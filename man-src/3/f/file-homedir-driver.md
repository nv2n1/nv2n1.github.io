---
title: "File::HomeDir::Driver(3)"
name: "file-homedir-driver"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-driver/"
description: "File::HomeDir::Driver – Base class for all File::HomeDir drivers"
---

<p>File::HomeDir::Driver – Base class for all File::HomeDir drivers</p> <h2>DESCRIPTION</h2>
<p>This module is the base class for all File::HomeDir drivers, and must be inherited from to identify a class as a driver.</p>
<p>It is primarily provided as a convenience for this specific identification purpose, as File::HomeDir supports the specification of custom drivers and an &quot;-&gt;isa&quot; check is used during the loading of the driver.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::HomeDir</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2011 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
