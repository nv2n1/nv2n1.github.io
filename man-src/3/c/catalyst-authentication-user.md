---
title: "Catalyst::Authentication::User(3)"
name: "catalyst-authentication-user"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-user/"
description: "Catalyst::Authentication::User – Base class for user objects."
---

<p>Catalyst::Authentication::User – Base class for user objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyStore::User;
    use base qw/Catalyst::Authentication::User/;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for authentication user objects.</p>
<p>THIS IS NOT A COMPLETE CLASS! it is intended to provide base functionality only.</p>
<p>It provides the base methods listed below, and any additional methods are proxied onto the user object fetched from the underlieing store.</p> <h2>NOTES TO STORE IMPLEMENTORS</h2>
<p>Please read the comments in the source code of this class to work out which methods you should override.</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>A unique ID by which a user can be retrieved from the store.</p> <h3>store( )</h3>
<p>Should return a class name that can be used to refetch the user using it's ID.</p> <h3>supports( )</h3>
<p>An introspection method used to determine what features a user object has, to support credential and authorization plugins.</p> <h3>get( $field )</h3>
<p>Returns the value for the $field provided.</p> <h3>get_object( )</h3>
<p>Returns the underlying object storing the user data. The return value of this method will vary depending on the storage module used.</p> <h3>obj( )</h3>
<p>Shorthand for get_object( )</p> <h3>AUTOLOAD</h3>
<p>Delegates any unknown methods onto the user object returned by -&gt;obj</p>
