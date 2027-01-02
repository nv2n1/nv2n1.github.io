---
title: "dsc-datatool-transformer-reranger(7)"
name: "dsc-datatool-transformer-reranger"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-transformer-reranger/"
description: "ReRanger – Rewrite ranged or numerical statistics into other ranges."
---

<p>ReRanger – Rewrite ranged or numerical statistics into other ranges.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--transform</b> <i>&quot;;ReRanger;&lt;dataset&gt;;&lt;options...&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This transformer can re-range values in datasets to new rangers.</p>
<p>It supports both values that are a single numerical value or one that is already a range itself (<i>num-num</i>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>dataset</b></dt> 
<dd>See <i>dsc-datatool</i>(1) on how to specify which dataset(s) to run the transformer on.</dd> 
<dt><b>key</b>=[low|mid|high]</dt> 
<dd>Specify what value to use when re-ranging an already ranged value (low-high). <p>Default to <i>mid</i>, which is high minus low then divided by 2.</p> </dd> 
<dt><b>func</b>=&lt;func&gt;</dt> 
<dd>The function to use when aggregating multiple values into a new ranger, default to <i>sum</i>. <p>Currently only one function exists, <i>sum</i>, which adds the sum of all values into the new range.</p> </dd> 
<dt><b>allow_invalid_keys</b></dt> 
<dd>If given the &quot;invalid&quot; keys/values that is not numerical or a range will be passed through unmodified.</dd> 
<dt><b>range</b>=&lt;/num&gt;</dt> 
<dd>The new range given as <i>/number</i> (required). <p>For example <i>range=/64</i> will re-range all values into buckets of 64, 0-63, 64-127 and so on.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsc-datatool</b>(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
