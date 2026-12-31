---

title: "codepage(1)"
name: "codepage"
section: "1"
letter: "c"
url: "/docs/linux/man/1-codepage/"
description: "codepage – extract a codepage from an MSDOS codepage file"
---

<p>codepage – extract a codepage from an MSDOS codepage file</p>
 <h2>SYNOPSIS</h2>
<pre><code>codepage [ -c | -l | -L | -a | nnn ] file.cpi</code></pre><h2>DESCRIPTION</h2>
<p>The <b>codepage</b> command extracts codepages from an MSDOS codepage file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i></dt> 
<dd>Input file is a single codepage  </dd> 
<dt><i>-L</i></dt> 
<dd>Print header info (you don't want to see this).  </dd> 
<dt><i>-l</i></dt> 
<dd>List all codepages contained in the file.  </dd> 
<dt><i>-a</i></dt> 
<dd>Extract all codepages from the file  </dd> 
<dt><i>nnn</i></dt> 
<dd>(3 digits): extract codepage <i>nnn</i> from the file.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To create a file 850.cp, with codepage 850 from a file ega.cpi, execute:</p>

<p>codepage ega.cpi 850</p>
 <h2>AUTHORS</h2>
<p>Ahmed M. Naas &lt;ahmed@oea.xs4all.nl&gt; <br/> Andries Brouwer &lt;aeb@cwi.nl&gt; <br/> Manpage by Alastair McKinstry &lt;mckinstry@computer.org&gt;</p>
