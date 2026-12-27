---
title: "Dpkg::Interface::Storable(3)"
name: "dpkg-interface-storable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-interface-storable/"
description: "Dpkg::Interface::Storable – common methods related to object serialization"
---

<p>Dpkg::Interface::Storable – common methods related to object serialization</p> <h2>DESCRIPTION</h2>
<p>Dpkg::Interface::Storable is only meant to be used as parent class for other classes. It provides common methods that are all implemented on top of two basic methods <b>parse()</b> and <b>output()</b>.</p> <h2>BASE METHODS</h2>
<p>Those methods must be provided by the class that wish to inherit from Dpkg::Interface::Storable so that the methods provided can work.</p>
<dl> 
<dt>$obj-&gt;parse($fh[, $desc])</dt> 
<dd>This methods initialize the object with the data stored in the filehandle. $desc is optional and is a textual description of the filehandle used in error messages.</dd> 
<dt>$string = $obj-&gt;output([$fh])</dt> 
<dd>This method returns a string representation of the object in $string and it writes the same string to $fh (if it's defined).</dd>
</dl> <h2>PROVIDED METHODS</h2>
<dl> 
<dt>$obj-&gt;load($filename, %opts)</dt> 
<dd>Initialize the object with the data stored in the file. The file can be compressed, it will be decompressed on the fly by using a Dpkg::Compression::FileHandle object. If $opts{compression} is false the decompression support will be disabled. If $filename is &quot;-&quot;, then the standard input is read (no compression is allowed in that case).</dd> 
<dt>$obj-&gt;save($filename, %opts)</dt> 
<dd>Store the object in the file. If the filename ends with a known compression extension, it will be compressed on the fly by using a Dpkg::Compression::FileHandle object. If $opts{compression} is false the compression support will be disabled. If $filename is &quot;-&quot;, then the standard output is used (data are written uncompressed in that case).</dd> 
<dt>&quot;$obj&quot;</dt> 
<dd>Return a string representation of the object.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.01 (dpkg 1.19.0)</h3>
<p>New options: The $obj-&gt;<b>load()</b> and $obj-&gt;<b>save()</b> methods support a new compression option.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
