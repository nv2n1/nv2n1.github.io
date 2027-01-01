---
title: "HTML::FormFu::Deflator::Strftime(3)"
name: "html-formfu-deflator-strftime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-deflator-strftime/"
description: "HTML::FormFu::Deflator::Strftime – Strftime deflator"
---

<p>HTML::FormFu::Deflator::Strftime – Strftime deflator</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    $form-&gt;deflator( Strftime =&gt; 'start_time' )
        -&gt;strftime( '%d/%m/%Y' );
    ---
    elements:
        - type: Text
          inflators:
              - type: DateTime
                parser:
                    strptime: "%Y/%m/%d"
          deflator:
              - type: Strftime
                strftime: "%Y/%m/%d"</code></pre><h2>DESCRIPTION</h2>
<p>Strftime deflator for DateTime objects.</p>
<p>When you redisplay a form to the user following an invalid submission, any fields with DateTime inflators will stringify to something like '1970-01-01T00:00:00'. In most cases it makes more sense to use the same format you've asked the user for. This deflator allows you to specify a more suitable and user-friendly format.</p>
<p>This deflator calls DateTime's &quot;strftime&quot; method. Possible values for the format string are documented at &lt;http://search.cpan.org/dist/DateTime/lib/DateTime.pm#strftime_Patterns&gt;.</p>
<p>If you set the form's locale (see &quot;locale&quot; in HTML::FormFu) this is set on the DateTime object. Now you can use %x to get the default date or %X for the default time for the object's locale.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
