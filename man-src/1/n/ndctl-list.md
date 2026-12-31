---

title: "ndctl-list(1)"
name: "ndctl-list"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-list/"
description: "ndctl-list – dump the platform nvdimm device topology and attributes in json"
---

<p>ndctl-list – dump the platform nvdimm device topology and attributes in json</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl list [&lt;options&gt;]</code></pre><p>Walk all the nvdimm buses in the system and list all attached devices along with some of their major attributes.</p><p>Options can be specified to limit the output to devices of a certain class. Where the classes are buses, dimms, regions, and namespaces. By default, ndctl list with no options is equivalent to:</p><pre><code>ndctl list --namespaces --bus=all --region=all</code></pre><h2>EXAMPLE</h2> <pre># ndctl list --buses --namespaces
{
  &quot;provider&quot;:&quot;nfit_test.1&quot;,
  &quot;dev&quot;:&quot;ndbus2&quot;,
  &quot;namespaces&quot;:[
    {
      &quot;dev&quot;:&quot;namespace9.0&quot;,
      &quot;mode&quot;:&quot;raw&quot;,
      &quot;size&quot;:33554432,
      &quot;blockdev&quot;:&quot;pmem9&quot;
    }
  ]
}
{
  &quot;provider&quot;:&quot;nfit_test.0&quot;,
  &quot;dev&quot;:&quot;ndbus1&quot;
}
{
  &quot;provider&quot;:&quot;e820&quot;,
  &quot;dev&quot;:&quot;ndbus0&quot;,
  &quot;namespaces&quot;:[
    {
      &quot;dev&quot;:&quot;namespace0.0&quot;,
      &quot;mode&quot;:&quot;fsdax&quot;,
      &quot;size&quot;:8589934592,
      &quot;blockdev&quot;:&quot;pmem0&quot;
    }
  ]
}</pre> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-d, --dimm=</p>
<p>An <i>nmemX</i> device name, or dimm id number. The dimm id number here is X in <i>nmemX</i>. Filter listing by devices that reference the given dimm. For example to see all namespaces comprised of storage capacity on nmem0:</p>
 <pre># ndctl list --dimm=nmem0 --namespaces</pre> <p>-n, --namespace=</p>
<p>An <i>namespaceX.Y</i> device name, or namespace region plus id tuple <i>X.Y</i>. Limit the namespace list to the single identified device if present.</p>
<p>-m, --mode=</p>
<p>Filter listing by the mode (<i>raw</i>, <i>fsdax</i>, <i>sector</i> or <i>devdax</i>) of the namespace(s).</p>
<p>-U, --numa-node=</p>
<p>Filter listing by numa node</p>
<p>-B, --buses</p>
<p>Include bus info in the listing</p>
<p>-D, --dimms</p>
<p>Include dimm info in the listing</p>

<pre>{
  &quot;dev&quot;:&quot;nmem0&quot;,
  &quot;id&quot;:&quot;cdab-0a-07e0-ffffffff&quot;,
  &quot;handle&quot;:0,
  &quot;phys_id&quot;:0,
  &quot;security:&quot;:&quot;disabled&quot;
}</pre>
<p>-H, --health</p>
<p>Include dimm health info in the listing. For example:</p>

<pre>{
  &quot;dev&quot;:&quot;nmem0&quot;,
  &quot;health&quot;:{
    &quot;health_state&quot;:&quot;non-critical&quot;,
    &quot;temperature_celsius&quot;:23,
    &quot;spares_percentage&quot;:75,
    &quot;alarm_temperature&quot;:true,
    &quot;alarm_spares&quot;:true,
    &quot;temperature_threshold&quot;:40,
    &quot;spares_threshold&quot;:5,
    &quot;life_used_percentage&quot;:5,
    &quot;shutdown_state&quot;:&quot;clean&quot;
  }
}</pre>
<p>-F, --firmware</p>
<p>Include firmware info in the listing, including the state and capability of runtime firmware activation:</p>
 <pre># ndctl list -BDF
