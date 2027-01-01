---
title: "kzonesign(1)"
name: "kzonesign"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kzonesign/"
description: "kzonesign – DNSSEC signing utility"
---

<p>kzonesign – DNSSEC signing utility</p> <h2>SYNOPSIS</h2>
<pre><code>kzonesign [config_option] [options] zone_name</code></pre><h2>DESCRIPTION</h2>
<p>This utility reads the zone's zone file, signs the zone according to given configuration, and writes the signed zone file back. An alternative mode is DNSSEC validation of the given zone. The signing or validation can run in parallel if enabled in the configuration (see policy.signing-threads and zone.adjust-threads).</p> <h3>Parameters</h3> <dl> 
<dt><b><i>zone_name</i></b></dt> 
<dd>A name of the zone to be signed.</dd>
</dl><h3>Config options</h3> <dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Use a textual configuration file (default is <b>/usr/local/etc/knot/knot.conf</b>).</dd> 
<dt><b>-C</b>, <b>--confdb</b> <i>directory</i></dt> 
<dd>Use a binary configuration database directory (default is <b>/usr/local/var/lib/knot/confdb</b>). The default configuration database, if exists, has a preference to the default configuration file.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-o</b>, <b>--outdir</b> <i>dir_name</i></dt> 
<dd>Write the output zone file to the specified directory instead of the configured one.</dd> 
<dt><b>-r</b>, <b>--rollover</b></dt> 
<dd>Allow key roll-overs and NSEC3 re-salt. In order to finish possible KSK submission, set the KSK's <b>active</b> timestamp to now (<b>+0</b>) using <i>keymgr</i>.</dd> 
<dt><b>-v</b>, <b>--verify</b></dt> 
<dd>Instead of (re-)signing the zone, just verify that the zone is correctly signed.</dd> 
<dt><b>-t</b>, <b>--time</b> <i>timestamp</i></dt> 
<dd>Sign/verify the zone (and roll the keys if necessary) as if it was at the time specified by timestamp.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b>, <b>keymgr(8)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
