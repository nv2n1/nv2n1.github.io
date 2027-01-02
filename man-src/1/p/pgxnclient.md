---
title: "pgxnclient(1)"
name: "pgxnclient"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgxnclient/"
description: "pgxnclient – Interact with the PostgreSQL Extension Network"
---

<p>pgxnclient – Interact with the PostgreSQL Extension Network</p> <h2>DESCRIPTION</h2>
<p>usage: pgxnclient [--version] [--help] COMMAND ...</p>
<p>Interact with the PostgreSQL Extension Network (PGXN).</p> <h3>options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>print the version number and exit</dd> 
<dt><b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>available commands:</h3>
<dl> 
<dt>COMMAND</dt> 
<dd>the command to execute. The complete list is available using `pgxn help <b>--all</b>`. Builtin commands are:</dd> 
<dt>check</dt> 
<dd>run a distribution's test</dd> 
<dt>download</dt> 
<dd>download a distribution from the network</dd> 
<dt>help</dt> 
<dd>display help and other program information</dd> 
<dt>info</dt> 
<dd>print information about a distribution</dd> 
<dt>install</dt> 
<dd>download, build and install a distribution</dd> 
<dt>load</dt> 
<dd>load a distribution's extensions into a database</dd> 
<dt>mirror</dt> 
<dd>return information about the available mirrors</dd> 
<dt>search</dt> 
<dd>search in the available extensions</dd> 
<dt>uninstall</dt> 
<dd>remove a distribution from the system</dd> 
<dt>unload</dt> 
<dd>unload a distribution's extensions from a database</dd>
</dl>
