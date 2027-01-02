---
title: "reverse-depends(1)"
name: "reverse-depends"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reverse-depends/"
description: "reverse-depends – List the reverse-dependencies (or build-dependencies) of a package"
---

<p>reverse-depends – List the reverse-dependencies (or build-dependencies) of a package</p>
 <h2>SYNOPSIS</h2>
<pre><code>reverse-depends [options] package</code></pre><h2>DESCRIPTION</h2>
<p>List reverse-dependencies (or build-dependencies) of <i>package</i>. If the package name is prefixed with <b>src:</b> then the reverse-dependencies of all the binary packages that the specified source package builds will be listed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b> <i>RELEASE</i>, <b>--release</b>=<i>RELEASE</i></dt> 
<dd>Query dependencies in <i>RELEASE</i>. Default: current development release.</dd> 
<dt><b>-R</b>, <b>--without-recommends</b></dt> 
<dd>Only consider Depends relationships, not Recommends.</dd> 
<dt><b>-s</b>, <b>--with-suggests</b></dt> 
<dd>Also consider Suggests relationships.</dd> 
<dt><b>-b</b>, <b>--build-depends</b></dt> 
<dd>Query build dependencies. Synonym for <b>--arch</b>=<i>source</i>.</dd> 
<dt><b>-a</b> <i>ARCH</i>, <b>--arch</b>=<i>ARCH</i></dt> 
<dd>Query dependencies in <i>ARCH</i>. Besides valid architecture names, the special values <b>any</b> and <b>source</b> may be used. <b>any</b> displays all reverse dependencies, the union across all architecture. <b>source</b> displays build dependencies. Default: <b>any</b>.</dd> 
<dt><b>-c</b> <i>COMPONENT</i>, <b>--component</b>=<i>COMPONENT</i></dt> 
<dd>Only consider reverse-dependencies in <i>COMPONENT</i>. Can be specified multiple times. Default: all components.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Display a simple, machine-readable list.</dd> 
<dt><b>-u</b> <i>URL</i>, <b>--service-url</b>=<i>URL</i></dt> 
<dd>Reverse Dependencies web-service <i>URL</i>. Default: UbuntuWire's service at <b>http://qa.ubuntuwire.org/rdepends/</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit  </dd>
</dl> <h2>EXAMPLES</h2>
<p>All reverse dependencies of source package bash:</p>
<dl> 
 
<dd> <pre><b>reverse-depends src:bash</b></pre>  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>reverse-depends</b> and this manpage were written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the ISC License.</p>
