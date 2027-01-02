---
title: "barman-wal-archive(1)"
name: "barman-wal-archive"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-wal-archive/"
description: "barman-wal-archive – Barman-cli Commands"
---

<p>barman-wal-archive – Barman-cli Commands</p> <h2>SYNOPSIS</h2>
<pre><code>barman-wal-archive
    [ { -h | --help } ]
    [ { -V | --version } ]
    [ { -U | --user } USER ]
    [ --port PORT ]
    [ { { -z | --gzip } | { -j | --bzip2 } | --xz | --snappy | --zstd | --lz4 } ]
    [ --compression-level COMPRESSION_LEVEL ]
    [ { -c | --config } CONFIG ]
    [ { -t | --test } ]
    [ --md5 ]
    BARMAN_HOST SERVER_NAME WAL_PATH</code></pre><h2>DESCRIPTION</h2>
<p>This script can be utilized in the <b>archive_command</b> of a Postgres server to transfer WAL files to a Barman host using the <b>put-wal</b> command (introduced in Barman 2.6). It establishes an SSH connection to the Barman host, enabling seamless integration of Barman within Postgres clusters for improved business continuity.</p>
<p><b>Exit Statuses</b> are:</p> <ul> <li><b>0</b> for <b>SUCCESS</b>.</li> <li><b>non-zero</b> for <b>FAILURE</b>.</li>
</ul><h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The server name configured in Barman for the Postgres server from which the WAL file is retrieved.</dd> 
<dt><b><b>BARMAN_HOST</b></b></dt> 
<dd>The host of the Barman server.</dd> 
<dt><b><b>WAL_PATH</b></b></dt> 
<dd>The value of the '%p' keyword (according to <b>archive_command</b>).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b><b>-V</b> / <b>--version</b></b></dt> 
<dd>Display the program's version number and exit.</dd> 
<dt><b><b>-U</b> / <b>--user</b></b></dt> 
<dd>Specify the user for the SSH connection to the Barman server (defaults to <b>barman</b>).</dd> 
<dt><b><b>--port</b></b></dt> 
<dd>Define the port used for the SSH connection to the Barman server.</dd> 
<dt><b><b>-z</b> / <b>--gzip</b></b></dt> 
<dd>gzip-compress the WAL file before sending it to the Barman server.</dd> 
<dt><b><b>-j</b> / <b>--bzip2</b></b></dt> 
<dd>bzip2-compress the WAL file before sending it to the Barman server.</dd> 
<dt><b><b>--xz</b></b></dt> 
<dd>xz-compress the WAL file before sending it to the Barman server.</dd> 
<dt><b><b>--snappy</b></b></dt> 
<dd>snappy-compress the WAL file before sending it to the Barman server (requires the <b>python-snappy</b> Python library to be installed).</dd> 
<dt><b><b>--zstd</b></b></dt> 
<dd>zstd-compress the WAL file before sending it to the Barman server (requires the <b>zstandard</b> Python library to be installed).</dd> 
<dt><b><b>--lz4</b></b></dt> 
<dd>lz4-compress the WAL file before sending it to the Barman server (requires the <b>lz4</b> Python library to be installed).</dd> 
<dt><b><b>--compression-level</b></b></dt> 
<dd>A compression level to be used by the selected compression algorithm. Valid values are integers within the supported range of the chosen algorithm or one of the predefined labels: <b>low</b>, <b>medium</b>, and <b>high</b>. The range of each algorithm as well as what level each predefined label maps to can be found in compression_level.</dd> 
<dt><b><b>-c</b> / <b>--config</b></b></dt> 
<dd>Specify the configuration file on the Barman server.</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test the connection and configuration of the specified Postgres server in Barman to ensure it is ready to receive WAL files. This option ignores the mandatory argument <b>WAL_PATH</b>.</dd> 
<dt><b><b>--md5</b></b></dt> 
<dd>Use MD5 instead of SHA256 as the hash algorithm to calculate the checksum of the WAL file when transmitting it to the Barman server. This is used to maintain compatibility with older server versions, as older versions of Barman server used to support only MD5.</dd>
</dl><p><b>Note:</b></p> <p>When compression is enabled in <b>barman-wal-archive</b>, it takes precedence over the compression settings configured on the Barman server, if they differ.</p><p><b>Important:</b></p> <p>When compression is enabled in <b>barman-wal-archive</b>, it is performed on the client side, before the file is sent to Barman. Be mindful of the database server's load and the chosen compression algorithm and level, as higher compression can delay WAL shipping, causing WAL files to accumulate.</p><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
