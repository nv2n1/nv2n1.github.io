---
title: "osmo-hlr-db-tool(1)"
name: "osmo-hlr-db-tool"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmo-hlr-db-tool/"
description: "OsmoHLR-db-tool – osmo-hlr-db-tool"
---

<p>OsmoHLR-db-tool – osmo-hlr-db-tool</p> <h2>SYNOPSIS</h2>
<pre><code>osmo-hlr-db-tool [-l &lt;hlr.db&gt;] [create|import-nitb-db &lt;nitb.db&gt;]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-l</b> <b>--database</b> db-name</dt> 
<dd>The OsmoHLR database to use, default 'hlr.db'.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>This text.</dd> 
<dt><b>-d</b> option <b>--debug</b>=<i>DMAIN</i>:DDB:DAUC</dt> 
<dd>Enable debugging.</dd> 
<dt><b>-s</b> <b>--disable-color</b></dt> 
<dd>Do not print ANSI colors in the log</dd> 
<dt><b>-T</b> <b>--timestamp</b></dt> 
<dd>Prefix every log line with a timestamp.</dd> 
<dt><b>-e</b> <b>--log-level</b> number</dt> 
<dd>Set a global loglevel.</dd> 
<dt><b>-U</b> <b>--db-upgrade</b></dt> 
<dd>Allow HLR database schema upgrades.</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Print the version of OsmoHLR-db-tool.</dd>
</dl>
<p>Commands:</p>
<dl> 
<dt>create</dt> 
<dd>Create an empty OsmoHLR database. (All commands imply this if none exists yet.)</dd> 
<dt>import-nitb-db &lt;nitb.db&gt;</dt> 
<dd>Add OsmoNITB db's subscribers to OsmoHLR db. Be aware that the import is somewhat lossy, only the IMSI, MSISDN, IMEI, nam_cs/ps, 2G auth data and last seen LU are set. The most recently associated IMEI from the Equipment table is used.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 by sysmocom - s.f.m.c. GmbH License AGPLv3+: GNU AGPL version 3 or later &lt;http://gnu.org/licenses/agpl-3.0.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="https://osmocom.org/projects/osmo-hlr">https://osmocom.org/projects/osmo-hlr</a></p>
<p>The full documentation for <b>OsmoHLR-db-tool</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>OsmoHLR-db-tool</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info OsmoHLR-db-tool</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
