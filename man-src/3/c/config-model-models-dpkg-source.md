---
title: "Config::Model::models::Dpkg::Source(3)"
name: "config-model-models-dpkg-source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-source/"
description: "Config::Model::models::Dpkg::Source – Configuration class Dpkg::Source"
---

<p>Config::Model::models::Dpkg::Source – Configuration class Dpkg::Source</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Model of files found under debian/source directory. See dpkg-source for details.</p> <h2>Elements</h2> <h3>format - source package format</h3>
<p>Specifies the format of the source package. A missing format implies a '1.0' source format. <i> Mandatory. Type enum. choice: '1.0', '2.0', '3.0 (native)', '3.0 (quilt)', '3.0 (custom)', '3.0 (git)', '3.0 (bzr)'. </i></p>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'1.0'</dt> 
<dd>A source package in this format consists either of a .orig.tar.gz associated to a .diff.gz or a single .tar.gz (in that case the package is said to be native).</dd> 
<dt>'2.0'</dt> 
<dd>was the first specification of a new-generation source package format. This format is not recommended for wide-spread usage, the format &quot;3.0 (quilt)&quot; replaces it.</dd> 
<dt>'3.0 (bzr)'</dt> 
<dd>This format is experimental. It generates a single tarball containing the bzr repository.</dd> 
<dt>'3.0 (custom)'</dt> 
<dd>This format is particular. It doesn't represent a real source package format but can be used to create source packages with arbitrary files.</dd> 
<dt>'3.0 (git)'</dt> 
<dd>This format is experimental. A source package in this format consists of a single bundle of a git repository .git to hold the source of a package. There may also be a .git shallow file listing revisions for a shallow git clone.</dd> 
<dt>'3.0 (native)'</dt> 
<dd>extension of the native package format as defined in the 1.0 format.</dd> 
<dt>'3.0 (quilt)'</dt> 
<dd>A source package in this format contains at least an original tarball (.orig.tar.ext where ext can be gz, bz2, lzma and xz) and a debian tarball (.debian.tar.ext). It can also contain additional original tarballs (.orig-component.tar.ext).</dd>
</dl> <h3>options</h3>
<p>Source options as described in dpkg-source <i> Optional. Type node of class Dpkg::Source::Options . </i></p> <h3>lintian-overrides</h3>
<p>Contains the lintian overrides parameters from all lintian overrides files contained in &quot;debian/*lintian-overrides&quot;.</p>
<p>plain &quot;lintian-overrides&quot; is contained in &quot;.&quot; element.</p>
<p>Other files are contained in basename element.</p>
<p>For instance, &quot;debian/foo.lintian-overrides&quot; is contained in &quot;foo&quot; element.</p>
<p>Unknown lintian tags trigger a warning.</p>
<p><i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::Source::Options</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
