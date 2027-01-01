---

title: "chrpath(1)"
name: "chrpath"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chrpath/"
description: "chrpath – change the rpath or runpath in binaries"
---

<p>chrpath – change the rpath or runpath in binaries</p> <h2>SYNOPSIS</h2>
<pre><code>chrpath [ -v | --version ] [ -d | --delete ] [ -r &lt;path&gt; | --replace &lt;path&gt; ] [ -c | --convert ] [ -l | --list ] [ -h | --help ] &lt;program&gt; [ &lt;program&gt; ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chrpath</b> changes, lists or removes the rpath or runpath setting in a binary. The rpath, or runpath if it is present, is where the runtime linker should look for the libraries needed for a program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> | <b>--version</b></dt> 
<dd>Display program version number</dd> 
<dt><b>-d</b> | <b>--delete</b></dt> 
<dd>Delete current rpath or runpath setting</dd> 
<dt><b>-c</b> | <b>--convert</b></dt> 
<dd>Convert the rpath setting into a runpath setting</dd> 
<dt><b>-r <i>&lt;path&gt;</i> | --replace <i>&lt;path&gt;</i></b></dt> 
<dd>Replace current rpath or runpath setting with the path given. The new path must be shorter or the same length as the current path.</dd> 
<dt><b>-k</b> | <b>--keepgoing</b></dt> 
<dd>Do not fail on first error, but process all arguments before returning the error.</dd> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List the current rpath or runpath (default)</dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Show usage information.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>If all operations were successful</dd> 
<dt><b>&gt;</b>0</dt> 
<dd>if one of the operations failed. A failing operation terminates the program unless -k is specified.  </dd>
</dl> <h2>BUGS</h2>
<p>This program cannot create an RPATH tag if the ELF does not have one, and it can only replace an RPATH with one of equal or shorter length. (Moving ELF sections following a lengthened string table would be difficult and error-prone at best, and is sometimes outright impossible due to issues like limited ranges in jump instructions.)</p>
 <h2>AUTHOR</h2>
<p>The chrpath program was written by Petter Reinholdtsen &lt;pere@hungry.com&gt;, based on works by Geoffrey Keating &lt;geoffk@ozemail.com.au&gt; and Peeter Joot &lt;peeterjoot@protonmail.com&gt;.</p>
<p>This manual page was originally written by Tollef Fog Heen &lt;tfheen@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
