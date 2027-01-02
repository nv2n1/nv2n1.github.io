---
title: "pyosmium-up-to-date(1)"
name: "pyosmium-up-to-date"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyosmium-up-to-date/"
description: "pyosmium-up-to-date"
---

<p>pyosmium-up-to-date</p> <h2>SYNOPSIS</h2>
<pre><code>pyosmium-up-to-date [options] &lt;osm file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Update an OSM file with changes from a OSM replication server.</p>
<p>Diffs are downloaded and kept in memory. To avoid running out of memory, the maximum size of diffs that can be downloaded at once is limited to 1 GB per default. This corresponds to approximately 3 days of update. The limit can be changed with the --size parameter. However, you should take into account that processing the files requires additional memory (about 1GB more).</p>
<p>The starting time is automatically determined from the data in the file. For PBF files, it is also possible to read and write the replication information from the osmosis headers. That means that after the first update, subsequent calls to pyosmium-up-to-date will continue the updates from the same server exactly where they have left of.</p>
<p>This program can update normal OSM data files as well as OSM history files. It detects automatically on what type of file it is called.</p>
<p>The program returns 0, if updates have been successfully applied up to the newest data or no new data was available. It returns 1, if some updates have been applied but there is still data available on the server (either because the size limit has been reached or there was a network error which could not be resolved). Any other error results in a return code larger than 1. The output file is guaranteed to be unmodified in that case.</p>
<p>Some OSM data sources require a cookie to be sent with the HTTP requests. pyosmium-up-to-date does not fetch the cookie from these services for you. However, it can read cookies from a Netscape-style cookie jar file, send these cookies to the server and will save received cookies to the jar file.</p>

<dl> 
<dt><b>&lt;osm file&gt;</b></dt> 
<dd>OSM file to update  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity (can be used multiple times).  </dd> 
<dt><b>-o</b> <i>OUTFILE</i>, <b>--outfile</b> <i>OUTFILE</i></dt> 
<dd>Name output of file. If missing, the input file will be overwritten.  </dd> 
<dt><b>--format</b> <i>FORMAT</i></dt> 
<dd>Format the data should be saved in. Usually determined from file name.  </dd> 
<dt><b>--server</b> <i>SERVER_URL</i></dt> 
<dd>Base URL of the replication server. Default: https://planet.osm.org/replication/hour/ (hourly diffs from osm.org)  </dd> 
<dt><b>--diff-type</b> <i>SERVER_DIFF_TYPE</i></dt> 
<dd>File format used by the replication server (default: osc.gz)  </dd> 
<dt><b>-s</b> <i>SIZE</i>, <b>--size</b> <i>SIZE</i></dt> 
<dd>Maximum size of change to apply at once in MB. Defaults to 1GB when no end ID or date was given.  </dd> 
<dt><b>--end-id</b> <i>ID</i></dt> 
<dd>Last sequence ID to download.  </dd> 
<dt><b>-E</b> <i>DATE</i>, <b>--end-date</b> <i>DATE</i></dt> 
<dd>Do not download diffs later than the given date.  </dd> 
<dt><b>--tmpdir</b> <i>TMPDIR</i></dt> 
<dd>Directory to use for temporary files. Usually the directory of input file is used.  </dd> 
<dt><b>--ignore-osmosis-headers</b></dt> 
<dd>Ignore potential replication information in the header of the input file and search for the newest OSM object in the file instead.  </dd> 
<dt><b>-b</b> <i>WIND_BACK</i>, <b>--wind-back</b> <i>WIND_BACK</i></dt> 
<dd>Number of minutes to start downloading before the newest addition to input data. (Ignored when the file contains a sequence ID.) Default: 60  </dd> 
<dt><b>--force-update-of-old-planet</b></dt> 
<dd>Apply update even if the input data is really old.  </dd> 
<dt><b>--cookie</b> <i>COOKIE</i></dt> 
<dd>Netscape-style cookie jar file to read cookies from and where received cookies will be written to.  </dd> 
<dt><b>--socket-timeout</b> <i>SOCKET_TIMEOUT</i></dt> 
<dd>Set timeout for file downloads.  </dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Sarah Hoffmann</pre>
<pre>lonvia@denofr.de</pre>
 <h2>DISTRIBUTION</h2>
<p>The latest version of pyosmium may be downloaded from <a href="https://github.com/osmcode/pyosmium/">https://github.com/osmcode/pyosmium/</a></p>
