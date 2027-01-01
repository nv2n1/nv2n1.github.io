---
title: "gfquotacheck(1)"
name: "gfquotacheck"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfquotacheck/"
description: "gfquotacheck – rebuild a table of file usage"
---

<p>gfquotacheck – rebuild a table of file usage</p> <h2>SYNOPSIS</h2>
<pre><code>gfquotacheck [options]</code></pre><h2>DESCRIPTION</h2>
<p>Gfarm 2.7.17 or later basically does not need to execute this command.</p>
<p><b>gfquotacheck</b> explicitly rebuilds a table of the current file usage for users and groups.</p>
<p>This command can be executed by an administrator in the gfarmadm group.</p> <h2>OPTIONS</h2>
<p><b>-P NAME</b></p>
<p>Specifies a path name to specify a metadata server instead of the root metadata server.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfedquota</b>(1), <b>gfquota</b>(1), <b>gfusage</b>(1)</p>
