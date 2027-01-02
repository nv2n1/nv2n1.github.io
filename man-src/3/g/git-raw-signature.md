---
title: "Git::Raw::Signature(3)"
name: "git-raw-signature"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-signature/"
description: "Git::Raw::Signature – Git signature class"
---

<p>Git::Raw::Signature – Git signature class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Signature represents the signature of an action.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( $name, $email, $time, $offset )</h3>
<p>Create a new signature.</p> <h3>now( $name, $email )</h3>
<p>Create a new signature with a timestamp of 'now'.</p> <h3>default( $repo )</h3>
<p>Create a new signature with default user and a timestamp of 'now'. This looks up the &quot;user.name&quot; and &quot;user.email&quot; from the configuration.</p> <h3>name( )</h3>
<p>Retrieve the name associated with the signature.</p> <h3>email( )</h3>
<p>Retrieve the email associated with the signature.</p> <h3>time( )</h3>
<p>Retrieve the time of the signature.</p> <h3>offset( )</h3>
<p>Retrieve the time offset (in minutes) of the signature.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
