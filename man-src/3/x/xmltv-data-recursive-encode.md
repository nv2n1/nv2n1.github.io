---
title: "XMLTV::Data::Recursive::Encode(3)"
name: "xmltv-data-recursive-encode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-data-recursive-encode/"
description: "XMLTV::Data::Recursive::Encode – Encode/Decode Values In A Structure"
---

<p>XMLTV::Data::Recursive::Encode – Encode/Decode Values In A Structure</p> <h2>SYNOPSIS</h2>
<pre><code>    use XMLTV::Data::Recursive::Encode;
    XMLTV::Data::Recursive::Encode-&gt;decode('euc-jp', $data);
    XMLTV::Data::Recursive::Encode-&gt;encode('euc-jp', $data);
    XMLTV::Data::Recursive::Encode-&gt;decode_utf8($data);
    XMLTV::Data::Recursive::Encode-&gt;encode_utf8($data);
    XMLTV::Data::Recursive::Encode-&gt;from_to($data, $from_enc, $to_enc[, $check]);</code></pre><h2>DESCRIPTION</h2>
<p>XMLTV::Data::Recursive::Encode visits each node of a structure, and returns a new structure with each node's encoding (or similar action). If you ever wished to do a bulk encode/decode of the contents of a structure, then this module may help you.</p> <h2>METHODS</h2>
<dl> 
<dt>decode</dt> 
<dd> <pre>    my $ret = XMLTV::Data::Recursive::Encode-&gt;decode($encoding, $data, [CHECK]);
    </pre> <p>Returns a structure containing nodes which are decoded from the specified encoding.</p> </dd> 
<dt>encode</dt> 
<dd> <pre>    my $ret = XMLTV::Data::Recursive::Encode-&gt;encode($encoding, $data, [CHECK]);
    </pre> <p>Returns a structure containing nodes which are encoded to the specified encoding.</p> </dd> 
<dt>decode_utf8</dt> 
<dd> <pre>    my $ret = XMLTV::Data::Recursive::Encode-&gt;decode_utf8($data, [CHECK]);
    </pre> <p>Returns a structure containing nodes which have been processed through decode_utf8.</p> </dd> 
<dt>encode_utf8</dt> 
<dd> <pre>    my $ret = XMLTV::Data::Recursive::Encode-&gt;encode_utf8($data);
    </pre> <p>Returns a structure containing nodes which have been processed through encode_utf8.</p> </dd> 
<dt>from_to</dt> 
<dd> <pre>    my $ret = XMLTV::Data::Recursive::Encode-&gt;from_to($data, FROM_ENC, TO_ENC[, CHECK]);
    </pre> <p>Returns a structure containing nodes which have been processed through from_to.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF GMAIL COM&gt;</p>
<p>gfx</p> <h2>SEE ALSO</h2>
<p>This module is inspired from Data::Visitor::Encode, but this module depended to too much modules. I want to use this module in pure-perl, but Data::Visitor::Encode depend to XS modules.</p>
<p>Unicode::RecursiveDowngrade does not supports perl5's Unicode way correctly.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2010 Tokuhiro Matsuno All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
