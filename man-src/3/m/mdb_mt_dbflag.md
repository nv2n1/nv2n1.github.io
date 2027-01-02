---
title: "mdb_mt_dbflag(3)"
name: "mdb_mt_dbflag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_mt_dbflag/"
description: "mt_dbflag – Transaction DB Flags"
---

<p>mt_dbflag – Transaction DB Flags</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define DB_DIRTY 0x01
#define DB_STALE 0x02
#define DB_NEW 0x04
#define DB_VALID 0x08
#define DB_USRVALID 0x10
#define DB_DUPDATA 0x20</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define DB_DIRTY 0x01</h3>
<p>DB was written in this txn</p> <h3>#define DB_STALE 0x02</h3>
<p>Named-DB record is older than txnID</p> <h3>#define DB_NEW 0x04</h3>
<p>Named-DB handle opened in this txn</p> <h3>#define DB_VALID 0x08</h3>
<p>DB handle is valid, see also <b>MDB_VALID</b></p> <h3>#define DB_USRVALID 0x10</h3>
<p>As <b>DB_VALID</b>, but not set for <b>FREE_DBI</b></p> <h3>#define DB_DUPDATA 0x20</h3>
<p>DB is <b>MDB_DUPSORT</b> data</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
