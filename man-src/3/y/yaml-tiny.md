---
title: "YAML::Tiny(3)"
name: "yaml-tiny"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-tiny/"
description: "YAML::Tiny – Read/Write YAML files with as little code as possible"
---

<p>YAML::Tiny – Read/Write YAML files with as little code as possible</p> <h2>VERSION</h2>
<p>version 1.76</p> <h2>PREAMBLE</h2>
<p>The YAML specification is huge. Really, <b>really</b> huge. It contains all the functionality of XML, except with flexibility and choice, which makes it easier to read, but with a formal specification that is more complex than XML.</p>
<p>The original pure-Perl implementation YAML costs just over 4 megabytes of memory to load. Just like with Windows <i>.ini</i> files (3 meg to load) and CSS (3.5 meg to load) the situation is just asking for a <b>YAML::Tiny</b> module, an incomplete but correct and usable subset of the functionality, in as little code as possible.</p>
<p>Like the other &quot;::Tiny&quot; modules, YAML::Tiny has no non-core dependencies, does not require a compiler to install, is back-compatible to Perl v5.8.1, and can be inlined into other modules if needed.</p>
<p>In exchange for adding this extreme flexibility, it provides support for only a limited subset of YAML. But the subset supported contains most of the features for the more common uses of YAML.</p> <h2>SYNOPSIS</h2>
<p>Assuming file.yml like this:</p><pre><code>    ---
    rootproperty: blah
    section:
      one: two
      three: four
      Foo: Bar
      empty: ~</code></pre><p>Read and write file.yml like this:</p><pre><code>    use YAML::Tiny;
    # Open the config
    my $yaml = YAML::Tiny-&gt;read( 'file.yml' );
    # Get a reference to the first document
    my $config = $yaml-&gt;[0];
    # Or read properties directly
    my $root = $yaml-&gt;[0]-&gt;{rootproperty};
    my $one  = $yaml-&gt;[0]-&gt;{section}-&gt;{one};
    my $Foo  = $yaml-&gt;[0]-&gt;{section}-&gt;{Foo};
    # Change data directly
    $yaml-&gt;[0]-&gt;{newsection} = { this =&gt; 'that' }; # Add a section
    $yaml-&gt;[0]-&gt;{section}-&gt;{Foo} = 'Not Bar!';     # Change a value
    delete $yaml-&gt;[0]-&gt;{section};                  # Delete a value
    # Save the document back to the file
    $yaml-&gt;write( 'file.yml' );</code></pre><p>To create a new YAML file from scratch:</p><pre><code>    # Create a new object with a single hashref document
    my $yaml = YAML::Tiny-&gt;new( { wibble =&gt; "wobble" } );
    # Add an arrayref document
    push @$yaml, [ 'foo', 'bar', 'baz' ];
    # Save both documents to a file
    $yaml-&gt;write( 'data.yml' );</code></pre><p>Then data.yml will contain:</p><pre><code>    ---
    wibble: wobble
    ---
    - foo
    - bar
    - baz</code></pre><h2>DESCRIPTION</h2>
