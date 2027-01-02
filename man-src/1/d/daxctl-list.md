---
title: "daxctl-list(1)"
name: "daxctl-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxctl-list/"
description: "daxctl-list – dump the platform Device-DAX regions, devices, and attributes in json."
---

<p>daxctl-list – dump the platform Device-DAX regions, devices, and attributes in json.</p> <h2>SYNOPSIS</h2>
<pre><code>daxctl list [&lt;options&gt;]</code></pre><p>Walk all the device-dax-regions in the system and list all device instances along with some of their major attributes.</p><p>Options can be specified to limit the output to objects of a certain class. Where the classes are regions or devices. By default, daxctl list with no options is equivalent to:</p><pre><code>daxctl list --devices</code></pre><h2>EXAMPLE</h2> <pre># daxctl list --regions --devices
{
  &quot;id&quot;:1,
  &quot;devices&quot;:[
    {
      &quot;chardev&quot;:&quot;dax1.0&quot;,
      &quot;size&quot;:3233808384
    }
  ]
}</pre> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>A device-dax region is a contiguous range of memory that hosts one or more /dev/daxX.Y devices, where X is the region id and Y is the device instance id. The keyword <i>all</i> can be specified to carry out the operation on every region in the system.</p>
<p>-d, --dev=</p>
<p>Specify a dax device name, &lt;region id&gt;.&lt;instance id&gt; tuple, or keyword <i>all</i> to filter the listing. For example to list the first device instance in region1:</p>
 <pre># daxctl list --dev=1.0
{
  &quot;chardev&quot;:&quot;dax1.0&quot;,
  &quot;size&quot;:3233808384
}</pre> <p>-D, --devices</p>
<p>Include device-dax instance info in the listing (default)</p>
<p>-M, --mappings</p>
<p>Include device-dax instance mappings info in the listing</p>
<p>-R, --regions</p>
<p>Include region info in the listing</p>
<p>-i, --idle</p>
<p>Include idle (not enabled / zero-sized) devices in the listing</p>
<p>-u, --human</p>
<p>By default <i>daxctl list</i> will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings. Example:</p>
 <pre># daxctl list
{
  &quot;chardev&quot;:&quot;dax1.0&quot;,
  &quot;size&quot;:32828817408
}
# daxctl list --human
{
  &quot;chardev&quot;:&quot;dax1.0&quot;,
  &quot;size&quot;:&quot;30.57 GiB (32.83 GB)&quot;
}</pre> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
