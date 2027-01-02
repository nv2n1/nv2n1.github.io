---
title: "Email::MessageID(3)"
name: "email-messageid"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-messageid/"
description: "Email::MessageID – Generate world unique message-ids."
---

<p>Email::MessageID – Generate world unique message-ids.</p> <h2>VERSION</h2>
<p>version 1.408</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::MessageID;
  my $mid = Email::MessageID-&gt;new-&gt;in_brackets;
  print "Message-ID: $mid\x0D\x0A";</code></pre><h2>DESCRIPTION</h2>
<p>Message-ids are optional, but highly recommended, headers that identify a message uniquely. This software generates a unique message-id.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $mid = Email::MessageID-&gt;new;
  my $new_mid = Email::MessageID-&gt;new( host =&gt; $myhost );
</pre>
<p>This class method constructs an Email::MessageID object containing a unique message-id. You may specify custom &quot;host&quot; and &quot;user&quot; parameters.</p>
<p>By default, the &quot;host&quot; is generated from &quot;Sys::Hostname::hostname&quot;.</p>
<p>By default, the &quot;user&quot; is generated using &quot;Time::HiRes&quot;'s &quot;gettimeofday&quot; and the process ID.</p>
<p>Using these values we have the ability to ensure world uniqueness down to a specific process running on a specific host, and the exact time down to six digits of microsecond precision.</p> <h3>create_host</h3>
<pre>  my $domain_part = Email::MessageID-&gt;create_host;
</pre>
<p>This method returns the domain part of the message-id.</p> <h3>create_user</h3>
<pre>  my $local_part = Email::MessageID-&gt;create_user;
</pre>
<p>This method returns a unique local part for the message-id. It includes some random data and some predictable data.</p> <h3>in_brackets</h3>
<p>When using Email::MessageID directly to populate the &quot;Message-ID&quot; field, be sure to use &quot;in_brackets&quot; to get the string inside angle brackets:</p>

<pre>  header =&gt; [
    ...
    'Message-Id' =&gt; Email::MessageID-&gt;new-&gt;in_brackets,
  ],
</pre>
<p>Don't make this common mistake:</p>

<pre>  header =&gt; [
    ...
    'Message-Id' =&gt; Email::MessageID-&gt;new-&gt;as_string, # WRONG!
  ],
</pre> <h2>AUTHORS</h2>
<ul> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Aaron Crane &lt;arc@cpan.org&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
