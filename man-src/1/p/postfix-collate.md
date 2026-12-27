---
title: "postfix-collate(1)"
name: "postfix-collate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postfix-collate/"
description: "This script, by Viktor Dukhovni, untangles a Postfix logfile and groups the records one \"session\" at a time based on queue ID and process ID information. From auxiliary/collate/collate.pl."
---

<p>This script, by Viktor Dukhovni, untangles a Postfix logfile and groups the records one &quot;session&quot; at a time based on queue ID and process ID information. From auxiliary/collate/collate.pl.</p><p>Records from different sessions are separated by an empty line. Such text is easy to process with $/=&quot;&quot; in perl, or RS=&quot;&quot; in awk.</p>
<p>Usage: postfix-collate file...</p>
<p>It reads standard input when no file is specified.</p>
