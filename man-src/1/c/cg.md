---
title: "cg(1)"
name: "cg"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cg/"
description: "cg – Recursively grep for a pattern and store it."
---

<p>cg – Recursively grep for a pattern and store it.</p> <h2>SYNOPSIS</h2>
<pre><code>cg [ -l ] | [ [ -i ] pattern [ files ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cg </b> does a search though text files (usually source code) recursively for a pattern, storing matches and displaying the output in a human-readable fashion. It is intended to give some of the functionally of AT&amp;T's <a href="/docs/linux/man/1-cscope/">cscope</a>(1) tool, with the advantages of simplicity and not being language-specific. The script will colorize output if configured as such.</p>
<p>It is typically run with a Perl regular expression to search for. The search can be made case insensitive by using the <b>-i</b> option. A list of files may also be specified with an additional argument after the pattern. Put the files pattern in quotes to make it be matched by Perl rather than by the shell. Running the script with no arguments will recall the results of the previous search. After the search, entries found can be edited using the vg(1) script. The <b>-l</b> option shows the last log made.</p> <h2>SOME EXAMPLES</h2>
<p><b>cg</b> - alone recalls the previous search results.</p>
<p><b>cg -i pattern</b> - search the default list of files for all files matching the pattern (and case-insensitively).</p>
<p><b>cg pattern '*.c'</b> - search recursively for pattern in all *.c files. This automatically converts '*' to '.*' and '.' to '\.' for you and does a Perl pattern match on all files in the tree.</p>
<p><b>cg pattern *.c</b> - search through the shell-expanded list of *.c files, so not done recursively (in other words, only the files your shell pass to the script as arguments).</p>
<p><b>cg -l</b> - show the last log made.</p> <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-i </b></dt> 
<dd>Do a case-insensitive search.</dd> 
<dt><b>-l </b></dt> 
<dd>Show the last log made.</dd> 
<dt><b>-p </b></dt> 
<dd>Toggle the default pager option. <b>cg</b> has a bulit-in pager function, which can be enabled or disabled by default (in .cgvgrc). If the default is enabled, this option disables the pager; if the default is disabled, this option enables it.</dd> 
<dt><b>-P </b></dt> 
<dd>Force the built-in pager to be disabled.    </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>${HOME}/.cglast</i></dt> 
<dd>Log file of the last search.</dd> 
<dt><i>${HOME}/.cgvgrc</i></dt> 
<dd>Per-user configuration file (if the defaults are not desirable).</dd> 
<dt><i>${HOME}/.cgvg/*</i></dt> 
<dd>Log files in $HOSTNAME.shell_pid form with the log of the last search.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vg</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-cscope/">cscope</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>cg</b> was written by Joshua Uziel &lt;uzi@uzix.org&gt;.</p>
