---

title: "check-language-support(1)"
name: "check-language-support"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check-language-support/"
description: "check-language-support – returns the list of missing packages in order to provide a complete language environment"
---

<p><b>check-language-support</b> - returns the list of missing packages in order to provide a complete language environment</p> <h2>SYNOPSIS</h2>
<pre><code>check-language-support [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b> LANGUAGE, <b>--language</b>=<i>LANGUAGE</i></dt> 
<dd>target language code - if omitted, check for all languages on the system</dd> 
<dt><b>-d</b> DATADIR, <b>--datadir</b>=<i>DATADIR</i></dt> 
<dd>use an alternative data directory instead of the default <b>/usr/share/language-selector</b></dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>check all available languages</dd> 
<dt><b>--show-installed</b></dt> 
<dd>show installed packages as well as missing ones</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage has been written by Arne Goetje &lt;arne@ubuntu.com&gt;</p>
