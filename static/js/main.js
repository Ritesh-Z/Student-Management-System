/* ============================================================
   Student Management System — Main JavaScript
   ============================================================ */

document.addEventListener('DOMContentLoaded', () => {
    'use strict';

    /* ----------------------------------------------------------
       1. Sidebar Toggle (Mobile)
    ---------------------------------------------------------- */
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');

    if (sidebarToggle) {
        sidebarToggle.addEventListener('click', () => {
            sidebar.classList.toggle('active');
            overlay.classList.toggle('active');
        });
    }

    if (overlay) {
        overlay.addEventListener('click', () => {
            sidebar.classList.remove('active');
            overlay.classList.remove('active');
        });
    }

    // Close sidebar on Escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && sidebar && sidebar.classList.contains('active')) {
            sidebar.classList.remove('active');
            if (overlay) overlay.classList.remove('active');
        }
    });

    /* ----------------------------------------------------------
       2. Auto-Dismiss Alerts
    ---------------------------------------------------------- */
    const autoDismissAlerts = () => {
        setTimeout(() => {
            const alerts = document.querySelectorAll('.alert-dismissible');
            alerts.forEach((alert) => {
                try {
                    // Use Bootstrap's Alert API if available
                    const bsAlert = new bootstrap.Alert(alert);
                    bsAlert.close();
                } catch (err) {
                    // Graceful fallback: fade out manually
                    alert.style.transition = 'opacity 0.4s ease';
                    alert.style.opacity = '0';
                    setTimeout(() => alert.remove(), 400);
                }
            });
        }, 5000);
    };
    autoDismissAlerts();

    /* ----------------------------------------------------------
       3. Delete Confirmation
    ---------------------------------------------------------- */
    const deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach((btn) => {
        btn.addEventListener('click', (e) => {
            const itemName = btn.dataset.name || 'this item';
            if (!confirm(`Are you sure you want to delete ${itemName}? This action cannot be undone.`)) {
                e.preventDefault();
            }
        });
    });

    /* ----------------------------------------------------------
       4. Dynamic Subject Filter for Attendance
    ---------------------------------------------------------- */
    const courseSelect = document.getElementById('id_course');
    const subjectSelect = document.getElementById('id_subject');

    if (courseSelect && subjectSelect) {
        courseSelect.addEventListener('change', function () {
            const courseId = this.value;

            // If there's an AJAX endpoint, fetch filtered subjects
            if (courseId && typeof subjectFilterUrl !== 'undefined') {
                fetch(`${subjectFilterUrl}?course_id=${courseId}`)
                    .then((response) => response.json())
                    .then((data) => {
                        subjectSelect.innerHTML = '<option value="">Select Subject</option>';
                        data.subjects.forEach((subject) => {
                            const option = document.createElement('option');
                            option.value = subject.id;
                            option.textContent = subject.name;
                            subjectSelect.appendChild(option);
                        });
                    })
                    .catch((err) => {
                        console.warn('Subject filter error:', err);
                    });
            }
            // Otherwise, let the server-side handle filtering on form submit
        });
    }

    /* ----------------------------------------------------------
       5. Card Entrance Animations
    ---------------------------------------------------------- */
    const animateCards = () => {
        const cards = document.querySelectorAll('.card, .stat-card');
        cards.forEach((card, index) => {
            card.style.animationDelay = `${index * 0.1}s`;
            card.classList.add('animate-fadeInUp');
        });
    };
    animateCards();

    /* ----------------------------------------------------------
       6. Active Sidebar Link Highlight
    ---------------------------------------------------------- */
    const highlightActiveSidebarLink = () => {
        const currentPath = window.location.pathname;
        const sidebarLinks = document.querySelectorAll('.sidebar-nav a');

        // Remove existing active classes
        sidebarLinks.forEach((link) => link.classList.remove('active'));

        let bestMatch = null;
        let bestLength = 0;

        sidebarLinks.forEach((link) => {
            const href = link.getAttribute('href');
            if (!href || href === '#') return;

            // Exact match takes priority
            if (href === currentPath) {
                bestMatch = link;
                bestLength = Infinity;
                return;
            }

            // Prefix match — pick the longest matching prefix
            if (currentPath.startsWith(href) && href.length > bestLength) {
                bestMatch = link;
                bestLength = href.length;
            }
        });

        if (bestMatch) {
            bestMatch.classList.add('active');
        }
    };
    highlightActiveSidebarLink();

    /* ----------------------------------------------------------
       7. Search Input UX Enhancements
    ---------------------------------------------------------- */
    const searchInput = document.getElementById('searchInput');

    if (searchInput) {
        // Clear button logic
        const clearBtn = searchInput.parentElement.querySelector('.search-clear');

        if (clearBtn) {
            clearBtn.addEventListener('click', () => {
                searchInput.value = '';
                searchInput.focus();
                clearBtn.style.display = 'none';
            });

            searchInput.addEventListener('input', () => {
                clearBtn.style.display = searchInput.value ? 'block' : 'none';
            });
        }

        // Submit search on Enter key
        searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const form = searchInput.closest('form');
                if (form) form.submit();
            }
        });
    }

    /* ----------------------------------------------------------
       8. Tooltips Initialization (Bootstrap)
    ---------------------------------------------------------- */
    const initTooltips = () => {
        try {
            const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
            tooltipTriggerList.forEach((el) => new bootstrap.Tooltip(el));
        } catch (err) {
            // Bootstrap JS not loaded — skip
        }
    };
    initTooltips();

    /* ----------------------------------------------------------
       9. Progress Bar Color Coding
    ---------------------------------------------------------- */
    const colorCodeProgressBars = () => {
        const bars = document.querySelectorAll('.progress-bar[data-percentage]');
        bars.forEach((bar) => {
            const pct = parseFloat(bar.dataset.percentage);
            bar.style.width = `${pct}%`;
            bar.classList.remove('high', 'medium', 'low');

            if (pct >= 75) {
                bar.classList.add('high');
            } else if (pct >= 60) {
                bar.classList.add('medium');
            } else {
                bar.classList.add('low');
            }
        });
    };
    colorCodeProgressBars();

    /* ----------------------------------------------------------
       10. Smooth Scroll-to-Top
    ---------------------------------------------------------- */
    const scrollTopBtn = document.getElementById('scrollTopBtn');

    if (scrollTopBtn) {
        window.addEventListener('scroll', () => {
            scrollTopBtn.style.display = window.scrollY > 300 ? 'flex' : 'none';
        });
        scrollTopBtn.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    /* ----------------------------------------------------------
       11. Form Validation Visual Feedback
    ---------------------------------------------------------- */
    const forms = document.querySelectorAll('.needs-validation');
    forms.forEach((form) => {
        form.addEventListener('submit', (e) => {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    /* ----------------------------------------------------------
       12. Print Page
    ---------------------------------------------------------- */
    const printBtn = document.getElementById('printBtn');
    if (printBtn) {
        printBtn.addEventListener('click', () => window.print());
    }

    /* ----------------------------------------------------------
       13. Table Row Click (optional — navigates to detail)
    ---------------------------------------------------------- */
    const clickableRows = document.querySelectorAll('tr[data-href]');
    clickableRows.forEach((row) => {
        row.style.cursor = 'pointer';
        row.addEventListener('click', (e) => {
            // Don't navigate if clicking an action button
            if (e.target.closest('.btn-action, .btn-delete, a, button')) return;
            window.location.href = row.dataset.href;
        });
    });

    /* ----------------------------------------------------------
       14. Responsive Window Resize — Close sidebar if wide
    ---------------------------------------------------------- */
    let resizeTimer;
    window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
            if (window.innerWidth > 768 && sidebar) {
                sidebar.classList.remove('active');
                if (overlay) overlay.classList.remove('active');
            }
        }, 150);
    });
});
