---
title: "HTML::FormFu::Filter(3)"
name: "html-formfu-filter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter/"
description: "HTML::FormFu::Filter – Filter Base Class"
---

<p>HTML::FormFu::Filter – Filter Base Class</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Text
        name: foo
        filters:
          - type: Encode
            candidates:
              - utf8
              - Hebrew
      - type: Text
        name: bar
        filters:
          - LowerCase
          - Encode
    filters:
      - TrimEdges</code></pre><h2>DESCRIPTION</h2>
<p>filters() and &quot;filter&quot; can be called on any form, block element (includes fieldsets) or field element.</p>
<p>If called on a field element, no &quot;name&quot; argument should be passed.</p>
<p>If called on a form or block element, if no &quot;name&quot; argument is provided, a new filter is created for and added to every field on that form or block.</p>
<p>See &quot;FORM LOGIC AND VALIDATION&quot; in HTML::FormFu for further details.</p> <h2>METHODS</h2> <h3>type</h3>
<p>Returns the &quot;type&quot; argument originally used to create the filter.</p> <h3>localise_args</h3>
<p>Provide arguments that should be passed to localize to replace &quot;[_1]&quot;, &quot;[_2]&quot;, etc. in the localized string.</p> <h3>parent</h3>
<p>Returns the HTML::FormFu::Role::Element::Field object that the filter is associated with.</p> <h3>get_parent</h3>
<p>Arguments: \%options</p>
<p>Traverses the parent hierarchy, returning the first parent that matches the supplied options.</p> <h3>form</h3>
<p>Returns the HTML::FormFu object that the filter's field is attached to.</p> <h3>name</h3>
<p>Shorthand for &quot;$filter-&gt;parent-&gt;name&quot;</p> <h2>CORE FILTERS</h2>
<dl> 
<dt>HTML::FormFu::Filter::Callback</dt> 
 
<dt>HTML::FormFu::Filter::CompoundJoin</dt> 
 
<dt>HTML::FormFu::Filter::CompoundSprintf</dt> 
 
<dt>HTML::FormFu::Filter::CopyValue</dt> 
 
<dt>HTML::FormFu::Filter::Default</dt> 
 
<dt>HTML::FormFu::Filter::Encode</dt> 
 
<dt>HTML::FormFu::Filter::ForceListValue</dt> 
 
<dt>HTML::FormFu::Filter::FormatNumber</dt> 
 
<dt>HTML::FormFu::Filter::HTMLEscape</dt> 
 
<dt>HTML::FormFu::Filter::HTMLScrubber</dt> 
 
<dt>HTML::FormFu::Filter::LowerCase</dt> 
 
<dt>HTML::FormFu::Filter::NonNumeric</dt> 
 
<dt>HTML::FormFu::Filter::Regex</dt> 
 
<dt>HTML::FormFu::Filter::Split</dt> 
 
<dt>HTML::FormFu::Filter::TrimEdges</dt> 
 
<dt>HTML::FormFu::Filter::UpperCase</dt> 
 
<dt>HTML::FormFu::Filter::Whitespace</dt> 

</dl> <h2>FILTER BASE CLASSES</h2>
<p>The following are base classes for other filters, and generally needn't be used directly.</p>
<dl> 
<dt>HTML::FormFu::Filter::_Compound</dt> 

</dl> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p>
<p>Based on the original source code of HTML::Widget::Filter, by Sebastian Riedel.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
