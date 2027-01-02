---
title: "wdwrite(1)"
name: "wdwrite"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wdwrite/"
description: "wdwrite – writes keys and values to the defaults database"
---

<p>wdwrite – writes keys and values to the defaults database</p> <h2>SYNOPSIS</h2>
<pre><code>wdwrite domain option value</code></pre><h2>DESCRIPTION</h2>
<p><b>wdwrite</b> writes <i>option</i> and <i>value</i> to the specified <i>domain</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>WMAKER_USER_ROOT</dt> 
<dd>specifies the initial path for the Defaults directory. &quot;Defaults/&quot; is appended to this variable to determine the actual location of the databases. If the variable is not set, it defaults to &quot;~/GNUstep&quot;</dd>
</dl> <h2>FILES</h2>
<p>The domains reside in WMAKER_USER_ROOT/Defaults/</p> <h2>SEE ALSO</h2>
<p><b>wdread</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;.</p>
