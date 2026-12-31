---
title: "textprintf_ex(3)"
name: "textprintf_ex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-textprintf_ex/"
description: "textprintf_ex – Formatted output of a string. Allegro game programming library."
---

<p>textprintf_ex – Formatted output of a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void textprintf_ex(BITMAP *bmp, const FONT *f, int x, int y, int color, int bg, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Formatted text output, using a printf() style format string. Due to an internal limitation, this function can't be used for extremely long texts. If you happen to reach this limit, you can work around it by using uszprintf() and textout_ex(), which don't have any. Example:</p>

<pre>   int player_score;
   ...
   textprintf_ex(screen, font, 10, 10, makecol(255, 100, 200),
                 -1, &quot;Score: %d&quot;, player_score);</pre>
 <h2>SEE ALSO</h2>
<p><b>font</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_centre_ex</b>(3alleg4), <b>textprintf_right_ex</b>(3alleg4), <b>textprintf_justify_ex</b>(3alleg4), <b>text_height</b>(3alleg4), <b>text_length</b>(3alleg4), <b>uszprintf</b>(3alleg4)</p>
