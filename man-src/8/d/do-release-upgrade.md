---
title: "do-release-upgrade(8)"
name: "do-release-upgrade"
section: "8"
letter: "d"
url: "/docs/linux/man/8-do-release-upgrade/"
description: "do-release-upgrade – upgrade operating system to latest release"
---

<p>do-release-upgrade – upgrade operating system to latest release</p> <h2>SYNOPSIS</h2>
<pre><code>do-release-upgrade [options]</code></pre><h2>DESCRIPTION</h2>
<p>Upgrade the operating system to the latest release from the command-line. This is the preferred command if the machine has no graphic environment or if the machine is to be upgraded over a remote connection.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd> 
<dt><b>-d</b>, <b>--devel-release</b></dt> 
<dd>If using the latest supported release, upgrade to the development release</dd> 
<dt><b>--data-dir</b>=<i>DATA_DIR</i></dt> 
<dd>Directory that contains the data files</dd> 
<dt><b>-p</b>, <b>--proposed</b></dt> 
<dd>Try upgrading to the latest release using the upgrader from Ubuntu-proposed</dd> 
<dt><b>-f</b> FRONTEND, <b>--frontend</b>=<i>FRONTEND</i></dt> 
<dd>Run the specified frontend</dd> 
<dt><b>-c</b>, <b>--check-dist-upgrade-only</b></dt> 
<dd>Check only if a new distribution release is available and report the result via the exit code</dd> 
<dt><b>--allow-third-party</b></dt> 
<dd>Try the upgrade with third party mirrors and repositories enabled instead of commenting them out.</dd>
</dl>
<p><b>-q</b>, <b>--quiet</b></p>
<dl> 
<dt><b>-e</b> ENV, <b>--env</b>=<i>ENV</i></dt> 
<dd>A comma-seprated list of environment variables (e.g. VAR1=VALUE1,VAR2=VALUE2) that should be set during the upgrade.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-update-manager/">update-manager</a></b>(8), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8)</p>
