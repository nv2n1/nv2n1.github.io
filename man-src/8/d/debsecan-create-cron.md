---
title: "debsecan-create-cron(8)"
name: "debsecan-create-cron"
section: "8"
letter: "d"
url: "/docs/linux/man/8-debsecan-create-cron/"
description: "debsecan-create-cron – Create cron entry for the Debian Security Analyzer"
---

<p>debsecan-create-cron – Create cron entry for the Debian Security Analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>debsecan-create-cron
debsecan-create-cron --upgrade</code></pre><h2>DESCRIPTION</h2>
<p><b>debsecan-create-cron</b> creates a cron entry for <b>debsecan</b>, the Debian security analyzer.</p>
<p>The cron entry runs hourly, but <b>debsecan</b> itself restricts actually processing to once a day. The minute the cron job runs is selected randomly, to reduce peak server load.</p>
<p><b>debsecan-create-cron --upgrade</b> is used internally to upgrade an older cron entry.</p> <h2>AUTHOR</h2>
<p><b>debsecan</b> was written by Florian Weimer.</p> <h2>SEE ALSO</h2>
<p><b>debsecan</b>(1), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)</p>
