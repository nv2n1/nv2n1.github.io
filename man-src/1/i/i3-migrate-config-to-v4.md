---
title: "i3-migrate-config-to-v4(1)"
name: "i3-migrate-config-to-v4"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-migrate-config-to-v4/"
description: "i3-migrate-config-to-v4 – migrates your i3 config file"
---

<p>i3-migrate-config-to-v4 – migrates your i3 config file</p> <h2>SYNOPSIS</h2>
<pre><code>mv ~/.i3/config ~/.i3/old.config
i3-migrate-config-to-v4 ~/.i3/old.config &gt; ~/.i3/config</code></pre><h2>DESCRIPTION</h2>
<p>i3-migrate-config-to-v4 is a Perl script which migrates your old (&lt; version 4) configuration files to a version 4 config file. The most significant changes are the new commands (see the release notes).</p>
<p>This script will automatically be run by i3 when it detects an old config file. Please migrate your config file as soon as possible. We plan to include this script in all i3 release until 2012-08-01. Afterwards, old config files will no longer be supported.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
