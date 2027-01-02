---
title: "osmo-hlr(1)"
name: "osmo-hlr"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmo-hlr/"
description: "OsmoHLR – osmo-hlr"
---

<p>OsmoHLR – osmo-hlr</p> <h2>SYNOPSIS</h2>
<pre><code>osmo-hlr</code></pre><h2>DESCRIPTION</h2>
<p>OsmoHLR, the Osmocom HLR is a minimal implementation of the Home Location Register, the subscriber database of a 2G/3G cellular network. It stores parameters such as the IMSI and MSISDN of each subscriber, together with the secret key material (Ki, K/OP/OPc) in order to generate authentication vectors.</p>
<p>OsmoHLR does not support the classic TCAP/MAP protocol but rather implements the more light-weight GSUP protocol.</p>
<p><a href="https://osmocom.org/projects/osmo-hlr/wiki/OsmoHLR">https://osmocom.org/projects/osmo-hlr/wiki/OsmoHLR</a></p>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>This text.</dd> 
<dt><b>-c</b> <b>--config-file</b> filename</dt> 
<dd>The config file to use.</dd> 
<dt><b>-l</b> <b>--database</b> db-name</dt> 
<dd>The database to use.</dd> 
<dt><b>-d</b> option <b>--debug</b>=<i>DRLL</i>:DCC:DMM:DRR:DRSL:DNM</dt> 
<dd>Enable debugging.</dd> 
<dt><b>-D</b> <b>--daemonize</b></dt> 
<dd>Fork the process into a background daemon.</dd> 
<dt><b>-s</b> <b>--disable-color</b></dt> 
<dd>Do not print ANSI colors in the log</dd> 
<dt><b>-T</b> <b>--timestamp</b></dt> 
<dd>Prefix every log line with a timestamp.</dd> 
<dt><b>-e</b> <b>--log-level</b> number</dt> 
<dd>Set a global loglevel.</dd> 
<dt><b>-U</b> <b>--db-upgrade</b></dt> 
<dd>Allow HLR database schema upgrades.</dd> 
<dt><b>-C</b> <b>--db-check</b></dt> 
<dd>Quit after opening (and upgrading) the database.</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Print the version of OsmoHLR.</dd>
</dl> <h3>VTY reference generation:</h3>
<dl> 
<dt><b>--vty-ref-mode</b> MODE</dt> 
<dd>VTY reference generation mode (e.g. 'expert').</dd> 
<dt><b>--vty-ref-xml</b></dt> 
<dd>Generate the VTY reference XML output and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2023 by Harald Welte, sysmocom s.f.m.c. GmbH License AGPLv3+: GNU AGPL version 3 or later &lt;http://gnu.org/licenses/agpl-3.0.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="http://ftp.osmocom.org/docs/latest/osmohlr-usermanual.pdf">http://ftp.osmocom.org/docs/latest/osmohlr-usermanual.pdf</a> <a href="http://ftp.osmocom.org/docs/latest/osmohlr-vty-reference.pdf">http://ftp.osmocom.org/docs/latest/osmohlr-vty-reference.pdf</a></p>
<p>The full documentation for <b>OsmoHLR</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>OsmoHLR</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info OsmoHLR</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
