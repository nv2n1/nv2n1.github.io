---
title: "Data::ObjectDriver::Driver::DBD::SQLite(3)"
name: "data-objectdriver-driver-dbd-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-dbd-sqlite/"
description: "Data::ObjectDriver::Driver::DBD::SQLite – SQLite driver"
---

<p>Data::ObjectDriver::Driver::DBD::SQLite – SQLite driver</p> <h3>DESCRIPTION</h3>
<p>This class provides an interface to the SQLite (&lt;http://sqlite.org&gt;) database through DBI.</p> <h3>NOTES &amp; BUGS</h3>
<p>This is experimental.</p>
<p>With the 1.11 version of DBD::SQLite Blobs are handled transparently, so &quot;bind_param_attributes&quot; is optional. With previous version of DBD::SQLite users have experimented issues with binary data in CHAR (partially solved by the DBI::SQL_BINARY binding).</p>
