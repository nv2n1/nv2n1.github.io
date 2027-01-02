---
title: "Catalyst::Authentication::Store::Htpasswd::User(3)"
name: "catalyst-authentication-store-htpasswd-user"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-store-htpasswd-user/"
description: "Catalyst::Authentication::Store::Htpasswd::User – A user object representing an entry in an htpasswd file."
---

<p>Catalyst::Authentication::Store::Htpasswd::User – A user object representing an entry in an htpasswd file.</p> <h2>VERSION</h2>
<p>version 1.006</p> <h2>DESCRIPTION</h2>
<p>This object wraps an Authen::Htpasswd::User object. An instance of it will be returned by &quot;$c-&gt;user&quot; when using Catalyst::Authentication::Store::Htpasswd. Methods not defined in this module are passed through to the Authen::Htpasswd::User object. The object stringifies to the username.</p> <h2>METHODS</h2> <h3>new($store,$user)</h3>
<p>Creates a new object from a store object, normally an instance of Catalyst::Plugin::Authentication::Store::Htpasswd::Backend, and a user object, normally an instance of Authen::Htpasswd::User.</p> <h3>id</h3>
<p>Returns the username.</p> <h3>check_password($password)</h3>
<p>Returns whether the password is valid.</p> <h3>roles</h3>
<p>Returns an array of roles, which is extracted from a comma-separated list in the third field of the htpasswd file.</p> <h3>for_session</h3>
<p>Returns the username, which is then stored in the session.</p> <h3>supported_features</h3>
<p>Returns data about which featurs this user module supports.</p> <h3>get_object</h3>
<p>Returns the underlieing Authen::Htpasswd::User object for this user</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Authentication-Store-Htpasswd&gt; (or bug-Catalyst-Authentication-Store-Htpasswd@rt.cpan.org &lt;mailto:bug-Catalyst-Authentication-Store-Htpasswd@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#catalyst&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#catalyst&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2005 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
