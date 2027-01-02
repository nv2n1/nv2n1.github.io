---
title: "mdb_errors(3)"
name: "mdb_errors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_errors/"
description: "errors – Return Codes"
---

<p>errors – Return Codes</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_SUCCESS 0
#define MDB_KEYEXIST (-30799)
#define MDB_NOTFOUND (-30798)
#define MDB_PAGE_NOTFOUND (-30797)
#define MDB_CORRUPTED (-30796)
#define MDB_PANIC (-30795)
#define MDB_VERSION_MISMATCH (-30794)
#define MDB_INVALID (-30793)
#define MDB_MAP_FULL (-30792)
#define MDB_DBS_FULL (-30791)
#define MDB_READERS_FULL (-30790)
#define MDB_TLS_FULL (-30789)
#define MDB_TXN_FULL (-30788)
#define MDB_CURSOR_FULL (-30787)
#define MDB_PAGE_FULL (-30786)
#define MDB_MAP_RESIZED (-30785)
#define MDB_INCOMPATIBLE (-30784)
#define MDB_BAD_RSLOT (-30783)
#define MDB_BAD_TXN (-30782)
#define MDB_BAD_VALSIZE (-30781)
#define MDB_BAD_DBI (-30780)
#define MDB_LAST_ERRCODE MDB_BAD_DBI</code></pre><h2>Detailed Description</h2>
<p>BerkeleyDB uses -30800 to -30999, we'll go under them</p> <h2>Macro Definition Documentation</h2> <h3>#define MDB_SUCCESS 0</h3>
<p>Successful result</p> <h3>#define MDB_KEYEXIST (-30799)</h3>
<p>key/data pair already exists</p> <h3>#define MDB_NOTFOUND (-30798)</h3>
<p>key/data pair not found (EOF)</p> <h3>#define MDB_PAGE_NOTFOUND (-30797)</h3>
<p>Requested page not found - this usually indicates corruption</p> <h3>#define MDB_CORRUPTED (-30796)</h3>
<p>Located page was wrong type</p> <h3>#define MDB_PANIC (-30795)</h3>
<p>Update of meta page failed or environment had fatal error</p> <h3>#define MDB_VERSION_MISMATCH (-30794)</h3>
<p>Environment version mismatch</p> <h3>#define MDB_INVALID (-30793)</h3>
<p>File is not a valid LMDB file</p> <h3>#define MDB_MAP_FULL (-30792)</h3>
<p>Environment mapsize reached</p> <h3>#define MDB_DBS_FULL (-30791)</h3>
<p>Environment maxdbs reached</p> <h3>#define MDB_READERS_FULL (-30790)</h3>
<p>Environment maxreaders reached</p> <h3>#define MDB_TLS_FULL (-30789)</h3>
<p>Too many TLS keys in use - Windows only</p> <h3>#define MDB_TXN_FULL (-30788)</h3>
<p>Txn has too many dirty pages</p> <h3>#define MDB_CURSOR_FULL (-30787)</h3>
<p>Cursor stack too deep - internal error</p> <h3>#define MDB_PAGE_FULL (-30786)</h3>
<p>Page has not enough space - internal error</p> <h3>#define MDB_MAP_RESIZED (-30785)</h3>
<p>Database contents grew beyond environment mapsize</p> <h3>#define MDB_INCOMPATIBLE (-30784)</h3>
<p>Operation and DB incompatible, or DB type changed. This can mean:</p>
<ul> <li>The operation expects an <b>MDB_DUPSORT</b> / <b>MDB_DUPFIXED</b> database.</li> <li>Opening a named DB when the unnamed DB has <b>MDB_DUPSORT</b> / <b>MDB_INTEGERKEY</b>.</li> <li>Accessing a data record as a database, or vice versa.</li> <li>The database was dropped and recreated with different flags.</li>
</ul> <h3>#define MDB_BAD_RSLOT (-30783)</h3>
<p>Invalid reuse of reader locktable slot</p> <h3>#define MDB_BAD_TXN (-30782)</h3>
<p>Transaction must abort, has a child, or is invalid</p> <h3>#define MDB_BAD_VALSIZE (-30781)</h3>
<p>Unsupported size of key/DB name/data, or wrong DUPFIXED size</p> <h3>#define MDB_BAD_DBI (-30780)</h3>
<p>The specified DBI was changed unexpectedly</p> <h3>#define MDB_LAST_ERRCODE <b>MDB_BAD_DBI</b></h3>
<p>The last defined error code</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
