---
title: "HTML::FormFu::Model::HashRef(3)"
name: "html-formfu-model-hashref"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-model-hashref/"
description: "HTML::FormFu::Model::HashRef – handle hashrefs"
---

<p>HTML::FormFu::Model::HashRef – handle hashrefs</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>  ---
    elements:
      - user_id
      - user_name
      - type: Repeatable
        nested_name: addresses
        elements:
          - type: Hidden
            name: id
          - street
  $form-&gt;model('HashRef')-&gt;default_values( {
    user_id =&gt; 123,
    user_name =&gt; 'Hans',
    addresses =&gt; [
      { id =&gt; 2,
        street =&gt; 'Somewhere' },
      { id =&gt; 3,
        street =&gt; 'Somewhere Else' }
    ]
    } );
  $form-&gt;default_model('HashRef');
  my $hashref = $form-&gt;model-&gt;create();
  # $hashref is very much the same as the hashref you passed to default_values()</code></pre><h2>DESCRIPTION</h2>
<p>If you need the content of a formular as hashref or for processing with other modules like &quot;JSON&quot; you can use this model.</p> <h2>METHODS</h2> <h3>create</h3>
<p>This method creates a hashref from a filled form. This form can be filled by calling &quot;default_values&quot; in HTML::FormFu, default_values of any other model class (e. g. HTML::FormFu::Model::DBIC) or by simply submitting the form.</p>
<p>If &quot;deflators&quot; is true all deflators are processed (defaults to 1).</p>
<p>If &quot;options&quot; is true the value of all elements which have options like HTML::FormFu::Element::Select will be transformed.</p>

<pre>  ---
    elements:
      - type: Select
        name: select
        options:
          - [1, &quot;Foo&quot;]
          - [2, &quot;Bar&quot;]
</pre>
<p>If the value of &quot;select&quot; is 1, create will create this hashref:</p>

<pre>  { 'select' =&gt; { label =&gt; 'Foo', value =&gt; 1 } }
</pre>
<p>If there is more than one value selected, an arrayref is created instead:</p>

<pre>  { 'select' =&gt; [ { label =&gt; 'Foo', value =&gt; 1 },
                  { label =&gt; 'Bar', value =&gt; 2 } ] }
</pre>
<p>If &quot;options&quot; is false, the output will look like this:</p>

<pre>  { 'select' =&gt; 1 }
</pre>
<p>respectively</p>

<pre>  { 'select' =&gt; [1, 2] }
</pre>
<p>&quot;options&quot; is false by default.</p>
<p>To get a flattened hash, you can set &quot;/flatten&quot; to a true value (defaults to 0). This will generate a hash which uses the nested name of each field as key and the value of this field as hash value. If there is a field which has more than one value, a counter is added. The above example would result in a hash like this using &quot;/flatten&quot;:</p>

<pre>  { 'select_0' =&gt; 1,
    'select_1' =&gt; 2 }
</pre> <h3>update</h3>
<p>Alias for &quot;create&quot;.</p> <h3>default_values</h3>
<p>Populate a form using a hashref. This hashref has the same format as the output of &quot;create&quot;. If &quot;inflators&quot; is true, all inflators will be processed (defaults to 1).</p> <h2>CONFIGURATION</h2>
<p>These methods do not return the model object so chaining is not possible!</p> <h3>options</h3>
<p>Adds the label of a value to the hashref if the element has &quot;options&quot; in HTML::FormFu::Role::Element::Group. See &quot;create&quot; for an example. Defaults to 0.</p> <h3>flatten</h3>
<p>Flattens the hash using Hash::Flatten. See &quot;create&quot; for an example. Defaults to 0.</p> <h3>deflators</h3>
<p>If true, processes deflators in &quot;/create&quot;. Defaults to 1.</p> <h3>inflators</h3>
<p>If true, processes inflators in &quot;/default_values&quot;. Defaults to 1.</p> <h2>SEE ALSO</h2>
<p>HTML::FormFu, Hash::Flatten</p> <h2>AUTHOR</h2>
<p>Moritz Onken, &quot;onken@houseofdesign.de&quot;</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
