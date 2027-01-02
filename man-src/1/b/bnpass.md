---
title: "bnpass(1)"
name: "bnpass"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnpass/"
description: "bnpass – bnetd password utility"
---

<p>bnpass – bnetd password utility</p> <h2>SYNOPSIS</h2>
<pre><code>bnpass [options] [--] [cleartextpassword]</code></pre><h2>DESCRIPTION</h2>
<p><b>bnpass</b> is a small utility which will output the ASCII hashed version of the clear text password in the same format as used in bnetd account files. This may be useful for writing a script to generate accounts or to reset a password in the bnetd user database.</p>
<p>If <i>cleartextpassword</i> is not specified you will be prompted to enter it into the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print its version number and exit.</dd> 
<dt><b>--</b></dt> 
<dd>Signal end of options. Any further arguments will be treated as passwords even if they begin with a &quot;-&quot;.</dd>
</dl> <h2>NOTES</h2>
<p>The current version is available with the bnetd distribution at:</p>

<p><i>http://www.bnetd.org/</i></p> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1), <b>bnchat</b>(1), <b>bnftp</b>(1)</p> <h2>AUTHOR</h2>
<p>Ross Combs (<i>ross@bnetd.org</i>)</p>