<p><b>YAML::Tiny</b> is a perl class for reading and writing YAML-style files, written with as little code as possible, reducing load time and memory overhead.</p>
<p>Most of the time it is accepted that Perl applications use a lot of memory and modules. The <b>::Tiny</b> family of modules is specifically intended to provide an ultralight and zero-dependency alternative to many more-thorough standard modules.</p>
<p>This module is primarily for reading human-written files (like simple config files) and generating very simple human-readable files. Note that I said <b>human-readable</b> and not <b>geek-readable</b>. The sort of files that your average manager or secretary should be able to look at and make sense of.</p>
<p>YAML::Tiny does not generate comments, it won't necessarily preserve the order of your hashes, and it will normalise if reading in and writing out again.</p>
<p>It only supports a very basic subset of the full YAML specification.</p>
<p>Usage is targeted at files like Perl's META.yml, for which a small and easily-embeddable module is extremely attractive.</p>
<p>Features will only be added if they are human readable, and can be written in a few lines of code. Please don't be offended if your request is refused. Someone has to draw the line, and for YAML::Tiny that someone is me.</p>
<p>If you need something with more power move up to YAML (7 megabytes of memory overhead) or YAML::XS (6 megabytes memory overhead and requires a C compiler).</p>
<p>To restate, YAML::Tiny does <b>not</b> preserve your comments, whitespace, or the order of your YAML data. But it should round-trip from Perl structure to file and back again just fine.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor &quot;new&quot; creates a &quot;YAML::Tiny&quot; object as a blessed array reference. Any arguments provided are taken as separate documents to be serialized.</p> <h3>read $filename</h3>
<p>The &quot;read&quot; constructor reads a YAML file from a file name, and returns a new &quot;YAML::Tiny&quot; object containing the parsed content.</p>
<p>Returns the object on success or throws an error on failure.</p> <h3>read_string $string;</h3>
<p>The &quot;read_string&quot; constructor reads YAML data from a character string, and returns a new &quot;YAML::Tiny&quot; object containing the parsed content. If you have read the string from a file yourself, be sure that you have correctly decoded it into characters first.</p>
<p>Returns the object on success or throws an error on failure.</p> <h3>write $filename</h3>
<p>The &quot;write&quot; method generates the file content for the properties, and writes it to disk using UTF-8 encoding to the filename specified.</p>
<p>Returns true on success or throws an error on failure.</p> <h3>write_string</h3>
<p>Generates the file content for the object and returns it as a character string. This may contain non-ASCII characters and should be encoded before writing it to a file.</p>
<p>Returns true on success or throws an error on failure.</p> <h3>errstr (DEPRECATED)</h3>
<p>Prior to version 1.57, some errors were fatal and others were available only via the $YAML::Tiny::errstr variable, which could be accessed via the errstr() method.</p>
<p>Starting with version 1.57, all errors are fatal and throw exceptions.</p>
<p>The $errstr variable is still set when exceptions are thrown, but $errstr and the errstr() method are deprecated and may be removed in a future release. The first use of errstr() will issue a deprecation warning.</p> <h2>FUNCTIONS</h2>
<p>YAML::Tiny implements a number of functions to add compatibility with the YAML API. These should be a drop-in replacement.</p> <h3>Dump</h3>
<pre>  my $string = Dump(list-of-Perl-data-structures);
</pre>
<p>Turn Perl data into YAML. This function works very much like <b>Data::Dumper::Dumper()</b>.</p>
<p>It takes a list of Perl data structures and dumps them into a serialized form.</p>
<p>It returns a character string containing the YAML stream. Be sure to encode it as UTF-8 before serializing to a file or socket.</p>
<p>The structures can be references or plain scalars.</p>
<p>Dies on any error.</p> <h3>Load</h3>
<pre>  my @data_structures = Load(string-containing-a-YAML-stream);
</pre>
<p>Turn YAML into Perl data. This is the opposite of Dump.</p>
<p>Just like Storable's <b>thaw()</b> function or the <b>eval()</b> function in relation to Data::Dumper.</p>
<p>It parses a character string containing a valid YAML stream into a list of Perl data structures representing the individual YAML documents. Be sure to decode the character string correctly if the string came from a file or socket.</p>

<pre>  my $last_data_structure = Load(string-containing-a-YAML-stream);
</pre>
<p>For consistency with YAML.pm, when Load is called in scalar context, it returns the data structure corresponding to the last of the YAML documents found in the input stream.</p>
<p>Dies on any error.</p> <h3><b>freeze()</b> and <b>thaw()</b></h3>
<p>Aliases to <b>Dump()</b> and <b>Load()</b> for Storable fans. This will also allow YAML::Tiny to be plugged directly into modules like POE.pm, that use the freeze/thaw API for internal serialization.</p> <h3>DumpFile(filepath, list)</h3>
<p>Writes the YAML stream to a file with UTF-8 encoding instead of just returning a string.</p>
<p>Dies on any error.</p> <h3>LoadFile(filepath)</h3>
<p>Reads the YAML stream from a UTF-8 encoded file instead of a string.</p>
<p>Dies on any error.</p> <h2>YAML TINY SPECIFICATION</h2>
<p>This section of the documentation provides a specification for &quot;YAML Tiny&quot;, a subset of the YAML specification.</p>
<p>It is based on and described comparatively to the YAML 1.1 Working Draft 2004-12-28 specification, located at &lt;http://yaml.org/spec/current.html&gt;.</p>
<p>Terminology and chapter numbers are based on that specification.</p> <h3>1. Introduction and Goals</h3>
<p>The purpose of the YAML Tiny specification is to describe a useful subset of the YAML specification that can be used for typical document-oriented use cases such as configuration files and simple data structure dumps.</p>
<p>Many specification elements that add flexibility or extensibility are intentionally removed, as is support for complex data structures, class and object-orientation.</p>
<p>In general, the YAML Tiny language targets only those data structures available in JSON, with the additional limitation that only simple keys are supported.</p>
<p>As a result, all possible YAML Tiny documents should be able to be transformed into an equivalent JSON document, although the reverse is not necessarily true (but will be true in simple cases).</p>
<p>As a result of these simplifications the YAML Tiny specification should be implementable in a (relatively) small amount of code in any language that supports Perl Compatible Regular Expressions (PCRE).</p> <h3>2. Introduction</h3>
<p>YAML Tiny supports three data structures. These are scalars (in a variety of forms), block-form sequences and block-form mappings. Flow-style sequences and mappings are not supported, with some minor exceptions detailed later.</p>
<p>The use of three dashes &quot;---&quot; to indicate the start of a new document is supported, and multiple documents per file/stream is allowed.</p>
<p>Both line and inline comments are supported.</p>
<p>Scalars are supported via the plain style, single quote and double quote, as well as literal-style and folded-style multi-line scalars.</p>
<p>The use of explicit tags is not supported.</p>
<p>The use of &quot;null&quot; type scalars is supported via the ~ character.</p>
<p>The use of &quot;bool&quot; type scalars is not supported.</p>
<p>However, serializer implementations should take care to explicitly escape strings that match a &quot;bool&quot; keyword in the following set to prevent other implementations that do support &quot;bool&quot; accidentally reading a string as a boolean</p>

