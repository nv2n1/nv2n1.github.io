---

title: "xapian-replicate(1)"
name: "xapian-replicate"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapian-replicate/"
description: "xapian-replicate – Replicate a database from a master server to a local copy"
---

<p>xapian-replicate – Replicate a database from a master server to a local copy</p> <h2>SYNOPSIS</h2>
<pre><code>xapian-replicate [OPTIONS] DATABASE</code></pre><h2>DESCRIPTION</h2>
<p>xapian-replicate - Replicate a database from a master server to a local copy</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--host</b>=<i>HOST</i></dt> 
<dd>host to connect to (required)</dd> 
<dt><b>-p</b>, <b>--port</b>=<i>PORT</i></dt> 
<dd>port to connect to (required)</dd> 
<dt><b>-m</b>, <b>--master</b>=<i>DB</i></dt> 
<dd>replicate database DB from the master (default: DATABASE)</dd> 
<dt><b>-i</b>, <b>--interval</b>=<i>N</i></dt> 
<dd>wait N seconds between each connection to the master (default: 60)</dd> 
<dt><b>-r</b>, <b>--reader-time</b>=<i>N</i> wait N seconds to allow readers time to close before</dt> 
<dd>applying repeated changesets (default: 30)</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>N</i></dt> 
<dd>set socket timeouts (if supported) to N seconds; N=0 for no timeout (default: 0)</dd> 
<dt><b>-f</b>, <b>--force-copy</b></dt> 
<dd>force a full copy of the database to be sent (and then replicate as normal)</dd> 
<dt><b>-o</b>, <b>--one-shot</b></dt> 
<dd>replicate only once and then exit</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only report errors</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be more verbose</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