[
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus2&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;,
    &quot;firmware&quot;:{
      &quot;activate_method&quot;:&quot;suspend&quot;,
      &quot;activate_state&quot;:&quot;idle&quot;
    },
    &quot;dimms&quot;:[
      {
        &quot;dev&quot;:&quot;nmem1&quot;,
        &quot;id&quot;:&quot;cdab-0a-07e0-ffffffff&quot;,
        &quot;handle&quot;:0,
        &quot;phys_id&quot;:0,
        &quot;security&quot;:&quot;disabled&quot;,
        &quot;firmware&quot;:{
          &quot;current_version&quot;:0,
          &quot;can_update&quot;:true
        }
      },
...
]</pre> <p>-X, --device-dax</p>
<p>Include device-dax (&quot;daxregion&quot;) details when a namespace is in &quot;devdax&quot; mode.</p>

<pre>{
  &quot;dev&quot;:&quot;namespace0.0&quot;,
  &quot;mode&quot;:&quot;devdax&quot;,
  &quot;size&quot;:4225761280,
  &quot;uuid&quot;:&quot;18ae1bbb-bb62-4efc-86df-4a5caacb5dcc&quot;,
  &quot;daxregion&quot;:{
    &quot;id&quot;:0,
    &quot;size&quot;:4225761280,
    &quot;align&quot;:2097152,
    &quot;devices&quot;:[
      {
        &quot;chardev&quot;:&quot;dax0.0&quot;,
        &quot;size&quot;:4225761280
      }
    ]
  }
}</pre>
<p>-R, --regions</p>
<p>Include region info in the listing</p>
<p>-N, --namespaces</p>
<p>Include namespace info in the listing. Namespace info is listed by default if no other options are specified to the command.</p>
<p>-i, --idle</p>
<p>Include idle (not enabled) devices in the listing</p>
<p>-c, --configured</p>
<p>Include configured devices (non-zero sized namespaces) regardless of whether they are enabled, or not. Other devices besides namespaces are always considered &quot;configured&quot;.</p>
<p>-C, --capabilities</p>
<p>Include region capabilities in the listing, i.e. supported namespace modes and variable properties like sector sizes and alignments.</p>
<p>-M, --media-errors</p>
<p>Include media errors (badblocks) in the listing. Note that the <i>badblock_count</i> property is included in the listing by default when the count is non-zero, otherwise it is hidden. Also, if the namespace is in <i>sector</i> mode the <i>badblocks</i> listing is not included and <i>badblock_count</i> property may include blocks that are located in metadata, or unused capacity in the namespace. Convert a <i>sector</i> namespace into <i>raw</i> mode to list precise <i>badblocks</i> offsets.</p>

<pre>{
  &quot;dev&quot;:&quot;namespace7.0&quot;,
  &quot;mode&quot;:&quot;raw&quot;,
  &quot;size&quot;:33554432,
  &quot;blockdev&quot;:&quot;pmem7&quot;,
  &quot;badblock_count&quot;:17,
  &quot;badblocks&quot;:[
    {
      &quot;offset&quot;:4,
      &quot;length&quot;:1
    },
    {
      &quot;offset&quot;:32768,
      &quot;length&quot;:8
    },
    {
      &quot;offset&quot;:65528,
      &quot;length&quot;:8
    }
  ]
}</pre>
<p>-v, --verbose</p>
<p>Increase verbosity of the output. This can be specified multiple times to be even more verbose on the informational and miscellaneous output, and can be used to override omitted flags for showing specific information.</p>
<p>•<b>-v</b> In addition to the enabled namespaces default output, show the numa_node, raw_uuid, and bad block media errors.
</p>

<p>•<b>-vv</b> Everything <i>-v</i> provides, plus automatically enable --dimms, --buses, and --regions.
</p>

<p>•<b>-vvv</b> Everything <i>-vv</i> provides, plus --health, --capabilities, --idle, and --firmware. :: The verbosity can also be scoped by the object type. For example to just list regions with capabilities and media error info.</p>  <pre># ndctl list -Ru -vvv -r 0
{
  &quot;dev&quot;:&quot;region0&quot;,
  &quot;size&quot;:&quot;4.00 GiB (4.29 GB)&quot;,
  &quot;available_size&quot;:0,
  &quot;max_available_extent&quot;:0,
  &quot;type&quot;:&quot;pmem&quot;,
  &quot;numa_node&quot;:0,
  &quot;target_node&quot;:2,
  &quot;capabilities&quot;:[
    {
      &quot;mode&quot;:&quot;sector&quot;,
      &quot;sector_sizes&quot;:[
        512,
        520,
        528,
        4096,
        4104,
        4160,
        4224
      ]
    },
    {
      &quot;mode&quot;:&quot;fsdax&quot;,
      &quot;alignments&quot;:[
        4096,
        2097152,
        1073741824
      ]
    },
    {
      &quot;mode&quot;:&quot;devdax&quot;,
      &quot;alignments&quot;:[
        4096,
        2097152,
        1073741824
      ]
    }
  ],
  &quot;persistence_domain&quot;:&quot;unknown&quot;
}</pre> <p>-u, --human</p>
<p>Format numbers representing storage sizes, or offsets as human readable strings with units instead of the default machine-friendly raw-integer data. Convert other numeric fields into hexadecimal strings.</p>
 <pre># ndctl list --region=7
{
  &quot;dev&quot;:&quot;region7&quot;,
  &quot;size&quot;:67108864,
  &quot;available_size&quot;:67108864,
  &quot;type&quot;:&quot;pmem&quot;,
  &quot;iset_id&quot;:-6382611090938810793,
  &quot;badblock_count&quot;:8
}</pre>  <pre># ndctl list --human --region=7
{
  &quot;dev&quot;:&quot;region7&quot;,
  &quot;size&quot;:&quot;64.00 MiB (67.11 MB)&quot;,
  &quot;available_size&quot;:&quot;64.00 MiB (67.11 MB)&quot;,
  &quot;type&quot;:&quot;pmem&quot;,
  &quot;iset_id&quot;:&quot;0xa76c6907811fae57&quot;,
  &quot;badblock_count&quot;:8
}</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>NDCTL_LIST_LINT</i></p>
<p>A bug in the &quot;ndctl list&quot; output needs to be fixed with care for other tooling that may have developed a dependency on the buggy behavior. The NDCTL_LIST_LINT variable is an opt-in to apply fixes, and not regress previously shipped behavior by default. This environment variable applies the following fixups:</p>
<p>•Fix &quot;ndctl list -Rv&quot; to only show region objects and not include namespace objects. ::</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a>(1)</p>
