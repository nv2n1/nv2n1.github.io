---
title: "dkimproxy-sign(1)"
name: "dkimproxy-sign"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dkimproxy-sign/"
description: "dkimsign.pl – computes a DKIM signature for an email message"
---

<p>dkimsign.pl – computes a DKIM signature for an email message</p> <h2>SYNOPSIS</h2>
<pre><code>  dkimsign.pl [options] &lt; original_email.txt
    options:
      --type=TYPE
      --method=METHOD
      --selector=SELECTOR
      --expiration=INTEGER
      --debug-canonicalization=FILE
  dkimsign.pl --help
    to see a full description of the various options</code></pre><h2>AUTHOR</h2>
<p>Jason Long, &lt;jlong@messiah.edu&gt;</p>
<p>Marc Bradshaw, &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006-2007 by Messiah College</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p> <h2>SEE ALSO</h2>
<p><b>dkimproxy.in</b>(8), <b>dkimproxy.out</b>(8), <b>dkimproxy-verify</b>(1p), <b>dkim_responder</b>(1)</p>
