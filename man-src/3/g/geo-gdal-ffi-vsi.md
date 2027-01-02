---
title: "Geo::GDAL::FFI::VSI(3)"
name: "geo-gdal-ffi-vsi"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-vsi/"
description: "Geo::GDAL::FFI::VSI – A GDAL virtual file system"
---

<p>Geo::GDAL::FFI::VSI – A GDAL virtual file system</p> <h2>SYNOPSIS</h2>
<pre><code>use Geo::GDAL::FFI::VSI qw/FOpen Mkdir ReadDir/;</code></pre> <h2>METHODS</h2> <h3>FOpen($path, $access)</h3>
<pre> my $file = FOpen('/vsimem/file', 'w');
</pre>
<p>Short for Geo::GDAL::FFI::VSI::File::Open</p> <h3>Mkdir($path, $mode)</h3>
<p>$mode is optional and by default 0x0666.</p> <h3>ReadDir($path, $max_files)</h3>
<p>$max_files is optional and by default 0, i.e., read all names of files in the dir.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
