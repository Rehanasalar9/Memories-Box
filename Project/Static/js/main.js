// Memory Journal - Main JavaScript File
// Handles animations, interactions, slideshow, and UI functionality

class MemoryJournal {
    constructor() {
        this.animationsEnabled = true;
        this.slideshow = null;
        this.init();
    }

    init() {
        this.setupAnimationToggle();
        this.setupNavigation();
        this.setupFlashMessages();
        this.setupSlideshow();
        this.setupMemoryDeletion();
        this.setupWelcomeModal();
        this.setupKeyboardNavigation();
    }

    // Animation Toggle
    setupAnimationToggle() {
        const toggle = document.getElementById('animationToggle');
        if (toggle) {
            toggle.addEventListener('change', (e) => {
                this.animationsEnabled = e.target.checked;
                document.body.classList.toggle('no-animations', !this.animationsEnabled);
                
                if (this.slideshow) {
                    this.slideshow.setAnimationsEnabled(this.animationsEnabled);
                }
            });
        }
    }

    // Navigation Toggle (Mobile)
    setupNavigation() {
        const navToggle = document.getElementById('navToggle');
        const navMenu = document.getElementById('navMenu');
        
        if (navToggle && navMenu) {
            navToggle.addEventListener('click', () => {
                navMenu.classList.toggle('active');
                
                // Animate hamburger menu
                const spans = navToggle.querySelectorAll('span');
                if (navMenu.classList.contains('active')) {
                    spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
                    spans[1].style.opacity = '0';
                    spans[2].style.transform = 'rotate(-45deg) translate(7px, -6px)';
                } else {
                    spans[0].style.transform = 'none';
                    spans[1].style.opacity = '1';
                    spans[2].style.transform = 'none';
                }
            });
            
            // Close menu when clicking outside
            document.addEventListener('click', (e) => {
                if (!navMenu.contains(e.target) && !navToggle.contains(e.target)) {
                    navMenu.classList.remove('active');
                    const spans = navToggle.querySelectorAll('span');
                    spans[0].style.transform = 'none';
                    spans[1].style.opacity = '1';
                    spans[2].style.transform = 'none';
                }
            });
        }
    }

    // Flash Messages Auto-hide
    setupFlashMessages() {
        const flashMessages = document.querySelectorAll('.flash-message');
        flashMessages.forEach((message, index) => {
            setTimeout(() => {
                message.style.opacity = '0';
                message.style.transform = 'translateX(100%)';
                setTimeout(() => message.remove(), 300);
            }, 5000 + (index * 1000));
        });
    }

    // Welcome Modal
    setupWelcomeModal() {
        const modal = document.getElementById('welcomeModal');
        if (modal) {
            // Close modal function
            window.closeWelcomeModal = () => {
                modal.style.opacity = '0';
                modal.style.visibility = 'hidden';
                setTimeout(() => modal.remove(), 300);
            };
            
            // Close on overlay click
            modal.addEventListener('click', (e) => {
                if (e.target === modal) {
                    closeWelcomeModal();
                }
            });
            
            // Close on escape key
            document.addEventListener('keydown', (e) => {
                if (e.key === 'Escape') {
                    closeWelcomeModal();
                }
            });
        }
    }

