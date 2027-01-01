---
title: "HTML::FormFu::Element::Repeatable(3)"
name: "html-formfu-element-repeatable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-repeatable/"
description: "HTML::FormFu::Element::Repeatable – repeatable block element"
---

<p>HTML::FormFu::Element::Repeatable – repeatable block element</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Repeatable
        name: my_rep
        elements:
          - name: foo
          - name: bar</code></pre><p>Calling "$element-&gt;repeat(2)" would result in the following markup:</p><pre><code>    &lt;div&gt;
        &lt;input name="my_rep.foo_1" type="text" /&gt;
        &lt;input name="my_rep.bar_1" type="text" /&gt;
    &lt;/div&gt;
    &lt;div&gt;
        &lt;input name="my_rep.foo_2" type="text" /&gt;
        &lt;input name="my_rep.bar_2" type="text" /&gt;
    &lt;/div&gt;</code></pre><p>Example of constraints:</p><pre><code>    ----
    elements:
      - type: Repeatable
        name: my_rep
        elements:
          - name: id
          - name: foo
            constraints:
              - type: Required
                when:
                  field: 'my_rep.id' # use full nested-name
          - name: bar
            constraints:
              - type: Equal
                others: 'my_rep.foo' # use full nested-name</code></pre><h2>DESCRIPTION</h2>
<p>Provides a way to extend a form at run-time, by copying and repeating its child elements.</p>
<p>The elements intended for copying must be added before &quot;repeat&quot; is called.</p>
<p>Although the Repeatable element inherits from Block, it doesn't generate a block tag around all the repeated elements - instead it places each repeat of the elements in a new Block element, which inherits the Repeatable's display settings, such as &quot;attributes&quot; and &quot;tag&quot;.</p>
<p>For all constraints attached to fields within a Repeatable block which use either others or when containing names of fields within the same Repeatable block, when repeat is called, those names will automatically be updated to the new nested-name for each field (taking into account increment_field_names).</p> <h2>METHODS</h2> <h3>repeat</h3>
<p>Arguments: [$count]</p>
<p>Return Value: $arrayref_of_new_child_blocks</p>
<p>This method creates $count number of copies of the child elements. If no argument $count is provided, it defaults to 1.</p>
<p>Note that &quot;$form-&gt;process&quot; will call &quot;repeat&quot; automatically to ensure the initial child elements are correctly set up - unless you call &quot;repeat&quot; manually first, in which case the child elements you created will be left untouched (otherwise process would overwrite your changes).</p>
<p>Any subsequent call to &quot;repeat&quot; will delete the previously copied elements before creating new copies - this means you cannot make repeated calls to &quot;repeat&quot; within a loop to create more copies.</p>
<p>Each copy of the elements returned are contained in a new Block element. For example, calling &quot;$element-&gt;repeat(2)&quot; on a Repeatable element containing 2 Text fields would return 2 Block elements, each containing a copy of the 2 Text fields.</p> <h3>counter_name</h3>
<p>Arguments: $name</p>
<p>If true, the &quot;query&quot; in HTML::FormFu will be searched during &quot;process&quot; in HTML::FormFu for a parameter with the given name. The value for that parameter will be passed to &quot;repeat&quot;, to automatically create the new copies.</p>
<p>If &quot;increment_field_names&quot; is true (the default), this is essential: if the elements corresponding to the new fieldnames (foo_1, bar_2, etc.) are not present on the form during &quot;process&quot; in HTML::FormFu, no Processors (Constraints, etc.) will be run on the fields, and their values will not be returned by &quot;params&quot; in HTML::FormFu or &quot;param&quot; in HTML::FormFu.</p> <h3>increment_field_names</h3>
<p>Arguments: $bool</p>
<p>Default Value: 1</p>
<p>If true, then all fields will have &quot;_n&quot; appended to their name, where &quot;n&quot; is the &quot;repeatable_count&quot; value.</p> <h3>repeatable_count</h3>
<p>This is set on each new Block element returned by &quot;repeat&quot;, starting at number 1.</p>
<p>Because this is an 'inherited accessor' available on all elements, it can be used to determine whether any element is a child of a Repeatable element.</p>
<p>Only available after repeat has been called.</p> <h3>repeatable_count_no_inherit</h3>
<p>A non-inheriting variant of &quot;repeatable_count&quot;.</p> <h3>nested_name</h3>
<p>If the &quot;nested_name&quot; attribute is set, the naming scheme of the Repeatable element's children is switched to add the counter to the repeatable blocks themselves.</p>

