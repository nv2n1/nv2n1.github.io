---
title: "Mail::SRS::Daemon(3)"
name: "mail-srs-daemon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-srs-daemon/"
description: "Mail::SRS::Daemon – modular daemon for Mail::SRS"
---

<p>Mail::SRS::Daemon – modular daemon for Mail::SRS</p> <h2>SYNOPSIS</h2>
<pre><code>my $daemon = new Mail::SRS::Daemon( SecretFile =&gt; $secretfile, Separator =&gt; $separator, ); $daemon-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The SRS daemon listens on a socket for SRS address transformation requests. It transforms the addresses and returns the new addresses on the socket.</p>
<p>It may be invoked from exim using ${readsocket ...}, and probably from other MTAs as well. See http://www.anarres.org/projects/srs/ for examples.</p> <h2>METHODS</h2> <h3>$daemon = new Mail::SRS::Daemon(...)</h3>
<p>Construct a new Mail::SRS object and return it. All parameters which are valid for Mail::SRS are also valid for Mail::SRS::Daemon and will be passed to the constructor of Mail::SRS verbatim. The exception to this rule is the Secret parameter, which will be promoted to a list and will have all secrets from SecretFile included. New parameters are documented here. See Mail::SRS for the rest.</p>
<dl> 
<dt>SecretFile =&gt; $string</dt> 
<dd>A file to read for secrets. Secrets are specified once per line. The first specified secret is used for encoding. Secrets are written one per line. Blank lines and lines starting with a # are ignored. If Secret is not given, then the secret file must be nonempty. <p>Secret will specify a primary secret and override SecretFile if both are specified. However, secrets read from SecretFile still be used for decoding if both are specified.</p> </dd> 
<dt>Socket =&gt; $socket</dt> 
<dd>An instance of IO::Socket, presumed to be a listening socket. This may be provided in order to use a preexisting socket, rather than have Mail::SRS::Daemon construct a new socket.</dd>
</dl> <h3>$daemon-&gt;<b>run()</b></h3>
<p>Run the daemon. This method will never return. Errors and exceptions are caught, and error messages are returned down the socket.</p> <h2>EXPORTS</h2>
<p>Given :all, this module exports the following variables.</p>
<dl> 
<dt>$SRSSOCKET</dt> 
<dd>The filename of the default socket created by Mail::SRS::Daemon.</dd>
</dl> <h2>PROTOCOL</h2>
<p>The daemon waits for a single line of text from the client, and will respond with a single line. The lines are all of the form &quot;COMMAND args...&quot;. Currently, two commands are supported: forward and reverse.</p>
<p>A forward request looks like:</p>

<pre>        FORWARD sender@source.com alias@forwarder.com
</pre>
<p>A reverse request looks like:</p>

<pre>        REVERSE srs0+HHH=TT=domain=local-part@forwarder.com
</pre>
<p>In either case, the daemon will respond with either a translated address, or a line starting &quot;ERROR &quot;, followed by a message.</p> <h2>TODO</h2>
<p>Add more daemon-related options, such as path to socket, or inet socket address.</p> <h2>SEE ALSO</h2>
<p>Mail::SRS, srsd, http://www.anarres.org/projects/srs/</p> <h2>AUTHOR</h2>
<pre>    Shevek
    CPAN ID: SHEVEK
    cpan@anarres.org
    http://www.anarres.org/projects/
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Shevek. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
