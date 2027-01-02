---
title: "Apache::Session::Serialize::Storable(3)"
name: "apache-session-serialize-storable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-serialize-storable/"
description: "Apache::Session::Serialize::Storable – Use Storable to zip up persistent data"
---

<p>Apache::Session::Serialize::Storable – Use Storable to zip up persistent data</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Serialize::Storable;
 $zipped = Apache::Session::Serialize::Storable::serialize($ref);
 $ref = Apache::Session::Serialize::Storable::unserialize($zipped);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the serialization interface of Apache::Session. It serializes the data in the session object by use of Storable's &quot;nfreeze()&quot; and &quot;thaw()&quot; functions. The result is a binary object ready for storage.</p> <h2>AUTHOR</h2>
<p>This module was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::Serialize::Base64, Apache::Session</p>
