---
title: "cdist-type__apt_pin(7)"
name: "cdist-type__apt_pin"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_pin/"
description: "cdist-type__apt_pin – Manage apt pinning rules"
---

<p>cdist-type__apt_pin – Manage apt pinning rules</p> <h2>DESCRIPTION</h2>
<p>Adds/removes/edits rules to pin some packages to a specific distribution. Useful if using multiple debian repositories at the same time. (Useful, if one wants to use a few specific packages from backports or perhaps Debain testing... or even sid.)</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>distribution</b></dt> 
<dd>Specifies what distribution the package should be pinned to. Accepts both codenames (buster/bullseye/sid) and suite names (stable/testing/...).</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>package</b></dt> 
<dd>Package name, glob or regular expression to match (multiple) packages. If not specified <i>__object_id</i> is used.</dd> 
<dt><b>priority</b></dt> 
<dd>The priority value to assign to matching packages. Deafults to 500. (To match the default target distro's priority)</dd> 
<dt><b>state</b></dt> 
<dd>Will be passed to underlying <i>__file</i> type; see there for valid values and defaults.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Add the bullseye repo to buster, but do not install any packages by default,
# only if explicitely asked for (-1 means &quot;never&quot; for apt)
 __apt_pin bullseye-default \
    --package &quot;*&quot; \
    --distribution bullseye \
    --priority -1
 require=&quot;__apt_pin/bullseye-default&quot; __apt_source bullseye \
    --uri http://deb.debian.org/debian/ \
    --distribution bullseye \
    --component main
 __apt_pin foo --package &quot;foo foo-*&quot; --distribution bullseye
 __foo # Assuming, this installs the `foo` package internally
 __package foo-plugin-extras # Assuming we also need some extra stuff
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5) <b>cdist-type__apt_source</b>(7) <b>cdist-type__apt_backports</b>(7) <b>cdist-type__file</b>(7)</p> <h2>AUTHORS</h2>
<p>Daniel Fancsali &lt;&lt;fancsali@gmail.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2021 Daniel Fancsali. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
