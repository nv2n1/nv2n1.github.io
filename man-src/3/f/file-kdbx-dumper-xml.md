---
title: "File::KDBX::Dumper::XML(3)"
name: "file-kdbx-dumper-xml"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-dumper-xml/"
description: "File::KDBX::Dumper::XML – Dump unencrypted XML KeePass files"
---

<p>File::KDBX::Dumper::XML – Dump unencrypted XML KeePass files</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>ATTRIBUTES</h2> <h3>allow_protection</h3>
<pre>    $bool = $dumper-&gt;allow_protection;
</pre>
<p>Get whether or not protected strings and binaries should be written in an encrypted stream. Default: &quot;TRUE&quot;</p> <h3>binaries</h3>
<pre>    $bool = $dumper-&gt;binaries;
</pre>
<p>Get whether or not binaries within the database should be written. Default: &quot;TRUE&quot;</p> <h3>compress_binaries</h3>
<pre>    $tristate = $dumper-&gt;compress_binaries;
</pre>
<p>Get whether or not to compress binaries. Possible values:</p>
<ul> <li>&quot;TRUE&quot; - Always compress binaries</li> <li>&quot;FALSE&quot; - Never compress binaries</li> <li>&quot;undef&quot; - Compress binaries if it results in smaller database sizes (default)</li>
</ul> <h3>compress_datetimes</h3>
<pre>    $bool = $dumper-&gt;compress_datetimes;
</pre>
<p>Get whether or not to write compressed datetimes. Datetimes are traditionally written in the human-readable string format of &quot;1970-01-01T00:00:00Z&quot;, but they can also be written in a compressed form to save some bytes. The default is to write compressed datetimes if the KDBX file version is 4+, otherwise use the human-readable format.</p> <h3>header_hash</h3>
<pre>    $octets = $dumper-&gt;header_hash;
</pre>
<p>Get the value to be written as the <b>HeaderHash</b> in the <b>Meta</b> section. This is the way KDBX3 files validate the authenticity of header data. This is unnecessary and should not be used with KDBX4 files because that format uses HMAC-SHA256 to detect tampering.</p>
<p>File::KDBX::Dumper::V3 automatically calculates the header hash an provides it to this module, and plain XML files which don't have a KDBX wrapper don't have headers and so should not have a header hash. Therefore there is probably never any reason to set this manually.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
