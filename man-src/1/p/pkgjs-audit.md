---
title: "pkgjs-audit(1)"
name: "pkgjs-audit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgjs-audit/"
description: "pkgjs-audit – pkgjs-audit"
---

<p>pkgjs-audit – pkgjs-audit</p> <h2>DESCRIPTION</h2>
<p>Usage: pkgjs-audit &lt;installed-module&gt; # OR # pkgjs-audit <b>-s</b> &lt;module&gt; &lt;version&gt;</p>
<p>Unless <b>-s</b> option is used, pkgjs-audit searches for a pkgjs-lock.json file, if not found, it builds a temporary package-lock.json file using (dev)dependencies. Then it launches a &quot;npm audit&quot; using these files. This permits one to check vulnerabilities in case of bundled package.</p>
<p>If &lt;module&gt; is given, pkgjs-audit uses installed module, else it launch audit using current directory.</p> <h2>OPTIONS</h2>
<p><b>-s</b>: just query npmjs.org registry with a module name and its version</p> <h2>COPYRIGHT</h2>
<p>Copyright © Yadd &lt;yadd@debian.org&gt;</p>
<p>Licensed under GPL-2+ (see <i>/usr/share/common-licenses/GPL-2</i>)</p>
