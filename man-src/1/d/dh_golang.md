---
title: "dh_golang(1)"
name: "dh_golang"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_golang/"
description: "dh_golang – Generates Static-Built-Using substvar for Go programs"
---

<p>dh_golang – Generates Static-Built-Using substvar for Go programs</p> <h2>SYNOPSIS</h2>
<pre><code>dh_golang [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_golang</b> is a debhelper program which adds the misc:Static-Built-Using substvar based on the dependencies of the package being built. It uses go list to determine the packages imported and dpkg-query to find the source package and version that provided that package.</p>
<p><b>dh_golang</b> started out in 2013 by generating the misc:Built-Using substvar, but it was clarified Debian Policy in 2017 that the Built-Using field was intended only for license-required dependencies, hence the switch to the new Static-Built-Using field in 2022.</p>
<p>For backward compatibility, <b>dh_golang</b> will continue to generate the misc:Built-Using substvar until all Go packages have transitioned to misc:Static-Built-Using.</p> <h2>NOTES</h2>
<p>The best way to invoke <b>dh_golang</b> is by adding <b>dh-sequence-golang</b> to the package build dependencies and using <b>dh</b> or by using <b>dh --with=golang</b>.</p> <h2>SEE ALSO</h2>
<p><b>Debian::Debhelper::Buildsystem::golang</b>(3pm), <b>dh-make-golang</b>(1), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Michael Stapelberg &lt;stapelberg@debian.org&gt;</dt> 
 
<dt>Debian Go Packaging Team &lt;team+pkg-go@tracker.debian.org&gt;</dt> 

</dl>
