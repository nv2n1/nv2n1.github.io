---
title: "sgclean(1)"
name: "sgclean"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgclean/"
description: "sgclean – Removing redundant entries in blacklists"
---

<p>sgclean – Removing redundant entries in blacklists</p> <h2>SYNOPSIS</h2>
<pre><code>sgclean configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>sgclean</b> removes redundant entries in domain files and urls files.</p>
<p><b>sgclean</b> always need explicit the `configfile' i.e. `/etc/squidguard/squidGuard.conf'.</p>
<p>Although <b>sgclean</b> makes a backup of the old files, it's always a good idea to make your own backup before running the program.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 1999 Lars Erik Håland</p>
<p>This script is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License version 2 can be found in `/usr/share/common-licenses/GPL-2'.</p> <h2>AUTHOR</h2>
<p><b>sgclean</b> was written by Lars Erik Håland.</p>
<p>This manual page was written by Joachim Wiedorn &lt;joodebian at joonet.de&gt; for the Debian project (and may be used by others).</p> <h2>SEE ALSO</h2>
<p><b>squidGuard</b>(1), <b>update-squidguard</b>(1)</p>
