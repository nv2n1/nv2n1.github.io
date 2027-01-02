---
title: "wmgenmenu(1)"
name: "wmgenmenu"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmgenmenu/"
description: "wmgenmenu – Writes a menu structure usable as ~/GNUstep/Defaults/WMRootMenu to stdout"
---

<p><b>wmgenmenu</b> - Writes a menu structure usable as ~/GNUstep/Defaults/WMRootMenu to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>wmgenmenu [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmgenmenu</b> writes a menu structure usable as ~/GNUstep/Defaults/WMRootMenu to stdout.</p>
<p>The output format is a <i>PropList</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd>
</dl> <h2>BUGS</h2>
<p>The program is using a built-in structure and list of applications, which means it cannot discover new programs, but it filters the programs that cannot be found in the <b>PATH</b>.</p> <h2>SEE ALSO</h2>
<p><b>wmmenugen</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>wmgenmenu is a part of Window Maker. It was written by Carlos R. Mafra and Tamas TEVESZ.</p>
<p>This manpage was written by Rodolfo García Peñas (kix) for the Debian GNU/Linux system (but may be used by others).</p>
