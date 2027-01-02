---
title: "barman-wal-restore(1)"
name: "barman-wal-restore"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-wal-restore/"
description: "barman-wal-restore – Barman-cli Commands"
---

<p>barman-wal-restore – Barman-cli Commands</p> <h2>SYNOPSIS</h2>
<pre><code>barman-wal-restore
    [ { -h | --help } ]
    [ { -V | --version } ]
    [ { -U | --user } USER ]
    [ --port PORT ]
    [ { -s | --sleep } SECONDS ]
    [ { -p | --parallel } JOBS ]
    [ --spool-dir SPOOL_DIR ]
    [ { -P | --partial } ]
    [ { { -z | --gzip } | { -j | --bzip2 } | --keep-compression } ]
    [ { -c | --config } CONFIG ]
    [ { -t | --test } ]
    BARMAN_HOST SERVER_NAME WAL_NAME WAL_DEST</code></pre><h2>DESCRIPTION</h2>
<p>This script serves as a <b>restore_command</b> for Postgres servers, enabling the retrieval of WAL files through Barman's <b>get-wal</b> feature. It establishes an SSH connection to the Barman host and facilitates the integration of Barman within Postgres clusters, enhancing business continuity.</p>
<p><b>Exit Statuses</b> are:</p> <ul> <li><b>0</b> for <b>SUCCESS</b>.</li> <li><b>1</b> for remote get-wal command <b>FAILURE</b>, likely because the requested WAL could not be found.</li> <li><b>2</b> for ssh connection <b>FAILURE</b>.</li> <li>Any other <b>non-zero</b> for <b>FAILURE</b>.</li>
</ul><h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The server name configured in Barman for the Postgres server from which the WAL file is retrieved.</dd> 
<dt><b><b>BARMAN_HOST</b></b></dt> 
<dd>The host of the Barman server.</dd> 
<dt><b><b>WAL_NAME</b></b></dt> 
<dd>The value of the '%f' keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>WAL_DEST</b></b></dt> 
<dd>The value of the '%p' keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b><b>-V</b> / <b>--version</b></b></dt> 
<dd>Display the program's version number and exit.</dd> 
<dt><b><b>-U</b> / <b>--user</b></b></dt> 
<dd>Specify the user for the SSH connection to the Barman server (defaults to <b>barman</b>).</dd> 
<dt><b><b>--port</b></b></dt> 
<dd>Define the port used for the SSH connection to the Barman server.</dd> 
<dt><b><b>-s</b> / <b>--sleep</b></b></dt> 
<dd>Pause for <b>SECONDS</b> after a failed <b>get-wal</b> request (defaults to <b>0</b> - no wait).</dd> 
<dt><b><b>-p</b> / <b>--parallel</b></b></dt> 
<dd>Specifies the number of WAL files to fetch in parallel. Default is <b>0</b> (disabled). When set to a value greater than <b>1</b>, fetches the requested WAL file along with the next <b>N - 1</b> files simultaneously. The additional files are staged in a local spool directory (see <b>--spool-dir</b>) so that subsequent restore requests can be served immediately from local storage.</dd> 
<dt><b><b>--spool-dir</b></b></dt> 
<dd>Directory used for staging extra WALs fetched when using <b>--parallel</b>. Default is <b>/var/tmp/walrestore</b>.</dd> 
<dt><b><b>-P</b> / <b>--partial</b></b></dt> 
<dd>Include partial WAL files (.partial) in the retrieval.</dd> 
<dt><b><b>-z</b> / <b>--gzip</b></b></dt> 
<dd>Transfer WAL files compressed with <b>gzip</b>.</dd> 
<dt><b><b>-j</b> / <b>--bzip2</b></b></dt> 
<dd>Transfer WAL files compressed with <b>bzip2</b>.</dd> 
<dt><b><b>--keep-compression</b></b></dt> 
<dd>If specified, compressed files will be trasnfered as-is and decompressed on arrival on the client-side.</dd> 
<dt><b><b>-c</b> / <b>--config</b></b></dt> 
<dd>Specify the configuration file on the Barman server.</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test the connection and configuration of the specified Postgres server in Barman to ensure it is ready to receive WAL files. This option ignores the mandatory arguments <b>WAL_NAME</b> and <b>WAL_DEST</b>.</dd>
</dl><p><b>Warning:</b></p> <p><b>-z</b> / <b>--gzip</b> and <b>-j</b> / <b>--bzip2</b> options are deprecated and will be removed in the future. For WAL compression, please make sure to enable it directly on the Barman server via the <b>compression</b> configuration option.</p><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
