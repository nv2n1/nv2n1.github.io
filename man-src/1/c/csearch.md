---
title: "csearch(1)"
name: "csearch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csearch/"
description: "csearch – like grep(1) over all indexed files"
---

<p>csearch – like <a href="/docs/linux/man/1-grep/">grep</a>(1) over all indexed files</p> <h2>SYNOPSIS</h2>
<pre><code>csearch [-c] [-f fileregexp] [-h] [-i] [-l] [-n] regexp</code></pre><h2>DESCRIPTION</h2>
<p>Csearch behaves like grep over all indexed files, searching for regexp, an RE2 (nearly PCRE) regular expression.</p>
<p>The -c, -h, -i, -l, and -n flags are as in grep, although note that as per Go's flag parsing convention, they cannot be combined: the option pair -i -n cannot be abbreviated to -in.</p>
<p>The -f flag restricts the search to files whose names match the RE2 regular expression fileregexp.</p>
<p>Csearch relies on the existence of an up-to-date index created ahead of time. To build or rebuild the index that csearch uses, run:</p>
<p>	cindex path...</p>
<p>where path... is a list of directories or individual files to be included in the index. If no index exists, this command creates one. If an index already exists, cindex overwrites it. See <b>cindex</b>(1) for more details.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Suppress normal output; instead print a count of matching lines for each input file.</dd> 
<dt><b>-f fileregexp</b></dt> 
<dd>Restricts the search to files whose names match the RE2 regular expression <i>fileregexp</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Suppress the prefixing of file names on output.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case distinctions in both the <i>regexp</i> and the input files.</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which output would normally have been printed.</dd> 
<dt><b>-n</b></dt> 
<dd>Prefix each line of output with the 1-based line number within its input file.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Csearch uses the index stored in $CSEARCHINDEX or, if that variable is unset or empty, $HOME/.csearchindex.</p>
 <h2>SEE ALSO</h2>
<p><b>cindex</b>(1), <b>cgrep</b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Michael Stapelberg &lt;stapelberg@debian.org&gt;, for the Debian project (and may be used by others).</p>
