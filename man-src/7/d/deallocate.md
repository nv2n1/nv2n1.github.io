---
title: "deallocate(7)"
name: "deallocate"
section: "7"
letter: "d"
url: "/docs/linux/man/7-deallocate/"
description: "deallocate – deallocate a prepared statement"
---

<p>DEALLOCATE – deallocate a prepared statement</p> <h2>SYNOPSIS</h2>
<pre><code>DEALLOCATE [ PREPARE ] { name | ALL }</code></pre><h2>DESCRIPTION</h2>
<p><b>DEALLOCATE</b> is used to deallocate a previously prepared SQL statement. If you do not explicitly deallocate a prepared statement, it is deallocated when the session ends.</p>
<p>For more information on prepared statements, see <b><a href="/docs/linux/man/7-prepare/">PREPARE</a></b>(7).</p> <h2>PARAMETERS</h2>
<p>PREPARE</p>
<p>This key word is ignored.</p>
<p><i>name</i></p>
<p>The name of the prepared statement to deallocate.</p>
<p>ALL</p>
<p>Deallocate all prepared statements.</p> <h2>COMPATIBILITY</h2>
<p>The SQL standard includes a <b>DEALLOCATE</b> statement, but it is only for use in embedded SQL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-execute/">EXECUTE</a></b>(7), <b><a href="/docs/linux/man/7-prepare/">PREPARE</a></b>(7)</p>
