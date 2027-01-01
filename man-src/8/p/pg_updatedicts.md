---
title: "pg_updatedicts(8)"
name: "pg_updatedicts"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pg_updatedicts/"
description: "pg_updatedicts – build PostgreSQL dictionaries from myspell/hunspell ones"
---

<p>pg_updatedicts – build PostgreSQL dictionaries from myspell/hunspell ones</p> <h2>SYNOPSIS</h2>
<pre><code>pg_updatedicts</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_updatedicts</b> makes dictionaries and affix files from installed myspell and hunspell dictionary packages available to PostgreSQL for usage with tsearch and word stem support. In particular, it takes all <i>*.dic</i> and <i>*.aff</i> files from /usr/share/myspell/dicts/, converts them to UTF-8, puts them into /var/cache/postgresql/dicts/ with <i>*.dict</i> and <i>*.affix</i> suffixes, and symlinks them into /usr/share/postgresql/<i>version</i>/tsearch_data/, where PostgreSQL looks for them.</p>
<p>Through postgresql-common's dpkg trigger, this program is automatically run whenever a myspell or hunspell dictionary package is installed or upgraded.</p> <h2>AUTHOR</h2>
<p>Martin Pitt &lt;mpitt@debian.org&gt;</p>
