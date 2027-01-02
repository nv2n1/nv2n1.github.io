---
title: "Message::Passing::Filter::Regexp::Log(3)"
name: "message-passing-filter-regexp-log"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-regexp-log/"
description: "Message::Passing::Filter::Regexp::Log – Extension for Regexp::Log with Config::Tiny"
---

<p>Message::Passing::Filter::Regexp::Log – Extension for Regexp::Log with Config::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>  use Message::Passing::Filter::Regexp::Log;
  my $regex = Message::Passing::Filter::Regexp::Log-&gt;new(
      regexfile =&gt; "./regexfile",
      format =&gt; ":syslog",
      capture =&gt; [qw(pri host msg time)]
  );
  my @fields = $foo-&gt;capture;
  my $re = $foo-&gt;regexp;
  while (&lt;&gt;) {
      my %data;
      @data{@fields} = /$re/;    # no need for /o, it's a compiled regexp
  };</code></pre> <h2>SEE ALSO</h2>
<p>&quot;Regexp::Log::Common&quot;</p> <h2>AUTHOR</h2>
<p>chenryn, &lt;rao.chenlin@gmail.com&lt;gt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 by chenryn</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.14.2 or, at your option, any later version of Perl 5 you may have available.</p>
