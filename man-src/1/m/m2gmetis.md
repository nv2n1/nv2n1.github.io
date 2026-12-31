---

title: "m2gmetis(1)"
name: "m2gmetis"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m2gmetis/"
description: "m2gmetis – manual page for m2gmetis 5.1.0"
---

<p>m2gmetis – manual page for m2gmetis 5.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>m2gmetis [options] &lt;meshfile&gt; &lt;graphfile&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Required parameters</dd>
</dl>
<dl> 
<dt>meshfile</dt> 
<dd>Stores the input mesh.</dd> 
<dt>graphfile</dt> 
<dd>The filename of the output graph.</dd>
<dd>Optional parameters</dd></dl>
<p><b>-gtype</b>=<i>string</i></p>
<dl> 
 
<dd>Specifies the graph that will be generated. The possible values are:</dd>
</dl>
<dl> 
<dt>dual</dt> 
<dd>- Generate dual graph of the mesh [default]</dd> 
<dt>nodal</dt> 
<dd>- Generate the nodal graph of the mesh</dd>
</dl>
<p><b>-ncommon</b>=<i>int</i> [applies when gtype=dual]</p>
<dl> 
 
<dd>Specifies the common number of nodes that two elements must have in order to put an edge between them in the dual graph. Default is 1.</dd>
</dl>
<p><b>-dbglvl</b>=<i>int</i></p>
<dl> 
 
<dd>Selects the dbglvl.</dd>
</dl>
<p><b>-help</b></p>
<dl> 
 
<dd>Prints this message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>m2gmetis</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>m2gmetis</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info m2gmetis</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
