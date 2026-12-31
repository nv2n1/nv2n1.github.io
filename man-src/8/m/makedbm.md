---
title: "makedbm(8)"
name: "makedbm"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makedbm/"
description: "makedbm – create or dump a ypserv database file"
---

<p>makedbm – create or dump a ypserv database file</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/yp/makedbm [-a | -r] [-b] [-c] [-s] [-l] [-i YP_INPUT_NAME] [-o YP_OUTPUT_NAME] [-m YP_MASTER_NAME] inputfile dbname</p><p>/usr/lib/yp/makedbm -u dbname</p><p>/usr/lib/yp/makedbm -c</p><p>/usr/lib/yp/makedbm --version</p><h2>DESCRIPTION</h2>
<p><b>makedbm</b> takes the inputfile and converts it to a ypserv database file. In the moment, GDBM is used as database. Each line of the input file is converted to a single record. All characters up to the first TAB or SPACE are the key, and the rest of the line is the data. <b>makedbm</b> does not treat `#' as a special character.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Special support for mail aliases. We couldn't use sendmail for it, since sendmail uses db, but ypserv gdbm as database format.</p>
<p><b>-b</b></p>
<p>Insert the <b>YP_INTERDOMAIN</b> into the output. This key causes <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8) to use <b>DNS</b> for host name and address lookups for hosts not found in the maps.</p>
<p><b>-c</b></p>
<p>send a <b>YPPROC_CLEAR</b> to the local <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8). This causes ypserv to invalidate all cached entries.</p>
<p><b>-l</b></p>
<p>Convert the keys of the given map to lower case.</p>
<p><b>-i</b><i> YP_INPUT_NAME</i></p>
<p>Create a special entry with the key <b>YP_INPUT_NAME</b>.</p>
<p><b>-m</b><i> YP_MASTER_NAME</i></p>
<p>Create a special entry with the key <b>YP_MASTER_NAME</b>. If no master host name is specified, <b>YP_MASTER_NAME</b> will be set to the local host name.</p>
<p><b>-o</b><i> YP_OUTPUT_NAME</i></p>
<p>Create a special entry with the key <b>YP_OUTPUT_NAME</b>.</p>
<p><b>-r</b></p>
<p>Handle `#' as comment sign and remove the comment.</p>
<p><b>-s</b></p>
<p>Secure map. Accept connections from secure <b>NIS</b> networks only (reserved ports).</p>
<p><b>-u</b><i> dbname</i></p>
<p>Dump a ypserv database file. Prints out the file in text format, one entry per line, with a single space separating keys from values.</p>
<p><b>--no-limit-check</b></p>
<p>Don't check for NIS key and data limit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>makedbm</b> was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
