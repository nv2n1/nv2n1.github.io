---
title: "upgrade-system(8)"
name: "upgrade-system"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upgrade-system/"
description: "upgrade-system – Command for upgrading and sanitizing a Debian system"
---

<p>upgrade-system – Command for upgrading and sanitizing a Debian system</p> <h2>SYNOPSIS</h2>
<pre><code>upgrade-system</code></pre><h2>DESCRIPTION</h2>
<p><b>upgrade-system</b> is an APT front-end that simplifies regular upgrading of Debian systems, only requiring an administrator's intervention whenever updated packages necessitate the configuration of new features.</p>
<p>The command sequentially performs the following operations:</p>
<ul> <li>Synchronize the list of available Debian packages.</li> <li>Upgrade all installed packages to their newest versions.</li> <li>Recursively uninstall all obsolete package dependencies.</li> <li>Clean retrieved archives off the APT cache.</li>
</ul> <h2>ENVIRONMENT</h2>
<p>Setting the <b>FLAUSCH</b> environment variable enables useful advanced system sanitization features. See <b>upgrade-system.conf</b>(5) for more details.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/upgrade-system.conf</i></dt> 

</dl> <h2>AUTHORS</h2>
<p>Copyright © 2004-2026 Martin-Éric Racine &lt;martin-eric.racine@iki.fi&gt; <br/> Copyright © 2004,2012 Christoph Schindler &lt;hop@30hopsmax.at&gt; <br/> Copyright © 2003-2004 Martin Zdrahal &lt;martin.zdrahal@konflux.at&gt;</p> <h2>LICENSE</h2>
<p>SPDX-License-Identifier: GPL-2.0-or-later</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt/">apt</a></b>(8), <b>upgrade-system.conf</b>(5).</p>
