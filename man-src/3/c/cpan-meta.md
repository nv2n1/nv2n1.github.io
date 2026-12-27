---
title: "CPAN::Meta(3)"
name: "cpan-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta/"
description: "CPAN::Meta – the distribution metadata for a CPAN dist"
---

<p>CPAN::Meta – the distribution metadata for a CPAN dist</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>SYNOPSIS</h2>
<pre><code>    use v5.10;
    use strict;
    use warnings;
    use CPAN::Meta;
    use Module::Load;
    my $meta = CPAN::Meta-&gt;load_file('META.json');
    printf "testing requirements for %s version %s\n",
    $meta-&gt;name,
    $meta-&gt;version;
    my $prereqs = $meta-&gt;effective_prereqs;
    for my $phase ( qw/configure runtime build test/ ) {
        say "Requirements for $phase:";
        my $reqs = $prereqs-&gt;requirements_for($phase, "requires");
        for my $module ( sort $reqs-&gt;required_modules ) {
            my $status;
            if ( eval { load $module unless $module eq 'perl'; 1 } ) {
                my $version = $module eq 'perl' ? $] : $module-&gt;VERSION;
                $status = $reqs-&gt;accepts_module($module, $version)
                        ? "$version ok" : "$version not ok";
            } else {
                $status = "missing"
            };
            say "  $module ($status)";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>Software distributions released to the CPAN include a <i>META.json</i> or, for older distributions, <i>META.yml</i>, which describes the distribution, its contents, and the requirements for building and installing the distribution. The data structure stored in the <i>META.json</i> file is described in CPAN::Meta::Spec.</p>
<p>CPAN::Meta provides a simple class to represent this distribution metadata (or <i>distmeta</i>), along with some helpful methods for interrogating that data.</p>
<p>The documentation below is only for the methods of the CPAN::Meta object. For information on the meaning of individual fields, consult the spec.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $meta = CPAN::Meta-&gt;new($distmeta_struct, \%options);
</pre>
<p>Returns a valid CPAN::Meta object or dies if the supplied metadata hash reference fails to validate. Older-format metadata will be up-converted to version 2 if they validate against the original stated specification.</p>
<p>It takes an optional hashref of options. Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>lazy_validation -- if true, new will attempt to convert the given metadata to version 2 before attempting to validate it. This means than any fixable errors will be handled by CPAN::Meta::Converter before validation. (Note that this might result in invalid optional data being silently dropped.) The default is false.</dd>
</dl> <h3>create</h3>
<pre>  my $meta = CPAN::Meta-&gt;create($distmeta_struct, \%options);
</pre>
<p>This is same as new(), except that &quot;generated_by&quot; and &quot;meta-spec&quot; fields will be generated if not provided. This means the metadata structure is assumed to otherwise follow the latest CPAN::Meta::Spec.</p> <h3>load_file</h3>
<pre>  my $meta = CPAN::Meta-&gt;load_file($distmeta_file, \%options);
</pre>
<p>Given a pathname to a file containing metadata, this deserializes the file according to its file suffix and constructs a new &quot;CPAN::Meta&quot; object, just like new(). It will die if the deserialized version fails to validate against its stated specification version.</p>
<p>It takes the same options as new() but &quot;lazy_validation&quot; defaults to true.</p> <h3>load_yaml_string</h3>
<pre>  my $meta = CPAN::Meta-&gt;load_yaml_string($yaml, \%options);
</pre>
<p>This method returns a new CPAN::Meta object using the first document in the given YAML string. In other respects it is identical to load_file().</p> <h3>load_json_string</h3>
<pre>  my $meta = CPAN::Meta-&gt;load_json_string($json, \%options);
</pre>
<p>This method returns a new CPAN::Meta object using the structure represented by the given JSON string. In other respects it is identical to load_file().</p> <h3>load_string</h3>
<pre>  my $meta = CPAN::Meta-&gt;load_string($string, \%options);
</pre>
<p>If you don't know if a string contains YAML or JSON, this method will use Parse::CPAN::Meta to guess. In other respects it is identical to load_file().</p> <h3>save</h3>
<pre>  $meta-&gt;save($distmeta_file, \%options);
</pre>
<p>Serializes the object as JSON and writes it to the given file. The only valid option is &quot;version&quot;, which defaults to '2'. On Perl 5.8.1 or later, the file is saved with UTF-8 encoding.</p>
<p>For &quot;version&quot; 2 (or higher), the filename should end in '.json'. JSON::PP is the default JSON backend. Using another JSON backend requires JSON 2.5 or later and you must set the $ENV{PERL_JSON_BACKEND} to a supported alternate backend like JSON::XS.</p>
<p>For &quot;version&quot; less than 2, the filename should end in '.yml'. CPAN::Meta::Converter is used to generate an older metadata structure, which is serialized to YAML. CPAN::Meta::YAML is the default YAML backend. You may set the $ENV{PERL_YAML_BACKEND} to a supported alternative backend, though this is not recommended due to subtle incompatibilities between YAML parsers on CPAN.</p> <h3>meta_spec_version</h3>
<p>This method returns the version part of the &quot;meta_spec&quot; entry in the distmeta structure. It is equivalent to:</p>

<pre>  $meta-&gt;meta_spec-&gt;{version};
</pre> <h3>effective_prereqs</h3>
<pre>  my $prereqs = $meta-&gt;effective_prereqs;
  my $prereqs = $meta-&gt;effective_prereqs( \@feature_identifiers );
</pre>
<p>This method returns a CPAN::Meta::Prereqs object describing all the prereqs for the distribution. If an arrayref of feature identifiers is given, the prereqs for the identified features are merged together with the distribution's core prereqs before the CPAN::Meta::Prereqs object is returned.</p> <h3>should_index_file</h3>
<pre>  ... if $meta-&gt;should_index_file( $filename );
</pre>
<p>This method returns true if the given file should be indexed. It decides this by checking the &quot;file&quot; and &quot;directory&quot; keys in the &quot;no_index&quot; property of the distmeta structure. Note that neither the version format nor &quot;release_status&quot; are considered.</p>
<p>$filename should be given in unix format.</p> <h3>should_index_package</h3>
<pre>  ... if $meta-&gt;should_index_package( $package );
</pre>
<p>This method returns true if the given package should be indexed. It decides this by checking the &quot;package&quot; and &quot;namespace&quot; keys in the &quot;no_index&quot; property of the distmeta structure. Note that neither the version format nor &quot;release_status&quot; are considered.</p> <h3>features</h3>
<pre>  my @feature_objects = $meta-&gt;features;
</pre>
<p>This method returns a list of CPAN::Meta::Feature objects, one for each optional feature described by the distribution's metadata.</p> <h3>feature</h3>
<pre>  my $feature_object = $meta-&gt;feature( $identifier );
</pre>
<p>This method returns a CPAN::Meta::Feature object for the optional feature with the given identifier. If no feature with that identifier exists, an exception will be raised.</p> <h3>as_struct</h3>
<pre>  my $copy = $meta-&gt;as_struct( \%options );
</pre>
<p>This method returns a deep copy of the object's metadata as an unblessed hash reference. It takes an optional hashref of options. If the hashref contains a &quot;version&quot; argument, the copied metadata will be converted to the version of the specification and returned. For example:</p>

<pre>  my $old_spec = $meta-&gt;as_struct( {version =&gt; &quot;1.4&quot;} );
</pre> <h3>as_string</h3>
<pre>  my $string = $meta-&gt;as_string( \%options );
</pre>
<p>This method returns a serialized copy of the object's metadata as a character string. (The strings are <b>not</b> UTF-8 encoded.) It takes an optional hashref of options. If the hashref contains a &quot;version&quot; argument, the copied metadata will be converted to the version of the specification and returned. For example:</p>

<pre>  my $string = $meta-&gt;as_string( {version =&gt; &quot;1.4&quot;} );
</pre>
<p>For &quot;version&quot; greater than or equal to 2, the string will be serialized as JSON. For &quot;version&quot; less than 2, the string will be serialized as YAML. In both cases, the same rules are followed as in the save() method for choosing a serialization backend.</p>
<p>The serialized structure will include a &quot;x_serialization_backend&quot; entry giving the package and version used to serialize. Any existing key in the given $meta object will be clobbered.</p> <h2>STRING DATA</h2>
<p>The following methods return a single value, which is the value for the corresponding entry in the distmeta structure. Values should be either undef or strings.</p>
<ul> <li>abstract</li> <li>description</li> <li>dynamic_config</li> <li>generated_by</li> <li>name</li> <li>release_status</li> <li>version</li>
</ul> <h2>LIST DATA</h2>
<p>These methods return lists of string values, which might be represented in the distmeta structure as arrayrefs or scalars:</p>
<ul> <li>authors</li> <li>keywords</li> <li>licenses</li>
</ul>
<p>The &quot;authors&quot; and &quot;licenses&quot; methods may also be called as &quot;author&quot; and &quot;license&quot;, respectively, to match the field name in the distmeta structure.</p> <h2>MAP DATA</h2>
<p>These readers return hashrefs of arbitrary unblessed data structures, each described more fully in the specification:</p>
<ul> <li>meta_spec</li> <li>resources</li> <li>provides</li> <li>no_index</li> <li>prereqs</li> <li>optional_features</li>
</ul> <h2>CUSTOM DATA</h2>
<p>A list of custom keys are available from the &quot;custom_keys&quot; method and particular keys may be retrieved with the &quot;custom&quot; method.</p>

<pre>  say $meta-&gt;custom($_) for $meta-&gt;custom_keys;
</pre>
<p>If a custom key refers to a data structure, a deep clone is returned.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Meta&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Meta::Converter</li> <li>CPAN::Meta::Validator</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/Perl-Toolchain-Gang/CPAN-Meta/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/Perl-Toolchain-Gang/CPAN-Meta&gt;</p>

<pre>  git clone https://github.com/Perl-Toolchain-Gang/CPAN-Meta.git
</pre> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Ansgar Burchardt &lt;ansgar@cpan.org&gt;</li> <li>Avar Arnfjord Bjarmason &lt;avar@cpan.org&gt;</li> <li>Benjamin Noggle &lt;agwind@users.noreply.github.com&gt;</li> <li>Christopher J. Madsen &lt;cjm@cpan.org&gt;</li> <li>Chuck Adams &lt;cja987@gmail.com&gt;</li> <li>Cory G Watson &lt;gphat@cpan.org&gt;</li> <li>Damyan Ivanov &lt;dam@cpan.org&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>Eric Wilhelm &lt;ewilhelm@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Gregor Hermann &lt;gregoa@debian.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Ken Williams &lt;kwilliams@cpan.org&gt;</li> <li>Lars Dieckow &lt;daxim@cpan.org&gt;</li> <li>Leon Timmermans &lt;leont@cpan.org&gt;</li> <li>majensen &lt;maj@fortinbras.us&gt;</li> <li>Mark Fowler &lt;markf@cpan.org&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Michael G. Schwern &lt;mschwern@cpan.org&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>mohawk2 &lt;mohawk2@users.noreply.github.com&gt;</li> <li>moznion &lt;moznion@gmail.com&gt;</li> <li>Niko Tyni &lt;ntyni@debian.org&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Randy Sims &lt;randys@thepierianspring.org&gt;</li> <li>Tomohiro Hosaka &lt;bokutin@bokut.in&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
