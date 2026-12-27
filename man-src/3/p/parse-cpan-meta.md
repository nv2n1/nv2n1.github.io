---
title: "Parse::CPAN::Meta(3)"
name: "parse-cpan-meta"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-cpan-meta/"
description: "Parse::CPAN::Meta – Parse META.yml and META.json CPAN metadata files"
---

<p>Parse::CPAN::Meta – Parse META.yml and META.json CPAN metadata files</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>SYNOPSIS</h2>
<pre><code>    #############################################
    # In your file
    ---
    name: My-Distribution
    version: 1.23
    resources:
      homepage: "http://example.com/dist/My-Distribution"
    #############################################
    # In your program
    use Parse::CPAN::Meta;
    my $distmeta = Parse::CPAN::Meta-&gt;load_file('META.yml');
    # Reading properties
    my $name     = $distmeta-&gt;{name};
    my $version  = $distmeta-&gt;{version};
    my $homepage = $distmeta-&gt;{resources}{homepage};</code></pre><h2>DESCRIPTION</h2>
<p><b>Parse::CPAN::Meta</b> is a parser for <i>META.json</i> and <i>META.yml</i> files, using JSON::PP and/or CPAN::Meta::YAML.</p>
<p><b>Parse::CPAN::Meta</b> provides three methods: &quot;load_file&quot;, &quot;load_json_string&quot;, and &quot;load_yaml_string&quot;. These will read and deserialize CPAN metafiles, and are described below in detail.</p>
<p><b>Parse::CPAN::Meta</b> provides a legacy API of only two functions, based on the YAML functions of the same name. Wherever possible, identical calling semantics are used. These may only be used with YAML sources.</p>
<p>All error reporting is done with exceptions (die'ing).</p>
<p>Note that META files are expected to be in UTF-8 encoding, only. When converted string data, it must first be decoded from UTF-8.</p> <h2>METHODS</h2> <h3>load_file</h3>
<pre>  my $metadata_structure = Parse::CPAN::Meta-&gt;load_file('META.json');
  my $metadata_structure = Parse::CPAN::Meta-&gt;load_file('META.yml');
</pre>
<p>This method will read the named file and deserialize it to a data structure, determining whether it should be JSON or YAML based on the filename. The file will be read using the &quot;:utf8&quot; IO layer.</p> <h3>load_yaml_string</h3>
<pre>  my $metadata_structure = Parse::CPAN::Meta-&gt;load_yaml_string($yaml_string);
</pre>
<p>This method deserializes the given string of YAML and returns the first document in it. (CPAN metadata files should always have only one document.) If the source was UTF-8 encoded, the string must be decoded before calling &quot;load_yaml_string&quot;.</p> <h3>load_json_string</h3>
<pre>  my $metadata_structure = Parse::CPAN::Meta-&gt;load_json_string($json_string);
</pre>
<p>This method deserializes the given string of JSON and the result. If the source was UTF-8 encoded, the string must be decoded before calling &quot;load_json_string&quot;.</p> <h3>load_string</h3>
<pre>  my $metadata_structure = Parse::CPAN::Meta-&gt;load_string($some_string);
</pre>
<p>If you don't know whether a string contains YAML or JSON data, this method will use some heuristics and guess. If it can't tell, it assumes YAML.</p> <h3>yaml_backend</h3>
<pre>  my $backend = Parse::CPAN::Meta-&gt;yaml_backend;
</pre>
<p>Returns the module name of the YAML serializer. See &quot;ENVIRONMENT&quot; for details.</p> <h3>json_backend</h3>
<pre>  my $backend = Parse::CPAN::Meta-&gt;json_backend;
</pre>
<p>Returns the module name of the JSON serializer. If &quot;CPAN_META_JSON_BACKEND&quot; is set, this will be whatever that's set to. If not, this will either be JSON::PP or JSON. If &quot;PERL_JSON_BACKEND&quot; is set, this will return JSON as further delegation is handled by the JSON module. See &quot;ENVIRONMENT&quot; for details.</p> <h3>json_decoder</h3>
<pre>  my $decoder = Parse::CPAN::Meta-&gt;json_decoder;
</pre>
<p>Returns the module name of the JSON decoder. Unlike &quot;json_backend&quot;, this is not necessarily a full JSON-style module, but only something that will provide a &quot;decode_json&quot; subroutine. If &quot;CPAN_META_JSON_DECODER&quot; is set, this will be whatever that's set to. If not, this will be whatever has been selected as &quot;json_backend&quot;. See &quot;ENVIRONMENT&quot; for more notes.</p> <h2>FUNCTIONS</h2>
<p>For maintenance clarity, no functions are exported by default. These functions are available for backwards compatibility only and are best avoided in favor of &quot;load_file&quot;.</p> <h3>Load</h3>
<pre>  my @yaml = Parse::CPAN::Meta::Load( $string );
</pre>
<p>Parses a string containing a valid YAML stream into a list of Perl data structures.</p> <h3>LoadFile</h3>
<pre>  my @yaml = Parse::CPAN::Meta::LoadFile( 'META.yml' );
</pre>
<p>Reads the YAML stream from a file instead of a string.</p> <h2>ENVIRONMENT</h2> <h3>CPAN_META_JSON_DECODER</h3>
<p>By default, JSON::PP will be used for deserializing JSON data. If the &quot;CPAN_META_JSON_DECODER&quot; environment variable exists, this is expected to be the name of a loadable module that provides a &quot;decode_json&quot; subroutine, which will then be used for deserialization. Relying only on the existence of said subroutine allows for maximum compatibility, since this API is provided by all of JSON::PP, JSON::XS, Cpanel::JSON::XS, JSON::MaybeXS, JSON::Tiny, and Mojo::JSON.</p> <h3>CPAN_META_JSON_BACKEND</h3>
<p>By default, JSON::PP will be used for deserializing JSON data. If the &quot;CPAN_META_JSON_BACKEND&quot; environment variable exists, this is expected to be the name of a loadable module that provides the JSON API, since downstream code expects to be able to call &quot;new&quot; on this class. As such, while JSON::PP, JSON::XS, Cpanel::JSON::XS and JSON::MaybeXS will work for this, to use Mojo::JSON or JSON::Tiny for decoding requires setting &quot;CPAN_META_JSON_DECODER&quot;.</p> <h3>PERL_JSON_BACKEND</h3>
<p>If the &quot;CPAN_META_JSON_BACKEND&quot; environment variable does not exist, and if &quot;PERL_JSON_BACKEND&quot; environment variable exists, is true and is not &quot;JSON::PP&quot;, then the JSON module (version 2.5 or greater) will be loaded and used to interpret &quot;PERL_JSON_BACKEND&quot;. If JSON is not installed or is too old, an exception will be thrown. Note that at the time of writing, the only useful values are 1, which will tell JSON to guess, or JSON::XS - if you want to use a newer JSON module, see &quot;CPAN_META_JSON_BACKEND&quot;.</p> <h3>PERL_YAML_BACKEND</h3>
<p>By default, CPAN::Meta::YAML will be used for deserializing YAML data. If the &quot;PERL_YAML_BACKEND&quot; environment variable is defined, then it is interpreted as a module to use for deserialization. The given module must be installed, must load correctly and must implement the Load() function or an exception will be thrown.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
