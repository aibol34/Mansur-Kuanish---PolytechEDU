document.addEventListener('DOMContentLoaded', () => {
    const menuToggle = document.getElementById('menuToggle');
    const sidebar = document.getElementById('sidebar');
    if (menuToggle && sidebar) {
        menuToggle.addEventListener('click', () => sidebar.classList.toggle('open'));
    }

    const notifBtn = document.getElementById('notifBtn');
    const notifPanel = document.getElementById('notifPanel');
    if (notifBtn && notifPanel) {
        notifBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            notifPanel.classList.toggle('open');
        });
        document.addEventListener('click', (e) => {
            if (!notifPanel.contains(e.target) && e.target !== notifBtn) {
                notifPanel.classList.remove('open');
            }
        });
    }

    document.querySelectorAll('.progress-fill').forEach((bar) => {
        const w = bar.style.width;
        bar.style.width = '0';
        requestAnimationFrame(() => {
            setTimeout(() => { bar.style.width = w; }, 100);
        });
    });

    document.querySelectorAll('.flash').forEach((el) => {
        setTimeout(() => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(-8px)';
            setTimeout(() => el.remove(), 400);
        }, 5000);
    });

    document.querySelectorAll('form.quiz-form').forEach((form) => {
        const total = form.querySelectorAll('.question-card').length;
        const answeredEl = form.querySelector('#quizAnswered');
        const fillEl = form.querySelector('#quizProgressFill');
        const progressBar = form.querySelector('#quizProgressBar');
        const submitBtn = form.querySelector('#quizSubmitBtn');
        const hintEl = form.querySelector('#quizSubmitHint');

        const updateQuizProgress = () => {
            const groups = {};
            form.querySelectorAll('input[type=radio]').forEach((r) => {
                if (!groups[r.name]) groups[r.name] = false;
                if (r.checked) groups[r.name] = true;
            });
            const answered = Object.values(groups).filter(Boolean).length;
            const allAnswered = total > 0 && answered === total;

            form.querySelectorAll('.question-card').forEach((card) => {
                const name = card.querySelector('input[type=radio]')?.name;
                const done = name && groups[name];
                card.classList.toggle('is-answered', Boolean(done));
            });

            if (answeredEl) answeredEl.textContent = String(answered);
            if (fillEl) fillEl.style.width = total ? `${(answered / total) * 100}%` : '0%';
            if (progressBar) progressBar.setAttribute('aria-valuenow', String(answered));
            if (submitBtn) submitBtn.disabled = !allAnswered;
            if (hintEl) {
                hintEl.textContent = allAnswered
                    ? 'Все вопросы отвечены — можно отправить'
                    : `Осталось ответить: ${total - answered}`;
            }
        };

        form.querySelectorAll('input[type=radio]').forEach((radio) => {
            radio.addEventListener('change', updateQuizProgress);
        });
        updateQuizProgress();

        form.addEventListener('submit', (e) => {
            const groups = {};
            form.querySelectorAll('input[type=radio]').forEach((r) => {
                if (!groups[r.name]) groups[r.name] = false;
                if (r.checked) groups[r.name] = true;
            });
            const allAnswered = Object.values(groups).every(Boolean);
            if (!allAnswered) {
                e.preventDefault();
                const firstUnanswered = form.querySelector('.question-card:not(.is-answered)');
                if (firstUnanswered) {
                    firstUnanswered.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    firstUnanswered.style.animation = 'none';
                    requestAnimationFrame(() => {
                        firstUnanswered.style.animation = '';
                        firstUnanswered.classList.add('quiz-shake');
                        setTimeout(() => firstUnanswered.classList.remove('quiz-shake'), 500);
                    });
                }
                if (hintEl) hintEl.textContent = 'Ответьте на все вопросы перед отправкой';
            } else if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="loading"></span> Проверка...';
            }
        });
    });

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                }
            });
        },
        { threshold: 0.1 }
    );
    document.querySelectorAll('.stat-card, .course-card, .hover-lift').forEach((el) => observer.observe(el));
});
