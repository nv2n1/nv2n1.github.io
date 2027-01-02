---
title: "dh-make-ruby(1)"
name: "dh-make-ruby"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-make-ruby/"
description: "dh-make-ruby – build Debian source package from Ruby library"
---

<p>dh-make-ruby – build Debian source package from Ruby library</p> <h2>USAGE</h2>
<p><b>dh-make-ruby</b> [<i>OPTIONS</i>] [<i>TARBALL</i>|<i>DIRECTORY</i>]</p> <h2>DESCRIPTION</h2>
<p><b>dh-make-ruby</b> will create a basic Debian source package from a tarball named <i>TARBALL</i> generated with <b>gem2tgz</b>, or from a <i>DIRECTORY</i> containing Ruby code and metadata in a .gemspec file. If no argument is specified, <b>dh-make-ruby</b> will build a Debian source package from the current directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p PACKAGE</b>, <b>--package PACKAGE</b></dt> 
<dd>Uses PACKAGE as package name. By default, new packages will be named as ruby-$gem, where $gem is the upstream name. If the package is mainly used as a library, then it should use the default. On the other hand, if the packages is mainly used as an application, then you should drop the ruby- prefix by using this option an explicit package u.</dd> 
<dt><b>-w</b>, <b>--overwrite</b></dt> 
<dd>Overwrites packaging files that already exists but would be created by dh-make-ruby if they didn't. Exception: <i>debian/copyright</i> is never touched.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays the help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd> 
<dt><b>--no-wnpp-check</b></dt> 
<dd>Prevents <b>dh-make-ruby</b> to check wnpp reports to get the number of a possible ITP (intend to package) bug report. By default, <b>dh-make-ruby</b> does check these reports, which requires an Internet access.</dd> 
<dt><b>--no-dependencies</b></dt> 
<dd>Skips the dependency detection based on Rubygems and APT metadata. You should usually not do this, unless you know what you are doing.</dd> 
<dt><b>-o</b>, <b>--offline</b></dt> 
<dd>Prevents <b>dh-make-ruby</b> from accessing the internet at all.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gem2deb</b>(1), <b>dh_ruby</b>(1)</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>Copyright (c) 2011, Lucas Nussbaum &lt;lucas@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
