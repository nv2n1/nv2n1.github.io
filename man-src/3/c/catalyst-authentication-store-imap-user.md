---
title: "Catalyst::Authentication::Store::IMAP::User(3)"
name: "catalyst-authentication-store-imap-user"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-imap-user/"
description: "Catalyst::Authentication::Store::IMAP::User – An authentication user for IMAP."
---

<p>Catalyst::Authentication::Store::IMAP::User – An authentication user for IMAP.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Catalyst::Authentication::Store::IMAP::User;
        
        Catalyst::Authentication::Store::IMAP::User-&gt;new(
                id =&gt; "username",
        );</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of authentication user handles is supposed to go hand in hand with Catalyst::Authentication::Store::IMAP.</p> <h2>METHODS</h2> <h3>new( @pairs )</h3>
<p>Create a new object with the key-value-pairs listed in the arg list.</p> <h3>supported_features( )</h3>
<p>Checks for existence of keys that correspond with features.</p> <h3>for_session( )</h3>
<p>Just returns $self, expecting it to be serializable.</p> <h3>from_session( )</h3>
<p>Just passes returns the unserialized object, hoping it's intact.</p> <h3>store( )</h3>
<p>Accessors that override superclass's dying virtual methods.</p> <h3>id( )</h3> <h3>check_password( $password )</h3>
<p>Establishes a connection to the IMAP server and checks the given user credentials. Stores the Mail::IMAPClient object on the stash as imapclient for usage by other components.</p> <h2>SEE ALSO</h2>
<p>Hash::AsObject</p> <h2>AUTHOR</h2>
<p>Stefan Seifert &lt;nine@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
