---

title: "dblink_is_busy(3)"
name: "dblink_is_busy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dblink_is_busy/"
description: "dblink_is_busy – checks if connection is busy with an async query"
---

<p>dblink_is_busy – checks if connection is busy with an async query</p> <h2>SYNOPSIS</h2>
<pre><code>dblink_is_busy(text connname) returns int</code></pre><h2>DESCRIPTION</h2>
<p><b>dblink_is_busy</b> tests whether an async query is in progress.</p> <h2>ARGUMENTS</h2>
<p><i>connname</i></p>
<p>Name of the connection to check.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 if connection is busy, 0 if it is not busy. If this function returns 0, it is guaranteed that <b>dblink_get_result</b> will not block.</p> <h2>EXAMPLES</h2> <pre>SELECT dblink_is_busy('dtest1');</pre>
