---
title: "MR::Tarantool::Box::Singleton(3)"
name: "mr-tarantool-box-singleton"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-tarantool-box-singleton/"
description: "MR::Tarantool::Box::Singleton – A singleton wrapper for MR::Tarantool::Box."
---

<p>MR::Tarantool::Box::Singleton – A singleton wrapper for MR::Tarantool::Box.</p>
<p>Provides connection-persistence and replica fallback. Please read &quot;MR::Tarantool::Box manual&quot; first.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Some::Tarantool::Box::Singleton;
    use MR::Tarantool::Box::Singleton;
    use base 'MR::Tarantool::Box::Singleton';
    BEGIN { # generates "TUPLE_$field_name" constants, and methods: FIELDS, FIELDS_HASH
        __PACKAGE__-&gt;mkfields(qw/ id f1 f2 f3 field4 f5 f6 f7 misc_string /); # applicable for DEFAULT_SPACE only
    }
    sub SERVER   { Some::Config-&gt;GetBoxServer()   }
    sub REPLICAS { Some::Config-&gt;GetBoxReplicas() }
    sub DEFAULT_SPACE { 0 }
    sub SPACES   {[{
        space         =&gt; 0,
        indexes =&gt; [ {
            index_name   =&gt; 'primary_id',
            keys         =&gt; [TUPLE_id],
        }, {
            index_name   =&gt; 'secondary_f1f2',
            keys         =&gt; [TUPLE_f1, TUPLE_f2],
        }, ],
        format        =&gt; 'QqLlSsCc&amp;',
        default_index =&gt; 'primary_id',
    }, {
        space         =&gt; 1,
        indexes =&gt; [ {
            index_name   =&gt; 'primary_id',
            keys         =&gt; [0],
        }, ],
        format        =&gt; '&amp;&amp;&amp;&amp;',
        fields        =&gt; [qw/ string1 str2 s3 s4 /],
    }]}</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>mkfields</i></p>

<pre>    BEGIN {
        $CLASS-&gt;mkfields(@names);
    }
</pre>
<ul> <li>Generates constants &quot;TUPLE_$fieldname&quot; =&gt; $fieldposition in $CLASS. Just Like if you say &quot;use constant TUPLE_id =&gt; 0, TUPLE_f1 =&gt; 1, ...;&quot;</li> <li>Generates $CLASS variable @fields containing field names, and a $CLASS method &quot;FIELDS&quot; returning @fields.</li> <li>Generates $CLASS variable %fields containing field names mapping to positions, and a $CLASS method &quot;FIELDS_HASH&quot; returning &quot;\%fields&quot;.</li> <li>These @fields are applied to the &quot;DEFAULT_SPACE&quot;, if <i>fields</i> were not set explicitly for that space.</li>
</ul>
<p><i>declare_stored_procedure</i></p>

<pre>    $CLASS-&gt;declare_stored_procedure(%args);
    
    $CLASS-&gt;declare_stored_procedure(
        name             =&gt; &quot;box.do.something&quot;,                        # internal procedure name, in da box
        method_name      =&gt; &quot;CallMyTestingStoredProcedure&quot;,            # will generate method named
        options          =&gt; { default =&gt; options },                    # MR::Tarantool::Box-&gt;Call \%options
        params           =&gt; [ qw{ P1 P2 P3 Param4 }],                  # names
    
        unpack_format    =&gt; &quot;&amp;LSC(L$)*&quot;,
    
        params_format    =&gt; [qw{ C S L a* }],
        params_default   =&gt; [ 1, 2, undef, 'the_default' ],            # undef's are mandatory params
    );
    
    ...
    
    my $data = $CLASS-&gt;CallMyTestingStoredProcedure(
        P1 =&gt; $val1,
        P2 =&gt; $val2,
        P3 =&gt; $val3,
        Param4 =&gt; $val3,
        { option =&gt; $value }, # optional
    ) or warn $CLASS-&gt;ErrorStr;
</pre>
<p>Declare a stored procedure. This generates $CLASS method $args{method_name} which calls Tarantool/Box procedure $args{name}, using $args{options} as default &quot;\%options&quot; for &quot;MR::Tarantool::Box-&gt;Call&quot; call. The generated method has the following prototype:</p>

