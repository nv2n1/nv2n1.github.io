---
title: "YAML::XS(3)"
name: "yaml-xs"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-xs/"
description: "YAML::XS – Perl YAML Serialization using XS and libyaml"
---

<p>YAML::XS – Perl YAML Serialization using XS and libyaml</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::XS;
    # Classic functional interface
    my $yaml = Dump [ 1..4 ];
    my $array = Load $yaml;
    # EXPERIMENTAL: Object Oriented interface for YAML 1.2
    # Incompatible to functional interface!
    my $xs = YAML::XS-&gt;new;
    my $yaml = $xs-&gt;dump([ 1..4 ]);
    my $array = $xs-&gt;load($yaml);</code></pre><h2>DESCRIPTION</h2>
<p>Kirill Simonov's &quot;libyaml&quot; is arguably the best YAML implementation. The C library is written precisely to the YAML 1.1 specification. It was originally bound to Python and was later bound to Ruby.</p>
<p>This module is a Perl XS binding to libyaml which offers Perl the best YAML support to date.</p>
<p>This module exports the functions &quot;Dump&quot;, &quot;Load&quot;, &quot;DumpFile&quot; and &quot;LoadFile&quot;. These functions are intended to work exactly like &quot;YAML.pm&quot;'s corresponding functions. Only &quot;Load&quot; and &quot;Dump&quot; are exported by default.</p> <h2>CONFIGURATION</h2>
<p>The object oriented interface is described below: &quot;OBJECT ORIENTED INTERFACE&quot;</p>
<ul> <li>$YAML::XS::LoadBlessed (since v0.69) <p>Default: false.</p> <p>The default was changed in version 0.81.</p> <p>When set to false, it will not bless data into objects, which can be a security problem, when loading YAML from an untrusted source. It will silently ignore the tag and just load the data unblessed.</p> <p>In PyYAML, this is called SafeLoad.</p> <p>If set to true, it will load the following YAML as objects:</p>  <pre>    ---
    local: !Foo::Bar [a]
    perl: !!perl/hash:Foo::Bar { a: 1 }
    regex: !!perl/regexp:Foo::Bar pattern
    </pre> <p>You can create any kind of object with YAML. The creation itself is not the critical part. If the class has a &quot;DESTROY&quot; method, it will be called once the object is deleted. An example with File::Temp removing files can be found at &lt;https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=862373&gt;.</p> </li> <li>$YAML::XS::ForbidDuplicateKeys (since 0.84) <p>Default: false</p> <p>When set to true, &quot;Load&quot; will die when encountering a duplicate key in a hash, e.g.</p>  <pre>    key: value
    key: another value
    </pre> <p>This can be useful for bigger YAML documents where it is not that obvious, and it is recommended to set it to true. That's also what a YAML loader should do by default according to the YAML specification.</p> </li> <li>$YAML::XS::UseCode</li> <li>$YAML::XS::DumpCode</li> <li>$YAML::XS::LoadCode <p>If enabled supports deparsing and evaling of code blocks.</p> <p>Note that support for loading code was added in version 0.75, although $LoadCode was documented already in earlier versions.</p> </li> <li>$YAML::XS::QuoteNumericStrings <p>When true (the default) strings that look like numbers but have not been numified will be quoted when dumping.</p> <p>This ensures leading that things like leading zeros and other formatting are preserved.</p> </li> <li>$YAML::XS::Boolean (since v0.67) <p>Default: undef</p> <p>Since YAML::XS 0.89: When used with perl 5.36 or later, builtin booleans will work out of the box. They will be created by &quot;Load&quot; and recognized by &quot;Dump&quot; automatically (since YAML::XS 0.89).</p>  <pre>    say Dump({ truth =&gt; builtin::true });
    # truth: true
    </pre> <p>Since YAML::XS v0.902: loaded booleans are not set to readonly anymore.</p> <p>For older perl versions you can use the following configuration to serialize data as YAML booleans:</p> <p>When set to &quot;JSON::PP&quot; or &quot;boolean&quot;, the plain (unquoted) strings &quot;true&quot; and &quot;false&quot; will be loaded as &quot;JSON::PP::Boolean&quot; or &quot;boolean.pm&quot; objects. Those objects will be dumped again as plain &quot;true&quot; or &quot;false&quot;.</p> <p>It will try to load [JSON::PP] or [boolean] and die if it can't be loaded.</p> <p>With that it's possible to add new &quot;real&quot; booleans to a data structure:</p>  <pre>    local $YAML::XS::Boolean = &quot;JSON::PP&quot;; # or &quot;boolean&quot;
    my $data = Load(&quot;booltrue: true&quot;);
    $data-&gt;{boolfalse} = JSON::PP::false;
    my $yaml = Dump($data);
    # boolfalse: false
    # booltrue: true
    </pre> <p>It also lets booleans survive when loading YAML via YAML::XS and encode it in JSON via one of the various JSON encoders, which mostly support JSON::PP booleans.</p> <p>Please note that JSON::PP::Boolean and boolean.pm behave a bit differently. Ideally you should only use them in boolean context.</p> <p>If not set, booleans are loaded as special perl variables &quot;PL_sv_yes&quot; and &quot;PL_sv_no&quot;, which have the disadvantage that they are readonly, and you can't add those to an existing data structure with pure perl.</p> <p>If you simply need to load &quot;perl booleans&quot; that are true or false in boolean context, you will be fine with the default setting.</p> </li> <li>$YAML::XS::Indent (since v0.76) <p>Default is 2.</p> <p>Sets the number of spaces for indentation for &quot;Dump&quot;.</p> </li>
