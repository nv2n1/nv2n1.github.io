---
title: "Alzabo::Driver::MySQL(3)"
name: "alzabo-driver-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-driver-mysql/"
description: "Alzabo::Driver::MySQL – MySQL specific Alzabo driver subclass"
---

<p>Alzabo::Driver::MySQL – MySQL specific Alzabo driver subclass</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Driver::MySQL;</code></pre><h2>DESCRIPTION</h2>
<p>This provides some MySQL specific implementations for the virtual methods in Alzabo::Driver.</p> <h2>METHODS</h2> <h3>connect, create_database, drop_database</h3>
<p>Besides the parameters listed in the Alzabo::Driver docs, these methods will also include any parameter starting with &quot;mysql_&quot; in the DSN used to connect to the database. This allows you to pass parameters such as &quot;mysql_default_file&quot;. See the DBD::mysql docs for more details.</p> <h3>schemas</h3>
<p>This method accepts optional &quot;host&quot; and &quot;port&quot; parameters.</p> <h3>get_last_id</h3>
<p>Returns the last id created via an AUTO_INCREMENT column.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
