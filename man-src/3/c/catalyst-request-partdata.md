---
title: "Catalyst::Request::PartData(3)"
name: "catalyst-request-partdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-request-partdata/"
description: "Catalyst::Request::Upload – handles file upload requests"
---

<p>Catalyst::Request::Upload – handles file upload requests</p> <h2>SYNOPSIS</h2>
<pre><code>    my $data_part =</code></pre><p>To specify where Catalyst should put the temporary files, set the 'uploadtmp' option in the Catalyst config. If unset, Catalyst will use the system temp dir.</p><pre><code>    __PACKAGE__-&gt;config( uploadtmp =&gt; '/path/to/tmpdir' );</code></pre><p>See also Catalyst.</p> <h2>ATTRIBUTES</h2>
<p>This class defines the following immutable attributes</p> <h3>raw_data</h3>
<p>The raw data as returned via HTTP::Body.</p> <h3>name</h3>
<p>The part name that gets extracted from the content-disposition header.</p> <h3>size</h3>
<p>The raw byte count (over http) of the data. This is not the same as the character length</p> <h3>headers</h3>
<p>An HTTP::Headers object that represents the submitted headers of the POST. This object will handle the following methods:</p>
<p><i>content_type</i></p>
<p><i>content_encoding</i></p>
<p><i>content_type_charset</i></p>
<p>These three methods are the same as methods described in HTTP::Headers.</p> <h2>METHODS</h2> <h3>build_from_part_data</h3>
<p>Factory method to build an object from part data returned by HTTP::Body</p> <h3>part_data_has_complex_headers</h3>
<p>Returns true if there more than one header (indicates the part data is complex and contains content type and encoding information.).</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
