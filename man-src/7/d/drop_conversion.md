---
title: "drop_conversion(7)"
name: "drop_conversion"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_conversion/"
description: "drop_conversion – remove a conversion"
---

<p>DROP_CONVERSION – remove a conversion</p> <h2>SYNOPSIS</h2>
<pre><code>DROP CONVERSION [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP CONVERSION</b> removes a previously defined conversion. To be able to drop a conversion, you must own the conversion.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the conversion does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the conversion. The conversion name can be schema-qualified.</p>
<p>CASCADE <br/> RESTRICT</p>
<p>These key words do not have any effect, since there are no dependencies on conversions.</p> <h2>EXAMPLES</h2>
<p>To drop the conversion named myname:</p>
 <pre>DROP CONVERSION myname;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP CONVERSION</b> statement in the SQL standard, but a <b>DROP TRANSLATION</b> statement that goes along with the <b>CREATE TRANSLATION</b> statement that is similar to the <b>CREATE CONVERSION</b> statement in PostgreSQL.</p> <h2>SEE ALSO</h2>
<p>ALTER CONVERSION (<b><a href="/docs/linux/man/7-alter_conversion/">ALTER_CONVERSION</a></b>(7)), CREATE CONVERSION (<b><a href="/docs/linux/man/7-create_conversion/">CREATE_CONVERSION</a></b>(7))</p>
