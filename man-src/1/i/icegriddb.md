---
title: "icegriddb(1)"
name: "icegriddb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icegriddb/"
description: "icegriddb – The IceGrid database import/export utility."
---

<p>icegriddb – The IceGrid database import/export utility.</p>
 <h2>SYNOPSIS</h2>
<pre><code>icegriddb [options]</code></pre><h2>DESCRIPTION</h2>
<p>The icegriddb utility is a command-line tool for importing and exporting IceGrid databases. Full documentation for icegriddb is available online at: <br/> https://docs.zeroc.com/ice/3.8/cpp/icegrid-database-utility</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show program help.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the Ice version.  </dd> 
<dt><b>--import</b> <b>FILE</b></dt> 
<dd>Import database from the specified file.  </dd> 
<dt><b>--export</b> <b>FILE</b></dt> 
<dd>Export database to the specified file.  </dd> 
<dt><b>--dbpath</b> <b>DIR</b></dt> 
<dd>Source or target database environment.  </dd> 
<dt><b>--mapsize</b> <b>VALUE</b></dt> 
<dd>Set LMDB map size in MB (optional, import only).  </dd> 
<dt><b>--server-version</b> <b>VER</b></dt> 
<dd>Set Ice version for IceGrid servers (optional, import only).  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debug messages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-icegridadmin/">icegridadmin</a></b>(1), <b><a href="/docs/linux/man/1-icegridnode/">icegridnode</a></b>(1), <b><a href="/docs/linux/man/1-icegridregistry/">icegridregistry</a></b>(1)</p>
