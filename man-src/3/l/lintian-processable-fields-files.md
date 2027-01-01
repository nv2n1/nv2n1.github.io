---
title: "Lintian::Processable::Fields::Files(3)"
name: "lintian-processable-fields-files"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-fields-files/"
description: "Lintian::Processable::Fields::Files – Lintian interface to .buildinfo or changes file data collection"
---

<p>Lintian::Processable::Fields::Files – Lintian interface to .buildinfo or changes file data collection</p> <h2>SYNOPSIS</h2>
<pre><code>   use Moo;
   with 'Lintian::Processable::Fields::Files';</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Fields::Files provides an interface to data for .buildinfo and changes files. It implements data collection methods specific to .buildinfo and changes files.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>files</dt> 
<dd>Returns a reference to a hash containing information about files listed in the .buildinfo file. Each hash may have the following keys:</dd>
</dl> <dl> 
<dt>name</dt> 
<dd>Name of the file.</dd> 
<dt>size</dt> 
<dd>The size of the file in bytes.</dd> 
<dt>section</dt> 
<dd>The archive section to which the file belongs.</dd> 
<dt>priority</dt> 
<dd>The priority of the file.</dd> 
<dt>checksums</dt> 
<dd>A hash with the keys being checksum algorithms and the values themselves being hashes containing</dd>
</dl> <dl> 
<dt>sum</dt> 
<dd>The result of applying the given algorithm to the file.</dd> 
<dt>filesize</dt> 
<dd>The size of the file as given in the .buildinfo section relating to the given checksum.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Originally written by Adam D. Barratt &lt;adsb@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1), Lintian::Processable</p>
