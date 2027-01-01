---
title: "App::Licensecheck(3)"
name: "app-licensecheck"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-licensecheck/"
description: "App::Licensecheck – functions for a simple license checker for source files"
---

<p>App::Licensecheck – functions for a simple license checker for source files</p> <h2>VERSION</h2>
<p>Version v3.3.9</p> <h2>SYNOPSIS</h2>
<pre><code>    use Path::Tiny;
    use App::Licensecheck;
    my $tempfile = Path::Tiny-&gt;tempfile;
    $tempfile-&gt;spew(&lt;&lt;EOF);
# Dummy file simply stating some copyright and license.
# Copyright (C) 2020, 2022  Foo Bar.
#
# This file is licensed under version 2 or later of the GPL.
EOF
    my $app = App::Licensecheck-&gt;new( top_lines =&gt; 0 );  # Parse whole files
    my @output = $app-&gt;parse($tempfile);
    my $license    = $output[0];  # =&gt; is "GPL-2.0-or-later"
    my $copyrights = $output[1];  # =&gt; is "2020, 2022 Foo Bar."</code></pre><h2>DESCRIPTION</h2>
<p>App::Licensecheck is the core of licensecheck script to check for licenses of source files. See the script for casual usage.</p> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This program is based on the script &quot;licensecheck&quot; from the KDE SDK, originally introduced by Stefan Westerfeld &quot;&lt;stefan@space.twc.de&gt;&quot;.</p>

<pre>  Copyright © 2007, 2008 Adam D. Barratt
  Copyright © 2012 Francesco Poli
  Copyright © 2016-2022 Jonas Smedegaard
  Copyright © 2017-2022 Purism SPC
</pre>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
