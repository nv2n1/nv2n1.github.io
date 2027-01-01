---
title: "YAML::PP(3)"
name: "yaml-pp"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp/"
description: "YAML::PP – YAML 1.2 processor"
---

<p>YAML::PP – YAML 1.2 processor</p> <h2>SYNOPSIS</h2>
<p>WARNING: Most of the inner API is not stable yet.</p><p>Here are a few examples of the basic load and dump methods:</p><pre><code>    use YAML::PP;
    my $ypp = YAML::PP-&gt;new;
    my $yaml = &lt;&lt;'EOM';
    --- # Document one is a mapping
    name: Tina
    age: 29
    favourite language: Perl
    --- # Document two is a sequence
    - plain string
    - 'in single quotes'
    - "in double quotes we have escapes! like \t and \n"
    - | # a literal block scalar
      line1
      line2
    - &gt; # a folded block scalar
      this is all one
      single line because the
      linebreaks will be folded
    EOM
    my @documents = $ypp-&gt;load_string($yaml);
    my @documents = $ypp-&gt;load_file($filename);
    my $yaml = $ypp-&gt;dump_string($data1, $data2);
    $ypp-&gt;dump_file($filename, $data1, $data2);
    # Enable perl data types and objects
    my $ypp = YAML::PP-&gt;new(schema =&gt; [qw/ + Perl /]);
    my $yaml = $yp-&gt;dump_string($data_with_perl_objects);
    # Legacy interface
    use YAML::PP qw/ Load Dump LoadFile DumpFile /;
    my @documents = Load($yaml);
    my @documents = LoadFile($filename);
    my @documents = LoadFile($filehandle);
    my $yaml = = Dump(@documents);
    DumpFile($filename, @documents);
    DumpFile($filenhandle @documents);</code></pre><p>Some utility scripts, mostly useful for debugging:</p><pre><code>    # Load YAML into a data structure and dump with Data::Dumper
    yamlpp-load &lt; file.yaml
    # Load and Dump
    yamlpp-load-dump &lt; file.yaml
    # Print the events from the parser in yaml-test-suite format
    yamlpp-events &lt; file.yaml
    # Parse and emit events directly without loading
    yamlpp-parse-emit &lt; file.yaml
    # Create ANSI colored YAML. Can also be useful for invalid YAML, showing
    # you the exact location of the error
    yamlpp-highlight &lt; file.yaml</code></pre><h2>DESCRIPTION</h2>
<p>YAML::PP is a modular YAML processor.</p>
<p>It aims to support &quot;YAML 1.2&quot; and &quot;YAML 1.1&quot;. See &lt;https://yaml.org/&gt;. Some (rare) syntax elements are not yet supported and documented below.</p>
<p>YAML is a serialization language. The YAML input is called &quot;YAML Stream&quot;. A stream consists of one or more &quot;Documents&quot;, separated by a line with a document start marker &quot;---&quot;. A document optionally ends with the document end marker &quot;...&quot;.</p>
<p>This allows one to process continuous streams additionally to a fixed input file or string.</p>
<p>The YAML::PP frontend will currently load all documents, and return only the first if called with scalar context.</p>
<p>The YAML backend is implemented in a modular way that allows one to add custom handling of YAML tags, perl objects and data types. The inner API is not yet stable. Suggestions welcome.</p>
<p>You can check out all current parse and load results from the yaml-test-suite here: &lt;https://perlpunk.github.io/YAML-PP-p5/test-suite.html&gt;</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $ypp = YAML::PP-&gt;new;
    
    # use YAML 1.2 Failsafe Schema
    my $ypp = YAML::PP-&gt;new( schema =&gt; ['Failsafe'] );
    # use YAML 1.2 JSON Schema
    my $ypp = YAML::PP-&gt;new( schema =&gt; ['JSON'] );
    # use YAML 1.2 Core Schema
    my $ypp = YAML::PP-&gt;new( schema =&gt; ['Core'] );
    
    # Die when detecting cyclic references
    my $ypp = YAML::PP-&gt;new( cyclic_refs =&gt; 'fatal' );
    
    my $ypp = YAML::PP-&gt;new(
        boolean =&gt; 'perl',
        schema =&gt; ['Core'],
        cyclic_refs =&gt; 'fatal',
        indent =&gt; 4,
        header =&gt; 1,
        footer =&gt; 0,
        version_directive =&gt; 0,
        require_footer =&gt; 0,
        max_depth =&gt; 512,
    );