</ul> <h2>USING YAML::XS WITH UNICODE</h2>
<p>Handling unicode properly in Perl can be a pain. YAML::XS only deals with streams of utf8 octets. Just remember this:</p>

<pre>    $perl = Load($utf8_octets);
    $utf8_octets = Dump($perl);
</pre>
<p>There are many, many places where things can go wrong with unicode. If you are having problems, use Devel::Peek on all the possible data points.</p> <h2>OBJECT ORIENTED INTERFACE</h2>
<p>Since version v0.904.0, EXPERIMENTAL</p>
<p>+++NOTE: This is incompatible with the functional interface and will treat YAML values in a different way.+++</p>
<p>This has two MAJOR differences to the old functional interface:</p>
<dl> 
<dt>Object with options</dt> 
<dd>This provides an interface where you create a YAML::XS object with options (instead of the old interface with global variables).</dd> 
<dt>YAML 1.2 Core Schema</dt> 
<dd>It implements the YAML 1.2 Core Schema. <p>(Note that the functional interface does not implement YAML 1.1, when it comes to loading numbers, booleans, null etc. It implements its own set of rules.)</p> <p>Here is an (incomplete!) example of values that are treated differently than with the functional interface. YAML values that match a certain pattern, are not loaded as strings, but as other types:</p>  <pre>    # Functional interface: special values (not compatible to other YAML modules)
    - [true, false]                             # booleans
    - [null, ~]                                 # undef
    - [inf, INF, iNf, iNF, InF, INf, -inf, ...] # Inf
    - [100_000]                                 # 100000
    - # anything that looks_like_number()       # number
    # OOP YAML 1.2 special values
    - [true, True, TRUE, false, False, FALSE]   # booleans
    - [null, Null, NULL, ~]                     # undef
    - [.inf, .Inf, .INF, -.inf, -.Inf, -.INF]   # Inf
    - [.nan, .NAN, .NaN]                        # nan
    - [42, 0x10, 0o10]                          # dec 42, hex 16, oct 8
    </pre> <p>For more subtle differences regarding numbers checkout the comprehensive data here:</p> </dd>
</dl> <dl> 
<dt>YAML 1.1 / 1.2 definitions: &lt;https://perlpunk.github.io/yaml-test-schema/schemas.html&gt;</dt> 
 
<dt>Test data: &lt;https://perlpunk.github.io/yaml-test-schema/data.html&gt;</dt> 

</dl> <p>This way the OOP interface is compatible to YAML::PP and YAML processors in other languages supporting YAML 1.2.</p> <dl> 
<dt>&quot;load&quot; will return the first document in scalar context</dt> 
<dd>The functional interface returns the last.</dd> 
<dt>Numbers don't have string flags</dt> 
 
<dt>Booleans currently are only preserved for the new builtin booleans</dt> 
<dd>Adding a JSON::PP boolean option for older perls is planned</dd> 
<dt>References, objects, globs, regexes and coderefs cannot be loaded or dumped</dt> 
<dd>This is planned.</dd>
</dl> <h3>Usage</h3>
<pre>    use YAML::XS ();
    my $xs = YAML::XS-&gt;new;
    my $yaml = &quot;foo: bar&quot;;
    # Load single (first) document:
    my $data = $xs-&gt;load($yaml);
    $yaml = $xs-&gt;dump($data);
    # Or to load all documents:
    my @data = $xs-&gt;load($yaml);
    $yaml = $xs-&gt;dump(@data);
