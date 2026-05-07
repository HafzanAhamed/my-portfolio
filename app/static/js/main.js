document.addEventListener('DOMContentLoaded', () => {
  const alerts = document.querySelectorAll('.alert')
  const nav = document.querySelector('.portfolio-nav')
  const revealItems = document.querySelectorAll('.reveal')
  const parallaxItems = document.querySelectorAll('[data-parallax-speed]')
  const contactForm = document.querySelector('[data-contact-form]')
  const submitButton = document.querySelector('[data-submit-button]')
  const interactiveFields = document.querySelectorAll('.interactive-field')

  const applyNavState = () => {
    if (!nav) {
      return
    }

    nav.classList.toggle('scrolled', window.scrollY > 24)
  }

  applyNavState()
  window.addEventListener('scroll', applyNavState, { passive: true })

  if ('IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) {
            return
          }

          const delay = entry.target.dataset.revealDelay
          if (delay) {
            entry.target.style.setProperty('--reveal-delay', `${delay}ms`)
          }
          entry.target.classList.add('is-visible')
          observer.unobserve(entry.target)
        })
      },
      { threshold: 0.15 },
    )

    revealItems.forEach((item) => revealObserver.observe(item))
  } else {
    revealItems.forEach((item) => item.classList.add('is-visible'))
  }

  const updateParallax = () => {
    if (!parallaxItems.length || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      return
    }

    const scrollY = window.scrollY

    parallaxItems.forEach((item) => {
      const speed = Number(item.dataset.parallaxSpeed || 0)
      const offsetY = scrollY * speed
      item.style.transform = `translate3d(0, ${offsetY}px, 0)`
    })
  }

  updateParallax()
  window.addEventListener('scroll', updateParallax, { passive: true })

  interactiveFields.forEach((field) => {
    field.addEventListener('input', () => {
      const isValid = field.checkValidity()
      field.classList.toggle('is-valid', Boolean(field.value) && isValid)
      field.classList.toggle('is-invalid', Boolean(field.value) && !isValid)
    })
  })

  alerts.forEach((alertElement) => {
    setTimeout(() => {
      const closeButton = alertElement.querySelector('.btn-close')
      if (closeButton) {
        closeButton.click()
      }
    }, 5000)
  })

  if (contactForm && submitButton) {
    contactForm.addEventListener('submit', () => {
      submitButton.classList.add('is-loading')
      submitButton.setAttribute('disabled', 'true')
      const helper = document.querySelector('.form-helper')
      if (helper) {
        helper.textContent = 'Submitting through Flask backend...'
      }
    })
  }
})
