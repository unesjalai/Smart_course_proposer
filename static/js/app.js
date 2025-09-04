// Okst - Academic Content Analyzer - Frontend JavaScript

document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    initializeLandingPage();
});

function initializeLandingPage() {
    // Navigation functionality
    initializeNavigation();

    // Smooth scrolling for anchor links
    initializeSmoothScrolling();

    // Course showcase functionality (if needed)
    initializeCourseShowcase();
}

function initializeNavigation() {
    const navbar = document.querySelector('.navbar');
    let lastScrollTop = 0;

    // Add scroll effect to navbar
    window.addEventListener('scroll', function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;

        if (scrollTop > 100) {
            navbar.style.background = 'rgba(255, 255, 255, 0.98)';
            navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
        } else {
            navbar.style.background = 'rgba(255, 255, 255, 0.95)';
            navbar.style.boxShadow = 'none';
        }

        lastScrollTop = scrollTop;
    });
}


function initializeSmoothScrolling() {
    // Add smooth scrolling to all anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();

            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                const headerOffset = 80;
                const elementPosition = target.offsetTop;
                const offsetPosition = elementPosition - headerOffset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}

function initializeCourseShowcase() {
    // Add any interactive functionality for course cards
    const courseCards = document.querySelectorAll('.course-card');

    courseCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-10px) scale(1.02)';
        });

        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
}

