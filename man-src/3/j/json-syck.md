---
title: "JSON::Syck(3)"
name: "json-syck"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-syck/"
description: "JSON::Syck – JSON is YAML (but consider using JSON::XS instead!)"
---

<p>JSON::Syck – JSON is YAML (but consider using JSON::XS instead!)</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::Syck; # no exports by default 
    my $data = JSON::Syck::Load($json);
    my $json = JSON::Syck::Dump($data);
    # $file can be an IO object, or a filename
    my $data = JSON::Syck::LoadFile($file);
    JSON::Syck::DumpFile($file, $data);
    # Dump into a pre-existing buffer
    my $json;
    JSON::Syck::DumpInto(\$json, $data);</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Syck is a syck implementation of JSON parsing and generation. Because JSON is YAML (&lt;http://redhanded.hobix.com/inspect/yamlIsJson.html&gt;), using syck gives you a fast and memory-efficient parser and dumper for JSON data representation.</p>
<p>However, a newer module JSON::XS, has since emerged. It is more flexible, efficient and robust, so please consider using it instead of this module.</p> <h2>DIFFERENCE WITH JSON</h2>
<p>You might want to know the difference between the <i>JSON</i> module and this one.</p>
<p>Since JSON is a pure-perl module and JSON::Syck is based on libsyck, JSON::Syck is supposed to be very fast and memory efficient. See chansen's benchmark table at &lt;http://idisk.mac.com/christian.hansen/Public/perl/serialize.pl&gt;</p>
<p>JSON.pm comes with dozens of ways to do the same thing and lots of options, while JSON::Syck doesn't. There's only &quot;Load&quot; and &quot;Dump&quot;.</p>
<p>Oh, and JSON::Syck doesn't use camelCase method names :-)</p> <h2>REFERENCES</h2> <h3>SCALAR REFERENCE</h3>
<p>For now, when you pass a scalar reference to JSON::Syck, it dereferences to get the actual scalar value.</p>
<p>JSON::Syck raises an exception when you pass in circular references.</p>
<p>If you want to serialize self referencing stuff, you should use YAML which supports it.</p> <h3>SUBROUTINE REFERENCE</h3>
<p>When you pass subroutine reference, JSON::Syck dumps it as null.</p> <h2>UTF-8 FLAGS</h2>
<p>By default this module doesn't touch any of utf-8 flags set in strings, and assumes UTF-8 bytes to be passed and emit.</p>
<p>However, when you set $JSON::Syck::ImplicitUnicode to 1, this module properly decodes UTF-8 binaries and sets UTF-8 flag everywhere, as in:</p>

<pre>  JSON (UTF-8 bytes)   =&gt; Perl (UTF-8 flagged)
  JSON (UTF-8 flagged) =&gt; Perl (UTF-8 flagged)
  Perl (UTF-8 bytes)   =&gt; JSON (UTF-8 flagged)
  Perl (UTF-8 flagged) =&gt; JSON (UTF-8 flagged)
</pre>
<p>By default, JSON::Syck::Dump will only transverse up to 512 levels of a datastructure in order to avoid an infinite loop when it is presented with an circular reference.</p>
<p>However, you can set $JSON::Syck::MaxDepth to a larger value if you have very complex structures.</p>
<p>Unfortunately, there's no implicit way to dump Perl UTF-8 flagged data structure to utf-8 encoded JSON. To do this, simply use Encode module, e.g.:</p>

<pre>  use Encode;
  use JSON::Syck qw(Dump);
  my $json = encode_utf8( Dump($data) );
</pre>
<p>Alternatively you can use Encode::JavaScript::UCS to encode Unicode strings as in <i>%uXXXX</i><i></i> form.</p>

<pre>  use Encode;
  use Encode::JavaScript::UCS;
  use JSON::Syck qw(Dump);
  my $json_unicode_escaped = encode( 'JavaScript-UCS', Dump($data) );
</pre> <h2>QUOTING</h2>
<p>According to the JSON specification, all JSON strings are to be double-quoted. However, when embedding JavaScript in HTML attributes, it may be more convenient to use single quotes.</p>
<p>Set $JSON::Syck::SingleQuote to 1 will make both &quot;Dump&quot; and &quot;Load&quot; expect single-quoted string literals.</p> <h2>BUGS</h2>
<p>Dumping into tied (or other magic variables) with &quot;DumpInto&quot; might not work properly in all cases.</p>
<p>When dumping with &quot;DumpFile&quot;, spacing differs from &quot;Dump&quot; (extra spaces after colons and a trailing newline) because &quot;DumpFile&quot; uses the C-level serializer directly.</p> <h2>SEE ALSO</h2>
<p>JSON::XS, YAML::Syck</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Tatsuhiko Miyagawa &lt;miyagawa@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p>
<p>The <i>libsyck</i> code bundled with this library is released by &quot;why the lucky stiff&quot;, under a BSD-style license. See the <i>COPYING</i> file for details.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
