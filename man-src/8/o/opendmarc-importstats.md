---
title: "opendmarc-importstats(8)"
name: "opendmarc-importstats"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opendmarc-importstats/"
description: "opendmarc-importstats – import OpenDMARC statistics/history data"
---

<p><b>opendmarc-importstats</b> - import OpenDMARC statistics/history data</p> <h2>SYNOPSIS</h2>
<pre><code>opendmarc-importstats</code></pre><h2>DESCRIPTION</h2>
<p><b>opendmarc-importstats</b> is a fairly trivial shell script, typically executed by <i><a href="/docs/linux/man/8-cron/">cron</a>(8),</i> that rotates an OpenDMARC statistics/history data file to a unique filename and then attempts to import it to a local database for later processing by executing <i>opendmarc-import(8).</i> On successful import, the unique file is removed; on failure, the script executes <i><a href="/docs/linux/man/1-ls/">ls</a>(1)</i> on the file and exits without removing the unique file. The intent of this last step is to cause <i>cron</i> to generate a message to a responsible party so that the failure will be investigated.</p> <h2>VERSION</h2>
<p>This man page covers the version of <i>opendmarc-importstats</i> that shipped with version 1.4.2 of <i>OpenDMARC.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-cron/">cron</a>(8),</i> <i>opendmarc(8),</i> <i>opendmarc-import(8)</i></p>
