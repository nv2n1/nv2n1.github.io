---
title: "MongoDB::CommandResult(3)"
name: "mongodb-commandresult"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-commandresult/"
description: "MongoDB::CommandResult – MongoDB generic command result document"
---

<p>MongoDB::CommandResult – MongoDB generic command result document</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>DESCRIPTION</h2>
<p>This class encapsulates the results from a database command. Currently, it is only available from the &quot;result&quot; attribute of &quot;MongoDB::DatabaseError&quot;.</p> <h2>ATTRIBUTES</h2> <h3>output</h3>
<p>Hash reference with the output document of a database command</p> <h3>address</h3>
<p>Address (&quot;host:port&quot;) of server that ran the command</p> <h3>session</h3>
<p>ClientSession which the command was ran with, if any</p> <h2>METHODS</h2> <h3>last_code</h3>
<p>Error code (if any) or 0 if there was no error.</p> <h3>last_errmsg</h3>
<p>Error string (if any) or the empty string if there was no error.</p> <h3>last_wtimeout</h3>
<p>True if a write concern error or timeout occurred or false otherwise.</p> <h3>last_error_labels</h3>
<p>Returns an array of error labels from the command, or an empty array if there are none</p> <h3>assert</h3>
<p>Throws an exception if the command failed.</p> <h3>assert_no_write_concern_error</h3>
<p>Throws an exception if a write concern error occurred</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