<pre>    ---
    elements:
      - type: Repeatable
        nested_name: my_rep
        elements:
          - name: foo
          - name: bar
</pre>
<p>Calling &quot;$element-&gt;repeat(2)&quot; would result in the following markup:</p>

<pre>    &lt;div&gt;
        &lt;input name=&quot;my_rep_1.foo&quot; type=&quot;text&quot; /&gt;
        &lt;input name=&quot;my_rep_1.bar&quot; type=&quot;text&quot; /&gt;
    &lt;/div&gt;
    &lt;div&gt;
        &lt;input name=&quot;my_rep_2.foo&quot; type=&quot;text&quot; /&gt;
        &lt;input name=&quot;my_rep_2.bar&quot; type=&quot;text&quot; /&gt;
    &lt;/div&gt;
</pre>
<p>Because this is an 'inherited accessor' available on all elements, it can be used to determine whether any element is a child of a Repeatable element.</p> <h3>attributes</h3> <h3>attrs</h3>
<p>Any attributes set will be passed to every repeated Block of elements.</p>

<pre>    ---
    elements:
      - type: Repeatable
        name: my_rep
        attributes:
          class: rep
        elements:
          - name: foo
</pre>
<p>Calling &quot;$element-&gt;repeat(2)&quot; would result in the following markup:</p>

<pre>    &lt;div class=&quot;rep&quot;&gt;
        &lt;input name=&quot;my_rep.foo_1&quot; type=&quot;text&quot; /&gt;
    &lt;/div&gt;
    &lt;div class=&quot;rep&quot;&gt;
        &lt;input name=&quot;my_rep.foo_2&quot; type=&quot;text&quot; /&gt;
    &lt;/div&gt;
</pre>
<p>See &quot;attributes&quot; in HTML::FormFu for details.</p> <h3>tag</h3>
<p>The &quot;tag&quot; value will be passed to every repeated Block of elements.</p>

<pre>    ---
    elements:
      - type: Repeatable
        name: my_rep
        tag: span
        elements:
          - name: foo
</pre>
<p>Calling &quot;$element-&gt;repeat(2)&quot; would result in the following markup:</p>

<pre>    &lt;span&gt;
        &lt;input name=&quot;my_rep.foo_1&quot; type=&quot;text&quot; /&gt;
    &lt;/span&gt;
    &lt;span&gt;
        &lt;input name=&quot;my_rep.foo_2&quot; type=&quot;text&quot; /&gt;
    &lt;/span&gt;
</pre>
<p>See &quot;tag&quot; in HTML::FormFu::Element::Block for details.</p> <h3>auto_id</h3>
<p>As well as the usual substitutions, any instances of %r will be replaced with the value of &quot;repeatable_count&quot;.</p>
<p>See &quot;auto_id&quot; in HTML::FormFu::Element::Block for further details.</p>

<pre>    ---
    elements:
      - type: Repeatable
        name: my_rep
        auto_id: &quot;%n_%r&quot;
        elements:
          - name: foo
</pre>
<p>Calling &quot;$element-&gt;repeat(2)&quot; would result in the following markup:</p>

<pre>    &lt;div&gt;
        &lt;input name=&quot;my_rep.foo_1&quot; id=&quot;foo_1&quot; type=&quot;text&quot; /&gt;
    &lt;/div&gt;
    &lt;div&gt;
        &lt;input name=&quot;my_rep.foo_2&quot; id=&quot;foo_2&quot; type=&quot;text&quot; /&gt;
    &lt;/div&gt;
</pre> <h3>content</h3>
<p>Not supported for Repeatable elements - will throw a fatal error if called as a setter.</p> <h2>CAVEATS</h2> <h3>Unsupported Constraints</h3>
<p>Note that constraints with an others method do not work correctly within a Repeatable block. Currently, these are: AllOrNone, DependOn, Equal, MinMaxFields, reCAPTCHA. Also, the CallbackOnce constraint won't work within a Repeatable block, as it wouldn't make much sense.</p> <h3>Work-arounds</h3>
<p>See HTML::FormFu::Filter::ForceListValue to address a problem with increment_field_names disabled, and increading the repeat on the server-side.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element::Block, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
