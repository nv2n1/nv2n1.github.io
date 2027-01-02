---
title: "squidGuard(1)"
name: "squidguard"
section: "1"
letter: "s"
url: "/docs/linux/man/1-squidguard/"
description: "squidGuard – Filter and redirector plugin for Squid and Squid3"
---

<p>squidGuard – Filter and redirector plugin for Squid and Squid3</p> <h2>SYNOPSIS</h2>
<pre><code>squidGuard [-u] [-C block]&gt; [-b] [-t time] [-c file] [-d] [-P] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>squidGuard</b> is flexible and ultra fast filter, redirector and access controller plugin for squid. It lets you define multiple access rules with different restrictions for different user groups on a squid cache. squidGuard uses squid's standard redirector interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>Update .db files from .diff files.</dd> 
<dt><b>-C</b> <i>file</i>|all</dt> 
<dd>Create new .db files from urls/domain files, which are specified in &quot;file&quot;.</dd> 
<dt><b>-b</b></dt> 
<dd>Switch on progress bar when updating the blacklists.</dd> 
<dt><b>-t</b> <i>time</i></dt> 
<dd>Specify startup time in the format: yyyy-mm-ddTHH:MM:SS</dd> 
<dt><b>-c</b> <i>file</i></dt> 
<dd>Load alternate config file.</dd> 
<dt><b>-d</b></dt> 
<dd>Send all errors to stderr.</dd> 
<dt><b>-P</b></dt> 
<dd>Do not go into emergency mode when an error with blacklists is encountered.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version number.</dd> 
<dt><b>-h</b></dt> 
<dd>Show the short help.</dd>
</dl> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 1999 Tele Danmark InterNordia, Oslo, Norway</p>
<p>Copyright (c) 2006-2011 Shalla Secure Services, Gauting, Germany</p>
<p>Copyright (c) 2019-2024 Joachim Wiedorn, Germany</p>
<p>This package is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License version 2 can be found in `/usr/share/common-licenses/GPL-2'.</p> <h2>AUTHOR</h2>
<p><b>squidguard</b> was written by Pål Baltzersen and Lars Erik Håland.</p>
<p>This manual page was written by Joachim Wiedorn &lt;joodebian at joonet.de&gt; for the Debian project (and may be used by others).</p> <h2>SEE ALSO</h2>
<p><b>update-squidguard</b>(1), <b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b>sgclean</b>(1), <b>hostbyname</b>(1)</p>
