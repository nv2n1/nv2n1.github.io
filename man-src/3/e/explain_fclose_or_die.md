---
title: "explain_fclose_or_die(3)"
name: "explain_fclose_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fclose_or_die/"
description: "explain_fclose_or_die – close a stream and report errors"
---

<p>explain_fclose_or_die – close a stream and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fclose.h&gt;
void explain_fclose_or_die(FILE *fp);</code></pre><h2>DESCRIPTION</h2>
<p>The explain_fclose_or_die function is used to <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3) and <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) the given stream. If there is an error, it will be reported using <i>explain_fclose</i>(3), and then terminates by calling exit(EXIT_FAILURE).</p> <pre>explain_fclose_or_die(fp);</pre> <dl> 
<dt><i>fp</i></dt> 
<dd>The fp, exactly as to be passed to the <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>Only returns on success. Reports error and process exits on failure.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