</pre>
<p>Options:</p>
<dl> 
<dt>boolean</dt> 
<dd>Values: &quot;perl&quot; (currently default), &quot;JSON::PP&quot;, &quot;boolean&quot;, &quot;perl_experimental&quot; <p>This option is for loading and dumping.</p> <p>In case of perl 5.36 and later, builtin booleans should work out of the box (since YAML::PP &gt;= 0.38.0).</p>  <pre>    print YAML::PP-&gt;new-&gt;dump_string([ builtin::true, !1 ]);
    # ---
    # - true
    # - false
    </pre> <p>For earlier perl versions, you can use &quot;pseudo&quot; booleans like documented in the following examples.</p>  <pre>    # load/dump booleans via boolean.pm
    my $ypp = YAML::PP-&gt;new( boolean =&gt; 'boolean' );
    # load/dump booleans via JSON::PP::true/false
    my $ypp = YAML::PP-&gt;new( boolean =&gt; 'JSON::PP' );
    </pre> <p>You can also specify more than one class, comma separated. This is important for dumping.</p>  <pre>    boolean =&gt; 'JSON::PP,boolean'
    Booleans will be loaded as JSON::PP::Booleans, but when dumping, also
    'boolean' objects will be recognized
    boolean =&gt; 'JSON::PP,*'
    Booleans will be loaded as JSON::PP::Booleans, but when dumping, all
    currently supported boolean classes will be recognized
    boolean =&gt; '*'
    Booleans will be loaded as perl booleans, but when dumping, all
    currently supported boolean classes will be recognized
    boolean =&gt; ''
    Booleans will be loaded as perl booleans, but when dumping, nothing
    will be recognized as booleans.
    This option is for backwards compatibility for perl versions &lt; 5.36,
    if you rely on [!!1, !1] being dumped as [1, ''].
    </pre> <p>The option &quot;perl_experimental&quot; was introduced when experimental boolean support was added to perl 5.36. Since it will not be experimental anymore in perl 5.40 \o/ the option is deprecated and the same as &quot;perl&quot;.</p> </dd> 
<dt>schema</dt> 
<dd>Default: &quot;['Core']&quot; <p>This option is for loading and dumping.</p> <p>Array reference. Here you can define what schema to use. Supported standard Schemas are: &quot;Failsafe&quot;, &quot;JSON&quot;, &quot;Core&quot;, &quot;YAML1_1&quot;.</p> <p>To get an overview how the different Schemas behave, see &lt;https://perlpunk.github.io/YAML-PP-p5/schemas.html&gt;</p> <p>Additionally you can add further schemas, for example &quot;Merge&quot;.</p> </dd> 
<dt>cyclic_refs</dt> 
<dd>Default: &quot;fatal&quot; (since 0.037) <p>Before the default was &quot;allow&quot;, but this can lead to memory leaks when loading on untrusted data, so it was changed to &quot;fatal&quot; by default.</p> <p>This option is for loading only.</p> <p>Defines what to do when a cyclic reference is detected when loading.</p>  <pre>    # fatal  - die
    # warn   - Just warn about them and replace with undef
    # ignore - replace with undef
    # allow  - Default
    </pre> </dd> 
<dt>duplicate_keys</dt> 
<dd>Default: 0 <p>Since version 0.027</p> <p>This option is for loading.</p> <p>The YAML Spec says duplicate mapping keys should be forbidden.</p> <p>When set to true, duplicate keys in mappings are allowed (and will overwrite the previous key).</p> <p>When set to false, duplicate keys will result in an error when loading.</p> <p>This is especially useful when you have a longer mapping and don't see the duplicate key in your editor:</p>  <pre>    ---
    a: 1
    b: 2
    # .............
    a: 23 # error
    </pre> </dd> 
<dt>indent</dt> 
<dd>Default: 2 <p>This option is for dumping.</p> <p>Use that many spaces for indenting</p> </dd> 
<dt>width</dt> 
<dd>Since version 0.025 <p>Default: 80</p> <p>This option is for dumping.</p> <p>Maximum columns when dumping.</p> <p>This is only respected when dumping flow collections right now.</p> <p>in the future it will be used also for wrapping long strings.</p> </dd> 
<dt>header</dt> 
<dd>Default: 1 <p>This option is for dumping.</p> <p>Print document header &quot;---&quot;</p> </dd> 
<dt>footer</dt> 
<dd>Default: 0 <p>Since version v0.39</p> <p>This option is for dumping.</p> <p>Print document footer &quot;...&quot;</p> </dd> 
<dt>require_footer</dt> 
<dd>Default: 0 <p>Will require a &quot;...&quot; at the end of each document. This can be useful in a context where you want to make sure you received the complete content, for example over network.</p>  <pre>    # Good
    ---
    a: 1
    ...
    ---
    a: 2
    ...
    # Bad
    ---
    a: 1
    ---
    a: 2
    </pre> </dd> 
