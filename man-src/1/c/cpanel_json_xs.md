---

title: "cpanel_json_xs(1)"
name: "cpanel_json_xs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpanel_json_xs/"
description: "cpanel_json_xs – Cpanel::JSON::XS commandline utility"
---

<p>cpanel_json_xs – Cpanel::JSON::XS commandline utility</p> <h2>SYNOPSIS</h2>
<pre><code>   cpanel_json_xs [-v] [-f inputformat] [-t outputformat]</code></pre><h2>DESCRIPTION</h2>
<p><i>cpanel_json_xs</i> converts between some input and output formats (one of them is JSON).</p>
<p>The default input format is &quot;json&quot; and the default output format is &quot;json-pretty&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Be slightly more verbose.</dd> 
<dt>-f fromformat</dt> 
<dd>Read a file in the given format from STDIN. <p>&quot;fromformat&quot; can be one of:</p> </dd>
</dl> <dl> 
<dt>json - a json text encoded, either utf-8, utf16-be/le, utf32-be/le</dt> 
 
<dt>json-nonref - json according to RFC 7159</dt> 
 
<dt>json-relaxed - json with all relaxed options</dt> 
 
<dt>json-unknown - json with allow_unknown</dt> 
 
<dt>storable - a Storable frozen value</dt> 
 
<dt>storable-file - a Storable file (Storable has two incompatible formats)</dt> 
 
<dt>bencode - uses one of Net::BitTorrent::Protocol::BEP03::Bencode, Bencode or the broken Convert::Bencode, if available (used by torrent files, among others)</dt> 
 
<dt>clzf - Compress::LZF format (requires that module to be installed)</dt> 
 
<dt>eval - evaluate the given code as (non-utf-8) Perl, basically the reverse of &quot;-t dump&quot;</dt> 
 
<dt>yaml - loose YAML (requires YAML)</dt> 
 
<dt>yaml-tiny - loose YAML (requires YAML::Tiny or CPAN::Meta::YAML)</dt> 
 
<dt>yaml-xs - strict YAML 1.2 (requires YAML::XS)</dt> 
 
<dt>yaml-syck - YAML (requires YAML::Syck)</dt> 
 
<dt>cbor - CBOR (via CBOR::XS)</dt> 
 
<dt>string - do not attempt to decode the file data</dt> 
 
<dt>sereal - Sereal (via Sereal::Decoder)</dt> 
 
<dt>none - nothing is read, creates an &quot;undef&quot; scalar - mainly useful with &quot;-e&quot;</dt> 

</dl> 
<dl> 
<dt>-t toformat</dt> 
<dd>Write the file in the given format to STDOUT. <p>&quot;toformat&quot; can be one of:</p> </dd>
</dl> <dl> 
<dt>json, json-utf-8 - json, utf-8 encoded</dt> 
 
<dt>json-pretty - as above, but pretty-printed with sorted object keys</dt> 
 
<dt>json-stringify - as json-pretty with allow_stringify</dt> 
 
<dt>json-relaxed - as json-pretty, but with the additional options</dt> 
<dd>-&gt;allow_stringify-&gt;allow_blessed-&gt;convert_blessed-&gt;allow_unknown -&gt;allow_tags-&gt;<b>stringify_infnan</b>(1)</dd> 
<dt>json-utf-16le, json-utf-16be - little endian/big endian utf-16</dt> 
 
<dt>json-utf-32le, json-utf-32be - little endian/big endian utf-32</dt> 
 
<dt>storable - a Storable frozen value in network format</dt> 
 
<dt>storable-file - a Storable file in network format (Storable has two incompatible formats)</dt> 
 
<dt>bencode - uses one of Net::BitTorrent::Protocol::BEP03::Bencode, Bencode or the broken Convert::Bencode, if available (used by torrent files, among others)</dt> 
 
<dt>clzf - Compress::LZF format</dt> 
 
<dt>yaml - loose YAML (requires YAML)</dt> 
 
<dt>yaml-tiny - loose YAML (requires YAML::Tiny or CPAN::Meta::YAML)</dt> 
 
<dt>yaml-xs - strict YAML 1.2 (requires YAML::XS)</dt> 
 
<dt>yaml-syck - YAML (requires YAML::Syck)</dt> 
 
<dt>dump - Data::Dump</dt> 
 
<dt>dumper - Data::Dumper</dt> 
 
<dt>string - writes the data out as if it were a string</dt> 
 
<dt>sereal - Sereal (via Sereal::Encoder)</dt> 
 
<dt>none - nothing gets written, mainly useful together with &quot;-e&quot;</dt> 
<dd>Note that Data::Dumper doesn't handle self-referential data structures correctly - use &quot;dump&quot; instead.</dd>
</dl> 
<dl> 
<dt>-e code</dt> 
<dd>Evaluate perl code after reading the data and before writing it out again - can be used to filter, create or extract data. The data that has been read is in $_, and whatever is in there is written out afterwards.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>   cpanel_json_xs -t none &lt;isitreally.json
</pre>
<p>&quot;JSON Lint&quot; - tries to parse the file <i>isitreally.json</i> as JSON - if it is valid JSON, the command outputs nothing, otherwise it will print an error message and exit with non-zero exit status.</p>

<pre>   &lt;src.json cpanel_json_xs &gt;pretty.json
</pre>
<p>Prettify the JSON file <i>src.json</i> to <i>dst.json</i>.</p>

<pre>   cpanel_json_xs -f storable-file &lt;file
</pre>
<p>Read the serialized Storable file <i>file</i> and print a human-readable JSON version of it to STDOUT.</p>

<pre>   cpanel_json_xs -f storable-file -t yaml &lt;file
</pre>
<p>Same as above, but write YAML instead (not using JSON at all :)</p>

<pre>   cpanel_json_xs -f none -e '$_ = [1, 2, 3]'
</pre>
<p>Dump the perl array as UTF-8 encoded JSON text.</p>

<pre>   &lt;torrentfile cpanel_json_xs -f bencode -e '$_ = join &quot;\n&quot;, map @$_, @{$_-&gt;{&quot;announce-list&quot;}}' -t string
</pre>
<p>Print the tracker list inside a torrent file.</p>

<pre>   lwp-request http://cpantesters.perl.org/show/Cpanel-JSON-XS.json | cpanel_json_xs
</pre>
<p>Fetch the cpan-testers result summary &quot;Cpanel::JSON::XS&quot; and pretty-print it.</p>

<pre>    cpanel_json_xs -f yaml-xs -t yaml-tiny &lt;META.yml   &gt;MYMETA.yml
    cpanel_json_xs -f yaml-tiny -t yaml-xs &lt;MYMETA.yml &gt;XSMETA.yml
    cpanel_json_xs -f yaml -t yaml &lt;XSMETA.yml #BOOM!
    Error: YAML_LOAD_ERR_BAD_MAP_ELEMENT
</pre>
<p>Compare YAML en- and decoders, and see that YAML::XS generates unparsable YAML &lt;https://github.com/ingydotnet/yaml-libyaml-pm/issues/9&gt;</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008 Marc Lehmann &lt;json@schmorp.de&gt; Copyright (C) 2016 Cpanel Inc</p>
