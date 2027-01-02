---
title: "lshowmount(8)"
name: "lshowmount"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lshowmount/"
description: "lshowmount – show lustre exports"
---

<p>lshowmount – show lustre exports</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lshowmount</code></td> <td>[<b>-ehlv</b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lshowmount</b> Utility to show the hosts that have lustre currently mounted to a server. This utility looks for any exports from the mgs, mds, and obdfilter.</p> <h2>OPTIONS</h2>
<p><b>lshowmount</b> accepts the following options:</p>
<dl> 
<dt><b>-e</b>, <b>--enumerate</b></dt> 
<dd>causes <b>lshowmount</b> to list each client mounted on a separate line instead of trying to compress the list of clients into a hostrange string.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>causes <b>lshowmount</b> to print out a usage message.</dd> 
<dt><b>-l</b>, <b>--lookup</b></dt> 
<dd>causes <b>lshowmount</b> to try to lookup the hostname for nids that look like IP addresses.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>causes <b>lshowmount</b> to output export information for each service instead of only displaying the aggregate information for all Lustre services on the server.</dd>
</dl> <h2>FILES</h2>
<pre>/proc/fs/lustre/mgs/&lt;server&gt;/exports/&lt;uuid&gt;/nid
/proc/fs/lustre/mds/&lt;server&gt;/exports/&lt;uuid&gt;/nid
/proc/fs/lustre/obdfilter/&lt;server&gt;/exports/&lt;uuid&gt;/nid
</pre> <h2>AUTHORS</h2>
<p>Herb Wartens</p> <h2>AVAILABILITY</h2>
<p><b>lshowmount</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p>
