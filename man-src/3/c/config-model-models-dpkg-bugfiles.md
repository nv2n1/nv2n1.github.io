---
title: "Config::Model::models::Dpkg::BugFiles(3)"
name: "config-model-models-dpkg-bugfiles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-bugfiles/"
description: "Config::Model::models::Dpkg::BugFiles – Configuration class Dpkg::BugFiles"
---

<p>Config::Model::models::Dpkg::BugFiles – Configuration class Dpkg::BugFiles</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>bug-control</h3>
<p>contains some directions for the bug reporting tool. See <b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1) &lt;https://manpages.debian.org/jessie/debhelper/dh_bugfiles.1&gt; man page. <i> Optional. Type node of class Dpkg::BugFiles::Control . </i></p> <h3>bug-script</h3>
<p>script to be run by the bug reporting program for generating a bug report template. See <b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1) &lt;https://manpages.debian.org/jessie/debhelper/dh_bugfiles.1&gt; man page. <i> Optional. Type string. </i></p> <h3>bug-presubj</h3>
<p>The contents of this file are displayed to the user by the bug reporting tool before allowing the user to write a bug report on the package to the Debian Bug Tracking System. See <b><a href="/docs/linux/man/1-dh_bugfiles/">dh_bugfiles</a></b>(1) &lt;https://manpages.debian.org/jessie/debhelper/dh_bugfiles.1&gt; man page. <i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::BugFiles::Control</li>
</ul>
