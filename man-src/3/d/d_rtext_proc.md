---

title: "d_rtext_proc(3)"
name: "d_rtext_proc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-d_rtext_proc/"
description: "d_text_proc, d_ctext_proc, d_rtext_proc – Dialogs procedure drawing text onto the screen. Allegro game programming library."
---

<p>d_text_proc, d_ctext_proc, d_rtext_proc – Dialogs procedure drawing text onto the screen. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int d_text_proc(int msg, DIALOG *d, int c);
int d_ctext_proc(int msg, DIALOG *d, int c);
int d_rtext_proc(int msg, DIALOG *d, int c);</code></pre><h2>DESCRIPTION</h2>
<p>These draw text onto the screen. The dp field should point to the string to display. d_ctext_proc() centers the string horizontally, and d_rtext_proc() right aligns it. Any '&amp;' characters in the string will be replaced with lines underneath the following character, for displaying keyboard shortcuts (as in MS Windows). To display a single ampersand, put &quot;&amp;&amp;&quot;. To draw the text in something other than the default font, set the dp2 field to point to your custom font data.</p>
 <h2>SEE ALSO</h2>
<p><b>exgui</b>(3alleg4), <b>exrgbhsv</b>(3alleg4)</p>
