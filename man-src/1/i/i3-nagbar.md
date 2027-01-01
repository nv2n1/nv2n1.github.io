---
title: "i3-nagbar(1)"
name: "i3-nagbar"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-nagbar/"
description: "i3-nagbar – displays an error bar on top of your screen"
---

<p>i3-nagbar – displays an error bar on top of your screen</p> <h2>SYNOPSIS</h2>
<pre><code>i3-nagbar [-m &lt;message&gt;] [-b &lt;button&gt; &lt;action&gt;] [-B &lt;button&gt; &lt;action&gt;] [-t warning|error] [-f &lt;font&gt;] [-v] [-p]</code></pre><h2>OPTIONS</h2>
<p><b>-v, --version</b></p>
<p>Display version number and exit.</p>
<p><b>-h, --help</b></p>
<p>Display a short help-message and exit.</p>
<p><b>-t, --type</b> <i>type</i></p>
<p>Display either a warning or error message. This only changes the color scheme for the i3-nagbar. Default: error.</p>
<p><b>-m, --message</b> <i>message</i></p>
<p>Display <i>message</i> as text on the left of the i3-nagbar.</p>
<p><b>-f, --font</b> <i>font</i></p>
<p>Select font that is being used.</p>
<p><b>-b, --button</b> <i>button</i> <i>action</i></p>
<p>Create a button with text <i>button</i>. The <i>action</i> are the shell commands that will be executed by this button. Multiple buttons can be defined. Will launch the shell commands inside a terminal emulator, using i3-sensible-terminal.</p>
<p><b>-B, --button-no-terminal</b> <i>button</i> <i>action</i></p>
<p>Same as above, but will execute the shell commands directly, without launching a terminal emulator.</p>
<p><b>-p, --primary</b></p>
<p>Always opens the i3-nagbar on the primary monitor. By default it opens on the focused monitor.</p> <h2>DESCRIPTION</h2>
<p>i3-nagbar is used by i3 to tell you about errors in your configuration file (for example). While these errors are logged to the logfile (if any), the past has proven that users are either not aware of their logfile or do not check it after modifying the configuration file.</p> <h2>EXAMPLE</h2> <pre>i3-nagbar -m 'You have an error in your i3 config file!' \
-b 'edit config' 'i3-sensible-editor ~/.config/i3/config'</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