<dt>max_depth</dt> 
<dd>Since version v0.40 <p>default: 512</p> <p>Loading deeply nested, but still small YAML documents, like</p>  <pre>    [[[[[[[[[[...]]]]]]]]]]
    </pre> <p>can be significantly slower than a &quot;normal&quot; document with the same size. By default the depth is limited to 512, which should be more than enough for 99% of the use cases.</p> </dd> 
<dt>yaml_version</dt> 
<dd>Since version 0.020 <p>This option is for loading and dumping.</p> <p>Default: 1.2</p> <p>Note that in this case, a directive &quot;%YAML 1.1&quot; will basically be ignored and everything loaded with the &quot;1.2 Core&quot; Schema.</p> <p>If you want to support both YAML 1.1 and 1.2, you have to specify that, and the schema (&quot;Core&quot; or &quot;YAML1_1&quot;) will be chosen automatically.</p>  <pre>    my $yp = YAML::PP-&gt;new(
        yaml_version =&gt; ['1.2', '1.1'],
    );
    </pre> <p>This is the same as</p>  <pre>    my $yp = YAML::PP-&gt;new(
        schema =&gt; ['+'],
        yaml_version =&gt; ['1.2', '1.1'],
    );
    </pre> <p>because the &quot;+&quot; stands for the default schema per version.</p> <p>When loading, and there is no %YAML directive, 1.2 will be considered as default, and the &quot;Core&quot; schema will be used.</p> <p>If there is a &quot;%YAML 1.1&quot; directive, the &quot;YAML1_1&quot; schema will be used.</p> <p>Of course, you can also make 1.1 the default:</p>  <pre>    my $yp = YAML::PP-&gt;new(
        yaml_version =&gt; ['1.1', '1.2'],
    );
    </pre> <p>You can also specify 1.1 only:</p>  <pre>    my $yp = YAML::PP-&gt;new(
        yaml_version =&gt; ['1.1'],
    );
    </pre> <p>In this case also documents with &quot;%YAML 1.2&quot; will be loaded with the &quot;YAML1_1&quot; schema.</p> </dd> 
<dt>version_directive</dt> 
<dd>Since version 0.020 <p>This option is for dumping.</p> <p>Default: 0</p> <p>Print Version Directive &quot;%YAML 1.2&quot; (or &quot;%YAML 1.1&quot;) on top of each YAML document. It will use the first version specified in the &quot;yaml_version&quot; option.</p> </dd> 
<dt>preserve</dt> 
<dd>Since version 0.021 <p>Default: false</p> <p>This option is for loading and dumping.</p> <p>Preserving scalar styles is still experimental.</p>  <pre>    use YAML::PP::Common qw/ :PRESERVE /;
    # Preserve the order of hash keys
    my $yp = YAML::PP-&gt;new( preserve =&gt; PRESERVE_ORDER );
    # Preserve the quoting style of scalars
    my $yp = YAML::PP-&gt;new( preserve =&gt; PRESERVE_SCALAR_STYLE );
    # Preserve block/flow style (since 0.024)
    my $yp = YAML::PP-&gt;new( preserve =&gt; PRESERVE_FLOW_STYLE );
    # Preserve alias names (since 0.027)
    my $yp = YAML::PP-&gt;new( preserve =&gt; PRESERVE_ALIAS );
    # Combine, e.g. preserve order and scalar style
    my $yp = YAML::PP-&gt;new( preserve =&gt; PRESERVE_ORDER | PRESERVE_SCALAR_STYLE );
    </pre> <p>Do NOT rely on the internal implementation of it.</p> <p>If you load the following input:</p>  <pre>    ---
    z: 1
    a: 2
    ---
    - plain
    - 'single'
    - &quot;double&quot;
    - |
      literal
    - &gt;
      folded
    ---
    block mapping: &amp;alias
      flow sequence: [a, b]
    same mapping: *alias
    flow mapping: {a: b}
    </pre> <p>with this code:</p>  <pre>    my $yp = YAML::PP-&gt;new(
        preserve =&gt; PRESERVE_ORDER | PRESERVE_SCALAR_STYLE
                    | PRESERVE_FLOW_STYLE | PRESERVE_ALIAS
    );
    my ($hash, $styles, $flow) = $yp-&gt;load_file($file);
    $yp-&gt;dump_file($hash, $styles, $flow);
    </pre> <p>Then dumping it will return the same output.</p> <p>Note that YAML allows repeated definition of anchors. They cannot be preserved with YAML::PP right now. Example:</p>  <pre>    ---
    - &amp;seq [a]
    - *seq
    - &amp;seq [b]
    - *seq
    </pre> <p>Because the data could be shuffled before dumping again, the anchor definition could be broken. In this case repeated anchor names will be discarded when loading and dumped with numeric anchors like usual.</p> <p>Implementation:</p> <p>When loading, hashes will be tied to an internal class (&quot;YAML::PP::Preserve::Hash&quot;) that keeps the key order.</p> <p>Scalars will be returned as objects of an internal class (&quot;YAML::PP::Preserve::Scalar&quot;) with overloading. If you assign to such a scalar, the object will be replaced by a simple scalar.</p>  <pre>    # assignment, style gets lost
    $styles-&gt;[1] .= ' append';
    </pre> <p>You can also pass 1 as a value. In this case all preserving options will be enabled, also if there are new options added in the future.</p> <p>There are also methods to create preserved nodes from scratch. See the preserved_(scalar|mapping|sequence) &quot;METHODS&quot; below.</p> </dd>
