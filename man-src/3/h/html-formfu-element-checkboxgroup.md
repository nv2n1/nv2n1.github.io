---
title: "HTML::FormFu::Element::Checkboxgroup(3)"
name: "html-formfu-element-checkboxgroup"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-checkboxgroup/"
description: "HTML::FormFu::Element::Checkboxgroup – Group of checkbox form fields"
---

<p>HTML::FormFu::Element::Checkboxgroup – Group of checkbox form fields</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<p>YAML config:</p><pre><code>    ---
    elements:
      - type: Checkboxgroup
        name: subjects
        options:
          - [ 'Math' ]
          - [ 'Science' ]
          - [ 'English' ]</code></pre><h2>DESCRIPTION</h2>
<p>Convenient to use group of checkbox fields.</p>
<p>Use the same syntax as you would to create a Select element optgroup to create Checkboxgroup sub-groups, see &quot;options&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h2>METHODS</h2> <h3>options</h3>
<p>See &quot;options&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>values</h3>
<p>See &quot;values&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>value_range</h3>
<p>See &quot;value_range&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>auto_id</h3>
<p>In addition to the substitutions documented by &quot;auto_id&quot; in HTML::FormFu, %c will be replaced by an incremented integer, to ensure there are no duplicated ID's, and %v will be replaced by the item's value to allow multiple elements with the same name to coexist, and their labels to correctly select the appropriate item.</p>

<pre>    ---
    elements:
      type: Checkboxgroup
      name: foo
      auto_id: &quot;%n_%c&quot;
</pre> <h3>reverse_group</h3>
<p>If true, then the label for each checkbox in the checkbox group should be rendered to the right of the field control. Otherwise, the label is rendered to the left of the field control.</p>
<p>The default value is &quot;true&quot;, causing each label to be rendered to the right of its field control (or to be explicit: the markup for the label comes after the field control in the source).</p>
<p>Default Value: &quot;true&quot;</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Group, HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
