---
title: "vala-gen-introspect(1)"
name: "vala-gen-introspect"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vala-gen-introspect/"
description: "vala-gen-introspect – generate a GI file for GObject and glib based packages"
---

<p>vala-gen-introspect – generate a GI file for GObject and glib based packages</p> <h2>SYNOPSIS</h2>
<pre><code>vala-gen-introspect PKGNAME PKGBASE</code></pre><h2>DESCRIPTION</h2>
<p><b>vala-gen-introspect</b> is a utility which generates GI files from GObject and glib based packages. It can be used in combination with vapigen(1) to generate an API for Vala, and allow its usage in Vala for compiling to native code. <i>PKGNAME</i> is the pkg-config name of the library and <i>PKGBASE</i> specifies the base directory for that package.</p> <h3>Usage:</h3>
<dl> 
 
<dd>gen-introspect [OPTION???]</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>write output here instead of stdout</dd> 
<dt><b>-n</b>, <b>--namespace</b>=<i>NAMESPACE</i></dt> 
<dd>Namespace of the module, like 'Gtk'</dd> 
<dt><b>--shared-library</b>=<i>FILE</i></dt> 
<dd>Shared library which contains the symbols</dd> 
<dt><b>--include-idl</b>=<i>IDL</i></dt> 
<dd>Other gidls to include</dd>
</dl> <h2>BUGS</h2>
<p>https://gitlab.gnome.org/GNOME/vala/issues</p> <h2>HOMEPAGE OR CONTACT</h2>
<p>https://vala.dev</p> <h2>AUTHORS</h2>
<p>J??rg Billeter, Raffaele Sandrini.</p> <h2>EXAMPLES</h2>
<p>After compilation, the following command generates a GI for pango: <b>vala-gen-introspect pango packages/pango</b></p>
<dl> 
<dt>This can then be converted to a Vala API as follows:</dt> 
<dd><b>vapigen --pkg cairo --vapidir . --library pango packages/pango/pango.gi</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>vapigen (1)</p>
