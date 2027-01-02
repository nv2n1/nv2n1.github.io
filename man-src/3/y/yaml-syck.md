---
title: "YAML::Syck(3)"
name: "yaml-syck"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-syck/"
description: "YAML::Syck – Fast, lightweight YAML loader and dumper"
---

<p>YAML::Syck – Fast, lightweight YAML loader and dumper</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::Syck;
    # Set this for interoperability with other YAML/Syck bindings:
    # e.g. Load('Yes') becomes 1 and Load('No') becomes ''.
    $YAML::Syck::ImplicitTyping = 1;
    $data = Load($yaml);
    $yaml = Dump($data);
    # $file can be an IO object, or a filename
    $data = LoadFile($file);
    DumpFile($file, $data);
    # A string with multiple YAML streams in it
    $yaml = Dump(@data);
    @data = Load($yaml);
    # Dumping into a pre-existing output buffer
    my $yaml;
    DumpInto(\$yaml, @data);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface to the <b>libsyck</b> data serialization library. It exports the &quot;Dump&quot; and &quot;Load&quot; functions for converting Perl data structures to YAML strings, and the other way around.</p>
<p><b>NOTE</b>: If you are working with other language's YAML/Syck bindings (such as Ruby), please set $YAML::Syck::ImplicitTyping to 1 before calling the &quot;Load&quot;/&quot;Dump&quot; functions. The default setting is for preserving backward-compatibility with &quot;YAML.pm&quot;.</p> <h2>Differences Between YAML::Syck and YAML</h2> <h3>Error handling</h3>
<p>Some calls are designed to die rather than returning YAML. You should wrap your calls in eval to assure you do not get unexpected results.</p> <h2>FLAGS</h2> <h3>$YAML::Syck::MaxDepth</h3>
<p>Maximum nesting depth for &quot;Load&quot; and &quot;Dump&quot;. Defaults to 512. &quot;Dump&quot; will &quot;croak&quot; if a data structure exceeds this depth, and &quot;Load&quot; will &quot;croak&quot; if a YAML document is nested deeper than this limit. This prevents stack exhaustion from maliciously crafted input. Increase the value if you legitimately need very deeply nested structures.</p> <h3>$YAML::Syck::Headless</h3>
<p>Defaults to false. Setting this to a true value will make &quot;Dump&quot; omit the leading &quot;---\n&quot; marker.</p> <h3>$YAML::Syck::SortKeys</h3>
<p>Defaults to true (1). Setting this to a true value will make &quot;Dump&quot; sort hash keys.</p> <h3>$YAML::Syck::SingleQuote</h3>
<p>Defaults to false. Setting this to a true value will make &quot;Dump&quot; always emit single quotes instead of bare strings.</p> <h3>$YAML::Syck::ImplicitTyping</h3>
<p>Defaults to false. Setting this to a true value will make &quot;Load&quot; recognize various implicit types in YAML, such as unquoted &quot;true&quot;, &quot;false&quot;, as well as integers and floating-point numbers. Otherwise, only &quot;~&quot; is recognized to be &quot;undef&quot;.</p> <h3>$YAML::Syck::ImplicitUnicode</h3>
<p>Defaults to false. For Perl 5.8.0 or later, setting this to a true value will make &quot;Load&quot; set Unicode flag on for every string that contains valid UTF8 sequences, and make &quot;Dump&quot; return a unicode string.</p>
<p>Regardless of this flag, Unicode strings are dumped verbatim without escaping; byte strings with high-bit set will be dumped with backslash escaping.</p>
<p>However, because YAML does not distinguish between these two kinds of strings, so this flag will affect loading of both variants of strings.</p>
<p>If you want to use LoadFile or DumpFile with unicode, you are required to open your own file in order to assure it's UTF8 encoded:</p>

<pre>  open(my $fh, &quot;&gt;:encoding(UTF-8)&quot;, &quot;out.yml&quot;);
  DumpFile($fh, $hashref);
