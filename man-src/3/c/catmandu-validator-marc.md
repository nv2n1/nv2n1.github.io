---
title: "Catmandu::Validator::MARC(3)"
name: "catmandu-validator-marc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-validator-marc/"
description: "Catmandu::Validator::MARC – Validate MARC records against a MARC21 Schema"
---

<p>Catmandu::Validator::MARC – Validate MARC records against a MARC21 Schema</p> <h2>SYNOPSIS</h2>
<p>In Perl code:</p><pre><code>    use Catmandu::Validator::MARC;
    Catmandu::Validator::MARC;
    use DDP;
        
    # load default MARC schema
    my $validator = Catmandu::Validator::MARC-&gt;new();
    
    # ... or load custom MARC schema
    my $validator = Catmandu::Validator::MARC-&gt;new( schema =&gt; 'schema.json' );
    my $importer = Catmandu::Importer::MARC-&gt;new(
        file =&gt; 't/camel.mrc',
        type =&gt; "ISO"
    );
    $importer-&gt;each( sub {
        my $record = shift;
        unless($validator-&gt;validate($record)){
            p $_ for @{$validator-&gt;last_errors()};
        }
    });</code></pre><p>In Catmandu Fix language:</p><pre><code>    # reject all items not conforming to the default MARC schema
    select valid(., MARC)
    # reject all items not conforming to a custom MARC schema
    select valid(., MARC, schema: 'schema.json')</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Validator can be used to check MARC records against an MARC21 schema. For more information see MARC::Schema and &quot;MARC21 structure in JSON&quot; &lt;https://pkiraly.github.io/2018/01/28/marc21-in-json/&gt;.</p>
<p>See also Catmandu::Fix::validate, and Catmandu::Fix::Condition::valid for usage of validators in Catmandu Fix language.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>schema</dt> 
<dd>MARC Schema given as filename (JSON) or instance of MARC::Schema.</dd> 
<dt>ignore_unknown_fields</dt> 
<dd>Don't report fields not included in the schema.</dd> 
<dt>ignore_unknown_subfields</dt> 
<dd>Don't report subfields not included in the schema.</dd>
</dl> <h2>AUTHOR</h2>
<p>Johann Rolschewski, &lt;jorol at cpan&gt;</p>
