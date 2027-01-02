---
title: "Apache::Session::Serialize::Base64(3)"
name: "apache-session-serialize-base64"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-serialize-base64/"
description: "Apache::Session::Serialize::Base64 – Use Storable and MIME::Base64 to zip up persistent data"
---

<p>Apache::Session::Serialize::Base64 – Use Storable and MIME::Base64 to zip up persistent data</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Serialize::Base64;
 $zipped = Apache::Session::Serialize::Base64::serialize($ref);
 $ref = Apache::Session::Serialize::Base64::unserialize($zipped);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the serialization interface of Apache::Session. It serializes the data in the session object by use of Storable's &quot;nfreeze()&quot; and &quot;thaw()&quot; functions, and MIME::Base64's &quot;encode_bas64&quot; and &quot;decode_base64&quot;. The serialized data is ASCII text, suitable for storage in backing stores that don't handle binary data gracefully, such as Postgres.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::Serialize::Storable, Apache::Session</p>
