---
title: "ceph-dencoder(8)"
name: "ceph-dencoder"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ceph-dencoder/"
description: "ceph-dencoder – ceph encoder/decoder utility"
---

<p>ceph-dencoder – ceph encoder/decoder utility</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-dencoder [commands...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ceph-dencoder</b> is a utility to encode, decode, and dump ceph data structures. It is used for debugging and for testing inter-version compatibility.</p>
<p><b>ceph-dencoder</b> takes a simple list of commands and performs them in order.</p> <h2>COMMANDS</h2> <dl> 
<dt><b>version</b></dt> 
<dd>Print the version string for the <b>ceph-dencoder</b> binary.</dd>
</dl><dl> 
<dt><b>import &lt;file&gt;</b></dt> 
<dd>Read a binary blob of encoded data from the given file. It will be placed in an in-memory buffer.</dd>
</dl><dl> 
<dt><b>export &lt;file&gt;</b></dt> 
<dd>Write the contents of the current in-memory buffer to the given file.</dd>
</dl><dl> 
<dt><b>list_types</b></dt> 
<dd>List the data types known to this build of <b>ceph-dencoder</b>.</dd>
</dl><dl> 
<dt><b>type &lt;name&gt;</b></dt> 
<dd>Select the given type for future <b>encode</b> or <b>decode</b> operations.</dd>
</dl><dl> 
<dt><b>skip &lt;bytes&gt;</b></dt> 
<dd>Seek &lt;bytes&gt; into the imported file before reading data structure, use this with objects that have a preamble/header before the object of interest.</dd>
</dl><dl> 
<dt><b>decode</b></dt> 
<dd>Decode the contents of the in-memory buffer into an instance of the previously selected type. If there is an error, report it.</dd>
</dl><dl> 
<dt><b>encode</b></dt> 
<dd>Encode the contents of the in-memory instance of the previously selected type to the in-memory buffer.</dd>
</dl><dl> 
<dt><b>dump_json</b></dt> 
<dd>Print a JSON-formatted description of the in-memory object.</dd>
</dl><dl> 
<dt><b>count_tests</b></dt> 
<dd>Print the number of built-in test instances of the previously selected type that <b>ceph-dencoder</b> is able to generate.</dd>
</dl><dl> 
<dt><b>select_test &lt;n&gt;</b></dt> 
<dd>Select the given built-in test instance as the in-memory instance of the type.</dd>
</dl><dl> 
<dt><b>get_features</b></dt> 
<dd>Print the decimal value of the feature set supported by this version of <b>ceph-dencoder</b>. Each bit represents a feature. These correspond to CEPH_FEATURE_* defines in src/include/ceph_features.h.</dd>
</dl><dl> 
<dt><b>set_features &lt;f&gt;</b></dt> 
<dd>Set the feature bits provided to <b>encode</b> to <i>f</i>. This allows you to encode objects such that they can be understood by old versions of the software (for those types that support it).</dd>
</dl><h2>EXAMPLE</h2>
<p>Say you want to examine an attribute on an object stored by <b>ceph-osd</b>. You can do this:</p> 
<pre>$ cd /mnt/osd.12/current/2.b_head
$ attr -l foo_bar_head_EFE6384B
Attribute &quot;ceph.snapset&quot; has a 31 byte value for foo_bar_head_EFE6384B
Attribute &quot;ceph._&quot; has a 195 byte value for foo_bar_head_EFE6384B
$ attr foo_bar_head_EFE6384B -g ceph._ -q &gt; /tmp/a
$ ceph-dencoder type object_info_t import /tmp/a decode dump_json
{ &quot;oid&quot;: { &quot;oid&quot;: &quot;foo&quot;,
      &quot;key&quot;: &quot;bar&quot;,
      &quot;snapid&quot;: -2,
      &quot;hash&quot;: 4024842315,
      &quot;max&quot;: 0},
  &quot;locator&quot;: { &quot;pool&quot;: 2,
      &quot;preferred&quot;: -1,
      &quot;key&quot;: &quot;bar&quot;},
  &quot;category&quot;: &quot;&quot;,
  &quot;version&quot;: &quot;9'1&quot;,
  &quot;prior_version&quot;: &quot;0'0&quot;,
  &quot;last_reqid&quot;: &quot;client.4116.0:1&quot;,
  &quot;size&quot;: 1681,
  &quot;mtime&quot;: &quot;2012-02-21 08:58:23.666639&quot;,
  &quot;lost&quot;: 0,
  &quot;wrlock_by&quot;: &quot;unknown.0.0:0&quot;,
  &quot;snaps&quot;: [],
  &quot;truncate_seq&quot;: 0,
  &quot;truncate_size&quot;: 0,
  &quot;watchers&quot;: {}}
</pre>
<p>Alternatively, perhaps you wish to dump an internal CephFS metadata object, you might do that like this:</p> 
<pre>$ rados -p metadata get mds_snaptable mds_snaptable.bin
$ ceph-dencoder type SnapServer skip 8 import mds_snaptable.bin decode dump_json
{ &quot;snapserver&quot;: { &quot;last_snap&quot;: 1,
   &quot;pending_noop&quot;: [],
   &quot;snaps&quot;: [],
   &quot;need_to_purge&quot;: {},
   &quot;pending_create&quot;: [],
   &quot;pending_destroy&quot;: []}}
</pre>
<h2>AVAILABILITY</h2>
<p><b>ceph-dencoder</b> is part of Ceph, a massively scalable, open-source, distributed storage system. Please refer to the Ceph documentation at &lt;https://docs.ceph.com&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>ceph &lt;&gt;(8)</p> <h2>Copyright</h2>
<p>2010-2014, Inktank Storage, Inc. and contributors. Licensed under Creative Commons Attribution Share Alike 3.0 (CC-BY-SA-3.0)</p>
