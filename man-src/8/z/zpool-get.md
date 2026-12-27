---
title: "zpool-get(8)"
name: "zpool-get"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-get/"
description: "zpool-get – retrieve properties of ZFS storage pools"
---

<p><code>zpool-get</code> – retrieve properties of ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>get</code> [<code>-Hp</code>] [<code>-j</code> [<var>--json-int, --json-pool-key-guid</var>]] [<code>-o</code> <var>field</var>[,<var>field</var>]…] <b>all</b>|<var>property</var>[,<var>property</var>]… [<var>pool</var>]…</td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>get</code> [<code>-Hp</code>] [<code>-j</code> [<var>--json-int</var>]] [<code>-o</code> <var>field</var>[,<var>field</var>]…] <b>all</b>|<var>property</var>[,<var>property</var>]… <var>pool</var> [<b>all-vdevs</b>|<var>vdev</var>]…</td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>set</code> <var>property</var>=<var>value</var> <var>pool</var></td> </tr>
</table><table> <tr> <td><code>zpool</code></td> <td><code>set</code> <var>property</var>=<var>value</var> <var>pool</var> <var>vdev</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zpool</code> <code>get</code> [<code>-Hp</code>] [<code>-j</code> [<var>--json-int, --json-pool-key-guid</var>]] [<code>-o</code> <var>field</var>[,<var>field</var>]…] <b>all</b>|<var>property</var>[,<var>property</var>]… [<var>pool</var>]…</dt> 
<dd>Retrieves the given list of properties (or all properties if <b>all</b> is used) for the specified storage pool(s). These properties are displayed with the following fields: <dl> 
<dt><b>name</b></dt> 
<dd>Name of storage pool.</dd> 
<dt><b>property</b></dt> 
<dd>Property name.</dd> 
<dt><b>value</b></dt> 
<dd>Property value.</dd> 
<dt><b>source</b></dt> 
<dd>Property source, either <b>default</b> or <b>local</b>.</dd> </dl> <p>See the zpoolprops(7) manual page for more information on the available pool properties.</p> <dl> 
<dt><code>-j</code>, <code>--json</code> [<var>--json-int, --json-pool-key-guid</var>]</dt> 
<dd>Display the list of properties in JSON format. Specify <b>--json-int</b> to display the numbers in integer format instead of strings in JSON output. Specify <b>--json-pool-key-guid</b> to set pool GUID as key for pool objects instead of pool name.</dd> 
<dt><code>-H</code></dt> 
<dd>Scripted mode. Do not display headers, and separate fields by a single tab instead of arbitrary space.</dd> 
<dt><code>-o</code> <var>field</var></dt> 
<dd>A comma-separated list of columns to display, defaults to <b>name</b>,<b>property</b>,<b>value</b>,<b>source</b>.</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> </dl> </dd> 
<dt><code>zpool</code> <code>get</code> [<code>-j</code> [<var>--json-int</var>]] [<code>-Hp</code>] [<code>-o</code> <var>field</var>[,<var>field</var>]…] <b>all</b>|<var>property</var>[,<var>property</var>]… <var>pool</var> [<b>all-vdevs</b>|<var>vdev</var>]…</dt> 
<dd>Retrieves the given list of properties (or all properties if <b>all</b> is used) for the specified vdevs (or all vdevs if <b>all-vdevs</b> is used) in the specified pool. These properties are displayed with the following fields: <dl> 
<dt><b>name</b></dt> 
<dd>Name of vdev.</dd> 
<dt><b>property</b></dt> 
<dd>Property name.</dd> 
<dt><b>value</b></dt> 
<dd>Property value.</dd> 
<dt><b>source</b></dt> 
<dd>Property source, either <b>default</b> or <b>local</b>.</dd> </dl> <p>See the vdevprops(7) manual page for more information on the available pool properties.</p> <dl> 
<dt><code>-j</code>, <code>--json</code> [<var>--json-int</var>]</dt> 
<dd>Display the list of properties in JSON format. Specify <b>--json-int</b> to display the numbers in integer format instead of strings in JSON output.</dd> 
<dt><code>-H</code></dt> 
<dd>Scripted mode. Do not display headers, and separate fields by a single tab instead of arbitrary space.</dd> 
<dt><code>-o</code> <var>field</var></dt> 
<dd>A comma-separated list of columns to display, defaults to <b>name</b>,<b>property</b>,<b>value</b>,<b>source</b>.</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> </dl> </dd> 
<dt><code>zpool</code> <code>set</code> <var>property</var>=<var>value</var> <var>pool</var></dt> 
<dd>Sets the given property on the specified pool. See the zpoolprops(7) manual page for more information on what properties can be set and acceptable values.</dd> 
<dt><code>zpool</code> <code>set</code> <var>property</var>=<var>value</var> <var>pool</var> <var>vdev</var></dt> 
<dd>Sets the given property on the specified vdev in the specified pool. See the vdevprops(7) manual page for more information on what properties can be set and acceptable values.</dd>
</dl> <h2>SEE ALSO</h2>
<p>vdevprops(7), zpool-features(7), zpoolprops(7), zpool-list(8)</p>