</pre> <h3>METHODS</h3>
<p><i>new</i></p>

<pre>    use YAML::XS;
    my $xs = YAML::XS-&gt;new(
        # load options
        # require_footer =&gt; 0,
        # dump options
        # indent =&gt; 2,
        # header =&gt; 1,
        # footer =&gt; 0,
        # width =&gt; 80,
        # anchor_prefix =&gt; '',
        # cyclic_refs =&gt; 0,
        # load and dump options
        # utf8 =&gt; 0,
        # boolean =&gt; 0,
    );
</pre>
<p>Options:</p>
<dl> 
<dt>indent</dt> 
<dd>Default: 2 <p>Sets the number of spaces for indentation for dumping.</p> </dd> 
<dt>utf8</dt> 
<dd>Default: false <p>When false, the loader will accept unencoded character strings, and the dumper returns unencoded character strings.</p> <p>When true, the loader accepts a UTF-8 encoded string of bytes, and the dumper returns a UTF-8 encoded string of bytes. This typically makes sense when you read from / write to a file directly.</p> </dd> 
<dt>header</dt> 
<dd>Default: 1 <p>Writes a &quot;---&quot; before every document</p> </dd> 
<dt>footer</dt> 
<dd>Default: 0 <p>Writes a &quot;...&quot; at the end of every document.</p> </dd> 
<dt>width</dt> 
<dd>Set the maximum number of colums for dumping. If a value has too many characters, it will be split into multiple lines.</dd> 
<dt>require_footer</dt> 
<dd>Default: 0 <p>Can be useful in a use case where you want to make sure you received the complete document from the sender.</p> </dd> 
<dt>anchor_prefix</dt> 
<dd>Default: '' <p>If set to a string like &quot;ANCHOR&quot;, anchors and aliases will be prefixed with this instead of just being numbers:</p>  <pre>    # my $xs = YAML::XS-&gt;new( anchor_prefix =&gt; 'ANCHOR' );
    # my $hash = { some =&gt; &quot;mapping&quot; };
    # say $xs-&gt;dump([$hash, $hash]);
    - &amp;ANCHOR1
      some: mapping
    - *ANCHOR1
    </pre> </dd> 
<dt>cyclic_refs</dt> 
<dd>Since version v0.907 <p>Default: 0</p> <p>YAML can contain data structures where an alias points to a node containing the current node, creating a cyclic (circular) data structure. If you load untrusted YAML documents, that can lead to memory leaks. Since it's not a very common use case, YAML::XS defaults to not allowing it. It will just behave as if the anchor was never created in this case. You an set it to 1 to allow it.</p> </dd> 
<dt>boolean</dt> 
<dd>Since version v0.909 <p>Default: 0</p> <p>Booleans will be loaded as real booleans since perl 5.36.0, and as &quot;1|''&quot; before.</p> <p>You can set the value to JSON::PP or boolean to load and dump booleans as instances of those classes. Mainly useful for older perl versions where booleans could not roundtrip.</p> </dd>
</dl>
<p><i>load</i></p>

<pre>    my $yaml = &lt;&lt;'EOM';
    ---
    - 23
    ---
    some: mapping
    EOM
    my $array = $xs-&gt;load($yaml);
    # [23]
    my @documents = $xs-&gt;load($yaml);
    # (
    #   [23],
    #   { some =&gt; &quot;mapping&quot; }
    # )
</pre>
<p>In scalar context, if the YAML string contains more than one document, it will return the first document.</p>
<p><i>dump</i></p>

<pre>    $yaml = $xs-&gt;dump($data);
    $yaml = $xs-&gt;dump($data1, $data2, $data3);
    $yaml = $xs-&gt;dump(@data);
</pre> <h2>LIBYAML</h2>
<p>You can find out (since v.079) which libyaml version this module was built with:</p>

<pre>    my $libyaml_version = YAML::XS::LibYAML::libyaml_version();
</pre> <h2>SEE ALSO</h2>
<ul> <li>YAML.pm</li> <li>YAML::Syck</li> <li>YAML::Tiny</li> <li>YAML::PP</li> <li>YAML::PP::LibYAML</li>
</ul> <h2>AUTHORS</h2>
<dl> 
<dt>Ingy döt Net ingy@ingy.net &lt;mailto:ingy@ingy.net&gt;</dt> 
 
<dt>Tina Müller &lt;tinita@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2025 - Ingy döt Net</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