<pre>    $CLASS-&gt;CallMyTestingStoredProcedure( %sp_params, \%optional_options );
</pre>
<p>Parameters description:</p>
<dl> 
<dt><b></b><b>%args</b><b></b>:</dt> 

</dl> <dl> 
<dt><b>name</b> =&gt; $tarantool_box_sp_name</dt> 
<dd>The name of procedure in Tarantool/Box to call.</dd> 
<dt><b>method_name</b> =&gt; $class_method_name</dt> 
<dd>Class method name to generate.</dd> 
<dt><b>options</b> =&gt; \%options</dt> 
<dd>Options to pass to MR::Taranatool::Box-Call|MR::Taranatool::Box/Call&gt; method.</dd> 
<dt><b>params</b> =&gt; \@names</dt> 
<dd>Procedure input parameters' names</dd> 
<dt><b>params_default</b> =&gt; \@defaults</dt> 
<dd>Procedure input parameters default values. Undefined or absent value makes its parameter mandatory.</dd> 
<dt><b>params_format</b> =&gt; \@format</dt> 
<dd>&quot;pack()&quot;-compatible format to pack input parameters. Must match &quot;params&quot;.</dd> 
<dt><b>unpack_format</b> =&gt; $format</dt> 
<dd>&quot;pack()&quot;-compatible format to unpack procedure output.</dd>
</dl> 
<dl> 
<dt><b></b><b>%sp_params</b><b></b>:</dt> 
<dd>&quot;Name =&gt; $value&quot; pairs.</dd> 
<dt><b></b><b>%optional_options</b><b></b>:</dt> 
<dd>Options to pass to MR::Taranatool::Box-Call|MR::Taranatool::Box/Call&gt; method. This overrides %options values key-by-key.</dd>
</dl>
<p><i>Configuration methods</i></p>
<dl> 
<dt><b>SERVER</b></dt> 
<dd>Must return a string of ip:port of <i>master</i> server.</dd> 
<dt><b>REPLICAS</b></dt> 
<dd>Must return a comma separated string of ip:port pairs of <i>replica</i> servers (see &quot;is_replica&quot;). Server is chosen from the list randomly.</dd> 
<dt><b>MR_TARANTOOL_BOX_CLASS</b></dt> 
<dd>Must return name of the class implementing MR::Tarantool::Box interface, or it's descendant.</dd> 
<dt><b>SPACES</b>, <b>RAISE</b>, <b>TIMEOUT</b>, <b>SELECT_TIMEOUT</b>, <b>RETRY</b>, <b>SELECT_RETRY</b>, <b>SOFT_RETRY</b>, <b>DEBUG</b></dt> 
<dd>See corresponding arguments of MR::Tarantool::Box-new|MR::Tarantool::Box/new&gt; method.</dd>
</dl>
<p><i>Add, Insert, Replace, UpdateMulti, Delete</i></p>
<p>These methods operate on &quot;SERVER&quot; only. See corresponding methods of MR::Tarantool::Box class.</p>
<p><i>Select, Call</i></p>
<p>These methods operate on &quot;SERVER&quot; at first, and then <b>may</b> try to query &quot;REPLICAS&quot;.</p>
<p>See corresponding methods of MR::Tarantool::Box class.</p>
<p>These methods have additional %options params:</p>
<dl> 
<dt><b>is_replica</b> =&gt; \$is_result_from_replica</dt> 
<dd>If this option is set, then if the query to &quot;SERVER&quot; fails, &quot;REPLICAS&quot; will be queried one-by-one until query succeeds or the list ends, and $is_result_from_replica will be set to &quot;true&quot;, no matter whether any query succeeds or not.</dd>
</dl>
<p><i></i><b><i>Error</i></b><i>, </i><b><i>ErrorStr</i></b><i></i></p>
<p>Return error code or description (see &lt;MR::Tarantool::Box|MR::Tarantool::Box/Error&gt;).</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://tarantool.org&gt;</p>
<p>MR::Tarantool::Box</p>
