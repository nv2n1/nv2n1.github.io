---
title: "dh_nodejs_build_debug_package(1)"
name: "dh_nodejs_build_debug_package"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_nodejs_build_debug_package/"
description: "dh_nodejs_build_debug_package – automatically move sourcemap files into a separate debug package."
---

<p>dh_nodejs_build_debug_package – automatically move sourcemap files into a separate debug package.</p> <h2>SYNOPSIS</h2>
<pre><code>  override_dh_install:
      dh_install
      dh_nodejs_build_debug_package node-foo-debug</code></pre><p>With custom regex (example to move typescript declarations):</p><pre><code>  override_dh_install:
      dh_install
      dh_nodejs_build_debug_package node-types-foo '^.*\.d\.ts$'</code></pre><h2>DESCRIPTION</h2>
<p>dh_nodejs_build_debug_package automatically move sourcemap files from all packages into a separate debug package. To be used when package size is too big.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Yadd &lt;yadd@debian.org&gt;</p>
<p>Licensed under GPL-2+ (see /usr/share/common-licenses/GPL-2)</p>
