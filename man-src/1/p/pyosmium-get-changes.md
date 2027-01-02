---
title: "pyosmium-get-changes(1)"
name: "pyosmium-get-changes"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyosmium-get-changes/"
description: "pyosmium-get-changes"
---

<p>pyosmium-get-changes</p> <h2>SYNOPSIS</h2>
<pre><code>pyosmium-get-changes [options]</code></pre><h2>DESCRIPTION</h2>
<p>Fetch diffs from an OSM planet server.</p>
<p>The starting point of the diff must be given either as a sequence ID or a date or can be computed from an OSM file. If no output file is given, the program will just print the initial sequence ID it would use (or save it in a file, if requested) and exit. This can be used to bootstrap the update process.</p>
<p>The program tries to download until the latest change on the server is found or the maximum requested diff size is reached. Note that diffs are kept in memory during download.</p>
<p>On success, the program will print a single number to stdout, the sequence number where to continue updates in the next run. This output can also be written to (and later read from) a file.</p>
<p>*Note:* you may pipe the diff also to standard output using '-o -'. Then the sequence number will not be printed. You must write it to a file in that case.</p>
<p>Some OSM data sources require a cookie to be sent with the HTTP requests. pyosmium-get-changes does not fetch the cookie from these services for you. However, it can read cookies from a Netscape-style cookie jar file, send these cookies to the server and will save received cookies to the jar file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity (can be used multiple times)  </dd> 
<dt><b>-o</b> <i>OUTFILE</i>, <b>--outfile</b> <i>OUTFILE</i></dt> 
<dd>Name of diff output file. If omitted, only the sequence ID will be printed where updates would start.  </dd> 
<dt><b>--format</b> <i>FORMAT</i></dt> 
<dd>Format the data should be saved in.  </dd> 
<dt><b>--server</b> <i>SERVER_URL</i></dt> 
<dd>Base URL of the replication server  </dd> 
<dt><b>--diff-type</b> <i>SERVER_DIFF_TYPE</i></dt> 
<dd>File format used by the replication server (default: osc.gz)  </dd> 
<dt><b>--cookie</b> <i>COOKIE</i></dt> 
<dd>Netscape-style cookie jar file to read cookies from and where received cookies will be written to.  </dd> 
<dt><b>-s</b> <i>OUTSIZE</i>, <b>--size</b> <i>OUTSIZE</i></dt> 
<dd>Maximum data to load in MB (Defaults to 100MB when no end date/ID has been set).  </dd> 
<dt><b>-I</b> <i>ID</i>, <b>--start-id</b> <i>ID</i></dt> 
<dd>Sequence ID to start with  </dd> 
<dt><b>-D</b> <i>DATE</i>, <b>--start-date</b> <i>DATE</i></dt> 
<dd>Date when to start updates  </dd> 
<dt><b>-O</b> <i>OSMFILE</i>, <b>--start-osm-data</b> <i>OSMFILE</i></dt> 
<dd>start at the date of the newest OSM object in the file  </dd> 
<dt><b>--end-id</b> <i>ID</i></dt> 
<dd>Last sequence ID to download.  </dd> 
<dt><b>-E</b> <i>DATE</i>, <b>--end-date</b> <i>DATE</i></dt> 
<dd>Do not download diffs later than the given date.  </dd> 
<dt><b>-f</b> <i>SEQ_FILE</i>, <b>--sequence-file</b> <i>SEQ_FILE</i></dt> 
<dd>Sequence file. If the file exists, then updates will start after the id given in the file. At the end of the process, the last sequence ID contained in the diff is written.  </dd> 
<dt><b>--ignore-osmosis-headers</b></dt> 
<dd>When determining the start from an OSM file, ignore potential replication information in the header and search for the newest OSM object.  </dd> 
<dt><b>-d</b>, <b>--no-deduplicate</b></dt> 
<dd>Do not deduplicate diffs.  </dd> 
<dt><b>--socket-timeout</b> <i>SOCKET_TIMEOUT</i></dt> 
<dd>Set timeout for file downloads.  </dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Sarah Hoffmann</pre>
<pre>lonvia@denofr.de</pre>
 <h2>DISTRIBUTION</h2>
<p>The latest version of pyosmium may be downloaded from <a href="https://github.com/osmcode/pyosmium/">https://github.com/osmcode/pyosmium/</a></p>
