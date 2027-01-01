---
title: "YAML::PP::Constructor(3)"
name: "yaml-pp-constructor"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-constructor/"
description: "YAML::PP::Constructor – Constructing data structure from parsing events"
---

<p>YAML::PP::Constructor – Constructing data structure from parsing events</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>The Constructor constructor  <pre>    my $constructor = YAML::PP::Constructor-&gt;new(
        schema =&gt; $schema,
        cyclic_refs =&gt; $cyclic_refs,
    );
    </pre> </dd> 
<dt>init</dt> 
<dd>Resets any data being used during construction.  <pre>    $constructor-&gt;init;
    </pre> </dd> 
<dt>document_start_event, document_end_event, mapping_start_event, mapping_end_event, sequence_start_event, sequence_end_event, scalar_event, alias_event, stream_start_event, stream_end_event</dt> 
<dd>These methods are called from YAML::PP::Parser:  <pre>    $constructor-&gt;document_start_event($event);
    </pre> </dd> 
<dt>anchors, set_anchors</dt> 
<dd>Helper for storing anchors during construction</dd> 
<dt>docs, set_docs</dt> 
<dd>Helper for storing resulting documents during construction</dd> 
<dt>stack, set_stack</dt> 
<dd>Helper for storing data during construction</dd> 
<dt>cyclic_refs, set_cyclic_refs</dt> 
<dd>Option for controlling the behaviour when finding circular references</dd> 
<dt>schema, set_schema</dt> 
<dd>Holds a YAML::PP::Schema object</dd> 
<dt>stringify_complex</dt> 
<dd>When constructing a hash and getting a non-scalar key, this method is used to stringify the key. <p>It uses a terse Data::Dumper output. Other modules, like YAML::XS, use the default stringification, ARRAY(0x55617c0c7398) for example.</p> </dd>
</dl>