</dl> <h3>load_string</h3>
<pre>    my $doc = $ypp-&gt;load_string(&quot;foo: bar&quot;);
    my @docs = $ypp-&gt;load_string(&quot;foo: bar\n---\n- a&quot;);
</pre>
<p>Input should be Unicode characters.</p>
<p>So if you read from a file, you should decode it, for example with Encode::decode().</p>
<p>Note that in scalar context, &quot;load_string&quot; and &quot;load_file&quot; return the first document (like YAML::Syck), while YAML and YAML::XS return the last.</p> <h3>load_file</h3>
<pre>    my $doc = $ypp-&gt;load_file(&quot;file.yaml&quot;);
    my @docs = $ypp-&gt;load_file(&quot;file.yaml&quot;);
</pre>
<p>Strings will be loaded as unicode characters.</p> <h3>dump_string</h3>
<pre>    my $yaml = $ypp-&gt;dump_string($doc);
    my $yaml = $ypp-&gt;dump_string($doc1, $doc2);
    my $yaml = $ypp-&gt;dump_string(@docs);
</pre>
<p>Input strings should be Unicode characters.</p>
<p>Output will return Unicode characters.</p>
<p>So if you want to write that to a file (or pass to YAML::XS, for example), you typically encode it via Encode::encode().</p> <h3>dump_file</h3>
<pre>    $ypp-&gt;dump_file(&quot;file.yaml&quot;, $doc);
    $ypp-&gt;dump_file(&quot;file.yaml&quot;, $doc1, $doc2);
    $ypp-&gt;dump_file(&quot;file.yaml&quot;, @docs);
</pre>
<p>Input data should be Unicode characters.</p> <h3>dump</h3>
<p>This will dump to a predefined writer. By default it will just use the YAML::PP::Writer and output a string.</p>

<pre>    my $writer = MyWriter-&gt;new(\my $output);
    my $yp = YAML::PP-&gt;new(
        writer =&gt; $writer,
    );
    $yp-&gt;dump($data);
</pre> <h3>preserved_scalar</h3>
<p>Since version 0.024</p>
<p>Experimental. Please report bugs or let me know this is useful and works.</p>
<p>You can define a certain scalar style when dumping data. Figuring out the best style is a hard task and practically impossible to get it right for all cases. It's also a matter of taste.</p>

<pre>    use YAML::PP::Common qw/ PRESERVE_SCALAR_STYLE YAML_LITERAL_SCALAR_STYLE /;
    my $yp = YAML::PP-&gt;new(
        preserve =&gt; PRESERVE_SCALAR_STYLE,
    );
    # a single linebreak would normally be dumped with double quotes: &quot;\n&quot;
    my $scalar = $yp-&gt;preserved_scalar(&quot;\n&quot;, style =&gt; YAML_LITERAL_SCALAR_STYLE );
    my $data = { literal =&gt; $scalar };
    my $dump = $yp-&gt;dump_string($data);
    # output
    ---
    literal: |+
    ...
</pre> <h3>preserved_mapping, preserved_sequence</h3>
<p>Since version 0.024</p>
<p>Experimental. Please report bugs or let me know this is useful and works.</p>
<p>With this you can define which nodes are dumped with the more compact flow style instead of block style.</p>
<p>If you add &quot;PRESERVE_ORDER&quot; to the &quot;preserve&quot; option, it will also keep the order of the keys in a hash.</p>

