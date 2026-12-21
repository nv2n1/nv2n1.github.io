---
title: "URI::data(3)"
name: "uri-data"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-data/"
description: "URI::data – URI that contains immediate data"
---

<p>URI::data – URI that contains immediate data</p> <h2>SYNOPSIS</h2>
<pre><code> use URI;
 $u = URI-&gt;new("data:");
 $u-&gt;media_type("image/gif");
 $u-&gt;data(scalar(`cat camel.gif`));
 print "$u\n";
 open(XV, "|xv -") and print XV $u-&gt;data;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;URI::data&quot; class supports &quot;URI&quot; objects belonging to the <i>data</i> URI scheme. The <i>data</i> URI scheme is specified in RFC 2397. It allows inclusion of small data items as &quot;immediate&quot; data, as if it had been included externally. Examples:</p>

<pre>  data:,Perl%20is%20good
  data:image/gif;base64,R0lGODdhIAAgAIAAAAAAAPj8+CwAAAAAI
    AAgAAAClYyPqcu9AJyCjtIKc5w5xP14xgeO2tlY3nWcajmZZdeJcG
    Kxrmimms1KMTa1Wg8UROx4MNUq1HrycMjHT9b6xKxaFLM6VRKzI+p
    KS9XtXpcbdun6uWVxJXA8pNPkdkkxhxc21LZHFOgD2KMoQXa2KMWI
    JtnE2KizVUkYJVZZ1nczBxXlFopZBtoJ2diXGdNUymmJdFMAADs=
</pre>
<p>&quot;URI&quot; objects belonging to the data scheme support the common methods (described in URI) and the following two scheme-specific methods:</p>
<dl> 
<dt>$uri-&gt;media_type( [$new_media_type] )</dt> 
<dd>Can be used to get or set the media type specified in the URI. If no media type is specified, then the default &quot;text/plain;charset=US-ASCII&quot; is returned.</dd> 
<dt>$uri-&gt;data( [$new_data] )</dt> 
<dd>Can be used to get or set the data contained in the URI. The data is passed unescaped (in binary form). The decision about whether to base64 encode the data in the URI is taken automatically, based on the encoding that produces the shorter URI string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>URI</p> <h2>COPYRIGHT</h2>
<p>Copyright 1995-1998 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
