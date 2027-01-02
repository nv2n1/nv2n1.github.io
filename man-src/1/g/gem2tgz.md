---
title: "gem2tgz(1)"
name: "gem2tgz"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gem2tgz/"
description: "gem2tgz – converts Rubygems' .gem file into tarballs"
---

<p>gem2tgz – converts Rubygems' .gem file into tarballs</p> <h2>SYNOPSIS</h2>
<pre><code>gem2tgz [OPTIONS] GEMNAME [TARBALL] (to download the gem with gem fetch)
gem2tgz [OPTIONS] GEMFILE [TARBALL] (to use a local .gem file)</code></pre><h2>DESCRIPTION</h2>
<p><b>gem2tgz</b> will convert the .gem file <i>GEM</i> into a tarball named <i>TARBALL</i>. If <i>TARBALL</i> is omitted, <b>gem2tgz</b> will try to guess the filename for the tarball by taking <i>GEM</i> and replacing '.gem' with '.tar.gz'.</p> <h2>SEE ALSO</h2>
<p><b>gem2deb</b>(1)</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>Copyright (c) 2010, Antonio Terceiro &lt;terceiro@softwarelivre.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
