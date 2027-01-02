---
title: "dh_octave_make(1)"
name: "dh_octave_make"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_octave_make/"
description: "dh_octave_make – generate a Debian package from the sources of an Octave add-on package"
---

<p>dh_octave_make – generate a Debian package from the sources of an Octave add-on package</p> <h2>SYNOPSIS</h2>
<pre><code>dh_octave_make</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_octave_make</b> is a helper script for generating a first version of a Debian package for an Octave add-on package. The command should be launched from the top directory of the unpacked sources of an Octave add-on package. A file called <i>DESCRIPTION</i> must be present, from which information about the package is gathered. The following files are generated with sensible contents, although they need further editing:</p>
<dl> 
<dt>debian/changelog</dt> 
 
<dt>debian/control</dt> 
 
<dt>debian/copyright</dt> 
 
<dt>debian/rules</dt> 
 
<dt>debian/source/format</dt> 
 
<dt>debian/upstream/metadata</dt> 
 
<dt>debian/watch</dt> 
 
<dt>debian/gbp.conf</dt> 
 
<dt>debian/.gitignore</dt> 
<dd>#item debian/salsa-ci.yml</dd>
</dl>
<p>The files above are only created if they do not exist yet. This allows the use of <b>dh_octave_make</b> for updating an already debianized source tree.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variables <b>DEBFULLNAME</b> and <b>DEBEMAIL</b> are used for generating the identity of the developer, which will appear in <i>debian/changelog</i> and <i>debian/copyright</i>. If they do not exist, <b>FULLNAME</b> and <b>EMAIL</b> are used instead.</p> <h2>DISCLAIMER</h2>
<p><b>dh_octave_make</b> is distributed in the hope that it will be useful, but <b>without any warranty</b>; without even the implied warranty of <b>merchantability</b> or <b>fitness for a particular purpose</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012, 2017-2021 Rafael Laboissière</p>
<p>This script is free software; you can redistribute it and/or modify it under the terms of the GNU GPL, v3 or later.</p> <h2>AUTHOR</h2>
<p>Rafael Laboissière &lt;rafael@debian.org&gt;</p>
