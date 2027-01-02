---
title: "vis-clipboard(1)"
name: "vis-clipboard"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vis-clipboard/"
description: "vis-clipboard – Read from or write to the system clipboard"
---

<p><code>vis-clipboard</code> – Read from or write to the system clipboard</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vis-clipboard</code></td> <td><code>--usable</code></td> </tr>
</table><table> <tr> <td><code>vis-clipboard</code></td> <td><code>--copy</code> [<code>--selection</code> <var>selection</var>]</td> </tr>
</table><table> <tr> <td><code>vis-clipboard</code></td> <td><code>--paste</code> [<code>--selection</code> <var>selection</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vis-clipboard</code> wraps various system-specific tools for interacting with a system clipboard, like xsel(1) for X11, pbcopy(1) for Mac OS X, and /dev/clipboard on Cygwin.</p>
<p><code>vis-clipboard</code> can run in three different ways, depending on the flag given on the command-line.</p>
<dl> 
<dt><code>--usable</code></dt> 
<dd>In this mode, <code>vis-clipboard</code> looks for a way to interface with the system clipboard. If it finds one, it terminates with exit code 0. If no interface to the system clipboard is available, it terminates with exit code 1.</dd> 
<dt><code>--copy</code></dt> 
<dd>In this mode, <code>vis-clipboard</code> reads the content of standard input, and stores it in the system clipboard.</dd> 
<dt><code>--paste</code></dt> 
<dd>In this mode, <code>vis-clipboard</code> reads the content of the system clipboard, and writes it to standard output.</dd> 
<dt><code>--selection</code> <var>selection</var></dt> 
<dd>specify which selection to use, options are &quot;primary&quot; or &quot;clipboard&quot;. Silently ignored on platforms with a single clipboard.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the operation of <code>vis-clipboard</code>:</p>
<dl> 
<dt><code>DISPLAY</code></dt> 
<dd>If non-empty, <code>vis-clipboard</code> will prefer to access the X11 clipboard even if other options are available.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>vis-clipboard</code> utility exits 0 on success, and &gt;0 if an error occurs. When run with the <code>--usable</code> flag, an exit status of 0 means that it found a supported system-specific tool, while 1 means that clipboard access is not available.</p> <h2>EXAMPLES</h2>
<p>Test whether clipboard access is available:</p> <pre>if vis-clipboard --usable; then
	echo &quot;Clipboard access available&quot;
else
	echo &quot;No clipboard&quot;
fi</pre> <p>Copy a friendly greeting to the clipboard:</p> <pre>echo &quot;Hello, World&quot; | vis-clipboard --copy</pre> <p>Send the current contents of the system clipboard to be recorded and analyzed:</p> <pre>vis-clipboard --paste | curl -d - https://www.nsa.gov/</pre> <h2>SEE ALSO</h2>
<p>pbcopy(1), pbpaste(1), vis(1), <a href="/docs/linux/man/1-xclip/">xclip</a>(1), xsel(1)</p>
