---
title: "srsd(1)"
name: "srsd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srsd/"
description: "srsd – daemon interface to Mail::SRS"
---

<p>srsd – daemon interface to Mail::SRS</p> <h2>SYNOPSIS</h2>
<pre><code>srsd --secretfile=/etc/srs_secret</code></pre><h2>DESCRIPTION</h2>
<p>The srsd daemon listens on a socket for SRS address transformation requests. It transforms the addresses and returns the new addresses on the socket.</p>
<p>It may be used from exim using ${readsocket ...}, from sendmail via a TCP socket in a rule, and probably from other MTAs as well. See http://www.anarres.org/projects/srs/ for examples.</p>
<p>Arguments take the form --name or --name=value.</p> <h2>ARGUMENTS</h2> <h3>--separator</h3>
<p>String, specified at most once. Defaults to $SRSSEP (&quot;=&quot;).</p>
<p>Specify the initial separator for the SRS address. See Mail::SRS for details.</p> <h3>--secret</h3>
<p>String, may be specified multiple times, at least one of --secret or --secretfile must be specified.</p>
<p>Specify an SRS secret. The first specified secret is used for encoding. All secrets are used for decoding.</p> <h3>--secretfile</h3>
<p>String, specified at most once, at least one of --secret or --secretfile must be specified.</p>
<p>A file to read for secrets. Secrets are specified once per line. The first specified secret is used for encoding. Secrets are written one per line. Blank lines and lines starting with a # are ignored. If --secret is not given, then the secret file must be nonempty.</p>
<p>--secret will specify a primary secret and override --secretfile if both are specified. However, secrets read from --secretfile will still be used for decoding if both are specified.</p> <h3>--hashlength</h3>
<p>Integer, may be specified at most once, defaults to 4.</p>
<p>Specify the number of base64 characters to use for the cryptographic authentication code.</p> <h3>--help</h3>
<p>Print some basic help.</p> <h2>PROTOCOL</h2>
<p>A forward request:</p>

<pre>        FORWARD sender@source.com alias@forwarder.com
</pre>
<p>A reverse request:</p>

<pre>        REVERSE srs0+HHH=TT=domain=local-part@forwarder.com
</pre>
<p>A client called srsc has been included in this distribution for testing purposes.</p> <h2>TODO</h2>
<p>Add more daemon-related options. Path to socket. Document protocol.</p> <h2>SEE ALSO</h2>
<p>Mail::SRS, Mail::SRS::Daemon, srsc, http://www.anarres.org/projects/srs/</p> <h2>AUTHOR</h2>
<pre>    Shevek
    CPAN ID: SHEVEK
    cpan@anarres.org
    http://www.anarres.org/projects/
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Shevek. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
