---
title: "amlabel(8)"
name: "amlabel"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amlabel/"
description: "amlabel – label an Amanda tape"
---

<p>amlabel – label an Amanda tape</p> <h2>SYNOPSIS</h2>
<pre><code>amlabel [--barcode barcode] [--meta meta-label] [--pool pool] [--storage storage] [--assign] [-f] [--version] [-o configoption...] config [label] [slot slot]</code></pre><h2>DESCRIPTION</h2>
<p>This command applies a label to an Amanda volume, erasing the volume in the process.</p>
<p>Amanda uses labels to identify volumes: <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8) and <b><a href="/docs/linux/man/8-amflush/">amflush</a></b>(8) verify the label before writing to make sure the proper volume is loaded, and the recovery programs use the label to ensure they are reading the data they expect.</p>
<p>If no [<i>slot</i>] and no [<i>barcode</i>] is given, then <b>amlabel</b> labels the tape in the current slot of the default changer. If a slot is given, it labels the volume in that slot. If a barcode is given, it labels the volume with that barcode. <i>Label</i> may be any string that does not contain whitespace and that matches the <b>labelstr</b> (see <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)).</p>
<p>If [<i>label</i>] is not given, an autolabel is generated, see <b>autolabel</b> in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5).</p>
<p>If [<b>--assign</b>] is given, the <i>label</i> is interpretad as an expression and the <i>barcode</i>, <i>meta-label</i>, <i>pool</i>, <i>storage</i> and config are assigned to all labels matching the expression, the volumes are not labelled. The labels must already be in the tapelist file.</p>
<p>This command also appends the new volume to the <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5) file, so that they will be used in the order they are labeled (depending on the taperscan in use — see <b><a href="/docs/linux/man/7-amanda-taperscan/">amanda-taperscan</a></b>(7)).</p>
<p>As a precaution, <b>amlabel</b> will not write a label if the volume already contains an active label or if the label specified is on an active tape. The [-f] (force) flag bypasses these verifications.</p> <h2>OPTIONS</h2>
<p><b>--barcode </b><b></b><i>barcode</i></p>
<p>With [--assign], assign the barcode to the label. Without [--assign], label the volume with that barcode.</p>
<p><b>--meta </b><b></b><i>meta-label</i></p>
<p>Assign the meta label to the label after labeling the volume.</p>
<p><b>--pool </b><b></b><i>pool</i></p>
<p>Assign the pool to the label after labeling the volume.</p>
<p><b>--storage </b><b></b><i>storage</i></p>
<p>Assign the storage to the label, it can only be used with <b>--assign</b>, you can't assign a storage to a new labelled volume.</p>
<p><b>--assign</b></p>
<p>Assign the barcode or meta-label to the label without labeling the volume. The label must already be in the tapelist file.</p>
<p><b>-f</b></p>
<p>Force the label operation; see above</p>
<p><b>--version</b></p>
<p>Output version information</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>EXAMPLE</h2>
<p>Write an Amanda label with the string &quot;DMP000&quot; on the current volume:</p>
<pre>% amlabel daily DMP000 </pre>
<p>Label the tape in slot 3 of the changer with the label &quot;DMP003&quot;:</p>
<pre>% amlabel daily DMP003 slot 3 </pre> <h2>MESSAGES</h2>
<p>Label '<i>label</i>' doesn't match labelstr '<i>labelstr</i>'</p>
<p>The given label does not match the configured labelstr. Even with <b>-f</b>, this is an error.</p>
<p>Label '<i>label</i>' already on a volume</p>
<p>The given label is already on another volume in the tapelist, and Amanda will not write it to this volume unless forced.</p>
<p>Found label '<i>label</i>', but it is not from configuration <i>config</i>.</p>
<p>The label <b>amlabel</b> found on the volume does not match this configuration's <b>labelstr</b>, so it is probably part of a different Amanda configuration. Amanda will not overwrite the label unless it is forced.</p>
<p>Volume with label '<i>label</i>' contains data from this configuration.</p>
<p>The label <b>amlabel</b> found on the volume still has valid data on it and Amanda will not overwrite it unless forced. Note that this does not distinguish between active and inactive volumes.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5), <b><a href="/docs/linux/man/7-amanda-taperscan/">amanda-taperscan</a></b>(7), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/8-amflush/">amflush</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
