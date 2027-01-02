---
title: "srs(1)"
name: "srs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srs/"
description: "srs – command line interface to Mail::SRS"
---

<p>srs – command line interface to Mail::SRS</p> <h2>SYNOPSIS</h2>
<pre><code>srs --alias=alias@forwarder.com --secretfile=/etc/srs_secret \ sender@source.com</code></pre><h2>DESCRIPTION</h2>
<p>The srs commandline interface will create an instance of Mail::SRS with parameters derived from the commandline arguments and perform forward or reverse transformations for all addresses given.</p>
<p>It is usually invoked from a sendmail envelope address transformation rule, a qmail alias, or similar. See http://www.anarres.org/projects/srs/ for examples.</p>
<p>Arguments take the form --name or --name=value.</p> <h2>ARGUMENTS</h2> <h3>--separator</h3>
<p>String, specified at most once. Defaults to $SRSSEP (&quot;=&quot;).</p>
<p>Specify the initial separator for the SRS address. See Mail::SRS for details.</p> <h3>--address</h3>
<p>String, may be specified multiple times, must be specified at least once.</p>
<p>Specify a sender address to transform.</p> <h3>--secret</h3>
<p>String, may be specified multiple times, at least one of --secret or --secretfile must be specified.</p>
<p>Specify an SRS secret. The first specified secret is used for encoding. All secrets are used for decoding.</p> <h3>--secretfile</h3>
<p>String, specified at most once, at least one of --secret or --secretfile must be specified.</p>
<p>A file to read for secrets. Secrets are specified once per line. The first specified secret is used for encoding. Secrets are written one per line. Blank lines and lines starting with a # are ignored. If --secret is not given, then the secret file must be nonempty.</p>
<p>--secret will specify a primary secret and override --secretfile if both are specified. However, secrets read from --secretfile will still be used for decoding if both are specified.</p> <h3>--forward</h3>
<p>No argument.</p>
<p>Specifies a forwards transformation. This is the default. --reverse must not also be given.</p> <h3>--reverse</h3>
<p>No argument.</p>
<p>Specifies a reverse transformation. --forward must not also be given.</p> <h3>--alias</h3>
<p>String, must be specified exactly once if doing forwards transformation.</p>
<p>Provides the alias address to which the mail was sent. The domain-part of this address is used in the generated SRS address. The local-part and @ are optional and may be omitted.</p> <h3>--hashlength</h3>
<p>Integer, may be specified at most once, defaults to 4.</p>
<p>Specify the number of base64 characters to use for the cryptographic authentication code.</p> <h3>--help</h3>
<p>Print some basic help.</p> <h2>SEE ALSO</h2>
<p>Mail::SRS, http://www.anarres.org/projects/srs/</p> <h2>AUTHOR</h2>
<pre>    Shevek
    CPAN ID: SHEVEK
    cpan@anarres.org
    http://www.anarres.org/projects/
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Shevek. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
