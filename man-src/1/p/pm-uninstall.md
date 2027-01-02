---
title: "pm-uninstall(1)"
name: "pm-uninstall"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pm-uninstall/"
description: "pm-uninstall – pmuninstall is a fast module uninstaller."
---

<pre>  pm-uninstall - Uninstall modules
</pre> <h2>SYNOPSIS</h2>
<pre><code>  pm-uninstall [options] Module ...
  options:
      -v,--verbose                  Turns on chatty output
      -f,--force                    Uninstalls without prompts
      -c,--checkdeps                Check dependencies (defaults to on)
      -n,--no-checkdeps             Don't check dependencies
      -q,--quiet                    Suppress some messages
      -h,--help                     This help message
      -V,--version                  Show version
      -l,--local-lib                Additional module path
      -L,--local-lib-contained      Additional module path (don't include non-core modules)</code></pre><h2>DESCRIPTION</h2>
<p>pmuninstall is a fast module uninstaller. It reads installed files lists from *.packlist files (generated when installing modules using e.g. cpanminus) and deletes them.</p>
<p>Note that it won't attempt to uninstall modules installed by Debian packages.</p>
