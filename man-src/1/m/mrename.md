---
title: "mrename(1)"
name: "mrename"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrename/"
description: "mrename – program to rename files"
---

<p>mrename – program to rename files</p> <h2>SYNOPSIS</h2>
<pre><code>mrename 'pattern' prefix [option]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mrename</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>mrename</b> is a tool for easy and automatic renaming of many files. The <b>'pattern'</b> is the pattern to search files to rename (quoted to avoid that bash resolve it), and <b>prefix</b> is the prefix that will be added to the name of each file. The two alternative <b>options</b> for copying or moving files in the new name are explained below. All parameters are needed, and you have to stay and launch the script in the same directory of the files to be renamed. The program should be able to write in this directory.</p> <h2>OPTIONS</h2>
<p>There are only the following three options.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>The option -c will copy each file with the new filename.</dd> 
<dt><b>-m</b></dt> 
<dd>The option -m will move each file in the new filename.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help.</dd>
</dl> <h2>EXAMPLE</h2>
<p>If you have a directory with two jpeg images prof.jpg and forp.jpg and you want to add them a prefix like item0, item1 etc.. (that is item0prof.jpg, item1forp.jpg etc..) do this:</p>
<p> <br/> cd /path/to/the/images <br/> mrename '*.jpg' item -c</p>
<p>to copy each matching file into another with the new name</p>
<p> <br/> mrename '*.jpg' item -m</p>
<p>to rename each file without keeping a copy with the previous name</p> <h2>Word-Wide-Web:</h2>
<p>http://alfalinux.sourceforge.net/mrename.php3</p> <h2>AUTHOR:</h2>
<p><i>Giancarlo -rofus- Erra</i> <br/> e-mail: rofus@mindless.com</p>
<p>This manual page was written by Dr. Guenter Bechly &lt;gbechly@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It is distributed under the GPL just like mrename itself.</p>
