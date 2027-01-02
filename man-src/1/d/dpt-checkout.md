---
title: "dpt-checkout(1)"
name: "dpt-checkout"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-checkout/"
description: "dpt-checkout – work on a pkg-perl package"
---

<p>dpt-checkout – work on a pkg-perl package</p> <h2>SYNOPSIS</h2>
<p>dpt checkout package-name [package-name ...]</p><p>dpt co package-name [package-name ...]</p><h2>DESCRIPTION</h2>
<p><b>dpt checkout</b> checks out a working copy for the packaging of a given package.</p>
<p>If you use <b>dpt-shell-lib</b>(1), <b>dpt checkout</b> even puts you in the directory of working copy if you checked out only one source package.</p>
<p>If the package directory exists, the clone is updated by calling <b>gbp-pull</b>(1). If it doesn't exist, it is cloned off pkg-perl git repositories via <b>gbp-clone</b>(1).</p>
<p>If there is an upstream repository information in <i>debian/upstream/metadata</i>, <b>dpt-upstreamvcs</b>(1) is invoked to add it as a Git remote.</p>
<p><b>dpt co</b> is an alias for <b>dpt checkout</b>.</p> <h2>CONFIGURATION</h2>
<p><b>dpt checkout</b> uses the &quot;DPT_PACKAGES&quot; environment variable. If &quot;DPT_PACKAGES&quot; is not defined, the current working directory is used.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright 2013-2025 gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2013, 2014 Damyan Ivanov dmn@debian.org</dt> 
 
<dt>Copyright 2013 Axel Beckert abe@debian.org</dt> 

</dl>
<p>This program is free software, licensed under the same terms as perl.</p>
