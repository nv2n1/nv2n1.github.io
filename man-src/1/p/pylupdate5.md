---
title: "pylupdate5(1)"
name: "pylupdate5"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pylupdate5/"
description: "pylupdate5 – create or update Qt Linguist translation files for PyQt5 applications"
---

<p>pylupdate5 – create or update Qt Linguist translation files for PyQt5 applications</p> <h2>SYNOPSIS</h2>
<pre><code>pylupdate5 [OPTION]... PROJECT-FILE
pylupdate5 [OPTION]... SOURCE... -ts TRANSLATION-FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>pylupdate5</b> reads a qmake project file (.pro), finds the translatable strings in the specified sources and updates the translation files (.ts files) specified in it. The translation files are given to the translator who can use Qt Linguist to read the files and insert the translations. <br/> The .ts file format is a simple human-readable XML format that can be used with version control systems if required.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>-version</b></dt> 
<dd>Display the version of pylupdate5 and exit.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Explain what is being done.</dd> 
<dt><b>-noobsolete</b></dt> 
<dd>Drop all obsolete strings.</dd> 
<dt><b>-tr-function</b> <i>name</i></dt> 
<dd>Specify name of function that should be used instead of tr().</dd> 
<dt><b>-translate-function</b> <i>name</i></dt> 
<dd>Specify name of function that should be used instead of translate().  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written for Debian GNU/Linux by Torsten Marek &lt;shlomme@debian.org&gt; and Dmitry Shachnev &lt;mitya57@debian.org&gt;, but may freely be used by others.</p>
