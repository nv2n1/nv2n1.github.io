---
title: "corosync-cmapctl(8)"
name: "corosync-cmapctl"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-cmapctl/"
description: "corosync-cmapctl: – A tool for accessing the object database."
---

<p>corosync-cmapctl: – A tool for accessing the object database.</p> <h2>DESCRIPTION</h2>
<p>usage: corosync-cmapctl [-b] [-DdghsTt] [-m map] [-p filename] [params...]</p>
<p><b>-b</b> show binary values</p>
<p><b>-m</b> select map to use</p>
<dl> 
 
<dd>The default map is 'icmap' which contains configuration information and some runtime variables used by corosync. A 'stats' map is also available which displays network statistics - in great detail when knet is used as the transport. Tracking of individual keys (but not prefixes) works on the stats map but notifications are sent on a timer, and not every time a value changes.  </dd>
</dl> <h3>Set key:</h3>
<dl> 
 
<dd>corosync-cmapctl <b>-s</b> key_name type value</dd> 
 
<dd>where type is one of ([i|u][8|16|32|64] | flt | dbl | str | bin) for bin, value is file name (or - for stdin)</dd>
</dl> <h3>Load settings from a file:</h3>
<dl> 
 
<dd>corosync-cmapctl <b>-p</b> filename</dd> 
 
<dd>the format of the file is: [^[^]]&lt;key_name&gt;[ &lt;type&gt; &lt;value&gt;]</dd> 
 
<dd>Keys prefixed with single caret ('^') are deleted (see <b>-d</b>).</dd> 
 
<dd>Keys (actually prefixes) prefixed with double caret ('^^') are deleted by prefix (see <b>-D</b>).</dd> 
 
<dd>&lt;type&gt; and &lt;value&gt; are optional (not checked) in above cases.</dd> 
 
<dd>Other keys are set (see <b>-s</b>) so both &lt;type&gt; and &lt;value&gt; are required.</dd>
</dl> <h3>Delete key:</h3>
<dl> 
 
<dd>corosync-cmapctl <b>-d</b> key_name...</dd>
</dl> <h3>Delete multiple keys with prefix:</h3>
<dl> 
 
<dd>corosync-cmapctl <b>-D</b> key_prefix...</dd>
</dl> <h3>Get key:</h3>
<dl> 
 
<dd>corosync-cmapctl [-b] <b>-g</b> key_name...</dd>
</dl> <h3>Quiet output:</h3>
<dl> 
 
<dd>corosync-cmapctl [-b] <b>-q</b> <b>-g</b> key_name...</dd>
</dl> <h3>Display all keys:</h3>
<dl> 
 
<dd>corosync-cmapctl [-b]</dd>
</dl> <h3>Display keys with prefix key_name:</h3>
<dl> 
 
<dd>corosync-cmapctl [-b] key_name...</dd>
</dl> <h3>Track changes on keys with key_name:</h3>
<dl> 
 
<dd>corosync-cmapctl [-b] <b>-t</b> key_name</dd>
</dl> <h3>Track changes on keys with key prefix:</h3>
<dl> 
 
<dd>corosync-cmapctl [-b] <b>-T</b> key_prefix</dd>
</dl> <h3>Clear statistics (-mstats is implied)</h3>
<dl> 
 
<dd>corosync-cmapctl <b>-C</b> [ipc|totem|knet|all]  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cmap_overview</b>(3), <b>cmap_keys</b>(7)</p>
