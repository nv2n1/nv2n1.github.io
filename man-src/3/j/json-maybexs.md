---
title: "JSON::MaybeXS(3)"
name: "json-maybexs"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-maybexs/"
description: "JSON::MaybeXS – Use Cpanel::JSON::XS with a fallback to JSON::XS and JSON::PP"
---

<p>JSON::MaybeXS – Use Cpanel::JSON::XS with a fallback to JSON::XS and JSON::PP</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::MaybeXS;
  my $data_structure = decode_json($json_input);
  my $json_output = encode_json($data_structure);
  my $json = JSON()-&gt;new;
  my $json_with_args = JSON::MaybeXS-&gt;new(utf8 =&gt; 1); # or { utf8 =&gt; 1 }</code></pre><h2>DESCRIPTION</h2>
<p>This module first checks to see if either Cpanel::JSON::XS or JSON::XS (at at least version 3.0) is already loaded, in which case it uses that module. Otherwise it tries to load Cpanel::JSON::XS, then JSON::XS, then JSON::PP in order, and either uses the first module it finds or throws an error.</p>
<p>It then exports the &quot;encode_json&quot; and &quot;decode_json&quot; functions from the loaded module, along with a &quot;JSON&quot; constant that returns the class name for calling &quot;new&quot; on.</p>
<p>If you're writing fresh code rather than replacing JSON.pm usage, you might want to pass options as constructor args rather than calling mutators, so we provide our own &quot;new&quot; method that supports that.</p> <h2>EXPORTS</h2>
<p>&quot;encode_json&quot;, &quot;decode_json&quot; and &quot;JSON&quot; are exported by default; &quot;is_bool&quot; is exported on request.</p>
<p>To import only some symbols, specify them on the &quot;use&quot; line:</p>

<pre>  use JSON::MaybeXS qw(encode_json decode_json is_bool); # functions only
  use JSON::MaybeXS qw(JSON); # JSON constant only
</pre>
<p>To import all available sensible symbols (&quot;encode_json&quot;, &quot;decode_json&quot;, and &quot;is_bool&quot;), use &quot;:all&quot;:</p>

<pre>  use JSON::MaybeXS ':all';
</pre>
<p>To import all symbols including those needed by legacy apps that use JSON::PP:</p>

<pre>  use JSON::MaybeXS ':legacy';
</pre>
<p>This imports the &quot;to_json&quot; and &quot;from_json&quot; symbols as well as everything in &quot;:all&quot;. NOTE: This is to support legacy code that makes extensive use of &quot;to_json&quot; and &quot;from_json&quot; which you are not yet in a position to refactor. DO NOT use this import tag in new code, in order to avoid the crawling horrors of getting UTF-8 support subtly wrong. See the documentation for JSON for further details.</p> <h3>encode_json</h3>
<p>This is the &quot;encode_json&quot; function provided by the selected implementation module, and takes a perl data structure which is serialised to JSON text.</p>

<pre>  my $json_text = encode_json($data_structure);
</pre> <h3>decode_json</h3>
<p>This is the &quot;decode_json&quot; function provided by the selected implementation module, and takes a string of JSON text to deserialise to a perl data structure.</p>

<pre>  my $data_structure = decode_json($json_text);
</pre> <h3>to_json</h3>
<p>This function is equivalent to calling &quot;JSON()-&gt;new-&gt;encode($data_structure)&quot;. It takes a perl data structure which is serialised to JSON text without encoding it to UTF-8. You should only use this function if you expect another layer to handle the UTF-8 encoding of the resulting JSON text.</p>

<pre>  my $json_text = to_json($data_structure);
</pre>
<p>Additional arguments can be passed and will be handled as in &quot;to_json&quot; in JSON, this is included to support legacy code <b>only</b>.</p> <h3>from_json</h3>
<p>This function is equivalent to calling &quot;JSON()-&gt;new-&gt;decode($json_text)&quot;. It takes a string of unencoded JSON text to deserialise to a perl data structure. You should only use this function if another layer is already handling the UTF-8 decoding of the input JSON text.</p>

<pre>  my $data_structure = from_json($json_text);
</pre>
<p>Additional arguments can be passed and will be handled as in &quot;from_json&quot; in JSON, this is included to support legacy code <b>only</b>.</p> <h3>JSON</h3>
<p>The &quot;JSON&quot; constant returns the selected implementation module's name for use as a class name - so:</p>

<pre>  my $json_obj = JSON()-&gt;new; # returns a Cpanel::JSON::XS or JSON::PP object
</pre>
<p>and that object can then be used normally:</p>

