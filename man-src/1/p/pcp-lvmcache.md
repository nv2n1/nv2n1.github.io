---
title: "pcp-lvmcache(1)"
name: "pcp-lvmcache"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-lvmcache/"
description: "pcp-dmcache, pcp-lvmcache – report on logical storage device caches"
---

<p><b>pcp-dmcache</b>, <b>pcp-lvmcache</b> - report on logical storage device caches</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] dmcache [-iRV?] [device ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-dmcache</b> reports on the activity of any configured Device Mapper Cache targets. The reported information includes device IOPs, cache and metadata device utilization, as well as hit and miss rates and ratios for both reads and writes for each cache device.</p>
<p><b>pcp-lvmcache</b> (Logical Volume Manager cache) is an exact synonym for <b>pcp-dmcache</b> (Device Mapper cache).</p>
<p>By default, <b>pcp-dmcache</b> reports on all available cache target devices (one line each, per sample), but this can be restricted to specific devices on the command line.</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-s</b>/<b>--samples</b>, <b>-t</b>/<b>--interval</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-dmcache</b> are:</p>
<dl> 
<dt><b>-i</b>, <b>--iops</b></dt> 
<dd>displays total read and write operations instead of the default cache hit ratio.</dd> 
<dt><b>-R</b>, <b>--repeat</b></dt> 
<dd>changes the frequency at which the column heading is displayed. By default, a header is displayed after every tenth sample.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-pmdadm/">pmdadm</a></b>(1), <b>dmsetup</b>(1) and <b><a href="/docs/linux/man/7-lvmcache/">lvmcache</a></b>(7).</p>
