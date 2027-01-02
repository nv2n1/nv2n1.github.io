---
title: "Kwalify(3)"
name: "kwalify"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kwalify/"
description: "Kwalify – Kwalify schema for data structures"
---

<p>Kwalify – Kwalify schema for data structures</p> <h2>SYNOPSIS</h2>
<pre><code>  use Kwalify qw(validate);
  validate($schema, $data);</code></pre><p>Typically used together with YAML or JSON:</p><pre><code>  use YAML;
  validate(YAML::LoadFile($schema_file), YAML::LoadFile($data_file));
  use JSON;
  validate(decode_json($schema_data), decode_json($data));</code></pre><h2>DESCRIPTION</h2>
<p>Kwalify is a Perl implementation for validating data structures against the Kwalify schema. For a schema definition, see &lt;https://web.archive.org/web/20190718083758/http://www.kuwata-lab.com/kwalify/ruby/users-guide.01.html&gt;, but see also below &quot;SCHEMA DEFINITION&quot;.</p> <h3>validate($schema_data, $data)</h3>
<p>Validate <i>$data</i><i></i> according to Kwalify schema specified in <i></i><i>$schema_data</i><i></i>. Dies if the validation fails.</p>
<p><b>validate</b> may be exported.</p> <h2>SCHEMA DEFINITION</h2>
<p>The original schema definition document is not very specific about types and behaviour. Here's how <b>Kwalify.pm</b> implements things:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the schema.</dd> 
<dt>desc</dt> 
<dd>The description for the rule. It is not used for validation.</dd> 
<dt>pattern</dt> 
<dd>A pattern matching the valid values. <p>Perl regular expressions are used for patterns. This may or may not be compatible with other Kwalify validators, so restrict to &quot;simple&quot; regular expression constructs to be compatible with other validators.</p> </dd> 
<dt>enum</dt> 
<dd>A list of the valid values.</dd> 
<dt>range</dt> 
<dd>A hash with the valid value ranges for types other than <b>seq</b>, <b>map</b>, <b>bool</b> and <b>any</b>.</dd>
</dl> <dl> 
<dt>max</dt> 
<dd>The maximum inclusive.</dd> 
<dt>min</dt> 
<dd>The minimum inclusive.</dd> 
<dt>max-ex</dt> 
<dd>The maximum exclusive.</dd> 
<dt>min-ex</dt> 
<dd>The minimum exclusive.</dd>
</dl> 
<dl> 
<dt>length</dt> 
<dd>Like <b>range</b> but for <b>str</b> and <b>text</b>.</dd> 
<dt>required</dt> 
<dd>A constraint to denote the value is required when <b>true</b>. The default is <b>false</b>.</dd> 
<dt>type</dt> 
<dd>The default <b>type</b> if omitted is <b>str</b>.</dd>
</dl> <dl> 
<dt>str</dt> 
<dd>Any defined value which is <b>not</b> a number. Most probably you will want to use <b>text</b> instead of <b>str</b>.</dd> 
<dt>int</dt> 
<dd>A possibly signed integer. Note that scientific notation is not supported, and it is also not clear whether it should be supported.</dd> 
<dt>float</dt> 
<dd>A possibly signed floating value with a mandatory decimal point. Note that scientific notation is also not supported here.</dd> 
<dt>number</dt> 
<dd>A possibly signed floating value with an optional decimal point (so either <b>int</b> or <b>float</b>). Note that scientific notation is also not supported here.</dd> 
<dt>text</dt> 
<dd>Any defined value which is either a <b>str</b> or a <b>number</b>.</dd> 
<dt>bool</dt> 
<dd>The values <b>yes</b>, <b>true</b>, and <b>1</b> for true values and the values <b>no</b>, <b>false</b>, and <b>0</b> for false values are allowed. The ruby implementation possibly allows more values, but this is not documented. <p>Note that this definition is problematic, because for example the string <b>no</b> is a true boolean value in Perl. So one should stick to <b>0</b> and <b>1</b> as data values, and probably define an additional <b>pattern</b> or <b>enum</b> to ensure this:</p>  <pre>    type: bool
    enum: [0, 1]
    </pre> </dd> 
<dt>date</dt> 
<dd>A string matching &quot;/^\d{4}-\d{2}-\d{2}$/&quot; (i.e. YYYY-MM-DD). Note that no date range checks are done (yet).</dd> 
<dt>time</dt> 
<dd>A string matching &quot;/^\d{2}:\d{2}:\d{2}$/&quot; (i.e. HH:MM:SS). Note that no time range checks are done (yet).</dd> 
<dt>timestamp</dt> 
<dd>Not supported --- it is not clear what this is supposed to be.</dd> 
<dt>seq</dt> 
<dd>A sequence (list) of rules.</dd> 
<dt>map</dt> 
<dd>A mapping (hash) of rules. <p>The name &quot;<b>=</b>&quot; can be used to apply rules to any key.</p> </dd> 
<dt>scalar</dt> 
<dd>Currently the same as <b>text</b>, but it's not clear if this is correct. Originally defined as all but <b>seq</b> and <b>map</b>.</dd> 
<dt>any</dt> 
<dd>Any data type.</dd>
</dl> 
<dl> 
<dt>unique</dt> 
<dd>The value is unique for a <b>seq</b> or a <b>map</b>.</dd> 
<dt>assert</dt> 
<dd>Currently not supported by the Perl implementation.</dd> 
<dt>classname</dt> 
<dd>Previously defined what is now <b>class</b>, see &lt;https://web.archive.org/web/20190718083758/http://www.kuwata-lab.com/kwalify/ruby/users-guide.01.html&gt;.</dd> 
<dt>class</dt> 
<dd>Currently not used, as there's no genclass action.</dd> 
<dt>default</dt> 
<dd>Currently not used, as there's no genclass action.</dd>
</dl> <h2>TECHNICAL NOTES</h2>
<p>As <b>Kwalify.pm</b> is a pure validator and de-coupled from a parser (in fact, it does not need to deal with YAML at all, but just with pure perl data structures), there's no connection to the original validated document. This means that no line numbers are available to the validator. In case of validation errors the validator is only able to show a path-like expression to the data causing the error.</p> <h2>AUTHOR</h2>
<p>Slaven Rezić, &lt;srezic@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006,2007,2008,2009,2010,2015 by Slaven Rezić</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>pkwalify, <b>kwalify</b>(1).</p>
<p>Other non-XML schema languages: &lt;http://rx.codesimply.com/&gt;</p>
