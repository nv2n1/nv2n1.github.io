---
title: "Email::Date(3)"
name: "email-date"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-date/"
description: "Email::Date – Find and Format Date Headers"
---

<p>Email::Date – Find and Format Date Headers</p> <h2>VERSION</h2>
<p>version 1.104</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Date;
  
  my $email = join '', &lt;&gt;;
  my $date  = find_date($email);
  print $date-&gt;ymd;
  
  my $header = format_date($date-&gt;epoch);
  
  Email::Simple-&gt;create(
      header =&gt; [
          Date =&gt; $header,
      ],
      body =&gt; '...',
  );</code></pre><h2>DESCRIPTION</h2>
<p><b>Achtung!</b> Probably you'll be find just using Email::Date::Format to produce dates or Date::Parse to parse dates. This module isn't much needed anymore, but does provide &quot;find_date&quot;, described below.</p>
<p>RFC 2822 defines the &quot;Date:&quot; header. It declares the header a required part of an email message. The syntax for date headers is clearly laid out. Stil, even a perfectly planned world has storms. The truth is, many programs get it wrong. Very wrong. Or, they don't include a &quot;Date:&quot; header at all. This often forces you to look elsewhere for the date, and hoping to find something.</p>
<p>For this reason, the tedious process of looking for a valid date has been encapsulated in this software. Further, the process of creating RFC compliant date strings is also found in this software.</p> <h2>FUNCTIONS</h2> <h3>find_date</h3>
<pre>  my $time_piece = find_date $email;
</pre>
<p>&quot;find_date&quot; accepts an email message in any format Email::Abstract can understand. It looks through the email message and finds a date, converting it to a Time::Piece object.</p>
<p>If it can't find a date, it returns false.</p>
<p>&quot;find_date&quot; is exported by default.</p> <h3>format_date</h3>
<pre>  my $date = format_date; # now
  my $date = format_date( time - 60*60 ); # one hour ago
</pre>
<p>&quot;format_date&quot; accepts an epoch value, such as the one returned by &quot;time&quot;. It returns a string representing the date and time of the input, as specified in RFC 2822. If no input value is provided, the current value of &quot;time&quot; is used.</p>
<p>&quot;format_date&quot; is exported by default.</p> <h3>format_gmdate</h3>
<pre>  my $date = format_gmdate;
</pre>
<p>&quot;format_gmdate&quot; is identical to &quot;format_date&quot;, but it will return a string indicating the time in Greenwich Mean Time, rather than local time.</p>
<p>&quot;format_gmdate&quot; is exported on demand, but not by default.</p> <h2>AUTHORS</h2>
<ul> <li>Casey West</li> <li>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
