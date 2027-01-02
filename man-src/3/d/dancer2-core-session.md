---
title: "Dancer2::Core::Session(3)"
name: "dancer2-core-session"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-session/"
description: "Dancer2::Core::Session – class to represent any session object"
---

<p>Dancer2::Core::Session – class to represent any session object</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>A session object encapsulates anything related to a specific session: its ID, its data, and its expiration.</p>
<p>It is completely agnostic of how it will be stored, this is the role of a factory that consumes Dancer2::Core::Role::SessionFactory to know about that.</p>
<p>Generally, session objects should not be created directly. The correct way to get a new session object is to call the create() method on a session engine that implements the SessionFactory role. This is done automatically by the app object if a session engine is defined.</p> <h2>ATTRIBUTES</h2> <h3>id</h3>
<p>The identifier of the session object. Required. By default, Dancer2::Core::Role::SessionFactory sets this to a randomly-generated, guaranteed-unique string.</p>
<p>This attribute can be modified if your Session implementation requires this.</p> <h3>data</h3>
<p>Contains the data of the session (Hash).</p> <h3>expires</h3>
<p>Number of seconds for the expiry of the session cookie. Don't add the current timestamp to it, will be done automatically.</p>
<p>Default is no expiry (session cookie will leave for the whole browser's session).</p>
<p>For a lifetime of one hour:</p>

<pre>  expires =&gt; 3600
</pre> <h3>is_dirty</h3>
<p>Boolean value for whether data in the session has been modified.</p> <h2>METHODS</h2> <h3>read</h3>
<p>Reader on the session data</p>

<pre>    my $value = $session-&gt;read('something');
</pre>
<p>Returns &quot;undef&quot; if the key does not exist in the session.</p> <h3>write</h3>
<p>Writer on the session data</p>

<pre>  $session-&gt;write('something', $value);
</pre>
<p>Sets &quot;is_dirty&quot; to true. Returns $value.</p> <h3>delete</h3>
<p>Deletes a key from session data</p>

<pre>  $session-&gt;delete('something');
</pre>
<p>Sets &quot;is_dirty&quot; to true. Returns the value deleted from the session.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
