---
title: "gen-ruby-trans-pkgs(1)"
name: "gen-ruby-trans-pkgs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gen-ruby-trans-pkgs/"
description: "gen-ruby-trans-pkgs – generate ruby transitional packages"
---

<p>gen-ruby-trans-pkgs – generate ruby transitional packages</p> <h2>SYNOPSIS</h2>
<pre><code>gen-ruby-trans-pkgs SOURCE_PKG_TO_REPLACE</code></pre><h2>DESCRIPTION</h2>
<p><b>gen-ruby-trans-pkgs</b> reads debian/control, debian/changelog, and the output of apt-cache showsrc <i>SOURCE_PKG_TO_REPLACE</i>, and generates debian/control snippets to add transitional packages.</p> <h2>SEE ALSO</h2>
<p><b>gem2deb</b>(1)</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>Copyright (c) 2011, Lucas Nussbaum &lt;lucas@debian.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
