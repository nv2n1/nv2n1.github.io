---

title: "smistrip(1)"
name: "smistrip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smistrip/"
description: "smistrip – extract MIB or PIB modules from text files, like RFCs or I-Ds"
---

<p>smistrip – extract MIB or PIB modules from text files, like RFCs or I-Ds</p> <h2>SYNOPSIS</h2>
<pre><code>smistrip [ -Vhn ] [ -d dir ] [ -m module ] [ file(s) ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>smistrip</b> program is used to extract MIB and PIB module files from ASCII documents like RFCs or Internet Drafts. Modules are identified by a starting ASN.1 DEFINITIONS clause and the matching END clause. The output is written to files named by the modules' names.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Show the smistrip version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-n</b></dt> 
<dd>Print only what would be extracted, but do not write any output file.</dd> 
<dt><b>-d </b><i>dir</i></dt> 
<dd>Write module file(s) to directory <i>dir</i> instead of the current working directory.</dd> 
<dt><b>-m </b><i>module</i></dt> 
<dd>Extract only the module <i>module</i> instead of all modules found in the input file(s).</dd> 
<dt><i>file(s)</i></dt> 
<dd>The input text file(s) from which modules will be extracted. If no file is given, input is read from stdin.</dd>
</dl>
<p>Note that <b>smistrip</b> tries to be smart about locating module start and end, detecting page breaks and blank lines near page breaks. It also tries to cut off blank prefixing columns from all lines of a modules. However, there might by documents that cannot be parsed correctly by <b>smistrip</b> and probably produce incorrect output. You might consider to use <b>smilint</b> on every extracted module file to check its syntactical correctness.</p> <h2>EXAMPLE</h2>
<p>This example extracts only the module IPV6-MIB from the file rfc2465 and writes it to the directory /usr/local/tmp.</p>
<pre>  $ smistrip -d /usr/local/tmp -m IPV6-MIB rfc2465</pre> <h2>SEE ALSO</h2>
<p>The <b>libsmi</b>(3) project is documented at <b>http://www.ibr.cs.tu-bs.de/projects/libsmi/</b>.</p>
<p><b><a href="/docs/linux/man/1-smilint/">smilint</a></b>(1)</p> <h2>AUTHOR</h2>
<p>(C) 1999-2004 F. Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt; <br/> (C) 2002 M. Bunkus, TU Braunschweig, Germany &lt;bunkus@ibr.cs.tu-bs.de&gt; <br/> and contributions by many other people.</p>
