---
title: "Alzabo::Driver::PostgreSQL(3)"
name: "alzabo-driver-postgresql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-driver-postgresql/"
description: "Alzabo::Driver::PostgreSQL – PostgreSQL specific Alzabo driver subclass"
---

<p>Alzabo::Driver::PostgreSQL – PostgreSQL specific Alzabo driver subclass</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Driver::PostgreSQL;</code></pre><h2>DESCRIPTION</h2>
<p>This provides some PostgreSQL specific implementations for the virtual methods in Alzabo::Driver.</p> <h2>METHODS</h2> <h3>connect, create_database, drop_database</h3>
<p>Besides the parameters listed in the Alzabo::Driver docs, the following parameters are accepted:</p>
<ul> <li>options</li> <li>tty</li>
</ul> <h3>schemas</h3>
<p>This method accepts the same parameters as the &quot;connect()&quot; method.</p> <h3>get_last_id</h3>
<p>Returns the last id created for a sequenced column.</p> <h3>identifier_length</h3>
<p>Returns the maximum identifier length allowed by the database. This is really a guess based on the server version, since the actual value is set when the server is compiled.</p> <h2>BUGS</h2>
<p>In testing, I found that there were some problems using Postgres in a situation where you start the app, connect to the database, get some data, fork, reconnect, and and then get more data. I suspect that this has more to do with the DBD::Pg driver and/or Postgres itself than Alzabo. I don't believe this would be a problem with an app which forks before ever connecting to the database (such as mod_perl).</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
