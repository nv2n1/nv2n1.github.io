---
title: "perli11ndoc(1)"
name: "perli11ndoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perli11ndoc/"
description: "perli11ndoc – view documentation of installed libraries bound using Glib::Object::Introspection"
---

<p>perli11ndoc – view documentation of installed libraries bound using Glib::Object::Introspection</p> <h2>ABSTRACT</h2>
<p>perli11ndoc allows you to view Perl documentation for Glib libraries bound to Perl using Glib::Object::Introspection. Glib::Object::Introspection uses the gobject-introspection and libffi projects to dynamically create Perl bindings for a wide variety of libraries. Examples include gtk+, webkit, libsoup and many more. All libraries currently installed will be shown with Perl-specific documentation and examples. Where Glib::Object::Introspection differs from the C library, differences are pointed out and the Perl-specific interface is defined.</p> <h2>DEPENDENCIES</h2>
<p>perli11ndoc requires that XML::LibXML be installed to run. It also requires that the corresponding C library headers be installed on the system to provide documentation. For instance, on a Debian-based system you would need libgtk-3-dev to see the Perl introspected documentation for Gtk3.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>perl-Glib: Glib</dt> 
 
<dt>gobject-introspection: &lt;http://live.gnome.org/GObjectIntrospection&gt;</dt> 
 
<dt>libffi: &lt;http://sourceware.org/libffi/&gt;</dt> 
 
<dt>Glib::Object::Introspection: &lt;https://metacpan.org/pod/Glib::Object::Introspection&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Emmanuele Bassi &lt;ebassi at linux intel com&gt;</dt> 
 
<dt>muppet &lt;scott asofyet org&gt;</dt> 
 
<dt>Torsten Schönfeld &lt;kaffeetisch at gmx de&gt;</dt> 

</dl> <h2>LICENSE</h2>
<p>This utility is free software; you can redistribute it and/or modify it under the terms of the Lesser General Public License (LGPL). For more information, see http://www.fsf.org/licenses/lgpl.txt</p>
