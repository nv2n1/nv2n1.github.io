---
title: "Catalyst::Authentication::User::Hash(3)"
name: "catalyst-authentication-user-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-user-hash/"
description: "Catalyst::Authentication::User::Hash – An easy authentication user object based on hashes."
---

<p>Catalyst::Authentication::User::Hash – An easy authentication user object based on hashes.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst::Authentication::User::Hash;
    
    Catalyst::Authentication::User::Hash-&gt;new(
        password =&gt; "s3cr3t",
    );</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of authentication user handles is supposed to go hand in hand with Catalyst::Authentication::Store::Minimal.</p> <h2>METHODS</h2> <h3>new( @pairs )</h3>
<p>Create a new object with the key-value-pairs listed in the arg list.</p> <h3>supports( )</h3>
<p>Checks for existence of keys that correspond with features.</p> <h3>for_session( )</h3>
<p>Just returns $self, expecting it to be serializable.</p> <h3>from_session( )</h3>
<p>Just passes returns the unserialized object, hoping it's intact.</p> <h3>AUTOLOAD( )</h3>
<p>Accessor for the key whose name is the method.</p> <h3>store( )</h3>
<p>Accessors that override superclass's dying virtual methods.</p> <h3>id( )</h3> <h3>can( )</h3> <h2>SEE ALSO</h2>
<p>Hash::AsObject</p>
