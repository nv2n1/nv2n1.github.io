---
title: "update-locale(8)"
name: "update-locale"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-locale/"
description: "update-locale – Modify global locale settings"
---

<p>update-locale – Modify global locale settings</p> <h2>SYNTAX</h2>
<p>update-locale [<i>OPTIONS</i>] [<i>var</i>=<i>locale</i> | <i>var</i>] [...]</p> <h2>DESCRIPTION</h2>
<p>This program can be called by maintainer scripts when Debian packages are installed or removed, it updates the <i>/etc/locale.conf</i> file to reflect changes in system configuration related to global locale settings. When variables have no value assigned, they are removed from the locale file. Some basic checks are performed to ensure that requested settings are valid.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display an help message and exit.</dd> 
<dt><b>--reset</b></dt> 
<dd>Variables which are not set on command-line are cleared out.</dd> 
<dt><b>--locale-file</b><i> FILE</i></dt> 
<dd>Define file containing locale variables. (Default: <i>/etc/locale.conf</i>)</dd> 
<dt><b>--no-checks</b></dt> 
<dd>Do not perform sanity checks on locale variables.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>The command
<b>        update-locale LANG=en_CA.UTF-8 LANGUAGE</b>
sets <b>LANG</b> to <b>en_CA.UTF-8</b> and removes definitions for <b>LANGUAGE</b>.</pre> <h2>FILES</h2>
<dl> 
<dt><i>/etc/locale.conf</i></dt> 
<dd>File where global locale settings are stored.</dd>
</dl> <h2>AUTHOR</h2>
<p>Denis Barbier &lt;barbier@linuxfr.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-locale-gen/">locale-gen</a></b>(8), <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1)</p>
