---

title: "uim-xim(1)"
name: "uim-xim"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uim-xim/"
description: "uim-xim – XIM interface to uim"
---

<p><b>uim-xim </b>- XIM interface to uim</p> <h2>SYNOPSIS</h2>
<pre><code>uim-xim [options] </code></pre><h2>DESCRIPTION</h2>
<p>uim-xim is a XIM interface to UIM that allows programs that can only interface with XIM input methods to work with UIM.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show usage</dd> 
<dt><b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>--list</b></dt> 
<dd>List available backend conversion engines</dd> 
<dt><b>--engine=ENGINE</b></dt> 
<dd>Use ENGINE as a backend conversion engine at startup</dd> 
<dt><b>--async</b></dt> 
<dd>Use on-demand-synchronous method of XIM event flow (using this option is not safe for Tcl/Tk GUI toolkit)</dd> 
<dt><b>--trace</b></dt> 
<dd>Trace connections</dd> 
<dt><b>--trace-xim</b></dt> 
<dd>Trace XIM messages</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Wesley J. Landaker &lt;wjl@icecavern.net&gt;, for the Debian project (but may be used by others).</p>
