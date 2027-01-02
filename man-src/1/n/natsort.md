---
title: "natsort(1)"
name: "natsort"
section: "1"
letter: "n"
url: "/docs/linux/man/1-natsort/"
description: "natsort – Natural sorting for shell"
---

<p>natsort – Natural sorting for shell</p> <h2>DESCRIPTION</h2>
<p>usage: natsort [-h] [--version] [-p] [-f LOW HIGH] [-F LOW HIGH] [-e EXCLUDE]</p>
<dl> 
 
<dd>[-r] [-t {int,float,real,f,i,r}] [--nosign] [-s] [--noexp] [-l] [entries ...]</dd>
</dl>
<p>Performs a natural sort on entries given on the command-line.</p>
<p>Arguments are read from sys.argv.</p> <h3>positional arguments:</h3>
<dl> 
<dt>entries</dt> 
<dd>The entries to sort. Taken from stdin if nothing is given on the command line.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-p</b>, <b>--paths</b></dt> 
<dd>Interpret the input as file paths. This is not strictly necessary to sort all file paths, but in cases where there are OS-generated file paths like &quot;Folder/&quot; and &quot;Folder (1)/&quot;, this option is needed to make the paths sorted in the order you expect (&quot;Folder/&quot; before &quot;Folder (1)/&quot;).</dd> 
<dt><b>-f</b>, <b>--filter</b> LOW HIGH</dt> 
<dd>Used for keeping only the entries that have a number falling in the given range.</dd> 
<dt><b>-F</b>, <b>--reverse-filter</b> LOW HIGH</dt> 
<dd>Used for excluding the entries that have a number falling in the given range.</dd> 
<dt><b>-e</b>, <b>--exclude</b> EXCLUDE</dt> 
<dd>Used to exclude an entry that contains a specific number.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Returns in reversed order.</dd> 
<dt><b>-t</b>, <b>--number-type</b>, <b>--number_type</b> {int,float,real,f,i,r}</dt> 
<dd>Choose the type of number to search for. &quot;float&quot; will search for floating-point numbers. &quot;int&quot; will only search for integers. &quot;real&quot; is a shortcut for &quot;float&quot; with <b>--sign</b>. &quot;i&quot; is a synonym for &quot;int&quot;, &quot;f&quot; is a synonym for &quot;float&quot;, and &quot;r&quot; is a synonym for &quot;real&quot;.The default is int.</dd> 
<dt><b>--nosign</b></dt> 
<dd>Do not consider &quot;+&quot; or &quot;-&quot; as part of a number, i.e. do not take sign into consideration. This is the default.</dd> 
<dt><b>-s</b>, <b>--sign</b></dt> 
<dd>Consider &quot;+&quot; or &quot;-&quot; as part of a number, i.e. take sign into consideration. The default is unsigned.</dd> 
<dt><b>--noexp</b></dt> 
<dd>Do not consider an exponential as part of a number, i.e. 1e4, would be considered as 1, &quot;e&quot;, and 4, not as 10000. This only effects the <b>--number-type</b>=<i>float</i>.</dd> 
<dt><b>-l</b>, <b>--locale</b></dt> 
<dd>Causes natsort to use locale-aware sorting. You will get the best results if you install PyICU.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>natsort</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>natsort</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info natsort</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
