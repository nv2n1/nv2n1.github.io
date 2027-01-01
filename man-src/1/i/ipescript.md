---
title: "ipescript(1)"
name: "ipescript"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipescript/"
description: "ipescript – Run an Ipe script (written in Lua)"
---

<p>ipescript – Run an Ipe script (written in Lua)</p> <h2>SYNOPSIS</h2>
<pre><code>ipescript script { arguments }</code></pre><h2>DESCRIPTION</h2>
<p><b>ipescript</b> runs an Ipe script written in Lua. The Ipe bindings are automatically available in the script. Ipescript looks for the script in any of the script directories.</p>

<p>The <i>script</i> argument should not contain the .lua extension.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p><b>ipescript</b> respects the following environment variables:</p>

<dl> 
<dt><b>IPELATEXDIR</b></dt> 
<dd>the directory where <b>ipetoipe</b> runs Pdflatex.</dd> 
<dt><b>IPELATEXPATH</b></dt> 
<dd>the directory containing pdflatex and xelatex. If not set, they are searched for on the path.</dd> 
<dt><b>IPESCRIPTS</b> a list of directories where Ipescript will look for</dt> 
<dd>scripts. When this variable is not set, Ipe searches first the current directory, then <i>~/.ipe/scripts</i>, and finally the system-wide Ipe script directory. When this variable is set, it should contain a list of directories, separated by semicolons. A single underscore is replaced by the system-wide Ipe script directory.</dd> 
<dt><b>IPEDEBUG</b></dt> 
<dd>set this to 1 for debugging output from <b>ipescript</b>.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Otfried Cheong</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs using Ipe bugzilla at <i>http://ipe.otfried.org/bugzilla.html</i></p>
 <h2>SEE ALSO</h2>
<p>Ipe is documented fully in <i>The Ipe Manual</i>, which is available online at <i>http://ipe.otfried.org/manual/manual.html .</i></p>
