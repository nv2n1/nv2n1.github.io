---
title: "locale-gen(8)"
name: "locale-gen"
section: "8"
letter: "l"
url: "/docs/linux/man/8-locale-gen/"
description: "locale-gen – generate localisation files from templates"
---

<p><code>locale-gen</code> – generate localisation files from templates</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>locale-gen</code></td> <td>[<code>--keep-existing</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>As compiled locales are large, only templates are distributed in the default <b>locales</b> package, and only the desired locales are compiled on the target system.</p>
<p>After selecting the locales into /etc/locale.gen (via <code>dpkg</code> package configuration, for example), <code>locale-gen</code> is run to compile them via <a href="/docs/linux/man/1-localedef/">localedef</a>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--keep-existing</code></dt> 
<dd>Do not remove /usr/lib/locale/locale-archive, only compiling new locales.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/locale.gen</dt> 
<dd>Whitespace-separated newline-delimited <var>locale charset</var> list of locales to build with <code>#</code> start-of-line comments.</dd>
</dl>
<dl> 
<dt>/var/lib/locales/supported.d</dt> 
<dd>A directory containing locale.gen snippets provided by language-pack packages. Do not edit these manually, they will be overwritten on package upgrades.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-locale/">locale</a>(1), <a href="/docs/linux/man/1-localedef/">localedef</a>(1), <a href="/docs/linux/man/5-locale-gen/">locale.gen</a>(5)</p>
<p>/usr/share/i18n/SUPPORTED (/usr/local/share/i18n/SUPPORTED) — list of all supported locales on the current system.</p>
<p>The <b>locales-all</b> package, which contains all supported locales in compiled form.</p>
