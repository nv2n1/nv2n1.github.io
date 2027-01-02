---
title: "HTML::FormFu::Constraint::DBIC::Unique(3)"
name: "html-formfu-constraint-dbic-unique"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-dbic-unique/"
description: "HTML::FormFu::Constraint::DBIC::Unique – unique constraint for HTML::FormFu::Model::DBIC"
---

<p>HTML::FormFu::Constraint::DBIC::Unique – unique constraint for HTML::FormFu::Model::DBIC</p> <h2>VERSION</h2>
<p>version 2.03</p> <h2>SYNOPSIS</h2>
<pre><code>    $form-&gt;stash-&gt;{schema} = $dbic_schema; # DBIC schema
    $form-&gt;element('text')
         -&gt;name('email')
         -&gt;constraint('DBIC::Unique')
         -&gt;resultset('User')
         ;
    $form-&gt;stash-&gt;{context} = $c; # Catalyst context
    $form-&gt;element('text')
         -&gt;name('email')
         -&gt;constraint('DBIC::Unique')
         -&gt;model('DBIC::User')
         ;
    $form-&gt;element('text')
         -&gt;name('user')
         -&gt;constraint('DBIC::Unique')
         -&gt;model('DBIC')
         -&gt;resultset('User')
         ;
    or in a config file:
    ---
    elements:
      - type: text
        name: email
        constraints:
          - Required
          - type: DBIC::Unique
            model: DBIC::User
      - type: text
        name: user
        constraints:
          - Required
          - type: DBIC::Unique
            model: DBIC::User
            column: username</code></pre><h2>DESCRIPTION</h2>
<p>Checks if the input value exists in a DBIC ResultSet.</p> <h2>METHODS</h2> <h3>model</h3>
<p>Arguments: $string # a Catalyst model name like 'DBIC::User'</p> <h3>resultset</h3>
<p>Arguments: $string # a DBIC resultset name like 'User'</p> <h3>self_stash_key</h3>
<p>reference to a key in the form stash. if this key exists, the constraint will check if the id matches the one of this element, so that you can use your own name.</p> <h3>id_field</h3>
<p>Use this key to define reference field which consist of primary key of resultset. If the field exists (and $self_stash_key not defined), the constraint will check if the id matches the primary key of row object:</p>

<pre>    ---
    elements:
      - type:  Hidden
        name:  id
        constraints:
          - Required
      - type:  Text
        name:  value
        label: Value
        constraints:
          - Required
          - type:       DBIC::Unique
            resultset:  ControlledVocab
            id_field:   id
</pre> <h3>others</h3>
<p>Use this key to manage unique compound database keys which consist of more than one column. For example, if a database key consists of 'category' and 'value', use a config file such as this:</p>

<pre>    ---
    elements:
      - type:  Text
        name:  category
        label: Category
        constraints:
          - Required
      - type:  Text
        name:  value
        label: Value
        constraints:
          - Required
          - type:       DBIC::Unique
            resultset:  ControlledVocab
            others:     category
</pre> <h3>method_name</h3>
<p>Name of a method which will be called on the resultset. The method is passed two argument; the value of the field, and the primary key value (usually `id`) of the record in the form stash (as defined by self_stash_key). An example config might be:</p>

<pre>    ---
    elements:
      - type: text
        name: user
        constraints:
          - Required
          - type: DBIC::Unique
            model: DBIC::User
            method_name: is_username_available
</pre> <h3>SEE ALSO</h3>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu::FormFu</p> <h2>AUTHOR</h2>
<p>Jonas Alves &quot;jgda@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
