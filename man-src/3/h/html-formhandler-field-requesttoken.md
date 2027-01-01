---
title: "HTML::FormHandler::Field::RequestToken(3)"
name: "html-formhandler-field-requesttoken"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-requesttoken/"
description: "HTML::FormHandler::Field::RequestToken – Hidden text field which contains a unique time-stamped token"
---

<p>HTML::FormHandler::Field::RequestToken – Hidden text field which contains a unique time-stamped token</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<pre><code>    with 'HTML::FormHandler::Field::Role::RequestToken';
    ...
    has_field '_token' =&gt; (
        type =&gt; 'RequestToken',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This field is for preventing CSRF attacks. It contains an encrypted token containing an expiration time for the form. No data needs to be persisted in the user's session or on the server.</p> <h2>ATTRIBUTES</h2> <h3>expiration_time</h3>
<p>Length of time (in seconds) that token will be accepted as valid from the time it is initially generated. Defaults to 3600.</p> <h3>token_prefix</h3>
<p>An optional string to prepend to the token value before encrypting it. If specified, any received tokens must begin with this value to be accepted as valid. Defaults to an empty string.</p>
<p>Passed on form process. &quot;$c-&gt;sessionid . '|'&quot;</p> <h3>crypto_key</h3>
<p>Key to use to encrypt/decrypt the token payload.</p> <h3>crypto_cipher_type</h3>
<p>The &quot;Crypt::CBC&quot; cipher to use to encrypt/decrypt the token payload. Defaults to &quot;Blowfish&quot;.</p> <h3>message</h3>
<p>Error message if token is missing/invalid.</p> <h3>cipher</h3>
<p>A &quot;Crypt::CBC&quot; object to handle encrypting/decrypting the token payload. If not specified, &quot;crypto_key&quot; and &quot;crypto_cipher_type&quot; will be used to construct one.</p> <h3>verify_token</h3>
<p>Validates whether the specified token is currently valid for this form.</p> <h3>get_token</h3>
<p>Generates a new token and returns it.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
