---
title: "kgb-ci-report(1)"
name: "kgb-ci-report"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kgb-ci-report/"
description: "kgb-ci-report – put DebCI status of maintained packages on IRC"
---

<p>kgb-ci-report – put DebCI status of maintained packages on IRC</p> <h2>SYNOPSIS</h2>
<pre><code>kgb-ci-report --maintainer email --kgb-config path [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>kgb-ci-report</b> retrieves tha packages with failing CI tests and reports a summary on IRC via <b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1).</p>
<p>The packages are filtered by maintainer email. Intented purpose is invoking it from cron, e.g. daily.</p>
<p>It uses UDD (&lt;https://udd.debian.org&gt;) to get the information about the maintained packages, and &lt;https://ci.debian.net&gt; to fetch their status.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--maintainer</b> <i>email</i></dt> 
 
<dt><b>-m</b> <i>email</i></dt> 
<dd>Maintainer email. <b>Mandatory</b>. If repeated multiple times all packages maintained by any of the emails are considered in the report.</dd> 
<dt><b>--kgb-config</b> <i>path</i></dt> 
<dd>Path to the <b><a href="/docs/linux/man/1-kgb-client/">kgb-client</a></b>(1) configuration. <b>Mandatory</b>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Stop reporting progress and results.</dd> 
<dt><b>--distribution</b> <i>name</i></dt> 
<dd>Set the wanted distribution when retrieving the list of maintained packages. Defaults to &quot;debian&quot;.</dd> 
<dt><b>--release</b> <i>codename</i></dt> 
<dd>Sets the wanted release name when retrieving the list of maintained packages. Defaults to &quot;sid&quot;.</dd> 
<dt><b>--kgb-client</b> <i>path</i></dt> 
<dd>Path to the kgb-client executable. Defaults to &quot;kgb-client&quot;.</dd>
</dl> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>kgb-ci-report was written during the pkg-perl sprint in Barcelona 2015. &lt;https://wiki.debian.org/Sprints/2015/DebianPerlSprint&gt;</p>
<p>Copyright (C) 2015 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
