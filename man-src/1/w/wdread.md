---
title: "wdread(1)"
name: "wdread"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wdread/"
description: "wdread – read value from defaults database"
---

<p><b>wdread</b> - read value from defaults database</p> <h2>SYNOPSIS</h2>
<pre><code>wdread [options] domain key</code></pre><h2>DESCRIPTION</h2>
<p><b>wdread</b> gets the value associated with the key <i>key</i> from the domain <i>domain</i> and prints it on stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The program <b>wdread</b> will exit with the following code:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>when the <i>key</i> was successfully found and its content printed.</dd> 
<dt><b>1</b></dt> 
<dd>if the program was not invoked properly (unknown option or incorrect argument count).</dd> 
<dt><b>1</b></dt> 
<dd>if the <i>domain</i>'s file could not be read (probably nonexistent domain).</dd> 
<dt><b>2</b></dt> 
<dd>if the <i>key</i> was not found in the <i>domain</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wdwrite</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;, wdread is a part of Window Maker, was cowardly remade from wdwrite.c; by judas@hell on Jan 26 2001</p>
<p>This manpage was written by Rodolfo García Peñas (kix) for the Debian GNU/Linux system (but may be used by others).</p>