    // Memory Deletion
    setupMemoryDeletion() {
        window.deleteMemory = async (memoryId) => {
            if (!confirm('Are you sure you want to delete this memory? This action cannot be undone.')) {
                return;
            }
            
            try {
                const response = await fetch(`/memories/${memoryId}/delete`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    }
                });
                
                const data = await response.json();
                
                if (data.success) {
                    // Remove the memory card with animation
                    const memoryCard = document.querySelector(`[data-memory-id="${memoryId}"]`);
                    if (memoryCard) {
                        memoryCard.style.opacity = '0';
                        memoryCard.style.transform = 'scale(0.8)';
                        setTimeout(() => memoryCard.remove(), 300);
                    }
                    
                    // Show success message
                    this.showFlashMessage('Memory deleted successfully', 'success');
                    
                    // Check if no memories left
                    const remainingCards = document.querySelectorAll('.memory-card');
                    if (remainingCards.length === 0) {
                        setTimeout(() => {
                            window.location.reload();
                        }, 1000);
                    }
                } else {
                    this.showFlashMessage(data.message || 'Failed to delete memory', 'error');
                }
            } catch (error) {
                console.error('Error deleting memory:', error);
                this.showFlashMessage('An error occurred while deleting the memory', 'error');
            }
        };
    }

    // Show Flash Message
    showFlashMessage(message, type = 'info') {
        const flashContainer = document.getElementById('flashMessages');
        if (!flashContainer) return;
        
        const flashMessage = document.createElement('div');
        flashMessage.className = `flash-message ${type}`;
        flashMessage.innerHTML = `
            ${message}
            <button class="flash-close" onclick="this.parentElement.remove()">&times;</button>
        `;
        
        flashContainer.appendChild(flashMessage);
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            if (flashMessage.parentNode) {
                flashMessage.style.opacity = '0';
                flashMessage.style.transform = 'translateX(100%)';
                setTimeout(() => flashMessage.remove(), 300);
            }
        }, 5000);
    }

    // Slideshow Functionality
    setupSlideshow() {
        if (typeof window.memoriesData !== 'undefined' && window.memoriesData.length > 0) {
            this.slideshow = new Slideshow(window.memoriesData);
        }
    }

    // Keyboard Navigation
    setupKeyboardNavigation() {
        document.addEventListener('keydown', (e) => {
            // Slideshow controls
            if (this.slideshow && document.querySelector('.slideshow-container')) {
                if (e.key === 'ArrowLeft') {
                    e.preventDefault();
                    this.slideshow.previous();
                } else if (e.key === 'ArrowRight') {
                    e.preventDefault();
                    this.slideshow.next();
                } else if (e.key === ' ') {
                    e.preventDefault();
                    this.slideshow.togglePlayPause();
                }
            }
        });
    }
}

// Slideshow Class
class Slideshow {
    constructor(memories) {
        this.memories = memories;
        this.currentIndex = 0;
        this.isPlaying = false;
        this.interval = null;
        this.defaultInterval = 3500;
        this.animationsEnabled = true;
        
        this.elements = {
            display: document.getElementById('slideshowDisplay'),
            prevBtn: document.getElementById('prevBtn'),
            nextBtn: document.getElementById('nextBtn'),
            playPauseBtn: document.getElementById('playPauseBtn'),
            playIcon: document.getElementById('playIcon'),
            pauseIcon: document.getElementById('pauseIcon'),
            progressFill: document.getElementById('progressFill'),
            currentSlide: document.getElementById('currentSlide'),
            totalSlides: document.getElementById('totalSlides'),
            intervalSelect: document.getElementById('intervalSelect'),
            animationToggle: document.getElementById('slideshowAnimationToggle')
        };
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.updateDisplay();
        this.startAutoplay();
    }

    setupEventListeners() {
        // Control buttons
        this.elements.prevBtn?.addEventListener('click', () => this.previous());
        this.elements.nextBtn?.addEventListener('click', () => this.next());
        this.elements.playPauseBtn?.addEventListener('click', () => this.togglePlayPause());
        
        // Interval selector
        this.elements.intervalSelect?.addEventListener('change', (e) => {
            this.defaultInterval = parseInt(e.target.value);
            if (this.isPlaying) {
                this.stopAutoplay();
                this.startAutoplay();
            }
        });
        
        // Animation toggle
        this.elements.animationToggle?.addEventListener('change', (e) => {
            this.setAnimationsEnabled(e.target.checked);
        });
    }