function initializeApp() {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const uploadBtn = document.getElementById('uploadBtn');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const fileInfo = document.getElementById('fileInfo');
    const fileName = document.getElementById('fileName');
    const fileSize = document.getElementById('fileSize');
    const progressSection = document.getElementById('progressSection');
    const progressFill = document.getElementById('progressFill');
    const progressText = document.getElementById('progressText');
    const resultsSection = document.getElementById('resultsSection');
    const resultsContent = document.getElementById('resultsContent');
    const errorSection = document.getElementById('errorSection');
    const errorMessage = document.getElementById('errorMessage');
    const retryBtn = document.getElementById('retryBtn');
    const excelDownload = document.getElementById('excelDownload');
    const csvDownload = document.getElementById('csvDownload');
    const headerDescription = document.getElementById('headerDescription');

    let selectedFile = null;
    let currentAnalysisType = null;

    function showMainButtons() {
        document.querySelector('.main-buttons').style.display = 'flex';
        document.getElementById('teachingOptions').style.display = 'none';
        document.getElementById('courseOptions').style.display = 'none';
        document.getElementById('backSection').style.display = 'none';
        document.querySelector('.upload-section').style.display = 'none';
        headerDescription.textContent = 'انتخاب نوع تحلیل مورد نظر خود را انتخاب کنید';
    }

    function showTeachingOptions() {
        document.querySelector('.main-buttons').style.display = 'none';
        document.getElementById('teachingOptions').style.display = 'block';
        document.getElementById('courseOptions').style.display = 'none';
        document.getElementById('backSection').style.display = 'block';
        document.querySelector('.upload-section').style.display = 'none';
        headerDescription.textContent = 'تحلیل محتوای علمی برای پیشنهاد دوره‌های قابل تدریس';
    }

    function showCourseOptions() {
        document.querySelector('.main-buttons').style.display = 'none';
        document.getElementById('teachingOptions').style.display = 'none';
        document.getElementById('courseOptions').style.display = 'block';
        document.getElementById('backSection').style.display = 'block';
        document.querySelector('.upload-section').style.display = 'none';
        headerDescription.textContent = 'تحلیل پروپوزال برای پیشنهاد دوره‌های مورد نیاز';
    }

    function selectAnalysisType(analysisType) {
        currentAnalysisType = analysisType;
        document.querySelector('.main-buttons').style.display = 'none';
        document.getElementById('teachingOptions').style.display = 'none';
        document.getElementById('courseOptions').style.display = 'none';
        document.getElementById('backSection').style.display = 'block';
        document.querySelector('.upload-section').style.display = 'block';

        // Update header description
        if (analysisType === 'courses') {
            headerDescription.textContent = 'پایان‌نامه، مقاله یا پروپوزال خود را بارگذاری کنید و پیشنهادات دوره و برنامه را دریافت کنید';
        } else {
            headerDescription.textContent = 'پایان‌نامه، مقاله یا پروپوزال خود را بارگذاری کنید و پیشنهادات دوره‌هایی که می‌توان تدریس کرد را دریافت کنید';
        }
    }

    // Main button event listeners
    const teachingBtn = document.getElementById('teachingBtn');
    const courseBtn = document.getElementById('courseBtn');
    const backBtn = document.getElementById('backBtn');

    if (teachingBtn) {
        teachingBtn.addEventListener('click', function(e) {
            console.log('Teaching button clicked');
            showTeachingOptions();
        });
    } else {
        console.error('Teaching button not found');
    }

    if (courseBtn) {
        courseBtn.addEventListener('click', function(e) {
            console.log('Course button clicked');
            showCourseOptions();
        });
    } else {
        console.error('Course button not found');
    }

    if (backBtn) {
        backBtn.addEventListener('click', function(e) {
            console.log('Back button clicked');
            showMainButtons();
        });
    } else {
        console.error('Back button not found');
    }

    // Option button event listeners
    document.querySelectorAll('.option-button').forEach(button => {
        button.addEventListener('click', (e) => {
            const analysisType = e.currentTarget.getAttribute('data-type');
            selectAnalysisType(analysisType);
        });
    });

    // File upload event listeners
    uploadBtn.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', handleFileSelect);

    // Drag and drop functionality
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleFileDrop);
    // Note: Removed duplicate click listener to prevent double triggering

    // Analyze button
    analyzeBtn.addEventListener('click', startAnalysis);

    // Retry button
    retryBtn.addEventListener('click', resetApp);

    // Initialize with main buttons
    showMainButtons();

    function handleFileSelect(event) {
        const file = event.target.files[0];
        if (file) {
            validateAndDisplayFile(file);
        }
    }

    function handleDragOver(event) {
        event.preventDefault();
        uploadArea.classList.add('dragover');
    }

    function handleDragLeave(event) {
        event.preventDefault();
        uploadArea.classList.remove('dragover');
    }

    function handleFileDrop(event) {
        event.preventDefault();
        uploadArea.classList.remove('dragover');

        const file = event.dataTransfer.files[0];
        if (file) {
            // Set the file input value for consistency
            const dt = new DataTransfer();
            dt.items.add(file);
            fileInput.files = dt.files;
            validateAndDisplayFile(file);
        }
    }

    function validateAndDisplayFile(file) {
        // Validate file type
        const fileName = file.name.toLowerCase();
        if (!fileName.endsWith('.pdf') && !fileName.endsWith('.docx')) {
            showError('لطفاً فقط فایل‌های PDF یا Word (.docx) را انتخاب کنید.');
            return;
        }

        // Validate file size (50MB limit)
        const maxSize = 50 * 1024 * 1024; // 50MB in bytes
        if (file.size > maxSize) {
            showError('حجم فایل نمی‌تواند بیشتر از ۵۰ مگابایت باشد.');
            return;
        }

        selectedFile = file;
        displayFileInfo(file);
    }

    function displayFileInfo(file) {
        fileName.textContent = file.name;
        fileSize.textContent = formatFileSize(file.size);
        fileInfo.style.display = 'flex';
        uploadArea.style.display = 'none';
        hideError();
    }

    function formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }

    function startAnalysis() {
        if (!selectedFile) {
            showError('لطفاً ابتدا یک فایل انتخاب کنید.');
            return;
        }

        if (!currentAnalysisType) {
            showError('لطفاً نوع تحلیل را انتخاب کنید.');
            return;
        }

        // Show progress section
        fileInfo.style.display = 'none';
        progressSection.style.display = 'block';
        hideError();

        // Start file upload and analysis
        uploadAndAnalyzeFile();
    }

    async function uploadAndAnalyzeFile() {
        const formData = new FormData();
        formData.append('file', selectedFile);
        formData.append('analysis_type', currentAnalysisType);

        try {
            updateProgress(10, 'در حال بارگذاری فایل...');

            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'خطا در بارگذاری فایل');
            }

            updateProgress(50, 'در حال تحلیل محتوا...');

            const result = await response.json();

            updateProgress(90, 'در حال تولید فایل‌های خروجی...');

            // Simulate final processing
            setTimeout(() => {
                updateProgress(100, 'تکمیل!');
                displayResults(result);
            }, 1000);

        } catch (error) {
            console.error('Upload error:', error);
            showError(error.message || 'خطا در پردازش فایل. لطفاً دوباره تلاش کنید.');
        }
    }

    function updateProgress(percentage, text) {
        progressFill.style.width = percentage + '%';
        progressText.textContent = text;
    }

    function displayResults(result) {
        progressSection.style.display = 'none';
        resultsSection.style.display = 'block';

        // Display results summary
        let resultsHtml = '<div class="results-summary">';

        if (result.results && result.results.courses) {
            const title = currentAnalysisType === 'teaching' ? 'دوره‌هایی که می‌توان تدریس کرد' : 'دوره‌های پیشنهادی';
            resultsHtml += `<h3>${title} (${result.results.courses.length})</h3>`;
            resultsHtml += '<ul>';
            result.results.courses.forEach(course => {
                resultsHtml += `<li><strong>${course.title || 'N/A'}</strong>`;
                if (course.description) resultsHtml += `<br><small>${course.description}</small>`;
                if (course.objectives && course.objectives.length > 0) {
                    resultsHtml += `<br><em>اهداف:</em> ${course.objectives.join(', ')}`;
                }
                if (course.audience) {
                    resultsHtml += `<br><em>مخاطب:</em> ${course.audience}`;
                }
                if (course.teaching_methods && course.teaching_methods.length > 0) {
                    resultsHtml += `<br><em>روش‌های تدریس:</em> ${course.teaching_methods.join(', ')}`;
                }
                resultsHtml += '</li>';
            });
            resultsHtml += '</ul>';
        }

        if (result.results && result.results.programs) {
            resultsHtml += `<h3>برنامه‌های پیشنهادی (${result.results.programs.length})</h3>`;
            resultsHtml += '<ul>';
            result.results.programs.forEach(program => {
                resultsHtml += `<li>${program}</li>`;
            });
            resultsHtml += '</ul>';
        }

        if (result.results && result.results.interdisciplinary_opportunities) {
            resultsHtml += `<h3>فرصت‌های میان‌رشته‌ای (${result.results.interdisciplinary_opportunities.length})</h3>`;
            resultsHtml += '<ul>';
            result.results.interdisciplinary_opportunities.forEach(opportunity => {
                resultsHtml += `<li>${opportunity}</li>`;
            });
            resultsHtml += '</ul>';
        }

        if (result.results && result.results.assessment_methods) {
            resultsHtml += `<h3>روش‌های ارزیابی (${result.results.assessment_methods.length})</h3>`;
            resultsHtml += '<ul>';
            result.results.assessment_methods.forEach(method => {
                resultsHtml += `<li>${method}</li>`;
            });
            resultsHtml += '</ul>';
        }

        resultsHtml += '</div>';
        resultsContent.innerHTML = resultsHtml;

        // Set download links
        excelDownload.href = result.excel_url;
        csvDownload.href = result.csv_url;
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorSection.style.display = 'block';
        progressSection.style.display = 'none';
        resultsSection.style.display = 'none';
    }

    function hideError() {
        errorSection.style.display = 'none';
    }

    function resetApp() {
        selectedFile = null;
        currentAnalysisType = null;
        fileInput.value = '';
        fileInfo.style.display = 'none';
        progressSection.style.display = 'none';
        resultsSection.style.display = 'none';
        uploadArea.style.display = 'block';
        hideError();
        updateProgress(0, '');
        showMainButtons();
    }
}

// Utility functions
function showNotification(message, type = 'info') {
    // Simple notification system
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'error' ? '#dc3545' : '#28a745'};
        color: white;
        padding: 15px 20px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        z-index: 1000;
        animation: slideIn 0.3s ease;
    `;

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Add notification styles dynamically
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(style);