---
title: "Test2::Harness::Util::JSON(3)"
name: "test2-harness-util-json"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-json/"
description: "Test2::Harness::Util::JSON – Utility class to help Test2::Harness pick the best JSON implementation."
---

<p>Test2::Harness::Util::JSON – Utility class to help Test2::Harness pick the best JSON implementation.</p> <h2>DESCRIPTION</h2>
<p>This package provides functions for encoding/decoding json, and uses the best json tools available.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::JSON qw/encode_json decode_json/;
    my $data = { foo =&gt; 1 };
    my $json = encode_json($data);
    my $copy = decode_json($json);</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$package = <b>JSON()</b></dt> 
<dd>This returns the JSON package being used by yath.</dd> 
<dt>$bool = <b>JSON_IS_PP()</b></dt> 
<dd>True if yath is using JSON::PP.</dd> 
<dt>$bool = <b>JSON_IS_XS()</b></dt> 
<dd>True if yath is using JSON::XS.</dd> 
<dt>$bool = <b>JSON_IS_CPANEL()</b></dt> 
<dd>True if yath is using Cpanel::JSON::XS.</dd> 
<dt>$bool = <b>JSON_IS_CPANEL_OR_XS()</b></dt> 
<dd>True if either JSON::XS or Cpanel::JSON::XS are being used.</dd> 
<dt>$string = encode_json($data)</dt> 
<dd>Encode data into json. String will be 1-line.</dd> 
<dt>$data = decode_json($string)</dt> 
<dd>Decode json data from the string.</dd> 
<dt>$string = encode_pretty_json($data)</dt> 
<dd>Encode into human-friendly json.</dd> 
<dt>$string = encode_canon_json($data)</dt> 
<dd>Encode into canon-json.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
