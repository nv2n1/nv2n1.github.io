---
title: "YAML::PP::Schema::JSON(3)"
name: "yaml-pp-schema-json"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-json/"
description: "YAML::PP::Schema::JSON – YAML 1.2 JSON Schema"
---

<p>YAML::PP::Schema::JSON – YAML 1.2 JSON Schema</p> <h2>SYNOPSIS</h2>
<pre><code>    my $yp = YAML::PP-&gt;new( schema =&gt; ['JSON'] );
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ JSON empty=str /] );
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ JSON empty=null /] );</code></pre><h2>DESCRIPTION</h2>
<p>With this schema, the resolution of plain values will work like in JSON. Everything that matches a special value will be loaded as such, other plain scalars will be loaded as strings.</p>
<p>Note that this is different from the official YAML 1.2 JSON Schema, where all strings have to be quoted.</p>
<p>Here you can see all Schemas and examples implemented by YAML::PP: &lt;https://perlpunk.github.io/YAML-PP-p5/schemas.html&gt;</p>
<p>Official Schema: &lt;https://yaml.org/spec/1.2/spec.html#id2803231&gt;</p> <h2>CONFIGURATION</h2>
<p>The official YAML 1.2 JSON Schema wants all strings to be quoted. YAML::PP currently does not require that (it might do this optionally in the future).</p>
<p>That means, there are no empty nodes allowed in the official schema. Example:</p>

<pre>    ---
    key:
</pre>
<p>The default behaviour of YAML::PP::Schema::JSON is to return an empty string, so it would be equivalent to:</p>

<pre>    ---
    key: ''
</pre>
<p>You can configure it to resolve this as &quot;undef&quot;:</p>

<pre>    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ JSON empty=null /] );
</pre>
<p>This way it is equivalent to:</p>

<pre>    ---
    key: null
</pre>
<p>The default is:</p>

<pre>    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ JSON empty=str /] );
</pre> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd> 
<dt>represent_bool, represent_float, represent_int, represent_literal, represent_undef</dt> 
<dd>Functions to represent the several node types.  <pre>    represent_bool($representer, $node);
    </pre> </dd>
</dl>
