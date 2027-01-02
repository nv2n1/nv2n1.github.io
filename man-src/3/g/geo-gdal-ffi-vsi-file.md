---
title: "Geo::GDAL::FFI::VSI::File(3)"
name: "geo-gdal-ffi-vsi-file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-vsi-file/"
description: "Geo::GDAL::FFI::VSI::File – A GDAL virtual file"
---

<p>Geo::GDAL::FFI::VSI::File – A GDAL virtual file</p>   <h2>METHODS</h2> <h3>Open</h3>
<pre> my $vsifile = Geo::GDAL::FFI::VSI::File-&gt;Open($name, $access);
</pre>
<p>Open a virtual file. $name is the name of the file to open. $access is 'r', 'r+', 'a', or 'w'. 'r' is the default.</p>
<p>Returns a Geo::GDAL::FFI::VSI::File object.</p> <h3>Close</h3>
<p>Closes the file handle. Is done automatically when the object is destroyed.</p> <h3>Read($len)</h3>
<p>Read $len bytes from the file. Returns the bytes in a Perl string. $len is optional and by default 1.</p> <h3>Write($buf)</h3>
<p>Write the Perl string $buf into the file. Returns the number of successfully written bytes.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
