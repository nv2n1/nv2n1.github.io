---
title: "AnyEvent::FTP::Client::Site::Proftpd(3)"
name: "anyevent-ftp-client-site-proftpd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-client-site-proftpd/"
description: "AnyEvent::FTP::Client::Site::Proftpd – Site specific commands for Proftpd"
---

<p>AnyEvent::FTP::Client::Site::Proftpd – Site specific commands for Proftpd</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Client;
 my $client = AnyEvent::FTP::Client-&gt;new;
 $client-&gt;connect('ftp://proftpdserver')-&gt;cb(sub {
   $client-&gt;site-&gt;proftpd-&gt;symlink('foo', 'bar');
 });</code></pre><h2>DESCRIPTION</h2>
<p>This class implements site specific commands for the Proftpd server. The implementation may be incomplete, and the documentation definitely is. Patches are welcome to fix this.</p> <h2>METHODS</h2> <h3>utime</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;utime( $arg1, $arg2 );
</pre>
<p>Execute &quot;SITE UTIME&quot; command.</p> <h3>mkdir</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;mkdir( $arg1 );
</pre>
<p>Execute &quot;SITE MKDIR&quot; command.</p> <h3>rmdir</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;rmdir( $arg1 );
</pre>
<p>Execute &quot;SITE RMDIR&quot; command.</p> <h3>symlink</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;symlink( $arg1, $arg2 );
</pre>
<p>Execute &quot;SITE SYMLINK&quot; command.</p> <h3>ratio</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;ratio;
</pre>
<p>Execute &quot;SITE RATIO&quot; command.</p> <h3>help</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;help( $arg1 );
</pre>
<p>Execute &quot;SITE HELP&quot; command.</p> <h3>chgrp</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;chgrp( $arg1, $arg2 );
</pre>
<p>Execute &quot;SITE CHGRP&quot; command.</p> <h3>chmodk</h3>
<pre> $client-&gt;site-&gt;proftpd-&gt;chmodk( $arg1, $arg2 );
</pre>
<p>Execute &quot;SITE CHMOD&quot; command.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
