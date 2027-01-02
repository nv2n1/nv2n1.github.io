---
title: "Dancer2::Core::Role::SessionFactory(3)"
name: "dancer2-core-role-sessionfactory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-sessionfactory/"
description: "Dancer2::Core::Role::SessionFactory – Role for session factories"
---

<p>Dancer2::Core::Role::SessionFactory – Role for session factories</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Any class that consumes this role will be able to store, create, retrieve and destroy session objects.</p>
<p>The default values for attributes can be overridden in your Dancer2 configuration. See &quot;Session-engine&quot; in Dancer2::Config.</p> <h2>ATTRIBUTES</h2> <h3>cookie_name</h3>
<p>The name of the cookie to create for storing the session key</p>
<p>Defaults to &quot;dancer.session&quot;</p> <h3>cookie_domain</h3>
<p>The domain of the cookie to create for storing the session key. Defaults to the empty string and is unused as a result.</p> <h3>cookie_path</h3>
<p>The path of the cookie to create for storing the session key. Defaults to &quot;/&quot;.</p> <h3>cookie_duration</h3>
<p>Default duration before session cookie expiration. If set, the Dancer2::Core::Session &quot;expires&quot; attribute will be set to the current time plus this duration (expression parsed by Dancer2::Core::Time).</p> <h3>cookie_same_site</h3>
<p>Restricts the session cookie to a first-party or same-site context. Defaults to the empty string and is unused as a result. See &quot;same_site&quot; in Dancer2::Core::Cookie.</p> <h3>session_duration</h3>
<p>Duration in seconds before sessions should expire, regardless of cookie expiration. If set, then SessionFactories should use this to enforce a limit on session validity.</p> <h3>is_secure</h3>
<p>Boolean flag to tell if the session cookie is secure or not.</p>
<p>Default is false.</p> <h3>is_http_only</h3>
<p>Boolean flag to tell if the session cookie is http only.</p>
<p>Default is true.</p> <h2>INTERFACE</h2>
<p>Following is the interface provided by this role. When specified the required methods to implement are described.</p> <h3>create</h3>
<p>Create a brand new session object and store it. Returns the newly created session object.</p>
<p>Triggers an exception if the session is unable to be created.</p>

<pre>    my $session = MySessionFactory-&gt;create();
</pre>
<p>This method does not need to be implemented in the class.</p> <h3>generate_id</h3>
<p>Returns a randomly-generated, guaranteed-unique string. By default, it is a 32-character, URL-safe, Base64 encoded combination of a 32 bit timestamp and a 160 bit SHA1 digest of random seed data. The timestamp ensures that session IDs are generally monotonic.</p>
<p>The default algorithm is not guaranteed cryptographically secure, but it's still reasonably strong for general use.</p>
<p>If you have installed Math::Random::ISAAC::XS and Crypt::URandom, the seed data will be generated from a cryptographically-strong random number generator.</p>
<p>This method is used internally by <b>create()</b> to set the session ID.</p>
<p>This method does not need to be implemented in the class unless an alternative method for session ID generation is desired.</p> <h3>validate_id</h3>
<p>Returns true if a session id is of the correct format, or false otherwise.</p>
<p>By default, this ensures that the session ID is a string of characters from the Base64 schema for &quot;URL Applications&quot; plus the &quot;~&quot; character.</p>
<p>This method does not need to be implemented in the class unless an alternative set of characters for session IDs is desired.</p> <h3>retrieve</h3>
<p>Return the session object corresponding to the session ID given. If none is found, triggers an exception.</p>

<pre>    my $session = MySessionFactory-&gt;retrieve(id =&gt; $id);
</pre>
<p>The method &quot;_retrieve&quot; must be implemented. It must take $id as a single argument and must return a hash reference of session data.</p> <h3>change_id</h3>
<p>Changes the session ID of the corresponding session.</p>

<pre>    MySessionFactory-&gt;change_id(session =&gt; $session_object);
</pre>
<p>The method &quot;_change_id&quot; must be implemented. It must take $old_id and $new_id as arguments and change the ID from the old one to the new one in the underlying session storage.</p> <h3>destroy</h3>
<p>Purges the session object that matches the ID given. Returns the ID of the destroyed session if succeeded, triggers an exception otherwise.</p>

<pre>    MySessionFactory-&gt;destroy(id =&gt; $id);
</pre>
<p>The &quot;_destroy&quot; method must be implemented. It must take $id as a single argument and destroy the underlying data.</p> <h3>flush</h3>
<p>Make sure the session object is stored in the factory's backend. This method is called to notify the backend about the change in the session object.</p>
<p>The Dancer application will not call flush unless the session &quot;is_dirty&quot; attribute is true to avoid unnecessary writes to the database when no data has been modified.</p>
<p>An exception is triggered if the session is unable to be updated in the backend.</p>

<pre>    MySessionFactory-&gt;flush(session =&gt; $session);
</pre>
<p>The &quot;_flush&quot; method must be implemented. It must take two arguments: the $id and a hash reference of session data.</p> <h3>set_cookie_header</h3>
<p>Sets the session cookie into the response object</p>

<pre>    MySessionFactory-&gt;set_cookie_header(
        response  =&gt; $response,
        session   =&gt; $session,
        destroyed =&gt; undef,
    );
</pre>
<p>The &quot;response&quot; parameter contains a Dancer2::Core::Response object. The &quot;session&quot; parameter contains a Dancer2::Core::Session object.</p>
<p>The &quot;destroyed&quot; parameter is optional. If true, it indicates the session was marked destroyed by the request context. The default &quot;set_cookie_header&quot; method doesn't need that information, but it is included in case a SessionFactory must handle destroyed sessions differently (such as signalling to middleware).</p> <h3>cookie</h3>
<p>Coerce a session object into a Dancer2::Core::Cookie object.</p>

<pre>    MySessionFactory-&gt;cookie(session =&gt; $session);
</pre> <h3>sessions</h3>
<p>Return a list of all session IDs stored in the backend. Useful to create cleaning scripts, in conjunction with session's creation time.</p>
<p>The &quot;_sessions&quot; method must be implemented. It must return an array reference of session IDs (or an empty array reference).</p> <h2>CONFIGURATION</h2>
<p>If there are configuration values specific to your session factory in your config.yml or environment, those will be passed to the constructor of the session factory automatically. In order to accept and store them, you need to define accessors for them.</p>

<pre>    engines:
      session:
        Example:
          database_connection: &quot;some_data&quot;
</pre>
<p>In your session factory:</p>

<pre>    package Dancer2::Session::Example;
    use Moo;
    with &quot;Dancer2::Core::Role::SessionFactory&quot;;
    has database_connection =&gt; ( is =&gt; &quot;ro&quot; );
</pre>
<p>You need to do this for every configuration key. The ones that do not have accessors defined will just go to the void.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
