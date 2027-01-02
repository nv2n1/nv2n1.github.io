---
title: "Authen::SCRAM::Server(3)"
name: "authen-scram-server"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-scram-server/"
description: "Authen::SCRAM::Server – RFC 5802 SCRAM Server"
---

<p>Authen::SCRAM::Server – RFC 5802 SCRAM Server</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>SYNOPSIS</h2>
<pre><code>    use Authen::SCRAM::Server;
    use Try::Tiny;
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
<p>This module implements the server-side SCRAM algorithm.</p> <h2>NAME</h2>
<p>Authen::SCRAM::Server - RFC 5802 SCRAM Server</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>ATTRIBUTES</h2> <h3>credential_cb (required)</h3>
<p>This attribute must contain a code reference that takes a username (as a character string normalized by SASLprep) and returns the four user-credential parameters required by SCRAM: &quot;salt&quot;, &quot;StoredKey&quot;, &quot;ServerKey&quot;, and &quot;iteration count&quot;. The &quot;salt&quot;, &quot;StoredKey&quot; and &quot;ServerKey&quot; must be provided as octets (i.e. <b>NOT</b> base64 encoded).</p>
<p>If the username is unknown, it should return an empty list.</p>

<pre>    ($salt, $stored_key, $server_key, $iterations) =
        $server-&gt;credential_cb-&gt;( $username );
</pre>
<p>See RFC 5802: SCRAM Algorithm Overview &lt;http://tools.ietf.org/html/rfc5802#section-3&gt; for details.</p> <h3>auth_proxy_cb</h3>
<p>If provided, this attribute must contain a code reference that takes an <b>authentication</b> username and a <b>authorization</b> username (both as character strings), and return a true value if the authentication username is permitted to act as the authorization username:</p>

<pre>    $bool = $server-&gt;auth_proxy_cb-&gt;(
        $authentication_user, $authorization_user
    );
</pre>
<p>It will only be all called if the authentication username has successfully authenticated. Both usernames will have been normalized via &quot;SASLprep&quot; with any transport encoding removed before being passed to this function.</p> <h3>digest</h3>
<p>Name of a digest function available via PBKDF2::Tiny. Valid values are SHA-1, SHA-224, SHA-256, SHA-384, or SHA-512. Defaults to SHA-1.</p> <h3>nonce_size</h3>
<p>Size of the client-generated nonce, in bits. Defaults to 192. The server-nonce will be appended, so the final nonce size will be substantially larger.</p> <h3>skip_saslprep</h3>
<p>A boolean that defaults to false. If set to true, usernames and passwords will not be normalized through SASLprep. This is a deviation from the RFC5802 spec and is not recommended.</p> <h2>METHODS</h2> <h3>first_msg</h3>
<pre>    $server_first_msg = $server-&gt;first_msg( $client_first_msg );
</pre>
<p>This takes the &quot;client-first-message&quot; received from the client and returns the &quot;server-first-message&quot; string to be sent to the client to continue a SCRAM session. Calling this again will reset the internal state and initiate a new session. This will throw an exception should an error occur.</p> <h3>final_msg</h3>
<pre>    $server_final_msg = $server-&gt;final_msg( $client_final_msg );
</pre>
<p>This takes the &quot;client-final-message&quot; received from the client and returns the &quot;server-final-message&quot; string containing the verification signature to be sent to the client.</p>
<p>If an authorization identity was provided by the client, it will confirm that the authenticating username is authorized to act as the authorization id using the &quot;auth_proxy_cb&quot; attribute.</p>
<p>If the client credentials do not match or the authentication name is not authorized to act as the authorization name, then an exception will be thrown.</p> <h3>authorization_id</h3>
<pre>    $username = $client-&gt;authorization_id();
</pre>
<p>This takes no arguments and returns the authorization identity resulting from the SCRAM exchange. This is the client-supplied authorization identity (if one was provided and validated) or else the successfully authenticated identity.</p> <h2>CHARACTER ENCODING CAVEAT</h2>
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
