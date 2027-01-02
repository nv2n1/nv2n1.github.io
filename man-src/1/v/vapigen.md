---
title: "vapigen(1)"
name: "vapigen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vapigen/"
description: "vapigen – generate a Vala API"
---

<p>vapigen – generate a Vala API</p> <h2>SYNOPSIS</h2>
<pre><code>vapigen SOURCE PKGBASE [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>vapigen</b> is a utility which generates Vala API (VAPI) files from GI files, which may be generated using the vala-gen-introspect(1) utility.</p> <h3>Usage:</h3>
<dl> 
 
<dd>vapigen [OPTION???] FILE... - Vala API Generator</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--vapidir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for package bindings in DIRECTORY</dd> 
<dt><b>--girdir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for GIR bindings in DIRECTORY</dd> 
<dt><b>--metadatadir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for GIR .metadata files in DIRECTORY</dd> 
<dt><b>--nostdpkg</b></dt> 
<dd>Do not include standard packages</dd> 
<dt><b>--pkg</b>=<i>PACKAGE</i>...</dt> 
<dd>Include binding for PACKAGE</dd> 
<dt><b>--library</b>=<i>NAME</i></dt> 
<dd>Library name</dd> 
<dt><b>-d</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>Output directory</dd> 
<dt><b>--disable-warnings</b></dt> 
<dd>Disable warnings</dd> 
<dt><b>--version</b></dt> 
<dd>Display version number</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print messages to the console</dd>
</dl> <h2>BUGS</h2>
<p>https://gitlab.gnome.org/GNOME/vala/issues</p> <h2>HOMEPAGE OR CONTACT</h2>
<p>https://vala.dev</p> <h2>AUTHORS</h2>
<p>J??rg Billeter, Raffaele Sandrini.</p> <h2>EXAMPLES</h2>
<p>After compilation, the following command generates a GI for pango: <b>vala-gen-introspect pango packages/pango</b></p>
<dl> 
<dt>This can then be converted to a Vala API as follows:</dt> 
<dd><b>vapigen --pkg cairo --vapidir . --library pango packages/pango/pango.gi</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>vala-gen-introspect (1)</p>