<pre>  my $data_structure = $json_obj-&gt;decode($json_text); # etc.
</pre>
<p>The use of parentheses here is optional, and only used as a hint to the reader that this use of &quot;JSON&quot; is a <i>subroutine</i> call, <i>not</i> a class name.</p> <h3>is_bool</h3>
<pre>  $is_boolean = is_bool($scalar)
</pre>
<p>Returns true if the passed scalar represents either &quot;true&quot; or &quot;false&quot;, two constants that act like 1 and 0, respectively and are used to represent JSON &quot;true&quot; and &quot;false&quot; values in Perl.</p>
<p>Since this is a bare sub in the various backend classes, it cannot be called as a class method like the other interfaces; it must be called as a function, with no invocant. It supports the representation used in all JSON backends.</p>
<p>Available since version 1.002004.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>With JSON::PP, JSON::XS and Cpanel::JSON::XS you are required to call mutators to set options, such as:</p>

<pre>  my $json = $class-&gt;new-&gt;utf8(1)-&gt;pretty(1);
</pre>
<p>Since this is a trifle irritating and noticeably un-perlish, we also offer:</p>

<pre>  my $json = JSON::MaybeXS-&gt;new(utf8 =&gt; 1, pretty =&gt; 1);
</pre>
<p>which works equivalently to the above (and in the usual tradition will accept a hashref instead of a hash, should you so desire).</p>
<p>The resulting object is blessed into the underlying backend, which offers (at least) the methods &quot;encode&quot; and &quot;decode&quot;.</p> <h2>BOOLEANS</h2>
<p>To include JSON-aware booleans (&quot;true&quot;, &quot;false&quot;) in your data, just do:</p>

<pre>    use JSON::MaybeXS;
    my $true = JSON()-&gt;true;
    my $false = JSON()-&gt;false;
</pre>
<p>The booleans are also available as subs or methods on JSON::MaybeXS.</p>

<pre>    use JSON::MaybeXS ();
    my $true = JSON::MaybeXS::true;
    my $true = JSON::MaybeXS-&gt;true;
    my $false = JSON::MaybeXS::false;
    my $false = JSON::MaybeXS-&gt;false;
</pre> <h2>CONVERTING FROM JSON::Any</h2>
<p>JSON::Any used to be the favoured compatibility layer above the various JSON backends, but over time has grown a lot of extra code to deal with legacy backends (e.g. JSON::Syck) that are no longer needed. This is a rough guide of translating such code:</p>
<p>Change code from:</p>

<pre>    use JSON::Any;
    my $json = JSON::Any-&gt;new-&gt;objToJson($data);    # or to_json($data), or Dump($data)
</pre>
<p>to:</p>

<pre>    use JSON::MaybeXS;
    my $json = encode_json($data);
</pre>
<p>Change code from:</p>

<pre>    use JSON::Any;
    my $data = JSON::Any-&gt;new-&gt;jsonToObj($json);    # or from_json($json), or Load($json)
</pre>
<p>to:</p>

<pre>    use JSON::MaybeXS;
    my $json = decode_json($data);
</pre> <h2>CAVEATS</h2>
<p>The new() method in this module is technically a factory, not a constructor, because the objects it returns will <i>NOT</i> be blessed into the &quot;JSON::MaybeXS&quot; class.</p>
<p>If you are using an object returned by this module as a Moo(se) attribute, this type constraint code:</p>

<pre>    is 'json' =&gt; ( isa =&gt; 'JSON::MaybeXS' );
</pre>
<p>will <i>NOT</i> do what you expect. Instead, either rely on the &quot;JSON&quot; class constant described above, as so:</p>

<pre>    is 'json' =&gt; ( isa =&gt; JSON::MaybeXS::JSON() );
</pre>
<p>Alternatively, you can use duck typing:</p>

<pre>    use Moose::Util::TypeConstraints 'duck_type';
    is 'json' =&gt; ( isa =&gt; Object , duck_type([qw/ encode decode /]));
</pre> <h2>INSTALLATION</h2>
<p>At installation time, <i>Makefile.PL</i> will attempt to determine if you have a working compiler available, and therefore whether you are able to run XS code. If so, Cpanel::JSON::XS will be added to the prerequisite list, unless JSON::XS is already installed at a high enough version. JSON::XS may also be upgraded to fix any incompatibility issues.</p>
<p>Because running XS code is not mandatory and JSON::PP (which is in perl core) is used as a fallback backend, this module is safe to be used in a suite of code that is fatpacked or installed into a restricted-resource environment.</p>
<p>You can also prevent any XS dependencies from being installed by setting &quot;PUREPERL_ONLY=1&quot; in <i>Makefile.PL</i> options (or in the &quot;PERL_MM_OPT&quot; environment variable), or using the &quot;--pp&quot; or &quot;--pureperl&quot; flags with the cpanminus client.</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Clinton Gormley &lt;drtech@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kieren Diment &lt;diment@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 the &quot;JSON::MaybeXS&quot; &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
