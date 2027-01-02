---
title: "CGI::Session::ID::static(3)"
name: "cgi-session-id-static"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-id-static/"
description: "CGI::Session::ID::static – CGI::Session ID Driver for generating static IDs"
---

<p>CGI::Session::ID::static – CGI::Session ID Driver for generating static IDs</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Session;
    $session = CGI::Session-&gt;new( 'driver:mysql;id:static', $ENV{REMOTE_ADDR}, { Handle =&gt; $dbh } );</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Session::ID::static is used to generate consistent, static session ID's. In other words, you tell CGI::Session ID you want to use, and it will honor it.</p>
<p>Unlike the other ID drivers, this one requires that you provide an ID when creating the session object; if you pass it an undefined value, it will croak.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Adam Jacob &lt;adam@sysadminsith.org&gt;,</p>
<p>This library is free software. You can modify and distribute it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Adam Jacob &lt;adam@sysadminsith.org&gt;,</p> <h2>LICENSING</h2>
<p>For additional support and licensing see CGI::Session</p>
