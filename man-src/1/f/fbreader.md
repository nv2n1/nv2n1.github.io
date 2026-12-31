---
title: "fbreader(1)"
name: "fbreader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbreader/"
description: "FBReader – e-book reader"
---

<p>FBReader – e-book reader</p> <h2>SYNOPSIS</h2>
<pre><code>FBReader [-lang language] [e-book]</code></pre><h2>DESCRIPTION</h2>
<p>FBReader is an e-book reader. It supports most open e-book formats, and can read compressed e-book archives.</p>
<p>For more information on using the program, see the &quot;About FBReader&quot; button on its toolbar.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-lang </b><i>language</i><b></b></dt> 
<dd>Language for user interface. Current version (0.12.0) of fbreader supports Arabic (specify <b>-lang ar</b> option), Chinese (<b>-lang zh</b>), Czech (<b>-lang cs</b>), Dutch (<b>-lang nl</b>), English (<b>-lang en</b>), Finnish (<b>-lang fi</b>), French (<b>-lang fr</b>), German (<b>-lang de</b>), Hungarian (<b>-lang hu</b>), Indonesian (<b>-lang id</b>), Italian (<b>-lang it</b>), Lithuanian (<b>-lang lt</b>), Russian (<b>-lang ru</b>), Spanish (<b>-lang es</b>) and Swedish (<b>-lang sv</b>) and Ukrainian (<b>-lang uk</b>).</dd> 
<dt><i>e-book</i></dt> 
<dd>Name of file to open. If this parameter is missing or if FBReader cannot open the specified file, the last opened file will be reopened. If you start FBReader for the first time or the last opened file is missing, &quot;About FBReader&quot; text will be opened.</dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was written by Joey Hess &lt;joeyh@debian.org&gt; and Nikolay Pultsin &lt;geometer@fbreader.org&gt; for the Debian system, but may be freely reused on other systems.</p>
