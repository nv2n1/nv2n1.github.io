---
title: "explain_pathconf_or_die(3)"
name: "explain_pathconf_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_pathconf_or_die/"
description: "explain_pathconf_or_die – get configuration values and report errors"
---

<p>explain_pathconf_or_die – get configuration values and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/pathconf.h&gt;
long explain_pathconf_or_die(const char *pathname, int name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_pathconf_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_pathconf</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>long value = explain_pathconf_or_die(pathname, name);</pre><p>Note that a −1 return value is still possible, meaning the system does not have a limit for the requested resource.</p><dl> 
<dt><i>pathname</i></dt> 
<dd>The pathname, exactly as to be passed to the <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) system call.</dd> 
<dt><i>name</i></dt> 
<dd>The name, exactly as to be passed to the <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3)</dt> 
<dd>get configuration values for files</dd> 
<dt><i>explain_pathconf</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
