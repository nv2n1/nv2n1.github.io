---
title: "update-ieee-data(8)"
name: "update-ieee-data"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-ieee-data/"
description: "update-ieee-data – update data files from IEEE Standards Association such as the OUI and IAB lists"
---

<p>update-ieee-data – update data files from IEEE Standards Association such as the OUI and IAB lists</p>
 <h2>SYNOPSIS</h2>
<pre><code>update-ieee-data</code></pre><h2>DESCRIPTION</h2>
<p><b>update-ieee-data</b> fetches the current version of the OUI and IAB lists from IEEE Standards Association and installs it, if the installed versions is older than 5 days.</p>
<p>This utility requires curl, wget or libwww-perl to be installed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-q</dt> 
<dd>Be quiet. Do not output messages.</dd> 
<dt>-f</dt> 
<dd>Force the update, even if the file is newer than 5 days.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/lib/ieee-data</b></dt> 
<dd>Directory with the updated listings.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Filippo Giunchedi &lt;filippo@debian.org&gt; and Luciano Bello &lt;luciano@debian.org&gt;.</p>
