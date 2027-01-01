---
title: "prosody-migrator(8)"
name: "prosody-migrator"
section: "8"
letter: "p"
url: "/docs/linux/man/8-prosody-migrator/"
description: "prosody-migrator – Migrate data between Prosody data stores"
---

<p><b>prosody-migrator </b>- Migrate data between Prosody data stores <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>      prosody-migrator [OPTIONS] [SOURCE_STORE DESTINATION_STORE]</code></pre><h2>DESCRIPTION</h2>
<p><b>prosody-migrator</b> is used to move data (user accounts, rosters, vcards, etc.) between different data stores. For example this allows you to migrate data from a file-based store to an SQL database, and vice-versa.</p>
<p>Note: the migrator assumes that the destination store is empty. Existing data that conflicts with data in the source store will be overwritten!</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--config</b>=FILENAME</b></dt> 
<dd>Specify an alternative config file to use. The default is /etc/prosody/migrator.cfg.lua.</dd> 
<dt><b><i>SOURCE_STORE</i></b></dt> 
<dd>The name of the store (defined in the config file) to migrate data from. Defaults to 'input'.</dd> 
<dt><b><i>DESTINATION_STORE</i></b></dt> 
<dd>The name of the store (also defined in the config file) to migrate data to. Defaults to 'output'.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/prosody/migrator.cfg.lua</b></dt> 
<dd>The migrator config file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>prosody</b>(8), <b>prosodyctl</b>(8)</p> <h2>AUTHOR</h2>
<p>Matthew Wild &lt;mwild1@gmail.com&gt;</p>
