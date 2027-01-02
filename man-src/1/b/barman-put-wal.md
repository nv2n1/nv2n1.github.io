---
title: "barman-put-wal(1)"
name: "barman-put-wal"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-put-wal/"
description: "barman-put-wal – Barman Sub-Commands"
---

<p>barman-put-wal – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>put-wal
    [ { -h | --help } ]
    [ { -t | --test } ]
    SERVER_NAME</code></pre><h2>DESCRIPTION</h2>
<p>Receive a WAL file from a remote server and securely save it into the server incoming directory. The WAL file should be provided via <b>STDIN</b>, encapsulated in a tar stream along with a <b>SHA256SUMS</b> or <b>MD5SUMS</b> file for validation (<b>sha256</b> is the default hash algorithm, but the user can choose <b>md5</b> when setting the <b>archive-command</b> via <b>barman-wal-archive</b>). This command is intended to be executed via SSH from a remote <b>barman-wal-archive</b> utility (included in the barman-cli package). Avoid using this command directly unless you fully manage the content of the files.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test both the connection and configuration of the specified Postgres server in Barman for WAL retrieval.</dd>
</dl><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
