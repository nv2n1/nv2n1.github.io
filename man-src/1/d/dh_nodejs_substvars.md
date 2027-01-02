---
title: "dh_nodejs_substvars(1)"
name: "dh_nodejs_substvars"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_nodejs_substvars/"
description: "dh_nodejs_substvars – automatically calculates ${package::Version} substitution variable"
---

<p>dh_nodejs_substvars – automatically calculates ${package::Version} substitution variable</p> <h2>SYNOPSIS</h2>
<p>Use result in "debian/control":</p><pre><code>  Source: node-jest
  Build-Depends: debhelper-compat (= 13)
   , dh-sequence-nodejs (&gt;= 0.14.5~)
  
  Package: jest
  Provides: ${jest:Provides}
  
  Package: node-jest-debbundle
  Provides: ${nodeJestDebbundle:Version}</code></pre><h2>DESCRIPTION</h2>
<p>dh-sequence-nodejs automatically adds dh_nodejs_substvars after dh_install step when source package provides several binary packages.</p>
<p>This tools dispatches &quot;${nodejs:Provides}&quot; values in the good package, looking at real content.</p> <h2>SEE ALSO</h2>
<p><b>dh-sequence-nodejs</b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Yadd &lt;yadd@debian.org&gt;</p>
<p>Licensed under GPL-2+ (see /usr/share/common-licenses/GPL-2)</p>
