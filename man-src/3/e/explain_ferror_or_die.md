---
title: "explain_ferror_or_die(3)"
name: "explain_ferror_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_ferror_or_die/"
description: "explain_ferror_or_die – check stream status and report errors"
---

<p>explain_ferror_or_die – check stream status and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/ferror.h&gt;
void explain_ferror_or_die(FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_ferror_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-ferror/">ferror</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_ferror</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_ferror_or_die(fp);</pre> <p>It is essential that this function cal be placed as close as possible to the I/O code that has caused the problem, otherwise intervening code could have altered the <i>errno</i> global variable.</p>
<dl> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-ferror/">ferror</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-ferror/">ferror</a></i>(3)</dt> 
<dd>check stream status</dd> 
<dt><i>explain_ferror</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-ferror/">ferror</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
