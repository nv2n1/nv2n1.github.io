---
title: "gem2deb(1)"
name: "gem2deb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gem2deb/"
description: "gem2deb – converts Rubygems' .gem file into Debian package"
---

<p>gem2deb – converts Rubygems' .gem file into Debian package</p> <h2>SYNOPSIS</h2>
<pre><code>gem2deb [OPTIONS] GEMNAME (to download the gem with gem fetch)
gem2deb [OPTIONS] GEMFILE (to use a local .gem file)</code></pre><h2>DESCRIPTION</h2>
<p><b>gem2deb</b> converts the gem into a Debian source package, and then will attempt to build it. The process is made of several steps.</p>
<p>First, <b>gem2deb</b> converts the gem file to a tar.gz archive containing a metadata.yml file with the Gem specification. This is equivalent to what <b>gem2tgz</b> does.</p>
<p>Then, <b>gem2deb</b> unpacks the tar.gz archive and prepares a Debian source package, guess many of the defaults from the files included in the archive, or the Gem specification. This is equivalent to what <b>dh-make-ruby</b> does. <b>gem2deb</b> cannot determine all parameters for obvious reasons. It is recommended to search for the &quot;FIXME&quot; string in the <i>debian/</i> directory. The generated Debian source package uses <b>dh_ruby</b> to build the package.</p>
<p>Finally, <b>gem2deb</b> tries to build the source and binary packages using <b>dpkg-buildpackage</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--only-tarball</b></dt> 
<dd>Stop after creating the tar.gz archive.</dd> 
<dt><b>-s</b>, <b>--only-source-dir</b></dt> 
<dd>Stop after preparing the Debian source package directory (do not attempt to build the package).</dd> 
<dt><b>-S</b>, <b>--only-debian-source</b></dt> 
<dd>Only build a Debian source package (do not build binary packages).</dd> 
<dt><b>-d</b>, <b>--no-check-builddeps</b></dt> 
<dd>Do not check build dependencies when building the package. Equivalent to the options with the same in <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a>(1)</b>.</dd> 
<dt><b>-p PACKAGE</b>, <b>--package PACKAGE</b></dt> 
<dd>Specify package name (default: ruby-*). Passed to dh-make-ruby. See <b>dh-make-ruby(1)</b>.</dd> 
<dt><b>-g</b>, <b>--git</b></dt> 
<dd>Import the resulting source package, if any, to a git repository under the current directory. The git repository will be named after the source package (i.e. it is influenced by <b>--package</b>). <p>Note that <b>--only-tarball</b> or <b>--only-source-dir</b> will prevent this, since they make <b>gem2deb</b> stop early.</p> <p>The import uses <b>gbp import-dsc --pristine-tar</b> (see <b>gbp-import-dsc(1)</b>), and thus <i>git-buildpackage</i> and <b>pristine-tar</b> need to be installed for this to work.</p> </dd> 
<dt><b>--purge</b></dt> 
<dd>After building the package, remove all files files that were produced by gem2deb. This includes source tarballs, Debian package artifacts (.dsc, .deb, .changes etc), and even the source directory. This is useful for example when used in conjunction with <b>--git</b>.</dd> 
<dt><b>--no-wnpp-check</b></dt> 
<dd>Prevents <b>dh-make-ruby</b> to check wnpp reports to get the number of a possible ITP (intend to package) bug report. By default, <b>dh-make-ruby</b> does check these reports, which requires an Internet access.</dd> 
<dt><b>-o</b>, <b>--offline</b></dt> 
<dd>Prevents <b>dh-make-ruby</b> from accessing the internet at all.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays <b>gem2deb</b> usage information.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays <b>gem2deb</b> version information.</dd>
</dl> <h2>HOW THE .GEM -&gt; .TGZ CONVERSION WORKS</h2>
<p>A gem named <i>mygem-0.1.0.gem</i> is converted in a tarball with (approximately) the following steps:</p>

<pre>  mkdir mygem-0.1.0
  cd mygem-0.1.0
  tar xfm /absolute/path/to/mygem-0.1.0.gem
  tar xzfm data.tar.gz
  zcat metadata.gz &gt; metadata.yml
  rm -f data.tar.gz metadata.gz
  cd ..
  tar czf mygem-0.1.0.tar.gz mygem-0.1.0
  rm -rf mygem-0.1.0
</pre>
<p>The generated tarball has the following properties:</p>
<dl> 
<dt>Files</dt> 
<dd>It contains all the files the gem contains.</dd> 
<dt>Metadata</dt> 
<dd>It contains the gem metadata in a file named ``metadata.yml`` inside the <i>mygem-0.1.0</i> directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dh_ruby</b>(1)</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>Copyright (c) 2011, Lucas Nussbaum &lt;lucas@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
