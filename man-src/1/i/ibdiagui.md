---

title: "ibdiagui(1)"
name: "ibdiagui"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibdiagui/"
description: "ibdiagui – IB Diagnostic GUI"
---

<p> <code>ibdiagui -- IB Diagnostic GUI</code></p>
<h2>SYNOPSYS</h2>
<p> ibdiagui [-c &lt;count&gt;] [-v] [-r] [-o &lt;out-dir&gt;]<br/>
&nbsp;&nbsp;[-t&nbsp;&lt;topo-file&gt;]&nbsp;[-s&nbsp;&lt;sys-name&gt;]&nbsp;[-i&nbsp;&lt;dev-index&gt;]&nbsp;[-p&nbsp;&lt;port-num&gt;]<br/>
&nbsp;&nbsp;[-pm]&nbsp;[-pc]&nbsp;[-P&nbsp;&lt;PM&nbsp;counter&gt;=&lt;Trash Limit&gt;]<br/>
&nbsp;&nbsp;[-lw&nbsp;&lt;1x|4x|12x&gt;]&nbsp;[-ls&nbsp;&lt;2.5|5|10&gt;]</p>
<h2>DESCRIPTION</h2>
<pre>
  ibdiagui is a GUI wrapper for ibdiagnet.
  Its main features:
</pre>
<dl>
<dt>1. Display a graph of the discovered fabric (with optional names annotattion)</dt>
<dt>2. Hyperlink the ibdiagnet log to the graph objects</dt>
<dt>3. Show each object properties and object type specific actions on a properties pannel.</dt>
</dl>
<h2>OPTIONS</h2>
<dl>
<dt>ibdiagui simply passes its options to ibdiagnet. Please see ibdiagnet man page for the complete list.</dt>
</dl>
