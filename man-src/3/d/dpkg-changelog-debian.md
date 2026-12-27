---
title: "Dpkg::Changelog::Debian(3)"
name: "dpkg-changelog-debian"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-changelog-debian/"
description: "Dpkg::Changelog::Debian – parse Debian changelogs"
---

<p>Dpkg::Changelog::Debian – parse Debian changelogs</p> <h2>DESCRIPTION</h2>
<p>This class represents a Debian changelog file as an array of changelog entries (Dpkg::Changelog::Entry::Debian). It implements the generic interface Dpkg::Changelog. Only methods specific to this implementation are described below, the rest are inherited.</p>
<p>Dpkg::Changelog::Debian parses Debian changelogs as described in <b><a href="/docs/linux/man/5-deb-changelog/">deb-changelog</a></b>(5).</p>
<p>The parser tries to ignore most cruft like # or /* */ style comments, RCS keywords, Vim modelines, Emacs local variables and stuff from older changelogs with other formats at the end of the file. NOTE: most of these are ignored silently currently, there is no parser error issued for them. This should become configurable in the future.</p> <h2>METHODS</h2>
<dl> 
<dt>$count = $c-&gt;parse($fh, $description)</dt> 
<dd>Read the filehandle and parse a Debian changelog in it, to store the entries as an array of Dpkg::Changelog::Entry::Debian objects. Any previous entries in the object are reset before parsing new data. <p>Returns the number of changelog entries that have been parsed with success.</p> </dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p> <h2>SEE ALSO</h2>
<p>Dpkg::Changelog.</p>
