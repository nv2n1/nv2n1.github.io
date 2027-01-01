---
title: "explain_getpgrp_or_die(3)"
name: "explain_getpgrp_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_getpgrp_or_die/"
description: "explain_getpgrp_or_die – get process group and report errors"
---

<p>explain_getpgrp_or_die – get process group and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/getpgrp.h&gt;
pid_t explain_getpgrp_or_die(pid_t pid);
pid_t explain_getpgrp_on_error(pid_t pid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_getpgrp_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_getpgrp</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_getpgrp_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_getpgrp</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>pid</i></dt> 
<dd>The pid, exactly as to be passed to the <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) system call.</dd>
</dl> <h3>API Inconsistencies</h3>
<p><b>Note:</b> the <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) function has two implementations. The POSIX.1 version has no arguments, while the BSD version has one argument. For simplicity of implementation, the argument list seen here includes the <i>pid</i> argument.</p>
<p>The POSIX.1 getpgid() semanatics can be obtained by calling getpgrp(0) on BSD systems, and this is the API for libexplain, even on systems that do not use the BSD API.</p> <h2>RETURN VALUE</h2>
<p>The <b>explain_getpgrp_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_getpgrp_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_getpgrp_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>pid_t result = explain_getpgrp_or_die(pid);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2)</dt> 
<dd>get process group</dd> 
<dt><i>explain_getpgrp</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2011 Peter Miller</p>
