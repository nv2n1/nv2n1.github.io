---
title: "cgrep(1)"
name: "cgrep"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgrep/"
description: "cgrep – like grep(1) over all indexed files"
---

<p>cgrep – like <a href="/docs/linux/man/1-grep/">grep</a>(1) over all indexed files</p> <h2>SYNOPSIS</h2>
<pre><code>cgrep [-c] [-h] [-i] [-l] [-n] regexp [ file... ]</code></pre><h2>DESCRIPTION</h2>
<p>Cgrep behaves like grep, searching for regexp, an RE2 (nearly PCRE) regular expression.</p>
<p>The -c, -h, -i, -l, and -n flags are as in grep, although note that as per Go's flag parsing convention, they cannot be combined: the option pair -i -n cannot be abbreviated to -in.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Suppress normal output; instead print a count of matching lines for each input file.</dd> 
<dt><b>-h</b></dt> 
<dd>Suppress the prefixing of file names on output.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case distinctions in both the <i>regexp</i> and the input files.</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which output would normally have been printed.</dd> 
<dt><b>-n</b></dt> 
<dd>Prefix each line of output with the 1-based line number within its input file.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Cgrep uses the index stored in $CSEARCHINDEX or, if that variable is unset or empty, $HOME/.csearchindex.</p>
 <h2>SEE ALSO</h2>
<p><b>cindex</b>(1), <b>csearch</b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Michael Stapelberg &lt;stapelberg@debian.org&gt;, for the Debian project (and may be used by others).</p>
