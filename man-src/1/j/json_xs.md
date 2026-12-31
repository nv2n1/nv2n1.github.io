---

title: "json_xs(1)"
name: "json_xs"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json_xs/"
description: "json_xs – JSON::XS commandline utility"
---

<p>json_xs – JSON::XS commandline utility</p> <h2>SYNOPSIS</h2>
<pre><code>   json_xs [-v] [-f inputformat] [-t outputformat]</code></pre><h2>DESCRIPTION</h2>
<p><i>json_xs</i> converts between some input and output formats (one of them is JSON).</p>
<p>The default input format is &quot;json&quot; and the default output format is &quot;json-pretty&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Be slightly more verbose.</dd> 
<dt>-f fromformat</dt> 
<dd>Read a file in the given format from STDIN. <p>&quot;fromformat&quot; can be one of:</p> </dd>
</dl> <dl> 
<dt>json - a json text encoded, either utf-8, utf16-be/le, utf32-be/le</dt> 
 
<dt>cbor - CBOR (RFC 7049, CBOR::XS), a kind of binary JSON</dt> 
 
<dt>storable - a Storable frozen value</dt> 
 
<dt>storable-file - a Storable file (Storable has two incompatible formats)</dt> 
 
<dt>bencode - use Convert::Bencode, if available (used by torrent files, among others)</dt> 
 
<dt>clzf - Compress::LZF format (requires that module to be installed)</dt> 
 
<dt>eval - evaluate the given code as (non-utf-8) Perl, basically the reverse of &quot;-t dump&quot;</dt> 
 
<dt>yaml - YAML format (requires that module to be installed)</dt> 
 
<dt>string - do not attempt to decode the file data</dt> 
 
<dt>none - nothing is read, creates an &quot;undef&quot; scalar - mainly useful with &quot;-e&quot;</dt> 

</dl> 
<dl> 
<dt>-t toformat</dt> 
<dd>Write the file in the given format to STDOUT. <p>&quot;toformat&quot; can be one of:</p> </dd>
</dl> <dl> 
<dt>json, json-utf-8 - json, utf-8 encoded</dt> 
 
<dt>json-pretty - as above, but pretty-printed</dt> 
 
<dt>json-utf-16le, json-utf-16be - little endian/big endian utf-16</dt> 
 
<dt>json-utf-32le, json-utf-32be - little endian/big endian utf-32</dt> 
 
<dt>cbor - CBOR (RFC 7049, CBOR::XS), a kind of binary JSON</dt> 
 
<dt>cbor-packed - CBOR using extensions to make it smaller</dt> 
 
<dt>storable - a Storable frozen value in network format</dt> 
 
<dt>storable-file - a Storable file in network format (Storable has two incompatible formats)</dt> 
 
<dt>bencode - use Convert::Bencode, if available (used by torrent files, among others)</dt> 
 
<dt>clzf - Compress::LZF format</dt> 
 
<dt>yaml - YAML::XS format</dt> 
 
<dt>dump - Data::Dump</dt> 
 
<dt>dumper - Data::Dumper</dt> 
 
<dt>string - writes the data out as if it were a string</dt> 
 
<dt>none - nothing gets written, mainly useful together with &quot;-e&quot;</dt> 
<dd>Note that Data::Dumper doesn't handle self-referential data structures correctly - use &quot;dump&quot; instead.</dd>
</dl> 
<dl> 
<dt>-e code</dt> 
<dd>Evaluate perl code after reading the data and before writing it out again - can be used to filter, create or extract data. The data that has been written is in $_, and whatever is in there is written out afterwards.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>   json_xs -t none &lt;isitreally.json
</pre>
<p>&quot;JSON Lint&quot; - tries to parse the file <i>isitreally.json</i> as JSON - if it is valid JSON, the command outputs nothing, otherwise it will print an error message and exit with non-zero exit status.</p>

<pre>   &lt;src.json json_xs &gt;pretty.json
</pre>
<p>Prettify the JSON file <i>src.json</i> to <i>dst.json</i>.</p>

<pre>   json_xs -f storable-file &lt;file
</pre>
<p>Read the serialised Storable file <i>file</i> and print a human-readable JSON version of it to STDOUT.</p>

<pre>   json_xs -f storable-file -t yaml &lt;file
</pre>
<p>Same as above, but write YAML instead (not using JSON at all :)</p>

<pre>   json_xs -f none -e '$_ = [1, 2, 3]'
</pre>
<p>Dump the perl array as UTF-8 encoded JSON text.</p>

<pre>   &lt;torrentfile json_xs -f bencode -e '$_ = join &quot;\n&quot;, map @$_, @{$_-&gt;{&quot;announce-list&quot;}}' -t string
</pre>
<p>Print the tracker list inside a torrent file.</p>

<pre>   lwp-request http://cpantesters.perl.org/show/JSON-XS.json | json_xs
</pre>
<p>Fetch the cpan-testers result summary &quot;JSON::XS&quot; and pretty-print it.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008 Marc Lehmann &lt;json@schmorp.de&gt;</p>
