---
title: "zarcstat(1)"
name: "zarcstat"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zarcstat/"
description: "zarcstat – report ZFS ARC and L2ARC statistics"
---

<p><code>zarcstat</code> – report ZFS ARC and L2ARC statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zarcstat</code></td> <td>[<code>-havxp</code>] [<code>-f</code> <var>field</var>[,<var>field</var>…]] [<code>-o</code> <var>file</var>] [<code>-s</code> <var>string</var>] [<var>interval</var>] [<var>count</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zarcstat</code> prints various ZFS ARC and L2ARC statistics in vmstat-like fashion:</p> <dl> 
<dt><b>c</b></dt> 
<dd>ARC target size</dd> 
<dt><b>dh%</b></dt> 
<dd>Demand hit percentage</dd> 
<dt><b>di%</b></dt> 
<dd>Demand I/O hit percentage</dd> 
<dt><b>dm%</b></dt> 
<dd>Demand miss percentage</dd> 
<dt><b>ddh%</b></dt> 
<dd>Demand data hit percentage</dd> 
<dt><b>ddi%</b></dt> 
<dd>Demand data I/O hit percentage</dd> 
<dt><b>ddm%</b></dt> 
<dd>Demand data miss percentage</dd> 
<dt><b>dmh%</b></dt> 
<dd>Demand metadata hit percentage</dd> 
<dt><b>dmi%</b></dt> 
<dd>Demand metadata I/O hit percentage</dd> 
<dt><b>dmm%</b></dt> 
<dd>Demand metadata miss percentage</dd> 
<dt><b>mfu</b></dt> 
<dd>MFU list hits per second</dd> 
<dt><b>mh%</b></dt> 
<dd>Metadata hit percentage</dd> 
<dt><b>mi%</b></dt> 
<dd>Metadata I/O hit percentage</dd> 
<dt><b>mm%</b></dt> 
<dd>Metadata miss percentage</dd> 
<dt><b>mru</b></dt> 
<dd>MRU list hits per second</dd> 
<dt><b>ph%</b></dt> 
<dd>Prefetch hits percentage</dd> 
<dt><b>pi%</b></dt> 
<dd>Prefetch I/O hits percentage</dd> 
<dt><b>pm%</b></dt> 
<dd>Prefetch miss percentage</dd> 
<dt><b>pdh%</b></dt> 
<dd>Prefetch data hits percentage</dd> 
<dt><b>pdi%</b></dt> 
<dd>Prefetch data I/O hits percentage</dd> 
<dt><b>pdm%</b></dt> 
<dd>Prefetch data miss percentage</dd> 
<dt><b>pmh%</b></dt> 
<dd>Prefetch metadata hits percentage</dd> 
<dt><b>pmi%</b></dt> 
<dd>Prefetch metadata I/O hits percentage</dd> 
<dt><b>pmm%</b></dt> 
<dd>Prefetch metadata miss percentage</dd> 
<dt><b>dhit</b></dt> 
<dd>Demand hits per second</dd> 
<dt><b>dioh</b></dt> 
<dd>Demand I/O hits per second</dd> 
<dt><b>dmis</b></dt> 
<dd>Demand misses per second</dd> 
<dt><b>ddhit</b></dt> 
<dd>Demand data hits per second</dd> 
<dt><b>ddioh</b></dt> 
<dd>Demand data I/O hits per second</dd> 
<dt><b>ddmis</b></dt> 
<dd>Demand data misses per second</dd> 
<dt><b>dmhit</b></dt> 
<dd>Demand metadata hits per second</dd> 
<dt><b>dmioh</b></dt> 
<dd>Demand metadata I/O hits per second</dd> 
<dt><b>dmmis</b></dt> 
<dd>Demand metadata misses per second</dd> 
<dt><b>hit%</b></dt> 
<dd>ARC hit percentage</dd> 
<dt><b>hits</b></dt> 
<dd>ARC hits per second</dd> 
<dt><b>ioh%</b></dt> 
<dd>ARC I/O hits percentage</dd> 
<dt><b>iohs</b></dt> 
<dd>ARC I/O hits per second</dd> 
<dt><b>mfug</b></dt> 
<dd>MFU ghost list hits per second</dd> 
<dt><b>mhit</b></dt> 
<dd>Metadata hits per second</dd> 
<dt><b>mioh</b></dt> 
<dd>Metadata I/O hits per second</dd> 
<dt><b>miss</b></dt> 
<dd>ARC misses per second</dd> 
<dt><b>mmis</b></dt> 
<dd>Metadata misses per second</dd> 
<dt><b>mrug</b></dt> 
<dd>MRU ghost list hits per second</dd> 
<dt><b>phit</b></dt> 
<dd>Prefetch hits per second</dd> 
<dt><b>pioh</b></dt> 
<dd>Prefetch I/O hits per second</dd> 
<dt><b>pmis</b></dt> 
<dd>Prefetch misses per second</dd> 
<dt><b>pdhit</b></dt> 
<dd>Prefetch data hits per second</dd> 
<dt><b>pdioh</b></dt> 
<dd>Prefetch data I/O hits per second</dd> 
<dt><b>pdmis</b></dt> 
<dd>Prefetch data misses per second</dd> 
<dt><b>pmhit</b></dt> 
<dd>Prefetch metadata hits per second</dd> 
<dt><b>pmioh</b></dt> 
<dd>Prefetch metadata I/O hits per second</dd> 
<dt><b>pmmis</b></dt> 
<dd>Prefetch metadata misses per second</dd> 
<dt><b>read</b></dt> 
<dd>Total ARC accesses per second</dd> 
<dt><b>time</b></dt> 
<dd>Current time</dd> 
<dt><b>size</b></dt> 
<dd>ARC size</dd> 
<dt><b>arcsz</b></dt> 
<dd>Alias for <b>size</b></dd> 
<dt><b>unc</b></dt> 
<dd>Uncached list hits per second</dd> 
<dt><b>dread</b></dt> 
<dd>Demand accesses per second</dd> 
<dt><b>ddread</b></dt> 
<dd>Demand data accesses per second</dd> 
<dt><b>dmread</b></dt> 
<dd>Demand metadata accesses per second</dd> 
<dt><b>eskip</b></dt> 
<dd>evict_skip per second</dd> 
<dt><b>miss%</b></dt> 
<dd>ARC miss percentage</dd> 
<dt><b>mread</b></dt> 
<dd>Metadata accesses per second</dd> 
<dt><b>pread</b></dt> 
<dd>Prefetch accesses per second</dd> 
<dt><b>pdread</b></dt> 
<dd>Prefetch data accesses per second</dd> 
<dt><b>pmread</b></dt> 
<dd>Prefetch metadata accesses per second</dd> 
<dt><b>l2hit%</b></dt> 
<dd>L2ARC access hit percentage</dd> 
<dt><b>l2hits</b></dt> 
<dd>L2ARC hits per second</dd> 
<dt><b>l2miss</b></dt> 
<dd>L2ARC misses per second</dd> 
<dt><b>l2read</b></dt> 
<dd>Total L2ARC accesses per second</dd> 
<dt><b>l2pref</b></dt> 
<dd>L2ARC prefetch allocated size per second</dd> 
<dt><b>l2pref%</b></dt> 
<dd>L2ARC prefetch allocated size percentage</dd> 
<dt><b>l2mfu</b></dt> 
<dd>L2ARC MFU allocated size per second</dd> 
<dt><b>l2mfu%</b></dt> 
<dd>L2ARC MFU allocated size percentage</dd> 
<dt><b>l2mru</b></dt> 
<dd>L2ARC MRU allocated size per second</dd> 
<dt><b>l2mru%</b></dt> 
<dd>L2ARC MRU allocated size percentage</dd> 
<dt><b>l2data</b></dt> 
<dd>L2ARC data (buf content) allocated size per second</dd> 
<dt><b>l2data%</b></dt> 
<dd>L2ARC data (buf content) allocated size percentage</dd> 
<dt><b>l2meta</b></dt> 
<dd>L2ARC metadata (buf content) allocated size per second</dd> 
<dt><b>l2meta%</b></dt> 
<dd>L2ARC metadata (buf content) allocated size percentage</dd> 
<dt><b>l2size</b></dt> 
<dd>Size of the L2ARC</dd> 
<dt><b>mtxmis</b></dt> 
<dd>mutex_miss per second</dd> 
<dt><b>l2bytes</b></dt> 
<dd>Bytes read per second from the L2ARC</dd> 
<dt><b>l2wbytes</b></dt> 
<dd>Bytes written per second to the L2ARC</dd> 
<dt><b>l2miss%</b></dt> 
<dd>L2ARC access miss percentage</dd> 
<dt><b>l2asize</b></dt> 
<dd>Actual (compressed) size of the L2ARC</dd> 
<dt><b>cmpsz</b></dt> 
<dd>Compressed size</dd> 
<dt><b>cmpsz%</b></dt> 
<dd>Compressed size percentage</dd> 
<dt><b>ovhsz</b></dt> 
<dd>Overhead size</dd> 
<dt><b>ovhsz%</b></dt> 
<dd>Overhead size percentage</dd> 
<dt><b>bonsz</b></dt> 
<dd>Bonus size</dd> 
<dt><b>bonsz%</b></dt> 
<dd>Bonus size percentage</dd> 
<dt><b>dnosz</b></dt> 
<dd>Dnode size</dd> 
<dt><b>dnosz%</b></dt> 
<dd>Dnode size percentage</dd> 
<dt><b>dbusz</b></dt> 
<dd>Dbuf size</dd> 
<dt><b>dbusz%</b></dt> 
<dd>Dbuf size percentage</dd> 
<dt><b>hdrsz</b></dt> 
<dd>Header size</dd> 
<dt><b>hdrsz%</b></dt> 
<dd>Header size percentage</dd> 
<dt><b>l2hsz</b></dt> 
<dd>L2 header size</dd> 
<dt><b>l2hsz%</b></dt> 
<dd>L2 header size percentage</dd> 
<dt><b>abdsz</b></dt> 
<dd>ABD chunk waste size</dd> 
<dt><b>abdsz%</b></dt> 
<dd>ABD chunk waste size percentage</dd> 
<dt><b>datatg</b></dt> 
<dd>ARC data target</dd> 
<dt><b>datatg%</b></dt> 
<dd>ARC data target percentage</dd> 
<dt><b>datasz</b></dt> 
<dd>ARC data size</dd> 
<dt><b>datasz%</b></dt> 
<dd>ARC data size percentage</dd> 
<dt><b>metatg</b></dt> 
<dd>ARC metadata target</dd> 
<dt><b>metatg%</b></dt> 
<dd>ARC metadata target percentage</dd> 
<dt><b>metasz</b></dt> 
<dd>ARC metadata size</dd> 
<dt><b>metasz%</b></dt> 
<dd>ARC metadata size percentage</dd> 
<dt><b>anosz</b></dt> 
<dd>Anonymous size</dd> 
<dt><b>anosz%</b></dt> 
<dd>Anonymous size percentage</dd> 
<dt><b>anoda</b></dt> 
<dd>Anonymous data size</dd> 
<dt><b>anoda%</b></dt> 
<dd>Anonymous data size percentage</dd> 
<dt><b>anome</b></dt> 
<dd>Anonymous metadata size</dd> 
<dt><b>anome%</b></dt> 
<dd>Anonymous metadata size percentage</dd> 
<dt><b>anoed</b></dt> 
<dd>Anonymous evictable data size</dd> 
<dt><b>anoed%</b></dt> 
<dd>Anonymous evictable data size percentage</dd> 
<dt><b>anoem</b></dt> 
<dd>Anonymous evictable metadata size</dd> 
<dt><b>anoem%</b></dt> 
<dd>Anonymous evictable metadata size percentage</dd> 
<dt><b>mfutg</b></dt> 
<dd>MFU target</dd> 
<dt><b>mfutg%</b></dt> 
<dd>MFU target percentage</dd> 
<dt><b>mfudt</b></dt> 
<dd>MFU data target</dd> 
<dt><b>mfudt%</b></dt> 
<dd>MFU data target percentage</dd> 
<dt><b>mfumt</b></dt> 
<dd>MFU metadata target</dd> 
<dt><b>mfumt%</b></dt> 
<dd>MFU metadata target percentage</dd> 
<dt><b>mfusz</b></dt> 
<dd>MFU size</dd> 
<dt><b>mfusz%</b></dt> 
<dd>MFU size percentage</dd> 
<dt><b>mfuda</b></dt> 
<dd>MFU data size</dd> 
<dt><b>mfuda%</b></dt> 
<dd>MFU data size percentage</dd> 
<dt><b>mfume</b></dt> 
<dd>MFU metadata size</dd> 
<dt><b>mfume%</b></dt> 
<dd>MFU metadata size percentage</dd> 
<dt><b>mfued</b></dt> 
<dd>MFU evictable data size</dd> 
<dt><b>mfued%</b></dt> 
<dd>MFU evictable data size percentage</dd> 
<dt><b>mfuem</b></dt> 
<dd>MFU evictable metadata size</dd> 
<dt><b>mfuem%</b></dt> 
<dd>MFU evictable metadata size percentage</dd> 
<dt><b>mfugsz</b></dt> 
<dd>MFU ghost size</dd> 
<dt><b>mfugd</b></dt> 
<dd>MFU ghost data size</dd> 
<dt><b>mfugm</b></dt> 
<dd>MFU ghost metadata size</dd> 
<dt><b>mrutg</b></dt> 
<dd>MRU target</dd> 
<dt><b>mrutg%</b></dt> 
<dd>MRU target percentage</dd> 
<dt><b>mrudt</b></dt> 
<dd>MRU data target</dd> 
<dt><b>mrudt%</b></dt> 
<dd>MRU data target percentage</dd> 
<dt><b>mrumt</b></dt> 
<dd>MRU metadata target</dd> 
<dt><b>mrumt%</b></dt> 
<dd>MRU metadata target percentage</dd> 
<dt><b>mrusz</b></dt> 
<dd>MRU size</dd> 
<dt><b>mrusz%</b></dt> 
<dd>MRU size percentage</dd> 
<dt><b>mruda</b></dt> 
<dd>MRU data size</dd> 
<dt><b>mruda%</b></dt> 
<dd>MRU data size percentage</dd> 
<dt><b>mrume</b></dt> 
<dd>MRU metadata size</dd> 
<dt><b>mrume%</b></dt> 
<dd>MRU metadata size percentage</dd> 
<dt><b>mrued</b></dt> 
<dd>MRU evictable data size</dd> 
<dt><b>mrued%</b></dt> 
<dd>MRU evictable data size percentage</dd> 
<dt><b>mruem</b></dt> 
<dd>MRU evictable metadata size</dd> 
<dt><b>mruem%</b></dt> 
<dd>MRU evictable metadata size percentage</dd> 
<dt><b>mrugsz</b></dt> 
<dd>MRU ghost size</dd> 
<dt><b>mrugd</b></dt> 
<dd>MRU ghost data size</dd> 
<dt><b>mrugm</b></dt> 
<dd>MRU ghost metadata size</dd> 
<dt><b>uncsz</b></dt> 
<dd>Uncached size</dd> 
<dt><b>uncsz%</b></dt> 
<dd>Uncached size percentage</dd> 
<dt><b>uncda</b></dt> 
<dd>Uncached data size</dd> 
<dt><b>uncda%</b></dt> 
<dd>Uncached data size percentage</dd> 
<dt><b>uncme</b></dt> 
<dd>Uncached metadata size</dd> 
<dt><b>uncme%</b></dt> 
<dd>Uncached metadata size percentage</dd> 
<dt><b>unced</b></dt> 
<dd>Uncached evictable data size</dd> 
<dt><b>unced%</b></dt> 
<dd>Uncached evictable data size percentage</dd> 
<dt><b>uncem</b></dt> 
<dd>Uncached evictable metadata size</dd> 
<dt><b>uncem%</b></dt> 
<dd>Uncached evictable metadata size percentage</dd> 
<dt><b>grow</b></dt> 
<dd>ARC grow disabled</dd> 
<dt><b>need</b></dt> 
<dd>ARC reclaim needed</dd> 
<dt><b>free</b></dt> 
<dd>The ARC's idea of how much free memory there is, which includes evictable memory in the page cache. Since the ARC tries to keep <b>avail</b> above zero, <b>avail</b> is usually more instructive to observe than <b>free</b>.</dd> 
<dt><b>avail</b></dt> 
<dd>The ARC's idea of how much free memory is available to it, which is a bit less than <b>free</b>. May temporarily be negative, in which case the ARC will reduce the target size <b>c</b>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>Print all possible stats.</dd> 
<dt><code>-f</code></dt> 
<dd>Display only specific fields. See DESCRIPTION for supported statistics.</dd> 
<dt><code>-h</code></dt> 
<dd>Display help message.</dd> 
<dt><code>-o</code></dt> 
<dd>Report statistics to a file instead of the standard output.</dd> 
<dt><code>-p</code></dt> 
<dd>Disable auto-scaling of numerical fields (for raw, machine-parsable values).</dd> 
<dt><code>-s</code></dt> 
<dd>Display data with a specified separator (default: 2 spaces).</dd> 
<dt><code>-x</code></dt> 
<dd>Print extended stats (same as <code>-f</code> <b>time</b>,<b>mfu</b>,<b>mru</b>,<b>mfug</b>,<b>mrug</b>,<b>eskip</b>,<b>mtxmis</b>,<b>dread</b>,<b>pread</b>,<b>read</b>).</dd> 
<dt><code>-v</code></dt> 
<dd>Show field headers and definitions</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands are supported:</p> <dl> 
<dt><var>interval</var></dt> 
<dd>Specify the sampling interval in seconds.</dd> 
<dt><var>count</var></dt> 
<dd>Display only <var>count</var> reports.</dd>
</dl>
