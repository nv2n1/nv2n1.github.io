---
title: "Authen::SCRAM::Client(3)"
name: "authen-scram-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-scram-client/"
description: "Authen::SCRAM::Client – RFC 5802 SCRAM client"
---

<p>Authen::SCRAM::Client – RFC 5802 SCRAM client</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::SCRAM::Client;
    use Try::Tiny;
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
    };</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the client-side SCRAM algorithm.</p> <h2>NAME</h2>
<p>Authen::SCRAM::Client - RFC 5802 SCRAM client</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>ATTRIBUTES</h2> <h3>username (required)</h3>
<p>Authentication identity. This will be normalized with the SASLprep algorithm before being transmitted to the server.</p> <h3>password (required)</h3>
<p>Authentication password. This will be normalized with the SASLprep algorithm before being transmitted to the server.</p> <h3>authorization_id</h3>
<p>If the authentication identity (&quot;username&quot;) will act as a different, authorization identity, this attribute provides the authorization identity. It is optional. If not provided, the authentication identity is considered by the server to be the same as the authorization identity.</p> <h3>minimum_iteration_count</h3>
<p>If the server requests an iteration count less than this value, the client throws an error. This protects against downgrade attacks. The default is 4096, consistent with recommendations in the RFC.</p> <h3>digest</h3>
<p>Name of a digest function available via PBKDF2::Tiny. Valid values are SHA-1, SHA-224, SHA-256, SHA-384, or SHA-512. Defaults to SHA-1.</p> <h3>nonce_size</h3>
<p>Size of the client-generated nonce, in bits. Defaults to 192. The server-nonce will be appended, so the final nonce size will be substantially larger.</p> <h3>skip_saslprep</h3>
<p>A boolean that defaults to false. If set to true, usernames and passwords will not be normalized through SASLprep. This is a deviation from the RFC5802 spec and is not recommended.</p> <h2>METHODS</h2> <h3>first_msg</h3>
<pre>    $client_first_msg = $client-&gt;first_msg();
</pre>
<p>This takes no arguments and returns the &quot;client-first-message&quot; character string to be sent to the server to initiate a SCRAM session. Calling this again will reset the internal state and initiate a new session. This will throw an exception should an error occur.</p> <h3>final_msg</h3>
<pre>    $client_final_msg = $client-&gt;final_msg( $server_first_msg );
</pre>
<p>This takes the &quot;server-first-message&quot; character string received from the server and returns the &quot;client-final-message&quot; character string containing the authentication proof to be sent to the server. This will throw an exception should an error occur.</p> <h3>validate</h3>
<pre>    $client-&gt;validate( $server_final_msg );
</pre>
<p>This takes the &quot;server-final-message&quot; character string received from the server and verifies that the server actually has a copy of the client credentials. It will return true if valid and throw an exception, otherwise.</p> <h3>computed_keys</h3>
<p>This method returns the opaque keys used in the SCRAM protocol. It returns the 'stored key', the 'client key' and the 'server key'. The server must have a copy of the stored key and server key for a given user in order to authenticate.</p>
<p>This method caches the computed values -- it generates them fresh only if the supplied salt and iteration count don't match the cached salt and iteration count.</p> <h2>CHARACTER ENCODING CAVEAT</h2>
<p>The SCRAM protocol mandates UTF-8 interchange. However, all methods in this module take and return <b>character</b> strings. You must encode to UTF-8 before sending and decode from UTF-8 on receiving according to whatever transport mechanism you are using.</p>
<p>This is done to avoid double encoding/decoding problems if your transport is already doing UTF-8 encoding or decoding as it constructs outgoing messages or parses incoming messages.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
