---
title: "update-squidguard(1)"
name: "update-squidguard"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-squidguard/"
description: "update-squidguard – Update script for SquidGuard."
---

<p>update-squidguard – Update script for SquidGuard.</p> <h2>SYNOPSIS</h2>
<pre><code>update-squidguard</code></pre><h2>DESCRIPTION</h2>
<p>This script performs a database rebuild for any blacklists listed in the default Squidguard config file `/etc/squid/squidGuard.conf'. After rebuilding the databases it will reload Squid / Squid3 so that it will make use of the updated lists.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v | --verbose</b></dt> 
<dd>Show some more information and switch on progress bar when updating database.</dd> 
<dt><b>-c | --checkdb</b></dt> 
<dd>Check Berkeley DB version and rebuild full database only if Berkeley DB version have changed. This option should be used after upgrade of squidguard to reduce wasteful wait time.</dd>
</dl> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2003 Ivan E. Moore II</p>
<p>Copyright (c) 2010-2024 Joachim Wiedorn, Germany</p>
<p>This script is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License version 2 can be found in `/usr/share/common-licenses/GPL-2'.</p> <h2>AUTHOR</h2>
<p><b>update-squidguard</b> was written by Ivan E. Moore II and updated by Joachim Wiedorn.</p>
<p>This manual page was written by Joachim Wiedorn &lt;joodebian at joonet.de&gt; for the Debian project (and may be used by others).</p> <h2>SEE ALSO</h2>
<p><b>squidGuard</b>(1), <b>squid</b>(1), <b>sgclean</b>(1), <b>hostbyname</b>(1)</p>
