---
title: "barman-get-wal(1)"
name: "barman-get-wal"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-get-wal/"
description: "barman-get-wal – Barman Sub-Commands"
---

<p>barman-get-wal – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>get-wal
    [ { --bzip | -j } ]
    [ { --gzip | -z | -x } ]
    [ { -h | --help } ]
    [ --keep-compression ]
    [ { --output-directory | -o } OUTPUT_DIRECTORY ]
    [ { --peek | -p } VALUE ]
    [ { -P | --partial } ]
    [ { -t | --test } ]
    SERVER_NAME WAL_NAME</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve a WAL file from the xlog archive of a specified server. By default, if the requested WAL file is found, it is returned as uncompressed content to <b>STDOUT</b>.</p> <h2>PARAMETERS</h2> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>WAL_NAME</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>--bzip2</b> / <b>-j</b></b></dt> 
<dd>Output will be compressed using bzip2.</dd> 
<dt><b><b>--gzip</b> / <b>-z</b> / <b>-x</b></b></dt> 
<dd>Output will be compressed using gzip.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--keep-compression</b></b></dt> 
<dd>Do not decompress the file content. The output will be the original compressed file.</dd> 
<dt><b><b>--output-directory</b> / <b>-o</b></b></dt> 
<dd>Destination directory where barman will store the WAL file.</dd> 
<dt><b><b>--peek</b> / <b>-p</b></b></dt> 
<dd>Specify an integer value greater than or equal to 1 to retrieve WAL files from the specified WAL file up to the value specified by this parameter. When using this option, <b>get-wal</b> returns a list of zero to the specified WAL segment names, with one name per row.</dd> 
<dt><b><b>-P</b> / <b>--partial</b></b></dt> 
<dd>Additionally, collect partial WAL files (.partial).</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test both the connection and configuration of the specified Postgres server in Barman for WAL retrieval. When this option is used, the required <b>WAL_NAME</b> argument is disregarded.</dd>
</dl><p><b>Warning:</b></p> <p><b>-z</b> / <b>--gzip</b> and <b>-j</b> / <b>--bzip2</b> options are deprecated and will be removed in the future. For WAL compression, please make sure to enable it directly on the Barman server via the <b>compression</b> configuration option.</p><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
