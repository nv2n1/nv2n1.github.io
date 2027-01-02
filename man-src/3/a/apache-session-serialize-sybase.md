---
title: "Apache::Session::Serialize::Sybase(3)"
name: "apache-session-serialize-sybase"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-serialize-sybase/"
description: "Apache::Session::Serialize::Sybase – Use Storable to zip up persistent data and unpack/pack to put into Sybase-compatible image field"
---

<p>Apache::Session::Serialize::Sybase – Use Storable to zip up persistent data and unpack/pack to put into Sybase-compatible image field</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Serialize::Sybase;
 $zipped = Apache::Session::Serialize::Sybase::serialize($ref);
 $ref = Apache::Session::Serialize::Sybase::unserialize($zipped);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the serialization interface of Apache::Session by taking the data from Apache::Session::Serialize::Storable and modifying it to work with Sybase IMAGE fields. Note that you do <b>not</b> need to quote these values before inserting into the database, and that if you are using DBI::Sybase, you cannot use the data in a placeholder. If you use Apache::Session::Sybase as your session class, this will all get taken care of.</p> <h2>AUTHOR</h2>
<p>Apache::Session::Serialize::Storable was written by Jeffrey William Baker &lt;jwbaker@acm.org&gt;; the Sybase-specific data manipulation was written by Mark Landry &lt;mdlandry@lincoln.midcoast.com&gt; for use in an earlier version of Apache::Session::DBI::Sybase and placed here by Chris Winters &lt;chris@cwinters.com&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Session::Serialize::Storable, Apache::Session::Sybase</p>
