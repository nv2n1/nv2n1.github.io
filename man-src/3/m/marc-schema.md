---
title: "MARC::Schema(3)"
name: "marc-schema"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-schema/"
description: "MARC::Schema – Specification of the MARC21 format"
---

<p>MARC::Schema – Specification of the MARC21 format</p> <h2>SYNOPSIS</h2>
<pre><code>    # in Perl
    use MARC::Schema;
    my $record = {
        _id    =&gt; 'fol05865967',
        record =&gt; [
            [ 'LDR', undef, undef, '_', '00661nam  22002538a 4500' ],
            [ '001', undef, undef, '_', 'fol05865967' ],
            [ '001', undef, undef, '_', 'field is not repeatable' ],
            [   '245', '1', '0', 'a', 'Programming Perl /',
                'c', 'Larry Wall, Tom Christiansen &amp; Jon Orwant.',
                'a', 'subfield is not repeatable',
                'x', 'unknown subfield',
            ],
            [ '999', undef, undef, '_', 'not a standard field']
        ]
    };
    # load default schema
    my $schema = MARC::Schema-&gt;new();
    # load custom schema from file
    my $schema = MARC::Schema-&gt;new({ file =&gt; share/marc-schema.json });
    # load custom schema
    my $schema = MARC::Schema-&gt;new(
        {   fields =&gt; {
                '001' =&gt; { label =&gt; 'Control Number', repetable =&gt; 0 }
            }
        }
    );
    my @check = $schema-&gt;check($record);
    # via the command line
    $ marcvalidate t/camel.mrc
    $ marcvalidate --schema marc_schema.json t/camel.mrc
    $ marcvalidate --type XML marc.xml</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Schema defines a set of MARC21 fields and subfields to validate Catmandu::MARC records. A schema is given as hash reference such as:</p>

<pre>    {   fields =&gt; {
            LDR =&gt; {
                positions =&gt;
                    [ { position =&gt; '00-04', label =&gt; 'Record length' } ],
                repeatable =&gt; 0,
            },
            '001' =&gt; { label =&gt; 'Control Number', repeatable =&gt; 0 }
        }
    }
</pre>
<p>For a more detailed description of the (default) schema see MARC21 structure in JSON &lt;https://pkiraly.github.io/2018/01/28/marc21-in-json/&gt;.</p> <h2>METHODS</h2> <h3>check( $record [, %options ] )</h3>
<p>Check whether a given &quot;Catmandu::Importer::MARC&quot; or &quot;MARC::Parser::*&quot; &lt;https://metacpan.org/search?q=%22MARC%3A%3AParser%22&gt; record confirms to the schema and return a list of detected violations. Possible options include:</p>
<dl> 
<dt>ignore_unknown_fields</dt> 
<dd>Don't report fields not included in the schema.</dd> 
<dt>ignore_unknown_subfields</dt> 
<dd>Don't report subfields not included in the schema.</dd>
</dl>
<p>Errors are given as list of hash references with keys &quot;error&quot;, &quot;tag&quot;, &quot;type&quot; and &quot;value&quot; of the violated field. &quot;error&quot; contains a human-readable error message for each violated field and/or subfield.</p> <h3>check_field( $field [, %options ] )</h3>
<p>Check whether a MARC21 field confirms to the schema. Use same options as method &quot;check&quot;.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Patrick Hochstenbach</p>
<p>Steve Rogerson</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018- Johann Rolschewski</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Validator</p>
<p>JSON::Schema</p>
<p>PICA::Schema</p>
<p>MARC::Lint</p> <h2>ACKNOWLEDGEMENT</h2>
<p>MARC::Schema uses the MARC21 schema developed by Péter Király &lt;https://github.com/pkiraly&gt; as default. For more information see &quot;Metadata assessment for MARC records&quot; &lt;https://github.com/pkiraly/metadata-qa-marc&gt; and &quot;MARC21 structure in JSON&quot; &lt;https://pkiraly.github.io/2018/01/28/marc21-in-json/&gt;.</p>
