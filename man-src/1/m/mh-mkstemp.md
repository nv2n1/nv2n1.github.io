---

title: "mh-mkstemp(1)"
name: "mh-mkstemp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mh-mkstemp/"
description: "mkstemp – create a temporary file"
---

<p>mkstemp – create a temporary file</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/mkstemp [-help] [-version] [-directory directory] [-prefix prefix] [-suffix suffix]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkstemp</b> creates a temporary file using <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></i>(3), or if the <b>-suffix</b> switch is available and used, <i><a href="/docs/linux/man/3-mkstemps/">mkstemps</a></i>(3). The file name identifies a unique, newly created file, and always contains 6 characters that appear to be random.</p>
<p>The <b>-directory</b> switch specifies a <i>directory</i> in which to create the file.</p>
<p>The <b>-prefix</b> switch specifies an initial part, before the 6 characters, of the file name.</p>
<p>The <b>-suffix</b> switch is only supported on platforms that provide the <i><a href="/docs/linux/man/3-mkstemps/">mkstemps</a></i>(3) library function. It specifies a <i>suffix</i> to appear after the 6 characters; if it should begin with a special character such as a period, that must be explicit in <i>suffix</i>.</p>
<p>Unlike arguments to most switches of other <b>nmh</b> commands, the arguments to <b>mkstemp</b> switches can begin with a dash.</p> <h2>EXIT STATUS</h2>
<p>If <b>mkstemp</b> successfully creates the temporary file, it prints the file name on standard output and exits with status 0. On failure, it prints a diagnostic message on standard error and exits with status 1.</p> <h2>PROFILE COMPONENTS</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></i>(3), <i><a href="/docs/linux/man/3-mkstemps/">mkstemps</a></i>(3)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>-directory</dt> 
<dd>current directory</dd> 
<dt>-prefix</dt> 
<dd>none</dd> 
<dt>-suffix</dt> 
<dd>none</dd>
</dl>
