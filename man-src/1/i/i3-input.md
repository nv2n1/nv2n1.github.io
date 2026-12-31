---

title: "i3-input(1)"
name: "i3-input"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-input/"
description: "i3-input – interactively take a command for i3 window manager"
---

<p>i3-input – interactively take a command for i3 window manager</p> <h2>SYNOPSIS</h2>
<pre><code>i3-input [-s &lt;socket&gt;] [-F &lt;format&gt;] [-l &lt;limit&gt;] [-P &lt;prompt&gt;] [-f &lt;font&gt;] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>i3-input is a tool to take commands (or parts of a command) composed by the user, and send it/them to i3. This is useful, for example, for the mark/goto command.</p>
<p>You can press Escape to close i3-input without sending any commands.</p> <h2>OPTIONS</h2>
<p>-s &lt;socket&gt;</p>
<p>Specify the path to the i3 IPC socket (it should not be necessary to use this option, i3-input will figure out the path on its own).</p>
<p>-F &lt;format&gt;</p>
<p>Every occurrence of &quot;%s&quot; in the &lt;format&gt; string is replaced by the user input, and the result is sent to i3 as a command. Default value is &quot;%s&quot;.</p>
<p>-l &lt;limit&gt;</p>
<p>Set the maximum allowed length of the user input to &lt;limit&gt; characters. i3-input will automatically issue the command when the user input reaches that length.</p>
<p>-P &lt;prompt&gt;</p>
<p>Display the &lt;prompt&gt; string in front of user input text field. The prompt string is not included in the user input/command.</p>
<p>-f &lt;font&gt;</p>
<p>Use the specified X11 core font (use xfontsel to choose a font).</p>
<p>-v</p>
<p>Show version and exit.</p> <h2>EXAMPLES</h2>
<p>Mark a container with a single character:</p>
 <pre>i3-input -F 'mark %s' -l 1 -P 'Mark: '</pre> <p>Go to the container marked with above example:</p>
 <pre>i3-input -F '[con_mark=&quot;%s&quot;] focus' -l 1 -P 'Go to: '</pre> <h2>ENVIRONMENT</h2> <h3>I3SOCK</h3>
<p>i3-input handles the different sources of socket paths in the following order:</p>

<p>•I3SOCK environment variable</p>

<p>•I3SOCK gets overwritten by the -s parameter, if specified</p>

<p>•if neither are available, i3-input reads the socket path from the X11 property, which is the recommended way</p>

<p>•if everything fails, i3-input tries /tmp/i3-ipc.sock</p>
<p>The socket path is necessary to connect to i3 and actually issue the command.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
