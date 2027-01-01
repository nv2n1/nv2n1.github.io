---
title: "HTML::FormFu::Constraint::Regex(3)"
name: "html-formfu-constraint-regex"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-regex/"
description: "HTML::FormFu::Constraint::Regex – Regex Constraint"
---

<p>HTML::FormFu::Constraint::Regex – Regex Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Regular expression-based constraint.</p> <h2>METHODS</h2> <h3>regex</h3>
<p>Arguments: $regex. In a config file, enclose the regex in a string, like this: &quot;regex: '^[-_+=!\w\d]*\z'&quot;.</p>
<p>Arguments: $string</p> <h3>common</h3>
<p>Arguments: \@parts</p>
<p>Used to build a Regexp::Common regex.</p>
<p>The following definition is equivalent to &quot;$RE{URI}{HTTP}{-scheme =&gt; 'https?'}&quot;</p>

<pre>    type: Regex
    common:
      - URI
      - HTTP
      - { '-scheme': 'https?' }
</pre>
<p>=-head2 anchored</p>
<p>Arguments: bool</p>
<p>If true, uses &quot;^&quot; and &quot;\z&quot; to anchor the &quot;regex&quot; or &quot;common&quot; to the start and end of the submitted value.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p>
<p>Based on the original source code of HTML::Widget::Constraint::Regex, by Sebastian Riedel, &quot;sri@oook.de&quot;.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
