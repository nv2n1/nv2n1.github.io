---
title: "dh_computeautosubstvars(1)"
name: "dh_computeautosubstvars"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_computeautosubstvars/"
description: "dh_computeautosubstvars – compute substvars relevant to most packages"
---

<p>dh_computeautosubstvars – compute substvars relevant to most packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_computeautosubstvars [debhelper options] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_computeautosubstvars</b> is a debhelper program that is responsible for computing substvars relevant to most packages. It needs to be run before <b>dh_gencontrol</b> but after all the content has been added into the package staging directory (<b>debian/</b><b><i>package</i></b><b>/</b>).</p>
<p>Note that this command generally assumes compat 14 or later where <b>dh_gencontrol</b> will apply relationship substvars automatically. It can be used in older compat levels but the substvars will not be used automatically in that case.</p> <h2>OPTIONS</h2>
<p>This helper only accepts standard <b>debhelper</b> options. Please refer to <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) for these.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p>
