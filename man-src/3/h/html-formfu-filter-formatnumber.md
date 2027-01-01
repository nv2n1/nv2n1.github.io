---
title: "HTML::FormFu::Filter::FormatNumber(3)"
name: "html-formfu-filter-formatnumber"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-formatnumber/"
description: "HTML::FormFu::Filter::FormatNumber – Convert a formatted number from a known locale"
---

<p>HTML::FormFu::Filter::FormatNumber – Convert a formatted number from a known locale</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<p>This filter simply does the opposite of HTML::FormFu::Deflator::FormatNumber. It removes all thousands separators and decimal points and returns the raw number which can be handled by perl. See "unformat_number" in Number::Format for more details.</p><pre><code>    locale: de_DE
    elements:
      - type: Text
        name: number
        filters:
          - type: FormatNumber
    # An input value like "13.233.444,22" will be transformed to "13233444.22"
    # Same for "13233444,22"</code></pre><h2>METHODS</h2> <h3>locale</h3>
<p>If no locale is found, the server's locale will be used.</p>
<p>This method is a special 'inherited accessor', which means it can be set on the form, a enclosing block element, the field, or this filter. When the value is read, if no value is defined it automatically traverses the element's hierarchy of parents, through any block elements and up to the form, searching for a defined value.</p> <h2>AUTHOR</h2>
<p>Moritz Onken, &quot;onken at houseofdesign.de&quot;</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Filter</p>
<p>HTML::FormFu::Deflator::FormatNumber</p>
<p>HTML::FormFu</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Moritz Onken, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
