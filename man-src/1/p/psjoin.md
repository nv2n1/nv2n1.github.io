---

title: "psjoin(1)"
name: "psjoin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psjoin/"
description: "psjoin"
---

<p>psjoin</p> <h2>SYNOPSIS</h2>
<pre><code>psjoin [OPTION...] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Concatenate PDF or PostScript documents to standard output.</p>

<dl> 
<dt><b>FILE</b></dt> 
<dd>`-' or no FILE argument means standard input  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--even</b></dt> 
<dd>force each file to an even number of pages  </dd> 
<dt><b>-s</b>, <b>--save</b></dt> 
<dd>try to close unclosed save operators  </dd> 
<dt><b>-n</b>, <b>--nostrip</b></dt> 
<dd>do not strip prolog or trailer from input files  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd>
</dl> <h2>COMMENTS</h2>
<p>The --save and --nostrip options only apply to PostScript files.</p>
 <h2>AUTHOR</h2>
<pre>Reuben Thomas &lt;rrt@sc3d.org&gt;</pre>
