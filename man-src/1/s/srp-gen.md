---
title: "srp-gen(1)"
name: "srp-gen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srp-gen/"
description: "srp-gen – generate a password verifier for the SRP protocol."
---

<p>srp-gen – generate a password verifier for the SRP protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>srp-gen [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>srp-gen</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>srp-gen</b> is a program that generates a password verifier for the Secure Remote Password protocol. The password verifier should be stored as ~/.lsh/srp-verifier on the target (remote) machine on which you want to authenticate using SRP.</p>
<p>For more information about SRP, see the &quot;srp&quot; node of the &quot;Getting started&quot; section of the Lsh manual available via the info system.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-l, --user=<i>username</i></b></dt> 
<dd>User name.</dd> 
<dt><b>-o, --output-file=<i>filename</i></b></dt> 
<dd>The file to output to. Default is to output to stdout.</dd> 
<dt><b>-p, --password=<i>password</i></b></dt> 
<dd>The password to use.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print lots of debug information.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress all warnings and diagnostic messages.</dd> 
<dt><b>--trace</b></dt> 
<dd>Detailed trace.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print verbose diagnostic messages.</dd> 
<dt><b>-f, --output-format=format</b></dt> 
<dd>The S-expression output format. Valid sexp formats are: transport, canonical, advanced and international.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--usage</b></dt> 
<dd>Show a short usage message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lsh</b>(1), <b>lshd</b>(1), <b>sexp-conv</b>(1). <br/> The lsh programs (including this one) are documented fully by <i>Lsh</i>, available via the Info system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Timshel Knoll &lt;timshel@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
