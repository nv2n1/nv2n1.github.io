---
title: "HTML::FormFu::Element::Select(3)"
name: "html-formfu-element-select"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-select/"
description: "HTML::FormFu::Element::Select – Select form field"
---

<p>HTML::FormFu::Element::Select – Select form field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<p>YAML config:</p><pre><code>    ---
    elements:
      - type: Select
        name: sex
        options:
          - [ 'm', 'Male' ]
          - [ 'f', 'Female' ]</code></pre><h2>DESCRIPTION</h2>
<p>Select form field.</p>
<p>Supports optgroups, see &quot;options&quot; in HTML::FormFu::Role::Element::Group for details.</p> <h2>METHODS</h2> <h3>options</h3>
<p>See &quot;options&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>values</h3>
<p>See &quot;values&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>value_range</h3>
<p>See &quot;value_range&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>empty_first</h3>
<p>See &quot;empty_first&quot; in HTML::FormFu::Role::Element::Group.</p> <h3>empty_first_label</h3>
<p>See &quot;empty_first_label&quot; in HTML::FormFu::Role::Element::Group.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Group, HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
