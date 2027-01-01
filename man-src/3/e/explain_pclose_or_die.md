---
title: "explain_pclose_or_die(3)"
name: "explain_pclose_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_pclose_or_die/"
description: "explain_pclose_or_die – process I/O and report errors"
---

<p>explain_pclose_or_die – process I/O and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/pclose.h&gt;
int explain_pclose_or_die(FILE *fp);
int explain_pclose_success(FILE *fp);
void explain_pclose_success_or_die(FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>These functions may be used to wait for program termination, and then reprt errors returned by the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call.</p> <h3>explain_pclose_or_die</h3>
<p>int explain_pclose_or_die(FILE *fp);</p>
<p>The <b>explain_pclose_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_pclose</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int status = explain_pclose_or_die(fp);</pre> <dl> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success, see <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) for more information. On failure, prints an explanation and exits.</dd>
</dl> <h3>explain_pclose_success_or_die</h3>
<p>void explain_pclose_success_or_die(FILE *);</p>
<p>The <b>explain_pclose_success_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call. On failure, including any exit status other than EXIT_SUCCESS, an explanation will be printed to <i>stderr</i>, obtained from <i>explain_pclose</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_pclose_success_or_die(fp);</pre> <dl> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h3>explain_pclose_success</h3>
<p>int explain_pclose_success(FILE *fp);</p>
<p>The <b>explain_pclose_success</b> function is used to call the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call. On failure, including any exit status other than EXIT_SUCCESS, an explanation will be printed to <i>stderr</i>, obtained from <i>explain_pclose</i>(3). However, the priniting of an error message does <b>not</b> also cause <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2) to be called.</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int status = explain_pclose_success(command);</pre> <dl> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>the value returned by the <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call. In all cases other than EXIT_SUCCESS, an error message will also have been printed to stderr.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3)</dt> 
<dd>process I/O</dd> 
<dt><i>explain_pclose</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
