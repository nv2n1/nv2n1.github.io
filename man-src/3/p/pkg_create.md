---
title: "pkg_create(3)"
name: "pkg_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkg_create/"
description: "pkg::create – Construct an appropriate 'package ifneeded' command for a given package specification"
---

<p>pkg::create – Construct an appropriate 'package ifneeded' command for a given package specification</p> <h2>SYNOPSIS</h2>
<p>::pkg::create -name packageName -version packageVersion ?-load filespec? ... ?-source filespec? ...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>::pkg::create</b> is a utility procedure that is part of the standard Tcl library. It is used to create an appropriate <b>package ifneeded</b> command for a given package specification. It can be used to construct a <b>pkgIndex.tcl</b> file for use with the <b>package</b> mechanism.</p>
 <h2>OPTIONS</h2>
<p>The parameters supported are:</p>
<dl> 
<dt><b>-name </b><i>packageName</i></dt> 
<dd>This parameter specifies the name of the package. It is required.</dd> 
<dt><b>-version </b><i>packageVersion</i></dt> 
<dd>This parameter specifies the version of the package. It is required.</dd> 
<dt><b>-load </b><i>filespec</i></dt> 
<dd>This parameter specifies a binary library that must be loaded with the <b>load</b> command. <i>filespec</i> is a list with two elements. The first element is the name of the file to load. The second, optional element is a list of commands supplied by loading that file. If the list of procedures is empty or omitted, <b>::pkg::create</b> will set up the library for direct loading (see <b>pkg_mkIndex</b>). Any number of <b>-load</b> parameters may be specified.</dd> 
<dt><b>-source </b><i>filespec</i></dt> 
<dd>This parameter is similar to the <b>-load</b> parameter, except that it specifies a Tcl library that must be loaded with the <b>source</b> command. Any number of <b>-source</b> parameters may be specified.</dd>
</dl>
<p>At least one <b>-load</b> or <b>-source</b> parameter must be given.</p> <h2>SEE ALSO</h2>
<p>package(3tcl)</p> <h2>KEYWORDS</h2>
<p>auto-load, index, package, version</p>