<pre>  y|Y|yes|Yes|YES|n|N|no|No|NO
  |true|True|TRUE|false|False|FALSE
  |on|On|ON|off|Off|OFF
</pre>
<p>The use of anchors and aliases is not supported.</p>
<p>The use of directives is supported only for the %YAML directive.</p> <h3>3. Processing YAML Tiny Information</h3>
<p><b>Processes</b></p>
<p>The YAML specification dictates three-phase serialization and three-phase deserialization.</p>
<p>The YAML Tiny specification does not mandate any particular methodology or mechanism for parsing.</p>
<p>Any compliant parser is only required to parse a single document at a time. The ability to support streaming documents is optional and most likely non-typical.</p>
<p>Because anchors and aliases are not supported, the resulting representation graph is thus directed but (unlike the main YAML specification) <b>acyclic</b>.</p>
<p>Circular references/pointers are not possible, and any YAML Tiny serializer detecting a circular reference should error with an appropriate message.</p>
<p><b>Presentation Stream</b></p>
<p>YAML Tiny reads and write UTF-8 encoded files. Operations on strings expect or produce Unicode characters not UTF-8 encoded bytes.</p>
<p><b>Loading Failure Points</b></p>
<p>YAML Tiny parsers and emitters are not expected to recover from, or adapt to, errors. The specific error modality of any implementation is not dictated (return codes, exceptions, etc.) but is expected to be consistent.</p> <h3>4. Syntax</h3>
<p><b>Character Set</b></p>
<p>YAML Tiny streams are processed in memory as Unicode characters and read/written with UTF-8 encoding.</p>
<p>The escaping and unescaping of the 8-bit YAML escapes is required.</p>
<p>The escaping and unescaping of 16-bit and 32-bit YAML escapes is not required.</p>
<p><b>Indicator Characters</b></p>
<p>Support for the &quot;~&quot; null/undefined indicator is required.</p>
<p>Implementations may represent this as appropriate for the underlying language.</p>
<p>Support for the &quot;-&quot; block sequence indicator is required.</p>
<p>Support for the &quot;?&quot; mapping key indicator is <b>not</b> required.</p>
<p>Support for the &quot;:&quot; mapping value indicator is required.</p>
<p>Support for the &quot;,&quot; flow collection indicator is <b>not</b> required.</p>
<p>Support for the &quot;[&quot; flow sequence indicator is <b>not</b> required, with one exception (detailed below).</p>
<p>Support for the &quot;]&quot; flow sequence indicator is <b>not</b> required, with one exception (detailed below).</p>
<p>Support for the &quot;{&quot; flow mapping indicator is <b>not</b> required, with one exception (detailed below).</p>
<p>Support for the &quot;}&quot; flow mapping indicator is <b>not</b> required, with one exception (detailed below).</p>
<p>Support for the &quot;#&quot; comment indicator is required.</p>
<p>Support for the &quot;&amp;&quot; anchor indicator is <b>not</b> required.</p>
<p>Support for the &quot;*&quot; alias indicator is <b>not</b> required.</p>
<p>Support for the &quot;!&quot; tag indicator is <b>not</b> required.</p>
<p>Support for the &quot;|&quot; literal block indicator is required.</p>
<p>Support for the &quot;&gt;&quot; folded block indicator is required.</p>
<p>Support for the &quot;'&quot; single quote indicator is required.</p>
<p>Support for the &quot;&quot;&quot; double quote indicator is required.</p>
<p>Support for the &quot;%&quot; directive indicator is required, but only for the special case of a %YAML version directive before the &quot;---&quot; document header, or on the same line as the document header.</p>
<p>For example:</p>

