---
title: "tilt(1)"
name: "tilt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tilt/"
description: "tilt – Generic interface to multiple Ruby template engines"
---

<p>tilt – Generic interface to multiple Ruby template engines</p> <h2>SYNOPSIS</h2>
<pre><code>tilt &lt;options&gt; &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Process template &lt;file&gt; and write output to stdout. With no &lt;file&gt; or when &lt;file&gt; is '-', read template from stdin and use the <b>--type</b> option to determine the template's type.</p>
<p>Options</p>
<dl> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List template engines + file patterns and exit</dd>
</dl>
<p><b>-t</b>, <b>--type=</b>&lt;pattern&gt; Use this template engine; required if no &lt;file&gt;</p>
<dl> 
<dt><b>-y</b>, <b>--layout=</b>&lt;file&gt;</dt> 
<dd>Use &lt;file&gt; as a layout template</dd> 
<dt><b>-D</b>&lt;name&gt;=&lt;value&gt;</dt> 
<dd>Define variable &lt;name&gt; as &lt;value&gt;</dd> 
<dt><b>-o</b>, <b>--vars=</b>&lt;ruby&gt;</dt> 
<dd>Evaluate &lt;ruby&gt; to Hash and use for variables</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message</dd>
</dl> <h3>Convert markdown to HTML:</h3>
<dl> 
 
<dd>$ tilt foo.markdown &gt; foo.html</dd>
</dl> <h3>Process ERB template:</h3>
<dl> 
 
<dd>$ echo &quot;Answer: &lt;%= 2 + 2 %&gt;&quot; | tilt <b>-t</b> erb Answer: 4</dd>
</dl> <h3>Define variables:</h3>
<dl> 
 
<dd>$ echo &quot;Answer: &lt;%= 2 + n %&gt;&quot; | tilt <b>--locals=</b>&quot;{:n=&gt;40, :x=&gt;0}&quot; Answer: 42 $ echo &quot;Answer: &lt;%= 2 + n %&gt;&quot; | tilt <b>-Dn</b>=<i>40</i> <b>-Dx</b>=<i>0</i> Answer: 42</dd>
</dl>