    updateDisplay() {
        if (!this.elements.display || this.memories.length === 0) return;
        
        const memory = this.memories[this.currentIndex];
        
        // Update slide content
        this.elements.display.innerHTML = `
            <div class="slideshow-slide active">
                ${memory.image_path ? `
                    <div class="slide-image">
                        <img src="/static/images/${memory.image_path}" 
                             alt="${memory.title}" loading="lazy">
                    </div>
                ` : ''}
                <div class="slide-content">
                    <h2 class="slide-title">${memory.title}</h2>
                    <p class="slide-date">${memory.memory_date}</p>
                    <p class="slide-description">${memory.description}</p>
                </div>
            </div>
        `;
        
        // Update progress
        if (this.elements.progressFill) {
            const progress = ((this.currentIndex + 1) / this.memories.length) * 100;
            this.elements.progressFill.style.width = `${progress}%`;
        }
        
        // Update counter
        if (this.elements.currentSlide) {
            this.elements.currentSlide.textContent = this.currentIndex + 1;
        }
        
        if (this.elements.totalSlides) {
            this.elements.totalSlides.textContent = this.memories.length;
        }
        
        // Animate slide transition
        if (this.animationsEnabled) {
            const slide = this.elements.display.querySelector('.slideshow-slide');
            slide.style.opacity = '0';
            slide.style.transform = 'translateX(20px)';
            
            setTimeout(() => {
                slide.style.opacity = '1';
                slide.style.transform = 'translateX(0)';
            }, 50);
        }
    }

    next() {
        this.currentIndex = (this.currentIndex + 1) % this.memories.length;
        this.updateDisplay();
        this.resetAutoplay();
    }

    previous() {
        this.currentIndex = (this.currentIndex - 1 + this.memories.length) % this.memories.length;
        this.updateDisplay();
        this.resetAutoplay();
    }

    togglePlayPause() {
        if (this.isPlaying) {
            this.stopAutoplay();
        } else {
            this.startAutoplay();
        }
    }

    startAutoplay() {
        if (this.memories.length <= 1) return;
        
        this.isPlaying = true;
        this.updatePlayPauseButton();
        
        this.interval = setInterval(() => {
            this.next();
        }, this.defaultInterval);
    }

    stopAutoplay() {
        this.isPlaying = false;
        this.updatePlayPauseButton();
        
        if (this.interval) {
            clearInterval(this.interval);
            this.interval = null;
        }
    }

    resetAutoplay() {
        if (this.isPlaying) {
            this.stopAutoplay();
            this.startAutoplay();
        }
    }

    updatePlayPauseButton() {
        if (!this.elements.playIcon || !this.elements.pauseIcon) return;
        
        if (this.isPlaying) {
            this.elements.playIcon.style.display = 'none';
            this.elements.pauseIcon.style.display = 'block';
        } else {
            this.elements.playIcon.style.display = 'block';
            this.elements.pauseIcon.style.display = 'none';
        }
    }

    setAnimationsEnabled(enabled) {
        this.animationsEnabled = enabled;
        
        if (!enabled) {
            // Disable CSS transitions temporarily
            const slide = this.elements.display?.querySelector('.slideshow-slide');
            if (slide) {
                slide.style.transition = 'none';
            }
        }
    }
}

// Utility Functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    }
}

// Scroll Animations
function setupScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe elements for animation
    document.querySelectorAll('.feature-card, .memory-card').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
    
    // Add animation class styles
    const style = document.createElement('style');
    style.textContent = `
        .animate-in {
            opacity: 1 !important;
            transform: translateY(0) !important;
        }
    `;
    document.head.appendChild(style);
}

// Initialize Application
document.addEventListener('DOMContentLoaded', () => {
    const app = new MemoryJournal();
    
    // Setup scroll animations if animations are enabled
    if (app.animationsEnabled) {
        setupScrollAnimations();
    }
    
    // Add CSS custom properties for no-animation state
    const noAnimationStyles = document.createElement('style');
    noAnimationStyles.textContent = `
        .no-animations *,
        .no-animations *::before,
        .no-animations *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }
    `;
    document.head.appendChild(noAnimationStyles);
});

// Export for global access
window.MemoryJournal = MemoryJournal;