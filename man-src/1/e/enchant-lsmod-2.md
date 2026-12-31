---

title: "enchant-lsmod-2(1)"
name: "enchant-lsmod-2"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enchant-lsmod-2/"
description: "enchant-lsmod – list provider and dictionary information"
---

<p>enchant-lsmod – list provider and dictionary information</p> <h2>SYNOPSIS</h2>
<pre><code>enchant-lsmod-2 [[-lang|-word-chars] [language_tag]|-list-dicts|-help|-version]</code></pre><h2>DESCRIPTION</h2>
<p><b>enchant-lsmod-2</b> gives information about Enchant’s spell-checker providers and the dictionaries each offers. See <b>enchant</b>(5) for details about how the providers and dictionaries are located. If no command-line options are given, the available providers are listed.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-lang</b></dt> 
<dd>Show which provider and dictionary will be used for the given language, or all languages if none is supplied.</dd> 
<dt><b>-word-chars</b></dt> 
<dd>Show the extra word characters for the given language, if available. This is of little interest to most users.</dd> 
<dt><b>-list-dicts</b></dt> 
<dd>List the provider and dictionary for all available languages.</dd> 
<dt><b>-help</b></dt> 
<dd>Show brief help.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the program’s version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>enchant</b>(5)</p> <h2>AUTHOR</h2>
<p>Written by Dom Lachowicz and Reuben Thomas.</p>
