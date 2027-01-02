---
title: "dh_octave_substvar(1)"
name: "dh_octave_substvar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_octave_substvar/"
description: "dh_octave_substvar – generate substitution variables for an Octave add-on package"
---

<p>dh_octave_substvar – generate substitution variables for an Octave add-on package</p> <h2>SYNOPSIS</h2>
<pre><code>dh_octave_substvar [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_octave_substvar</b> generates the substitution variables &quot;${octave:Depends}&quot;, &quot;${octave:Recommends}&quot;, and &quot;${octave:Upstream-Description}&quot; needed for building an Octave add-on Debian package. It also injects the dependency on the appropriate virtual package octave-abi-N into &quot;${shlibs:Depends}&quot;, for packages that contain *.oct and *.mex, according to the current Octave's API_VERSION.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dh_octave_clean</b>(1), <b>dh_octave_check</b>(1), <b>dh_octave_version</b>(1), <b>dh_octave_changelogs</b>(1), , <b>dh_octave_examples</b>(1)</p>
<p>This program is meant to be used together with debhelper for Debian packages derived from Octave add-on packages. It is recommended to enable it by adding the dh-sequence-octave virtual package to Build-Depends, Build-Depends-Arch or Build-Depends-Indep. This is equivalent to adding dh-octave to the same field and adding --with=octave to the dh sequencer in debian/rules, except that only -arch/-indep/profiled builds are affected. This is also slightly more simple in the most common case.</p> <h2>AUTHOR</h2>
<p>Rafael Laboissière &lt;rafael@debian.org&gt;</p>
