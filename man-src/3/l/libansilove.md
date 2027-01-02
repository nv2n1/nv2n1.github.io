---
title: "libansilove(3)"
name: "libansilove"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libansilove/"
description: "libansilove – Library for converting ANSI, ASCII, and other formats to PNG"
---

<p><code>libansilove</code> – Library for converting ANSI, ASCII, and other formats to PNG</p> <h2>DESCRIPTION</h2>
<p><code>libansilove</code> is a library to convert ANSi and artscene related file formats into PNG images, supporting ANSI (.ANS), PCBoard (.PCB), Binary (.BIN), Artworx (.ADF), iCE Draw (.IDF), Tundra (.TND) and XBin (.XB) formats.</p>
<p>It creates size optimized 4-bit PNG files and supports 80x25 and 80x50 PC fonts (including all the 14 MS-DOS charsets), Amiga fonts, and iCE colors.</p>
<p>All library functions take a context, defined as an <i>ansilove_ctx</i> structure in include/ansilove.h:</p> <pre>struct ansilove_ctx {
        uint8_t *buffer;
        size_t maplen;
        size_t length;
        struct ansilove_png png;
        uint8_t error;
};</pre> <p>Options are passed to the different loaders using the <i>ansilove_options</i> structure in include/ansilove.h:</p> <pre>struct ansilove_options {
        bool diz;
        bool dos;
        bool icecolors;
        bool truecolor;
        int16_t columns;
        uint8_t font;
        uint8_t bits;
        uint8_t mode;
        uint8_t scale_factor;
};</pre> <h2>AUTHORS</h2>
<p><code>libansilove</code> was written by Stefan Vogt, Brian Cassidy, and Frederic Cambus.</p>
