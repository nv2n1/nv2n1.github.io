---
title: "al_do_multiline_text(3)"
name: "al_do_multiline_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_do_multiline_text/"
description: "al_do_multiline_text – Allegro 5 API"
---

<p>al_do_multiline_text – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_do_multiline_text(const ALLEGRO_FONT *font,
   float max_width, const char *text,
   bool (*cb)(int line_num, const char *line, int size, void *extra),
   void *extra)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function processes the text and splits it into lines as al_draw_multiline_text(3alleg5) would, and then calls the callback cb once for every line. This is useful for custom drawing of multiline text, or for calculating the size of multiline text ahead of time. See the documentation on al_draw_multiline_text(3alleg5) for an explanation of the splitting algorithm.</p>
<p>For every line that this function splits text into the callback cb will be called once with the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>line_num - the number of the line starting from zero and counting up</dd> 
<dt>•</dt> 
<dd>line - a pointer to the beginning character of the line (see below)</dd> 
<dt>•</dt> 
<dd>size - the size of the line (0 for empty lines)</dd> 
<dt>•</dt> 
<dd>extra - the same pointer that was passed to al_do_multiline_text</dd>
</dl>
<p>Note that line is <i>not</i> guaranteed to be a NUL-terminated string, but will merely point to a character within text or to an empty string in case of an empty line. If you need a NUL-terminated string, you will have to copy line to a buffer and NUL-terminate it yourself. You will also have to make your own copy if you need the contents of line after cb has returned, as line is <i>not</i> guaranteed to be valid after that.</p>
<p>If the callback cb returns false, al_do_multiline_text will stop immediately, otherwise it will continue on to the next line.</p> <h2>SINCE</h2>
<p>5.1.9</p> <h2>SEE ALSO</h2>
<p>al_draw_multiline_text(3alleg5)</p>
