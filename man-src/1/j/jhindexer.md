---
title: "jhindexer(1)"
name: "jhindexer"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jhindexer/"
description: "jhindexer – JavaHelp command line utility"
---

<p>jhindexer – JavaHelp command line utility</p> <h2>SYNOPSIS</h2>
<pre><code>jhindexer [ options ] [ file | folder ]</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>options</dt> 
<dd>Command-line options.</dd> 
<dt>file</dt> 
<dd>JavaHelp system content file. If the argument is a folder, the folder is searched recursively for JavaHelp system content files.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>jhindexer</b> creates a full-text search database used by the JavaHelp system full-text search engine to locate matches. You can use the jhsearch command to verify the validity of the database.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c file</dt> 
<dd>A configuration file name.</dd> 
<dt>-db dir</dt> 
<dd>The name of the database output folder. By default the output folder is named JavaHelpSearch and is created in the current folder.</dd> 
<dt>-locale lang_country_variant</dt> 
<dd>The name of the locale as described in java.util.Locale.For example: en_US (English, United States) or en_US_WIN (English, United States, Windows variant).</dd> 
<dt>-logfile file</dt> 
<dd>Captures jhindexer messages in a specified file. You can use this option to preserve jhindexer output on Win32 machines where the console window is dismissed after execution terminates.</dd> 
<dt>-nostop words</dt> 
<dd>Causes stop words to be indexed in the full-text search database.</dd> 
<dt>-verbose</dt> 
<dd>Displays verbose messages while processing.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jhsearch</b> (1)</p>
