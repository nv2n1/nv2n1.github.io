---
title: "CPAN::Meta::Converter(3)"
name: "cpan-meta-converter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-converter/"
description: "CPAN::Meta::Converter – Convert CPAN distribution metadata structures"
---

<p>CPAN::Meta::Converter – Convert CPAN distribution metadata structures</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>SYNOPSIS</h2>
<pre><code>  my $struct = decode_json_file('META.json');
  my $cmc = CPAN::Meta::Converter-&gt;new( $struct );
  my $new_struct = $cmc-&gt;convert( version =&gt; "2" );</code></pre><h2>DESCRIPTION</h2>
<p>This module converts CPAN Meta structures from one form to another. The primary use is to convert older structures to the most modern version of the specification, but other transformations may be implemented in the future as needed. (E.g. stripping all custom fields or stripping all optional fields.)</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $cmc = CPAN::Meta::Converter-&gt;new( $struct );
</pre>
<p>The constructor should be passed a valid metadata structure but invalid structures are accepted. If no meta-spec version is provided, version 1.0 will be assumed.</p>
<p>Optionally, you can provide a &quot;default_version&quot; argument after $struct:</p>

<pre>  my $cmc = CPAN::Meta::Converter-&gt;new( $struct, default_version =&gt; &quot;1.4&quot; );
</pre>
<p>This is only needed when converting a metadata fragment that does not include a &quot;meta-spec&quot; field.</p> <h3>convert</h3>
<pre>  my $new_struct = $cmc-&gt;convert( version =&gt; &quot;2&quot; );
</pre>
<p>Returns a new hash reference with the metadata converted to a different form. &quot;convert&quot; will die if any conversion/standardization still results in an invalid structure.</p>
<p>Valid parameters include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;version&quot; -- Indicates the desired specification version (e.g. &quot;1.0&quot;, &quot;1.1&quot; ... &quot;1.4&quot;, &quot;2&quot;). Defaults to the latest version of the CPAN Meta Spec.</dd>
</dl>
<p>Conversion proceeds through each version in turn. For example, a version 1.2 structure might be converted to 1.3 then 1.4 then finally to version 2. The conversion process attempts to clean-up simple errors and standardize data. For example, if &quot;author&quot; is given as a scalar, it will converted to an array reference containing the item. (Converting a structure to its own version will also clean-up and standardize.)</p>
<p>When data are cleaned and standardized, missing or invalid fields will be replaced with sensible defaults when possible. This may be lossy or imprecise. For example, some badly structured META.yml files on CPAN have prerequisite modules listed as both keys and values:</p>

<pre>  requires =&gt; { 'Foo::Bar' =&gt; 'Bam::Baz' }
</pre>
<p>These would be split and each converted to a prerequisite with a minimum version of zero.</p>
<p>When some mandatory fields are missing or invalid, the conversion will attempt to provide a sensible default or will fill them with a value of 'unknown'. For example a missing or unrecognized &quot;license&quot; field will result in a &quot;license&quot; field of 'unknown'. Fields that may get an 'unknown' include:</p>
<ul> <li>abstract</li> <li>author</li> <li>license</li>
</ul> <h3>upgrade_fragment</h3>
<pre>  my $new_struct = $cmc-&gt;upgrade_fragment;
</pre>
<p>Returns a new hash reference with the metadata converted to the latest version of the CPAN Meta Spec. No validation is done on the result -- you must validate after merging fragments into a complete metadata document.</p>
<p>Available since version 2.141170.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Meta&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
