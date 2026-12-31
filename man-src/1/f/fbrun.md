---

title: "fbrun(1)"
name: "fbrun"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbrun/"
description: "fbrun – display run dialog window"
---

<p>fbrun – display run dialog window</p> <h2>SYNOPSIS</h2>
<pre><code>fbrun [options]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-fbrun/">fbrun</a>(1)</b> is basically equivalent to the “Run...” dialog in other desktop environments. This means that it is an easy way to start a program that isn’t contained in the menu (or needs a special set of parameters for this particular invocation).</p>
<p>Pressing “Enter” will close the window and execute the command in your present <b>$SHELL</b>. Pressing “Esc” will close the window and does not execute anything.</p>
<p>Another way fbrun can be useful is to be called from the menu with a preloaded command line that you can edit and then execute. An example might be sshing to a very long host name with lots of options of which one changes all the time. In this case, you could add an entry for fbrun to your menu that contains all the options and the host name. When you use said entry, you could edit the line as necessary and execute it.</p> <h2>OPTIONS</h2>
<p><b>-title</b> <i>title</i></p>
<p>Set title</p>
<p><b>-text</b> <i>text</i></p>
<p>Text input</p>
<p><b>-w</b> <i>width</i></p>
<p>Window width in pixels</p>
<p><b>-h</b> <i>height</i></p>
<p>Window height in pixels</p>
<p><b>-display</b> <i>display</i></p>
<p>Display name, defaults to <b>$DISPLAY</b></p>
<p><b>-pos</b> <i>x</i> <i>y</i></p>
<p>Window position in pixels</p>
<p><b>-nearmouse</b></p>
<p>Position the window under the mouse cursor</p>
<p><b>-fg</b> <i>color</i></p>
<p>Foreground text color. The default is <b>black</b></p>
<p><b>-bg</b> <i>color</i></p>
<p>Background color. The default is <b>white</b></p>
<p><b>-font</b> <i>name</i></p>
<p>Text font name</p>
<p><b>-hf</b> <i>filename</i></p>
<p>History file to load. The default is <b>~/.fluxbox/fbrun_history</b>.</p>
<p><b>-help</b></p>
<p>Show this help</p> <h2>EXAMPLE</h2> <pre>fbrun -fg black -bg white -text xterm -title &quot;run xterm&quot;</pre> <h2>AUTHORS</h2>
<p>This manpage was originally written by Bastian Kleineidam &lt;calvin at debian.org&gt; for the Debian distribution of fluxbox (but may be used by others).</p>
<p>It was then converted to asciidoc format by Jim Ramsay &lt;i.am at jimramsay.com&gt; for fluxbox-1.1.2</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>
