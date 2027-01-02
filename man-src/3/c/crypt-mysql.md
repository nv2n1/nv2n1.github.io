---
title: "Crypt::MySQL(3)"
name: "crypt-mysql"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-mysql/"
description: "Crypt::MySQL – emulate MySQL PASSWORD() function."
---

<p>Crypt::MySQL – emulate MySQL PASSWORD() function.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::MySQL qw(password password41);
  my $encrypted = password("foobar"); # for MySQL 3.23, 4.0
  my $encrypted = password41("foobar"); # for MySQL 4.1 or later.</code></pre><h2>DESCRIPTION</h2>
<p>Crypt::MySQL emulates MySQL <b>PASSWORD()</b> SQL function, without libmysqlclient. You can compare encrypted passwords, without real MySQL environment.</p> <h2>AUTHOR</h2>
<p>IKEBE Tomohiro &lt;ikebe@shebang.jp&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DBD::mysql Digest::SHA</p>
