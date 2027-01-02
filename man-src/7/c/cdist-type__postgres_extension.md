---
title: "cdist-type__postgres_extension(7)"
name: "cdist-type__postgres_extension"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__postgres_extension/"
description: "cdist-type__postgres_extension – Manage PostgreSQL extensions"
---

<p>cdist-type__postgres_extension – Manage PostgreSQL extensions</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage PostgreSQL extensions.</p>
<p>The <b>__object_id</b> to pass to <b>__postgres_extension</b> is of the form <b>dbname:extension</b>, e.g.:</p> 
<pre>rails_test:unaccent
</pre>
<p><b>CAUTION!</b> Be careful when installing extensions from (untrusted) third-party sources:</p> <pre>Installing an extension as superuser requires trusting that the extension's
author wrote the extension installation script in a secure fashion. It is
not terribly difficult for a malicious user to create trojan-horse objects
that will compromise later execution of a carelessly-written extension
script, allowing that user to acquire superuser privileges.
– &lt;https://www.postgresql.org/docs/13/sql-createextension.html#id-1.9.3.64.7&gt;</pre>

<h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>either <b>present</b> or <b>absent</b>, defaults to <b>present</b>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install extension unaccent into database rails_test
__postgres_extension rails_test:unaccent
# Drop extension unaccent from database fails_test
__postgres_extension rails_test:unaccent --state absent
</pre>
<h2>SEE ALSO</h2> <ul> <li><b>cdist-type__postgres_database</b>(7)</li> <li>PostgreSQL &quot;CREATE EXTENSION&quot; documentation at: &lt;http://www.postgresql.org/docs/current/static/sql-createextension.html&gt;.</li>
</ul><h2>AUTHORS</h2>
<pre>Tomas Pospisek &lt;&lt;tpo_deb--@--sourcepole.ch&gt;&gt;
Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2014 Tomas Pospisek, 2021 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
