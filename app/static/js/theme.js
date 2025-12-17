// static/theme.js

// Cấu hình Tailwind CSS cho dự án NVR
tailwind.config = {
    theme: {
        extend: {
            colors: {
                nvr: '#1a1a1a',      // Màu nền chính (Dark gray)
                panel: '#2d2d2d',    // Màu các khối (Lighter gray)
                accent: '#00ff00',   // Màu điểm nhấn (Bright Green)
                danger: '#ef4444',   // Màu cảnh báo (Red)
            },
            fontFamily: {
                // Thêm font mono cho các thông số kỹ thuật nhìn cho "ngầu"
                mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'Monaco', 'Consolas', "Liberation Mono", "Courier New", 'monospace'],
            }
        }
    }
}