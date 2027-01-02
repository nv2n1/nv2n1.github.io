---
title: "Authen::SCRAM(3)"
name: "authen-scram"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-scram/"
description: "Authen::SCRAM – Salted Challenge Response Authentication Mechanism (RFC 5802)"
---

<p>Authen::SCRAM – Salted Challenge Response Authentication Mechanism (RFC 5802)</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::SCRAM::Client;
    use Authen::SCRAM::Server;
    use Try::Tiny;
    ### CLIENT SIDE ###
    $client = Authen::SCRAM::Client-&gt;new(
        username =&gt; 'johndoe',
        password =&gt; 'trustno1',
    );
    try {
        $client_first = $client-&gt;first_msg();
        # send to server and get server-first-message
        $client_final = $client-&gt;final_msg( $server_first );
        # send to server and get server-final-message
        $client-&gt;validate( $server_final );
    }
    catch {
        die "Authentication failed!"
    };
    ### SERVER SIDE ###
    $server = Authen::SCRAM::Server-&gt;new(
        credential_cb =&gt; \&amp;get_credentials,
    );
    $username = try {
        # get client-first-message
        $server_first = $server-&gt;first_msg( $client_first );
        # send to client and get client-final-message
        $server_final = $server-&gt;final_msg( $client_final );
        # send to client
        return $server-&gt;authorization_id; # returns valid username
    }
    catch {
        die "Authentication failed!"
    };</code></pre><h2>DESCRIPTION</h2>
<p>The modules in this distribution implement the Salted Challenge Response Authentication Mechanism (SCRAM) from RFC 5802.</p>
<p>See Authen::SCRAM::Client and Authen::SCRAM::Server for usage details.</p> <h2>NAME</h2>
<p>Authen::SCRAM - Salted Challenge Response Authentication Mechanism (RFC 5802)</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Authen-SCRAM/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Authen-SCRAM&gt;</p>

<pre>  git clone https://github.com/dagolden/Authen-SCRAM.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>David Golden &lt;xdg@xdg.me&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Authen-SCRAM/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Authen-SCRAM&gt;</p>

<pre>  git clone https://github.com/dagolden/Authen-SCRAM.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>David Golden &lt;xdg@xdg.me&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
