---
title: "Net::SSH2::Dir(3)"
name: "net-ssh2-dir"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh2-dir/"
description: "Net::SSH2::Dir – SSH 2 SFTP directory object"
---

<p>Net::SSH2::Dir – SSH 2 SFTP directory object</p> <h2>DESCRIPTION</h2>
<p>An SFTP file object is created by the Net::SSH2::SFTP &quot;opendir&quot; method.</p> <h3>read</h3>
<p>Returns a hash (hashref in scalar context); keys are &quot;name&quot; and those returned by Net::SSH2::SFTP::stat; returns empty list or undef if no more files.</p> <h2>SEE ALSO</h2>
<p>Net::SSH2::SFTP.</p> <h2>AUTHOR</h2>
<p>David B. Robins, &lt;dbrobins@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2006 by David B. Robins; all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.0 or, at your option, any later version of Perl 5 you may have available.</p>
