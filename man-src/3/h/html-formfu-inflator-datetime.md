---
title: "HTML::FormFu::Inflator::DateTime(3)"
name: "html-formfu-inflator-datetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-inflator-datetime/"
description: "HTML::FormFu::Inflator::DateTime – DateTime inflator"
---

<p>HTML::FormFu::Inflator::DateTime – DateTime inflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Text
        name: start_date
        inflators:
          - type: DateTime
            parser:
              strptime: '%d-%m-%Y'
            strptime:
              pattern: '%d-%b-%Y'
              locale: de
      - type: Text
        name: end_time
        inflators:
          - type: DateTime
            time_zone: Europe/Rome
            parser:
              regex: '^ (\d{2}) - (\d{2}) - (\d{4}) $'
              params: [day, month, year]
            strptime: '%d-%m-%Y'</code></pre><p>An example of using the same parser declaration for both a DateTime constraint and a DateTime inflator, using YAML references:</p><pre><code>    ---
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
<p>Inflate dates into DateTime objects.</p>
<p>For a corresponding deflator, see HTML::FormFu::Deflator::Strftime.</p> <h2>METHODS</h2> <h3>parser</h3>
<p>Arguments: \%args</p>
<p>Required. Define the expected input string, so DateTime::Format::Builder knows how to inflate it into a DateTime object.</p>
<p>Accepts arguments to be passed to &quot;parser&quot; in DateTime::Format::Builder.</p> <h3>strptime</h3>
<p>Arguments: \%args</p>
<p>Arguments: $string</p>
<p>Optional. Define the format that should be used if the DateTime object is stringified.</p> <h3>time_zone</h3>
<p>Arguments: $string</p>
<p>Optional. You can pass along a time_zone in which the DateTime will be created. This is useful if the string to parse does not contain time zone information and you want the DateTime to be in a specific zone instead of the floating one (which is likely).</p>
<p>Accepts a hashref of arguments to be passed to &quot;new&quot; in DateTime::Format::Strptime. Alternatively, accepts a single string argument, suitable for passing to &quot;DateTime::Format::Strptime-&gt;new( pattern =&gt; $string )&quot;.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
