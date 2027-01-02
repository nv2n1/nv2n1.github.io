---
title: "dsc-datatool-transformer-labler(7)"
name: "dsc-datatool-transformer-labler"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-transformer-labler/"
description: "Labler – Rewrite numeric labels to textual labels using the provided YAML data as lookup tables."
---

<p>Labler – Rewrite numeric labels to textual labels using the provided YAML data as lookup tables.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--transform</b> <i>&quot;;Labler;&lt;dataset&gt;;yaml=&lt;file&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This transformer rewrites labels in datasets based on information provided in a YAML file.</p>
<p>The YAML structure is as follows:</p>
<pre>---
dataset_name:
  DimentionName:
    DimentionValue: RewriteTo
</pre>
<p>The <i>dataset_name</i> is the name of the dataset, <i>DimentionName</i> is the name of the dimension to rewrite and <i>DimensionValue</i> is the value to change to <i>RewriteTo</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>dataset</b></dt> 
<dd>See <i>dsc-datatool</i>(1) on how to specify which dataset(s) to run the transformer on.</dd> 
<dt><b>yaml</b>=&lt;file&gt;</dt> 
<dd>The YAML file to load rewrite data from (required).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsc-datatool</b>(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
