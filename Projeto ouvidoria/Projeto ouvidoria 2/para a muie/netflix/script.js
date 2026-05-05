// Header scroll effect
window.addEventListener('scroll', function() {
    const header = document.querySelector('.header');
    if (window.scrollY > 50) {
        header.classList.add('black');
    } else {
        header.classList.remove('black');
    }
});

// Carousel scroll
const carousel = document.querySelector('.carousel');
let isDown = false;
let startX;
let scrollLeft;

carousel.addEventListener('mousedown', (e) => {
    isDown = true;
    carousel.classList.add('active');
    startX = e.pageX - carousel.offsetLeft;
    scrollLeft = carousel.scrollLeft;
});

carousel.addEventListener('mouseleave', () => {
    isDown = false;
    carousel.classList.remove('active');
});

carousel.addEventListener('mouseup', () => {
    isDown = false;
    carousel.classList.remove('active');
});

carousel.addEventListener('mousemove', (e) => {
    if (!isDown) return;
    e.preventDefault();
    const x = e.pageX - carousel.offsetLeft;
    const walk = (x - startX) * 2;
    carousel.scrollLeft = scrollLeft - walk;
});

// Button interactions
document.querySelectorAll('.button').forEach(button => {
    button.addEventListener('click', function() {
        if (this.textContent.includes('ASSISTIR')) {
            alert('Reproduzindo filme...');
        } else {
            alert('Mais informações sobre o filme...');
        }
    });
});

// Movie hover effects
document.querySelectorAll('.movie-item').forEach(item => {
    item.addEventListener('click', function() {
        alert('Filme selecionado!');
    });
});

// Carousel navigation
function scrollCarousel(direction) {
    const carousel = document.querySelector('.carousel');
    const scrollAmount = 300;
    
    if (direction === 1) {
        carousel.scrollLeft += scrollAmount;
    } else {
        carousel.scrollLeft -= scrollAmount;
    }
}

// Auto scroll with arrow keys
document.addEventListener('keydown', function(e) {
    if (e.key === 'ArrowLeft') {
        scrollCarousel(-1);
    } else if (e.key === 'ArrowRight') {
        scrollCarousel(1);
    }
});