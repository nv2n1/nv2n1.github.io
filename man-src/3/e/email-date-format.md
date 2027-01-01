---
title: "Email::Date::Format(3)"
name: "email-date-format"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-date-format/"
description: "Email::Date::Format – produce RFC 2822 date strings"
---

<p>Email::Date::Format – produce RFC 2822 date strings</p> <h2>VERSION</h2>
<p>version 1.008</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Date::Format qw(email_date);
  my $header = email_date($date-&gt;epoch);
  Email::Simple-&gt;create(
    header =&gt; [
      Date =&gt; $header,
    ],
    body =&gt; '...',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple means for generating an RFC 2822 compliant datetime string. (In case you care, they're not RFC 822 dates, because they use a four digit year, which is not allowed in RFC 822.)</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>email_date</h3>
<pre>  my $date = email_date; # now
  my $date = email_date( time - 60*60 ); # one hour ago
</pre>
<p>&quot;email_date&quot; accepts an epoch value, such as the one returned by &quot;time&quot;. It returns a string representing the date and time of the input, as specified in RFC 2822. If no input value is provided, the current value of &quot;time&quot; is used.</p>
<p>&quot;email_date&quot; is exported only if requested.</p> <h3>email_gmdate</h3>
<pre>  my $date = email_gmdate;
</pre>
<p>&quot;email_gmdate&quot; is identical to &quot;email_date&quot;, but it will return a string indicating the time in Greenwich Mean Time, rather than local time.</p>
<p>&quot;email_gmdate&quot; is exported only if requested.</p> <h2>AUTHORS</h2>
<ul> <li>Casey West</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>bitcardbmw@lsmod.de &lt;bitcardbmw@lsmod.de&gt;</li> <li>Eric Sproul &lt;esproul@omniti.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
