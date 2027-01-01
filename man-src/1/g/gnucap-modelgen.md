---
title: "gnucap-modelgen(1)"
name: "gnucap-modelgen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnucap-modelgen/"
description: "gnucap-modelgen – GNU Circuit Analysis Package .model translator"
---

<p>gnucap-modelgen – GNU Circuit Analysis Package .model translator</p> <h2>SYNOPSIS</h2>
<pre><code>gnucap-modelgen [-cc] [-h] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gnucap-Modelgen</b> is a .model translator tool in the Gnucap suite. It will transform .model models into c++ code implementing gnucap component plugins.</p>
<p>A typical usage can be</p>
<p>gnucap-modelgen -cc mymodel.model</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-cc</i><i></i></dt> 
<dd>generate c++ file</dd> 
<dt><i>-h</i><i></i></dt> 
<dd>create header  </dd>
</dl> <h2>BUGS</h2>
<p>See <b>/usr/share/doc/gnucap/bugs</b> for a list of known bugs in this release.</p>
<p>Gnucap is an ongoing research project. It is being released in a preliminary phase in hopes that it will be useful and that others will use it as a thrust or base for their research. I also hope for some comments that may help me direct my research.</p>
 <h2>AUTHOR</h2>
<p>Gnucap is being written by Albert Davis &lt;al211@freeelectron.org&gt;</p>
<p>This manual page was written by Felix Salfelder &lt;felix@salfelder.org&gt;. For the full LaTeX documentation, please see <b>/usr/share/doc/gnucap/manual.</b></p>
