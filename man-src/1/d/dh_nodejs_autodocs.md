---
title: "dh_nodejs_autodocs(1)"
name: "dh_nodejs_autodocs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_nodejs_autodocs/"
description: "dh_nodejs_autodocs – automatically install components doc files"
---

<p>dh_nodejs_autodocs – automatically install components doc files</p> <h2>SYNOPSIS</h2>
<pre><code>  override_dh_installdocs:
      dh_installdocs
      dh_nodejs_autodocs</code></pre><p>For multiple binary packages:</p><pre><code>  override_dh_installdocs:
      dh_installdocs
      dh_nodejs_autodocs node-foo</code></pre><p>Or best:</p><pre><code>  override_dh_installdocs:
      dh_installdocs
      dh_nodejs_autodocs auto_dispatch</code></pre><h2>DESCRIPTION</h2>
<p>dh_nodejs_autodocs automatically install README.md, CONTRIBUTING.md,... for each root component in its &quot;/usr/share/doc/node-name&quot; directory.</p>
<p>If no &quot;debian/*docs&quot; is found, it does the same for the main component.</p> <h3>Multiple binary package</h3>
<ul> <li>If no argument is given, dh_nodejs_autodocs installs the whole auto-selected documentation in the binary package which name starts with &quot;node-&quot;. If none exists or if there is more than one, it fails.</li> <li>If dh_nodejs_autodocs is launched with <b>auto_dispatch</b>, it dispatches auto-selected doc in related binary packages.</li> <li>If dh_nodejs_autodocs is launched with a binary package name, it installs the whole auto-selected doc in it.</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Yadd &lt;yadd@debian.org&gt;</p>
<p>Licensed under GPL-2+ (see /usr/share/common-licenses/GPL-2)</p>