</pre> <h3>$YAML::Syck::ImplicitBinary</h3>
<p>Defaults to false. For Perl 5.8.0 or later, setting this to a true value will make &quot;Dump&quot; generate Base64-encoded &quot;!!binary&quot; data for all non-Unicode scalars containing high-bit bytes.</p> <h3>$YAML::Syck::UseCode / $YAML::Syck::LoadCode / $YAML::Syck::DumpCode</h3>
<p>These flags control whether or not to try and eval/deparse perl source code; each of them defaults to false.</p>
<p>Setting $YAML::Syck::UseCode to a true value is equivalent to setting both $YAML::Syck::LoadCode and $YAML::Syck::DumpCode to true.</p> <h3>$YAML::Syck::LoadBlessed</h3>
<p>Defaults to false. Setting to true will allow YAML::Syck to bless objects as it imports objects. This default changed in 1.32.</p>
<p>You can create any kind of object with YAML. The creation itself is not the critical part. If the class has a DESTROY method, it will be called once the object is deleted. An example with File::Temp removing files can be found at &lt;https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=862373&gt;</p> <h2>ENCODING-EXPLICIT FUNCTIONS</h2>
<p>The standard &quot;Load&quot; and &quot;Dump&quot; functions rely on Perl's internal string representation, which can lead to surprising results when a string has been &quot;utf8::upgrade&quot;'d. The following functions make the encoding explicit:</p> <h3>LoadBytes($yaml_string)</h3>
<p>Treats the input as a byte (octet) string. If the string has been internally upgraded to UTF-8 by Perl, it is downgraded first so the parser sees the original bytes. Croaks if the string contains characters above 0xFF.</p>

<pre>    use YAML::Syck qw(LoadBytes);
    my $data = LoadBytes($yaml_bytes);
</pre> <h3>LoadUTF8($yaml_string)</h3>
<p>Treats the input as UTF-8. The parsed values will have Perl's UTF-8 flag set (equivalent to &quot;local $YAML::Syck::ImplicitUnicode = 1&quot;). Works correctly regardless of whether the input string is upgraded or not.</p>

<pre>    use YAML::Syck qw(LoadUTF8);
    my $data = LoadUTF8($yaml_utf8);
</pre> <h3>DumpBytes($data, ...)</h3>
<p>Dumps data to a YAML byte string. The return value will never have the UTF-8 flag set; any UTF-8 content is encoded to raw bytes.</p>

<pre>    use YAML::Syck qw(DumpBytes);
    my $yaml = DumpBytes($data);
</pre> <h3>DumpUTF8($data, ...)</h3>
<p>Dumps data to a YAML string with the UTF-8 flag set (equivalent to &quot;local $YAML::Syck::ImplicitUnicode = 1&quot;).</p>

<pre>    use YAML::Syck qw(DumpUTF8);
    my $yaml = DumpUTF8($data);
</pre> <h2>BUGS</h2>
<p>Dumping Glob/IO values do not work yet.</p>
<p>Dumping into tied (or other magic variables) with &quot;DumpInto&quot; might not work properly in all cases.</p> <h2>CAVEATS</h2>
<p>This module implements the YAML 1.0 spec. To deal with data in YAML 1.1, please use the &quot;YAML::XS&quot; module instead.</p>
<p>The current implementation bundles libsyck source code; if your system has a site-wide shared libsyck, it will <i>not</i> be used.</p>
<p>Tag names such as &quot;!!perl/hash:Foo&quot; is blessed into the package &quot;Foo&quot;, but the &quot;!hs/foo&quot; and &quot;!!hs/Foo&quot; tags are blessed into &quot;hs::Foo&quot;. Note that this holds true even if the tag contains non-word characters; for example, &quot;!haskell.org/Foo&quot; is blessed into &quot;haskell.org::Foo&quot;. Please use Class::Rebless to cast it into other user-defined packages. You can also set the LoadBlessed flag false to disable all blessing.</p>
<p>This module has a lot of known issues &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=YAML-Syck&gt; and has only been semi-actively maintained since 2007. If you encounter an issue with it probably won't be fixed unless you offer up a patch &lt;http://github.com/toddr/YAML-Syck&gt; in Git that's ready for release.</p>
<p>There are still good reasons to use this module, such as better interoperability with other syck wrappers (like Ruby's), or some edge case of YAML's syntax that it handles better. It'll probably work perfectly for you, but if it doesn't you may want to look at YAML::XS, or perhaps at looking another serialization format like JSON.</p> <h2>SEE ALSO</h2>
<p>YAML, JSON::Syck</p>
<p>&lt;http://www.yaml.org/&gt;</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p>
<p>The <i>libsyck</i> code bundled with this library is released by &quot;why the lucky stiff&quot;, under a BSD-style license. See the <i>COPYING</i> file for details.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
