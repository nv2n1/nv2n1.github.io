---

title: "hlint(1)"
name: "hlint"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hlint/"
description: "HLint – haskell source code suggestions"
---

<p>HLint – haskell source code suggestions</p> <h2>SYNOPSIS</h2>
<pre><code>hlint [files/directories] [options]</code></pre><h2>DESCRIPTION</h2>
<p><i>HLint</i> is a tool for suggesting possible improvements to Haskell code. These suggestions include ideas such as using alternative functions, simplifying code and spotting redundancies.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b> <b>--help</b></dt> 
<dd>Display help message</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-r[file]</b> <b>--report</b>[=<i>file</i>]</dt> 
<dd>Generate a report in HTML</dd> 
<dt><b>-h</b> <i>file</i> <b>--hint</b>=<i>file</i></dt> 
<dd>Hint/ignore file to use</dd> 
<dt><b>-c</b> <b>--color</b>, <b>--colour</b></dt> 
<dd>Color the output (requires ANSI terminal)</dd> 
<dt><b>-i</b> <i>message</i> <b>--ignore</b>=<i>message</i></dt> 
<dd>Ignore a particular hint</dd> 
<dt><b>-s</b> <b>--show</b></dt> 
<dd>Show all ignored ideas</dd> 
<dt><b>-t</b> <b>--test</b></dt> 
<dd>Run in test mode</dd>
</dl> <h2>EXAMPLE</h2>
<p>&quot;To check all Haskell files in 'src' and generate a report type:&quot;</p>
<dl> 
 
<dd>hlint src <b>--report</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>HLint</b> is available in <i>/usr/share/doc/hlint/README.md.gz</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joachim Breitner &lt;nomeata@debian.org&gt; for the Debian system (but may be used by others).</p>
