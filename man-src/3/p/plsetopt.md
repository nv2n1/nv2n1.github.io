---
title: "plsetopt(3)"
name: "plsetopt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsetopt/"
description: "plsetopt – Set any command-line option"
---

<p><b>plsetopt</b> - Set any command-line option</p> <h2>SYNOPSIS</h2>
<pre><code>PLINT plsetopt(opt, optarg)</code></pre><h2>DESCRIPTION</h2>
<p>Set any command-line option internally from a program before it invokes <b>plinit</b>(3plplot). opt is the name of the command-line option and optarg is the corresponding command-line option argument.</p>
<p>This function returns 0 on success.</p>
<p>Redacted form: <b>plsetopt(opt, optarg)</b></p>
<p>This function is used in example 14.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>opt</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the command-line option.</dd> 
<dt><i>optarg</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the argument of the command-line option.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
