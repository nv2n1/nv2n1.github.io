---

title: "chmoddic(1)"
name: "chmoddic"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chmoddic/"
description: "chmoddic – change access rights for a directory"
---

<p><b><i>chmoddic</i></b> - change access rights for a directory</p> <h2>SYNOPSIS</h2>
<pre><code>chmoddic [{(-cs | - cannaserver} canna-server] {+ | -}{r|w|rw|wr} 
[-G] dicname</code></pre><h2>DESCRIPTION</h2>
<p>Add and/or remove READ/WRITE rights for the dictionary <i>dicname</i>. The access rights for the dictionary cannot be changed if it is being used.</p> <h2>OPTION</h2>
<dl> 
<dt><b><i>-cs </i></b><i>cannaserver</i> (or <b><i>-cannaserver </i></b><i>canna-server</i>)</dt> 
<dd>Specify the server machine which has a dictionary to be changed.</dd> 
<dt><b><i>-</i></b></dt> 
<dd>Remove the following access rights.</dd> 
<dt><b><i>+</i></b></dt> 
<dd>Add the following access rights.</dd> 
<dt><b><i>r</i></b></dt> 
<dd>Change READ rights. w can be specified at the same time.</dd> 
<dt><b><i>w</i></b></dt> 
<dd>Change WRITE rights. r can be specified at the same time.</dd> 
<dt><b><i>-G</i></b></dt> 
<dd>Change the access rights for the user's own group dictionary.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt><b><i>chmoddic -r +w test</i></b></dt> 
<dd>Remove READ rights from and add WRITE rights for user dictionary test.</dd> 
<dt><b><i>chmoddic +wr -G test</i></b></dt> 
<dd>Add READ/WRITE rights to group dictionary test.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><i>lsdic</i></b>(1), <b><i>mkdic</i></b>(1)</p>
