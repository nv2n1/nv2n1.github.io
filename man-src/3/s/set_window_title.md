---
title: "set_window_title(3)"
name: "set_window_title"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_window_title/"
description: "set_window_title – Sets the window title of the Allegro program."
---

<p>set_window_title – Sets the window title of the Allegro program.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_window_title(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>On platforms that are capable of it, this routine alters the window title for your Allegro program. Note that Allegro cannot set the window title when running in a DOS box under Windows. Example:</p>

<pre>   set_window_title(&quot;Allegro rules!&quot;);</pre>
 <h2>SEE ALSO</h2>
<p><b>set_close_button_callback</b>(3alleg4), <b>set_uformat</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>
