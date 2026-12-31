---

title: "alert(3)"
name: "alert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alert/"
description: "alert – Displays a popup alert box. Allegro game programming library."
---

<p>alert – Displays a popup alert box. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int alert(const char *s1, *s2, *s3, const char *b1, *b2, int c1, c2);</code></pre><h2>DESCRIPTION</h2>
<p>Displays a popup alert box, containing three lines of text (s1-s3), and with either one or two buttons. The text for these buttons is passed in `b1' and `b2' (`b2' may be NULL), and the keyboard shortcuts in `c1' and `c2' as ASCII value. Example:</p>

<pre>   if (!exists(CONFIG_FILE))
      alert(CONFIG_FILE, &quot;not found.&quot;, &quot;Using defaults.&quot;,
            &quot;&amp;Continue&quot;, NULL, 'c', 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns 1 or 2 depending on which button was clicked. If the alert is dismissed by pressing ESC when ESC is not one of the keyboard shortcuts, it treats it as a click on the second button (this is consistent with the common &quot;Ok&quot;, &quot;Cancel&quot; alert).</p>
 <h2>SEE ALSO</h2>
<p><b>alert3</b>(3alleg4), <b>gui_fg_color</b>(3alleg4), <b>exgui</b>(3alleg4), <b>expackf</b>(3alleg4), <b>exspline</b>(3alleg4)</p>
