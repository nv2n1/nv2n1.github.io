---
title: "Git::Raw::Odb(3)"
name: "git-raw-odb"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-odb/"
description: "Git::Raw::Odb – Git object database class"
---

<p>Git::Raw::Odb – Git object database class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Odb represents a git object database.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Create a new object database.</p> <h3>open( $directory )</h3>
<p>Create a new object database and automatically add the two default backends. $directory should be the path to the 'objects' directory.</p> <h3>backend_count( )</h3>
<p>Get the number of ODB backend objects.</p> <h3>refresh( )</h3>
<p>Refresh the object database to load newly added files. If the object databases have changed on disk while the library is running, this function will force a reload of the underlying indexes. Use this method when you're confident that an external application has tampered with the ODB.</p> <h3>foreach( $repo, $callback )</h3>
<p>Run $callback for every object available in the database. The callback receives a single argument, the OID of the object. A non-zero return value will terminate the loop.</p> <h3>add_backend( $backend, $priority )</h3>
<p>Add a custom backend to the ODB. The backends are checked in relative ordering, based on the value of $priority.</p> <h3>add_alternate( $backend, $priority )</h3>
<p>Add an alternate custom backend to the ODB. Alternate backends are always checked for objects after all the main backends have been exhausted. Writing is disabled on alternate backends.</p> <h3>read( $id )</h3>
<p>Read an object from the database. Returns a Git::Raw::Odb::Object or &quot;undef&quot; if the object does not exist.</p> <h3>write( $data, type )</h3>
<p>Write an object directly to the database. Returns the OID of the object. $type should be one of the values as defines in the constants section of Git::Raw::Object.</p> <h3>hash( $data, $type )</h3>
<p>Determine the object-ID (sha1 hash) of $data. $type should be one of the values as defined in the constants section of Git::Raw::Object.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
