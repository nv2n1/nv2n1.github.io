---
title: "Apache::Singleton::Request(3)"
name: "apache-singleton-request"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-singleton-request/"
description: "Apache::Singleton::Request – One instance per One Request"
---

<p>Apache::Singleton::Request – One instance per One Request</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  # in httpd.conf
  PerlOptions +GlobalRequest
  # in your module (e.g.: Printer.pm)
  package Printer;
  use base qw(Apache::Singleton::Request);</code></pre><h2>DESCRIPTION</h2>
<p>See Apache::Singleton.</p> <h2>SEE ALSO</h2>
<p>Apache::Singleton</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/mschout/apache-singleton&gt; and may be cloned from &lt;git://github.com/mschout/apache-singleton.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-apache-singleton@rt.cpan.org or through the web interface at: <br/> http://rt.cpan.org/Public/Dist/Display.html?Name=Apache-Singleton</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
