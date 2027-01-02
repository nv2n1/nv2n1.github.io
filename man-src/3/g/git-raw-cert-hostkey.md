---
title: "Git::Raw::Cert::HostKey(3)"
name: "git-raw-cert-hostkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-cert-hostkey/"
description: "Git::Raw::Cert::HostKey – Git hostkey class"
---

<p>Git::Raw::Cert::HostKey – Git hostkey class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Cert::HostKey object represents a hostkey.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>ssh_types( )</h3>
<p>List of hostkey types, valid values include &quot;md5&quot; and/or &quot;sha1&quot;.</p> <h3>sha1( )</h3>
<p>SHA-1 hostkey hash or &quot;undef&quot; if not available.</p> <h3>md5( )</h3>
<p>MD5 hostkey hash or &quot;undef&quot; if not available.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
