---

title: "getmode(3)"
name: "getmode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getmode/"
description: "getmode, setmode – modify mode bits"
---

<p><code>getmode</code>, <code>setmode</code> – modify mode bits</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;unistd.h&gt; (See libbsd(7)
    for include usage.)
  
  void *
  
  setmode(const
    char *mode_str);
mode_t
  
  getmode(const
    void *set, mode_t
    mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>setmode</code>() function accepts a string representation of a file mode change, compiles it to binary form, and returns an abstract representation that may be passed to <code>getmode</code>(). The string may be an numeric (octal) or symbolic string of the form accepted by <a href="/docs/linux/man/1-chmod/">chmod</a>(1), and may represent either an exact mode to set or a change to make to the existing mode.</p>
<p>The <code>getmode</code>() function adjusts the file permission bits given by <var>mode</var> according to the compiled change representation <var>set</var>, and returns the adjusted mode. While only the permission bits are altered, other parts of the file mode, particularly the type, may be examined.</p>
<p>Because some of the possible symbolic values are defined relative to the file creation mask, <code>setmode</code>() may call <a href="/docs/linux/man/2-umask/">umask</a>(2), temporarily changing the mask. If this occurs, the file creation mask will be restored before <code>setmode</code>() returns. If the calling program changes the value of its file creation mask after calling <code>setmode</code>(), <code>setmode</code>() must be called again to recompile the mode string if <code>getmode</code>() is to modify future file modes correctly.</p>
<p>If the mode passed to <code>setmode</code>() is invalid, <code>setmode</code>() returns <code>NULL</code>.</p>
<p>The value returned from <code>setmode</code>() is obtained from <code>malloc</code>() and should be returned to the system with <code>free</code>() when the program is done with it, generally after a call to <code>getmode</code>().</p> <h2>EXAMPLES</h2>
<p>The effects of the shell command ‘<code>chmod a+x myscript.sh</code>’ can be duplicated as follows:</p> <pre>const char *file = &quot;myscript.sh&quot;;
struct stat st;
mode_t newmode;

stat(file, &amp;st);
newmode = getmode(setmode(&quot;a+x&quot;), st.st_mode);
chmod(file, newmode);</pre> <h2>ERRORS</h2>
<p>The <code>setmode</code>() function may fail and set <var>errno</var> for any of the errors specified for the library routines <a href="/docs/linux/man/3-malloc/">malloc</a>(3) or <a href="/docs/linux/man/3-strtol/">strtol</a>(3). In addition, <code>setmode</code>() will fail and set <var>errno</var> to:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>mode</var> argument does not represent a valid mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chmod/">chmod</a>(1), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-umask/">umask</a>(2), <a href="/docs/linux/man/3-malloc/">malloc</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>getmode</code>() and <code>setmode</code>() functions first appeared in 4.4BSD.</p> <h2>BUGS</h2>
<p>The type of <var>set</var> should really be some opaque struct type used only by these functions rather than <var>void *</var>.</p>