<pre>    use YAML::PP::Common qw/
        PRESERVE_ORDER PRESERVE_FLOW_STYLE
        YAML_FLOW_MAPPING_STYLE YAML_FLOW_SEQUENCE_STYLE
    /;
    my $yp = YAML::PP-&gt;new(
        preserve =&gt; PRESERVE_FLOW_STYLE | PRESERVE_ORDER
    );
    my $hash = $yp-&gt;preserved_mapping({}, style =&gt; YAML_FLOW_MAPPING_STYLE);
    # Add values after initialization to preserve order
    %$hash = (z =&gt; 1, a =&gt; 2, y =&gt; 3, b =&gt; 4);
    my $array = $yp-&gt;preserved_sequence([23, 24], style =&gt; YAML_FLOW_SEQUENCE_STYLE);
    my $data = $yp-&gt;preserved_mapping({});
    %$data = ( map =&gt; $hash, seq =&gt; $array );
    my $dump = $yp-&gt;dump_string($data);
    # output
    ---
    map: {z: 1, a: 2, y: 3, b: 4}
    seq: [23, 24]
</pre> <h3>loader</h3>
<p>Returns or sets the loader object, by default YAML::PP::Loader</p> <h3>dumper</h3>
<p>Returns or sets the dumper object, by default YAML::PP::Dumper</p> <h3>schema</h3>
<p>Returns or sets the schema object</p> <h3>default_schema</h3>
<p>Creates and returns the default schema</p> <h2>FUNCTIONS</h2>
<p>The functions &quot;Load&quot;, &quot;LoadFile&quot;, &quot;Dump&quot; and &quot;DumpFile&quot; are provided as a drop-in replacement for other existing YAML processors. No function is exported by default.</p>
<p>Note that in scalar context, &quot;Load&quot; and &quot;LoadFile&quot; return the first document (like YAML::Syck), while YAML and YAML::XS return the last.</p>
<dl> 
<dt>Load</dt> 
<dd> <pre>    use YAML::PP qw/ Load /;
    my $doc = Load($yaml);
    my @docs = Load($yaml);
    </pre> <p>Works like &quot;load_string&quot;.</p> </dd> 
<dt>LoadFile</dt> 
<dd> <pre>    use YAML::PP qw/ LoadFile /;
    my $doc = LoadFile($file);
    my @docs = LoadFile($file);
    my @docs = LoadFile($filehandle);
    </pre> <p>Works like &quot;load_file&quot;.</p> </dd> 
<dt>Dump</dt> 
<dd> <pre>    use YAML::PP qw/ Dump /;
    my $yaml = Dump($doc);
    my $yaml = Dump(@docs);
    </pre> <p>Works like &quot;dump_string&quot;.</p> </dd> 
<dt>DumpFile</dt> 
<dd> <pre>    use YAML::PP qw/ DumpFile /;
    DumpFile($file, $doc);
    DumpFile($file, @docs);
    DumpFile($filehandle, @docs);
    </pre> <p>Works like &quot;dump_file&quot;.</p> </dd>
</dl> <h2>PLUGINS</h2>
<p>You can alter the behaviour of YAML::PP by using the following schema classes:</p>
<dl> 
<dt>YAML::PP::Schema::Failsafe</dt> 
<dd>One of the three YAML 1.2 official schemas</dd> 
<dt>YAML::PP::Schema::JSON</dt> 
<dd>One of the three YAML 1.2 official schemas.</dd> 
<dt>YAML::PP::Schema::Core</dt> 
<dd>One of the three YAML 1.2 official schemas. Default</dd> 
<dt>YAML::PP::Schema::YAML1_1</dt> 
<dd>Schema implementing the most common YAML 1.1 types</dd> 
<dt>YAML::PP::Schema::Perl</dt> 
<dd>Serializing Perl objects and types</dd> 
<dt>YAML::PP::Schema::Binary</dt> 
<dd>Serializing binary data</dd> 
<dt>YAML::PP::Schema::Merge</dt> 
<dd>YAML 1.1 merge keys for mappings</dd> 
<dt>YAML::PP::Schema::Catchall</dt> 
<dd>Experimental. <p>It was accidentally added in 0.38.1, and unknown tags forbidden. This was reverted in 0.39.0</p> <p>By default they will result in an error.</p> </dd> 
<dt>YAML::PP::Schema::Include</dt> 
<dd>Include other YAML files via &quot;!include&quot; tags</dd> 
<dt>YAML::PP::Schema::Tie::IxHash</dt> 
<dd>Deprecated. See option &quot;preserve&quot;</dd>
</dl>
<p>To make the parsing process faster, you can plugin the libyaml parser with YAML::PP::LibYAML.</p> <h2>IMPLEMENTATION</h2>
<p>The process of loading and dumping is split into the following steps:</p>

<pre>    Load:
    YAML Stream        Tokens        Event List        Data Structure
              ---------&gt;    ---------&gt;        ---------&gt;
                lex           parse           construct
    Dump:
    Data Structure       Event List        YAML Stream
                ---------&gt;        ---------&gt;
                represent           emit
