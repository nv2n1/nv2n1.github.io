---
title: "ftpsync-cron(1)"
name: "ftpsync-cron"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftpsync-cron/"
description: "ftpsync-cron – Wrapper around ftpsync for use in cron(8)"
---

<p>ftpsync-cron – Wrapper around ftpsync for use in <a href="/docs/linux/man/8-cron/">cron</a>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>ftpsync-cron [ARCHIVE]</code></pre><h2>DESCRIPTION</h2>
<p><b>ftpsync-cron</b> is part of the ftpsync suite for mirroring Debian and Debian-like repositories of packages. As there are way too many mirrors of Debian to populate them all from the machine that generates the archive (“ftp-master”), mirrors are organized in a tree-shaped hierarchy. Thus, every mirror has exactly one upstream from which it syncs, and each mirror can have any number of downstreams which in turn sync from it.</p>
<p><b>ftpsync-cron</b> is a wrapper around <b>ftpsync</b> itself, intended to be run out of cron at regular, frequent intervals, such as hourly. When started, it reads the corresponding <b>ftpsync.conf</b> configuration file for the archive in question and determines this mirror’s upstream. It then fetches the upstream’s trace file via HTTP and compares it to the version on disk from the last mirror run, thus learning whether the upstream mirror has updated. If it has, <b>ftpsync</b> is triggered.</p> <h2>EXAMPLE</h2>
<p>Example use in a user crontab:</p>
<p>SHELL=/bin/bash 31 * * * * sleep $(( RANDOM %% 1800 )) &amp;&amp; ./bin/ftpsync-cron</p> <h2>SEE ALSO</h2>
<p><b>ftpsync</b>(1) +</p> <h2>AUTHORS</h2>
<p>Debian mirror team.</p>
