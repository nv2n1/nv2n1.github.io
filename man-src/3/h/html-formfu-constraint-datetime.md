---
title: "HTML::FormFu::Constraint::DateTime(3)"
name: "html-formfu-constraint-datetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-datetime/"
description: "HTML::FormFu::Constraint::DateTime – DateTime constraint"
---

<p>HTML::FormFu::Constraint::DateTime – DateTime constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Text
        name: start_date
        constraints:
          - type: DateTime
            parser:
              strptime: '%d-%m-%Y'
      - type: Text
        name: end_time
        constraints:
          - type: DateTime
            parser:
              regex: !!perl/regexp '^(\d{2}) - (\d{2}) - (\d{4})$'
              params: [day, month, year]</code></pre><p>An example of using the same parser declaration for both a DateTime constraint and a DateTime inflator, using YAML references:</p><pre><code>    ---
    elements:
      - type: Text
        name: date
        constraints:
          - type: DateTime
            parser: &amp;PARSER
              strptime: '%d-%m-%Y'
        inflators:
          - type: DateTime
            parser: *PARSER</code></pre><h2>DESCRIPTION</h2>
<p>Ensure input can later be inflated to a DateTime object.</p> <h2>METHODS</h2> <h3>parser</h3>
<p>Arguments: \%args</p>
<p>Required. Define the expected input string, so DateTime::Format::Builder knows how to turn it into a DateTime object.</p>
<p>Accepts arguments to be passed to &quot;parser&quot; in DateTime::Format::Builder.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