</pre>
<p>You can dump basic perl types like hashes, arrays, scalars (strings, numbers). For dumping blessed objects and things like coderefs have a look at YAML::PP::Perl/YAML::PP::Schema::Perl.</p>
<dl> 
<dt>YAML::PP::Lexer</dt> 
<dd>The Lexer is reading the YAML stream into tokens. This makes it possible to generate syntax highlighted YAML output. <p>Note that the API to retrieve the tokens will change.</p> </dd> 
<dt>YAML::PP::Parser</dt> 
<dd>The Parser retrieves the tokens from the Lexer. The main YAML content is then parsed with the Grammar.</dd> 
<dt>YAML::PP::Grammar</dt> 
 
<dt>YAML::PP::Constructor</dt> 
<dd>The Constructor creates a data structure from the Parser events.</dd> 
<dt>YAML::PP::Loader</dt> 
<dd>The Loader combines the constructor and parser.</dd> 
<dt>YAML::PP::Dumper</dt> 
<dd>The Dumper will delegate to the Representer</dd> 
<dt>YAML::PP::Representer</dt> 
<dd>The Representer will create Emitter events from the given data structure.</dd> 
<dt>YAML::PP::Emitter</dt> 
<dd>The Emitter creates a YAML stream.</dd>
</dl> <h3>YAML::PP::Parser</h3>
<p>Still TODO:</p>
<dl> 
<dt>Implicit collection keys</dt> 
<dd> <pre>    ---
    [ a, b, c ]: value
    </pre> </dd> 
<dt>Implicit mapping in flow style sequences</dt> 
<dd>This is supported since 0.029 (except some not relevant cases):  <pre>    ---
    [ a, b, c: d ]
    # equals
    [ a, b, { c: d } ]
    </pre> </dd> 
<dt>Plain mapping keys ending with colons</dt> 
<dd> <pre>    ---
    key ends with two colons::: value
    </pre> <p>This was implemented in 0.037.</p> </dd> 
<dt>Supported Characters</dt> 
<dd>If you have valid YAML that's not parsed, or the other way round, please create an issue.</dd> 
<dt>Line and Column Numbers</dt> 
<dd>You will see line and column numbers in the error message. The column numbers might still be wrong in some cases.</dd> 
<dt>Error Messages</dt> 
<dd>The error messages need to be improved.</dd> 
<dt>Unicode Surrogate Pairs</dt> 
<dd>Currently loaded as single characters without validating</dd> 
<dt>Possibly more</dt> 

</dl> <h3>YAML::PP::Constructor</h3>
<p>The Constructor now supports all three YAML 1.2 Schemas, Failsafe, JSON and Core. Additionally you can choose the schema for YAML 1.1 as &quot;YAML1_1&quot;.</p>
<p>Too see what strings are resolved as booleans, numbers, null etc. look at &lt;https://perlpunk.github.io/YAML-PP-p5/schema-examples.html&gt;.</p>
<p>You can choose the Schema like this:</p>

<pre>    my $ypp = YAML::PP-&gt;new(schema =&gt; ['JSON']); # default is 'Core'
</pre>
<p>The Tags &quot;!!seq&quot; and &quot;!!map&quot; are still ignored for now.</p>
<p>It supports:</p>
<dl> 
<dt>Handling of Anchors/Aliases</dt> 
<dd>Like in modules like YAML, the Constructor will use references for mappings and sequences, but obviously not for scalars. <p>YAML::XS uses real aliases, which allows also aliasing scalars. I might add an option for that since aliasing is now available in pure perl.</p> </dd> 
<dt>Boolean Handling</dt> 
<dd>You can choose between 'perl' (1/'', currently default), 'JSON::PP' and 'boolean'.pm for handling boolean types. That allows you to dump the data structure with one of the JSON modules without losing information about booleans.</dd> 
<dt>Numbers</dt> 
<dd>Numbers are created as real numbers instead of strings, so that they are dumped correctly by modules like JSON::PP or JSON::XS, for example.</dd> 
<dt>Complex Keys</dt> 
<dd>Mapping Keys in YAML can be more than just scalars. Of course, you can't load that into a native perl structure. The Constructor will stringify those keys with Data::Dumper instead of just returning something like HASH(0x55dc1b5d0178). <p>Example:</p>  <pre>    use YAML::PP;
    use JSON::PP;
    my $ypp = YAML::PP-&gt;new;
    my $coder = JSON::PP-&gt;new-&gt;ascii-&gt;pretty-&gt;allow_nonref-&gt;canonical;
    my $yaml = &lt;&lt;'EOM';
    complex:
        ?
            ?
                a: 1
                c: 2
            : 23
        : 42
    EOM
    my $data = $yppl-&gt;load_string($yaml);
    say $coder-&gt;encode($data);
    __END__
    {
       &quot;complex&quot; : {
          &quot;{'{a =&gt; 1,c =&gt; 2}' =&gt; 23}&quot; : 42
       }
    }
    </pre> </dd>
