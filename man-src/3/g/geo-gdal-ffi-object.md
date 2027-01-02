---
title: "Geo::GDAL::FFI::Object(3)"
name: "geo-gdal-ffi-object"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-object/"
description: "Geo::GDAL::FFI::Object – A GDAL major object"
---

<p>Geo::GDAL::FFI::Object – A GDAL major object</p>  <h2>DESCRIPTION</h2>
<p>The base class for classes Driver, Dataset, Band, and Layer.</p> <h2>METHODS</h2> <h3>GetDescription</h3>
<pre> my $desc = $object-&gt;GetDescription;
</pre> <h3>HasCapability</h3>
<pre> my $has_cap = $object-&gt;HasCapability($capability);
</pre> <h3>GetMetadataDomainList</h3>
<pre> my @domains = $object-&gt;GetMetadataDomainList;
</pre> <h3>GetMetadata</h3>
<pre> my %metadata = $object-&gt;GetMetadata($domain);
</pre>
<p>Returns the object metadata of a given domain.</p>

<pre> my $metadata = $object-&gt;GetMetadata($domain);
</pre>
<p>Returns the object metadata of a given domain in an anonymous hash.</p>

<pre> my %metadata = $object-&gt;GetMetadata;
</pre>
<p>Returns the object metadata.</p>

<pre> my $metadata = $object-&gt;GetMetadata;
</pre>
<p>Returns the object metadata in an anonymous hash.</p> <h3>SetMetadata</h3>
<pre> $object-&gt;SetMetadata($metadata, $domain);
</pre>
<p>Sets the object metadata in a given domain. The metadata is in an anonymous hash.</p>

<pre> $object-&gt;SetMetadata($metadata);
</pre>
<p>Sets the object metadata in the domains that are the keys of the hash $metadata references. The values of the hash are the metadata in anonymous hashes.</p> <h3>GetMetadataItem</h3>
<pre> my $value = $object-&gt;GetMetadataItem($item, $domain)
</pre>
<p>Gets the value of the metadata item in a domain (by default an empty string).</p> <h3>SetMetadataItem</h3>
<pre> $object-&gt;GetMetadataItem($item, $value, $domain)
</pre>
<p>Sets the value of the metadata item in a domain (by default an empty string).</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
