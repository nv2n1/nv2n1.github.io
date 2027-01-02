---
title: "cruft(8)"
name: "cruft"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cruft/"
description: "cruft – Check the filesystem for cruft (missing and unexplained files)"
---

<p>cruft – Check the filesystem for cruft (missing and unexplained files)</p> <h2>SYNOPSIS</h2>
<pre><code>cruft [ FILE ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cruft</b> is a program that goes over the Debian packaging system's database, and compares the contents of that with the files actually on your system, and produces a summary of the differences.</p> <h2>OPTIONS</h2>
<p>If a file is provided, cruft-ng will analyze this single file and print matching package(s) name(s). <br/> Without any option, cruft-ng will analyze the whole system.</p> <h2>FILES</h2>
<p>A user can tune execution by providing extra configuration files:</p>
<dl> 
<dt><b>/etc/cruft/ignore</b></dt> 
<dd>Do not process paths listed in this file, this can speed-up matching. Format is one line per path. Example values: /var/schroot/, /var/www/ ...</dd> 
<dt><b>/etc/cruft/filters/*</b></dt> 
<dd>Rules (glob-patterns) similar that are similar to those built-in into <i>cruft</i> package. The uppercase files are always processed, the lowercase ones are processed when matching package is installed.</dd> 
<dt><b>/etc/cruft/explain/*</b></dt> 
<dd>Shell scripts that will print-out a list of temporary file belonging to a package. The uppercase files are always processed, the lowercase ones are processed when matching package is installed.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>It is possible to get some debugging information from cruft by setting the variable <b>DEBUG.</b></p> <h2>CAVEAT</h2>
<p>The cleansing command <b>apt purge '~c'</b> should be run beforehand. Beware that this may cleanse old databases and currently unused settings you would have liked to preserve.</p> <h2>SEE ALSO</h2>
<p>Documentation from original cruft package: https://github.com/a-detiste/cruft/blob/master/README</p> <h2>AUTHOR</h2>
<p>This manual page was written by Alexandre Detiste &lt;alexandre@detiste.be&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