</dl>
<p>TODO:</p>
<dl> 
<dt>Parse Tree</dt> 
<dd>I would like to generate a complete parse tree, that allows you to manipulate the data structure and also dump it, including all whitespaces and comments. The spec says that this is throwaway content, but I read that many people wish to be able to keep the comments.</dd>
</dl> <h3>YAML::PP::Dumper, YAML::PP::Emitter</h3>
<p>The Dumper should be able to dump strings correctly, adding quotes whenever a plain scalar would look like a special string, like &quot;true&quot;, or when it contains or starts with characters that are not allowed.</p>
<p>Most strings will be dumped as plain scalars without quotes. If they contain special characters or have a special meaning, they will be dumped with single quotes. If they contain control characters, including &lt;&quot;\n&quot;&gt;, they will be dumped with double quotes.</p>
<p>It will recognize JSON::PP::Boolean and boolean.pm objects and dump them correctly.</p>
<p>Numbers which also have a &quot;PV&quot; flag will be recognized as numbers and not as strings:</p>

<pre>    my $int = 23;
    say &quot;int: $int&quot;; # $int will now also have a PV flag
</pre>
<p>That means that if you accidentally use a string in numeric context, it will also be recognized as a number:</p>

<pre>    my $string = &quot;23&quot;;
    my $something = $string + 0;
    print $yp-&gt;dump_string($string);
    # will be emitted as an integer without quotes!
</pre>
<p>The layout is like libyaml output:</p>

<pre>    key:
    - a
    - b
    - c
    ---
    - key1: 1
      key2: 2
      key3: 3
    ---
    - - a1
      - a2
    - - b1
      - b2
</pre> <h2>FAQ - Frequently Asked Questions</h2>
<dl> 
<dt>Are &quot;&lt;&lt;&quot; merge keys supported?</dt> 
<dd>Yes, this can be enabled optionally, see YAML::PP::Schema::Merge</dd> 
<dt>Is there a linter / formatter for YAML</dt> 
<dd>There is the widely used &quot;yamllint&quot; &lt;https://yamllint.readthedocs.io/&gt;, based on python's PyYAML. It is very configurable and will report errors or warnings. It cannot format. <p>Now there is also YAML::Tidy, which will format the given file according to your configuration. So far only a few configuration options exist, but they can already be quite helpful.</p> </dd>
</dl> <h2>Which YAML module should I use?</h2>
<p>There are many YAML modules on CPAN. For historical reasons some of them aren't handling YAML correctly.</p>
<p>Most of them are not compatible with the YAML spec and with each other, meaning they can interpret the same YAML differently.</p>
<p>The behaviours we are discussing here can be divided into parsing issues (syntax) and loading/constructing issues (for example type resolving which decides what is a number, boolean or null).</p>
<p>See also &lt;https://matrix.yaml.info/&gt; (parsing) and &lt;https://perlpunk.github.io/YAML-PP-p5/schema-examples.html&gt; (loading).</p>
<dl> 
<dt>&quot;YAML.pm&quot;</dt> 
<dd>It was written even before the YAML 1.0 spec was finished and by that enabled perl users to process YAML very early. It might work for you if you have simple data, but it's missing quite some features and can also produce YAML that doesn't roundtrip. Nowadays it might be a good idea to switch.</dd> 
<dt>YAML::XS</dt> 
<dd>A libyaml binding that is robust and widely used. However, there are two things to consider. <p>1. (syntax) libyaml diverged from the spec in several aspects. They are rare though. 2. The type resolving does not adhere to YAML 1.1 or YAML 1.2, meaning it is <br/> incompatible with other YAML libraries in perl or other languages.</p> </dd> 
<dt>YAML::Tiny</dt> 
<dd>It implements both a tiny subset of YAML, but also a superset. Meaning it will happily accept some YAML documents that are not officially valid. Type resolving is also not implemented according to the spec.</dd> 
<dt>YAML::Syck</dt> 
<dd>A binding to libsyck. It is even less compatible to YAML than libyaml. Also type resolving is not implemented according to the spec.</dd> 
<dt>YAML::PP</dt> 
<dd>Regarding YAML syntax, it is the second most YAML 1.2 compatible perl module. The cases it cannot (yet) parse are not relevant in perl programming, e.g. hash keys that are not strings. Regarding type resolving, it is compatible with the YAML 1.2 Core schema, so it should be possible to exchange data as YAML with other libraries in other languages. One downside is that it is the slowest perl YAML module.</dd> 
<dt>YAML::Parser</dt> 
<dd>This is a parser generated by the YAML grammar, and it's passing all official tests. A YAML::PP::Ref frontend exists that you can use just like YAML::PP. It is quite slow (although it might be ok for small files depending on the use case). The error messages it creates on invalid YAML are not helpful currently.</dd> 
<dt>YAML::PP::LibYAML</dt> 
<dd>This combines the YAML::LibYAML::API binding for parsing with the YAML::PP frontend for loading and type resolving. It is faster than YAML::PP but slower than YAML::XS. The divergence from the YAML spec regarding syntax is usually not a problem, and at the same time you have the advantage of being compatible to the YAML 1.2 Core Schema.</dd>
</dl> <h2>WHY</h2>
<p>Why did I start to write a new YAML module?</p>
<p>All the available parsers and loaders for Perl are behaving differently, and more important, aren't conforming to the spec. YAML::XS is doing pretty well, but &quot;libyaml&quot; only handles YAML 1.1 and diverges a bit from the spec. The pure perl loaders lack support for a number of features.</p>
<p>I was going over YAML.pm issues end of 2016, integrating old patches from rt.cpan.org and creating some pull requests myself. I realized that it would be difficult to patch YAML.pm to parse YAML 1.1 or even 1.2, and it would also break existing usages relying on the current behaviour.</p>
<p>In 2016 Ingy döt Net initiated two really cool projects:</p>
<dl> 
<dt>&quot;YAML TEST SUITE&quot;</dt> 
 
