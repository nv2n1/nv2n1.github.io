---
title: "Apache::Session::Serialize::UUEncode(3)"
name: "apache-session-serialize-uuencode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-serialize-uuencode/"
description: "Apache::Session::Serialize::UUEncode – Use Storable and \"pack()\" to zip up persistent data"
---

<p>Apache::Session::Serialize::UUEncode – Use Storable and &quot;pack()&quot; to zip up persistent data</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Serialize::UUEncode;
 $zipped = Apache::Session::Serialize::UUEncode::serialize($ref);
 $ref = Apache::Session::Serialize::UUEncode::unserialize($zipped);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the serialization interface of Apache::Session. It serializes the data in the session object by use of Storable's &quot;nfreeze()&quot; and &quot;thaw()&quot; functions, and Perl's &quot;pack()&quot; and &quot;unpack()&quot;. The serialized data is ASCII text, suitable for storage in backing stores that don't handle binary data gracefully, such as Postgres.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::Serialize::Storable, Apache::Session::Serialize::Base64, Apache::Session</p>
