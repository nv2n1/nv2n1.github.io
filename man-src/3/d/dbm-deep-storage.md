---
title: "DBM::Deep::Storage(3)"
name: "dbm-deep-storage"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep-storage/"
description: "DBM::Deep::Storage – abstract base class for storage"
---

<p>DBM::Deep::Storage – abstract base class for storage</p> <h3><b>flush()</b></h3>
<p>This flushes the filehandle. This takes no parameters and returns nothing.</p> <h3><b>is_writable()</b></h3>
<p>This takes no parameters. It returns a boolean saying if this filehandle is writable.</p>
<p>Taken from &lt;http://www.perlmonks.org/?node_id=691054/&gt;.</p> <h2>LOCKING</h2>
<p>This is where the actual locking of the storage medium is performed. Nested locking is supported.</p>
<p><b>NOTE</b>: It is unclear what will happen if a read lock is taken, then a write lock is taken as a nested lock, then the write lock is released.</p>
<p>Currently, the only locking method supported is <b><a href="/docs/linux/man/1-flock/">flock</a></b>(1). This is a whole-file lock. In the future, more granular locking may be supported. The API for that is unclear right now.</p>
<p>The following methods manage the locking status. In all cases, they take a DBM::Deep object and returns nothing.</p>
<ul> <li>lock_exclusive( $obj ) <p>Take a lock usable for writing.</p> </li> <li>lock_shared( $obj ) <p>Take a lock usable for reading.</p> </li> <li>unlock( $obj ) <p>Releases the last lock taken. If this is the outermost lock, then the object is actually unlocked.</p> </li>
</ul>