<dt>&quot;YAML EDITOR&quot;</dt> 

</dl>
<p>These projects are a big help for any developer. So I got the idea to write my own parser and started on New Year's Day 2017. Without the test suite and the editor I would have never started this.</p>
<p>I also started another YAML Test project which allows one to get a quick overview of which frameworks support which YAML features:</p>
<dl> 
<dt>&quot;YAML TEST MATRIX&quot;</dt> 

</dl> <h3>YAML TEST SUITE</h3>
<p>&lt;https://github.com/yaml/yaml-test-suite&gt;</p>
<p>It contains almost 400 test cases and expected parsing events and more. There will be more tests coming. This test suite allows you to write parsers without turning the examples from the Specification into tests yourself. Also the examples aren't completely covering all cases - the test suite aims to do that.</p>
<p>Thanks also to Felix Krause, who is writing a YAML parser in Nim. He turned all the spec examples into test cases.</p> <h3>YAML EDITOR</h3>
<p>This is a tool to play around with several YAML parsers and loaders in vim.</p>
<p>&lt;https://github.com/yaml/yaml-editor&gt;</p>
<p>The project contains the code to build the frameworks (16 as of this writing) and put it into one big Docker image.</p>
<p>It also contains the yaml-editor itself, which will start a vim in the docker container. It uses a lot of funky vimscript that makes playing with it easy and useful. You can choose which frameworks you want to test and see the output in a grid of vim windows.</p>
<p>Especially when writing a parser it is extremely helpful to have all the test cases and be able to play around with your own examples to see how they are handled.</p> <h3>YAML TEST MATRIX</h3>
<p>I was curious to see how the different frameworks handle the test cases, so, using the test suite and the docker image, I wrote some code that runs the tests, manipulates the output to compare it with the expected output, and created a matrix view.</p>
<p>&lt;https://github.com/perlpunk/yaml-test-matrix&gt;</p>
<p>You can find the latest build at &lt;https://matrix.yaml.info&gt;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>Ingy döt Net</dt> 
<dd>Ingy is one of the creators of YAML. In 2016 he started the YAML Test Suite and the YAML Editor. He also made useful suggestions on the class hierarchy of YAML::PP.</dd> 
<dt>Felix &quot;flyx&quot; Krause</dt> 
<dd>Felix answered countless questions about the YAML Specification.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>YAML</dt> 
 
<dt>YAML::XS</dt> 
 
<dt>YAML::Syck</dt> 
 
<dt>YAML::Tiny</dt> 
 
<dt>YAML::PP::LibYAML</dt> 
 
<dt>YAML::LibYAML::API</dt> 
 
<dt>YAML::Tidy</dt> 
 
<dt>&lt;https://www.yaml.info/&gt;</dt> 

</dl> <h2>SPONSORS</h2>
<p>The Perl Foundation &lt;https://www.perlfoundation.org/&gt; sponsored this project (and the YAML Test Suite) with a grant of 2500 USD in 2017-2018.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2017-2022 by Tina Müller</p>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