<pre>  %YAML 1.1
  ---
  - A sequence with a single element
</pre>
<p>Special Exception:</p>
<p>To provide the ability to support empty sequences and mappings, support for the constructs [] (empty sequence) and {} (empty mapping) are required.</p>
<p>For example,</p>

<pre>  %YAML 1.1
  # A document consisting of only an empty mapping
  --- {}
  # A document consisting of only an empty sequence
  --- []
  # A document consisting of an empty mapping within a sequence
  - foo
  - {}
  - bar
</pre>
<p><b>Syntax Primitives</b></p>
<p>Other than the empty sequence and mapping cases described above, YAML Tiny supports only the indentation-based block-style group of contexts.</p>
<p>All five scalar contexts are supported.</p>
<p>Indentation spaces work as per the YAML specification in all cases.</p>
<p>Comments work as per the YAML specification in all simple cases. Support for indented multi-line comments is <b>not</b> required.</p>
<p>Separation spaces work as per the YAML specification in all cases.</p>
<p><b>YAML Tiny Character Stream</b></p>
<p>The only directive supported by the YAML Tiny specification is the %YAML language/version identifier. Although detected, this directive will have no control over the parsing itself.</p>
<p>The parser must recognise both the YAML 1.0 and YAML 1.1+ formatting of this directive (as well as the commented form, although no explicit code should be needed to deal with this case, being a comment anyway)</p>
<p>That is, all of the following should be supported.</p>

<pre>  --- #YAML:1.0
  - foo
  %YAML:1.0
  ---
  - foo
  % YAML 1.1
  ---
  - foo
</pre>
<p>Support for the %TAG directive is <b>not</b> required.</p>
<p>Support for additional directives is <b>not</b> required.</p>
<p>Support for the document boundary marker &quot;---&quot; is required.</p>
<p>Support for the document boundary market &quot;...&quot; is <b>not</b> required.</p>
<p>If necessary, a document boundary should simply be indicated with a &quot;---&quot; marker, with no preceding &quot;...&quot; marker.</p>
<p>Support for empty streams (containing no documents) is required.</p>
<p>Support for implicit document starts is required.</p>
<p>That is, the following must be equivalent.</p>

<pre> # Full form
 %YAML 1.1
 ---
 foo: bar
 # Implicit form
 foo: bar
</pre>
<p><b>Nodes</b></p>
<p>Support for nodes optional anchor and tag properties is <b>not</b> required.</p>
<p>Support for node anchors is <b>not</b> required.</p>
<p>Support for node tags is <b>not</b> required.</p>
<p>Support for alias nodes is <b>not</b> required.</p>
<p>Support for flow nodes is <b>not</b> required.</p>
<p>Support for block nodes is required.</p>
<p><b>Scalar Styles</b></p>
<p>Support for all five scalar styles is required as per the YAML specification, although support for quoted scalars spanning more than one line is <b>not</b> required.</p>
<p>Support for multi-line scalar documents starting on the header is not required.</p>
<p>Support for the chomping indicators on multi-line scalar styles is required.</p>
<p><b>Collection Styles</b></p>
<p>Support for block-style sequences is required.</p>
<p>Support for flow-style sequences is <b>not</b> required.</p>
<p>Support for block-style mappings is required.</p>
<p>Support for flow-style mappings is <b>not</b> required.</p>
<p>Both sequences and mappings should be able to be arbitrarily nested.</p>
<p>Support for plain-style mapping keys is required.</p>
<p>Support for quoted keys in mappings is <b>not</b> required.</p>
<p>Support for &quot;?&quot;-indicated explicit keys is <b>not</b> required.</p>
<p>Here endeth the specification.</p> <h3>Additional Perl-Specific Notes</h3>
<p>For some Perl applications, it's important to know if you really have a number and not a string.</p>
<p>That is, in some contexts is important that 3 the number is distinctive from &quot;3&quot; the string.</p>
<p>Because even Perl itself is not trivially able to understand the difference (certainly without XS-based modules) Perl implementations of the YAML Tiny specification are not required to retain the distinctiveness of 3 vs &quot;3&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=YAML-Tiny&gt;</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>YAML</li> <li>YAML::Syck</li> <li>Config::Tiny</li> <li>CSS::Tiny</li> <li>&lt;http://use.perl.org/use.perl.org/_Alias/journal/29427.html&gt;</li> <li>&lt;http://ali.as/&gt;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2013 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
