---
title: "IM::Iso2022jp(3)"
name: "im-iso2022jp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-iso2022jp/"
description: "IM::Iso2022jp – MIME header encoder for ISO-2022-JP"
---

<p>IM::Iso2022jp – MIME header encoder for ISO-2022-JP</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Iso2022jp;
 $encoded_string_for_structured_header = struct_iso2022jp_mimefy(string);
 $encoded_string_for_unstructured_header = line_iso2022jp_mimefy(string);
 $rcode = header_iso2022jp_conv(\@Header, code_conv_flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Iso2022jp</i> module is MIME header encoder for ISO-2022-JP.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
