---
title: "cxl-list(1)"
name: "cxl-list"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-list/"
description: "cxl-list – List platform CXL objects, and their attributes, in json."
---

<p>cxl-list – List platform CXL objects, and their attributes, in json.</p> <h2>SYNOPSIS</h2>
<pre><code>cxl list [&lt;options&gt;]</code></pre><p>Walk the CXL capable device hierarchy in the system and list all device instances along with some of their major attributes.</p><p>Options can be specified to limit the output to specific objects. When a single object type is specified the return json object is an array of just those objects, when multiple objects types are specified the returned object may be an array of arrays with the inner array named for the given object type. The top-level arrays are elided when the objects can nest under a higher object-type in the hierarchy. The potential top-level array names and their nesting properties are:</p><p>"anon memdevs"</p><p>(disabled memory devices) do not nest</p><p>"buses"</p><p>do not nest</p><p>"ports"</p><p>nest under buses</p><p>"endpoints"</p><pre><code>nest under ports or buses (if ports are not emitted)</code></pre><p>"memdevs"</p><pre><code>nest under endpoints or ports (if endpoints are not emitted) or buses (if endpoints and ports are not emitted)</code></pre><p>"root decoders"</p><p>nest under buses</p><p>"port decoders"</p><pre><code>nest under ports, or buses (if ports are not emitted)</code></pre><p>"endpoint decoders"</p><pre><code>nest under endpoints, or ports (if endpoints are not emitted) or buses (if endpoints and ports are not emitted)</code></pre><p>Filters can be specified as either a single identifier, a space separated quoted string, or a comma separated list. When multiple filter identifiers are specified within a filter string, like "-m mem0,mem1,mem2", they are combined as an OR filter. When multiple filter string types are specified, like "-m mem0,mem1,mem2 -p port10", they are combined as an AND filter. So, "-m mem0,mem1,mem2 -p port10" would only list objects that are beneath port10 AND map mem0, mem1, OR mem2.</p><p>Given that many topology queries seek to answer questions relative to a given memdev, buses, ports, endpoints, and decoders can be filtered by one or more memdevs. For example:</p><pre><code># cxl list -P -p switch,endpoint -m mem0
[
  {
    "port":"port1",
    "host":"ACPI0016:00",
    "endpoints:port1":[
      {
        "endpoint":"endpoint2",
        "host":"mem0"
      }
    ]
  }
]</code></pre><p>Additionally, when provisioning new interleave configurations it is useful to know which memdevs can be referenced by a given decoder like a root decoder, or mapped by a given port if the decoders are not configured.</p><pre><code># cxl list -Mu -d decoder0.0
{
  "memdev":"mem0",
  "pmem_size":"256.00 MiB (268.44 MB)",
  "serial":"0",
  "host":"0000:35:00.0"
}</code></pre><p>Note that for the -m/--memdev=, -p/--port=, and -e/--endpoint= filters a host device name can be substituted for the CXL object identifier. For -m/--memdev= this is an endpoint PCI device name of the form "DDDD:bb:dd.f" (D: Domain b: Bus d: Device f: Function) (see /sys/bus/pci/devices), for -p/--port= this is an upstream switch port PCI device name of the form "DDDD:bb:dd.f", or a PCI bus name of the form "pciDDDD:bb", and for -e/--endpoint= the host device is CXL memory device object name of the form "memX".</p><p>The --human option in addition to reformatting some fields to more human friendly strings also unwraps the array to reduce the number of lines of output.</p><h2>EXAMPLE</h2> <pre># cxl list --memdevs
[
  {
    &quot;memdev&quot;:&quot;mem0&quot;,
    &quot;pmem_size&quot;:268435456,
    &quot;serial&quot;:0,
    &quot;host&quot;:&quot;0000:35:00.0&quot;
  }
]
# cxl list -BMu
[
  {
    &quot;anon memdevs&quot;:[
      {
        &quot;memdev&quot;:&quot;mem0&quot;,
        &quot;pmem_size&quot;:&quot;256.00 MiB (268.44 MB)&quot;,
        &quot;serial&quot;:&quot;0&quot;
      }
    ]
  },
  {
    &quot;buses&quot;:[
      {
        &quot;bus&quot;:&quot;root0&quot;,
        &quot;provider&quot;:&quot;ACPI.CXL&quot;
      }
    ]
  }
]</pre> <h2>OPTIONS</h2>
<p>-m, --memdev=</p>
<p>Specify CXL memory device name(s) (&quot;mem0&quot;), device id(s) (&quot;0&quot;), and/or host device name(s) (&quot;0000:35:00.0&quot;) to filter the listing. For example:</p>
 <pre># cxl list -M --memdev=&quot;0 mem3 5&quot;
[
  {
    &quot;memdev&quot;:&quot;mem0&quot;,
    &quot;pmem_size&quot;:268435456,
    &quot;serial&quot;:0
  },
  {
    &quot;memdev&quot;:&quot;mem3&quot;,
    &quot;pmem_size&quot;:268435456,
    &quot;ram_size&quot;:268435456,
    &quot;serial&quot;:2
  },
  {
    &quot;memdev&quot;:&quot;mem5&quot;,
    &quot;pmem_size&quot;:268435456,
    &quot;ram_size&quot;:268435456,
    &quot;serial&quot;:4
  }
]</pre> <p>-s, --serial=</p>
<p>Specify CXL memory device serial number(s) to filter the listing</p>
<p>-M, --memdevs</p>
<p>Include CXL memory devices in the listing</p>
<p>-i, --idle</p>
<p>Include idle (not enabled / zero-sized) devices in the listing</p>
<p>-H, --health</p>
<p>Include health information in the memdev listing. Example listing:</p>
 <pre># cxl list -m mem0 -H
[
  {
    &quot;memdev&quot;:&quot;mem0&quot;,
    &quot;pmem_size&quot;:268435456,
    &quot;ram_size&quot;:268435456,
    &quot;health&quot;:{
      &quot;maintenance_needed&quot;:true,
      &quot;performance_degraded&quot;:true,
      &quot;hw_replacement_needed&quot;:true,
      &quot;media_normal&quot;:false,
      &quot;media_not_ready&quot;:false,
      &quot;media_persistence_lost&quot;:false,
      &quot;media_data_lost&quot;:true,
      &quot;media_powerloss_persistence_loss&quot;:false,
      &quot;media_shutdown_persistence_loss&quot;:false,
      &quot;media_persistence_loss_imminent&quot;:false,
      &quot;media_powerloss_data_loss&quot;:false,
      &quot;media_shutdown_data_loss&quot;:false,
      &quot;media_data_loss_imminent&quot;:false,
      &quot;ext_life_used&quot;:&quot;normal&quot;,
      &quot;ext_temperature&quot;:&quot;critical&quot;,
      &quot;ext_corrected_volatile&quot;:&quot;warning&quot;,
      &quot;ext_corrected_persistent&quot;:&quot;normal&quot;,
      &quot;life_used_percent&quot;:15,
      &quot;temperature&quot;:25,
      &quot;dirty_shutdowns&quot;:10,
      &quot;volatile_errors&quot;:20,
      &quot;pmem_errors&quot;:30
    }
  }
]</pre> <p>-I, --partition</p>
<p>Include partition information in the memdev listing. Example listing:</p>
 <pre># cxl list -m mem0 -I
[
  {
    &quot;memdev&quot;:&quot;mem0&quot;,
    &quot;ram_size&quot;:273535729664,
    &quot;partition_info&quot;:{
      &quot;total_size&quot;:273535729664,
      &quot;volatile_only_size&quot;:0,
      &quot;persistent_only_size&quot;:0,
      &quot;partition_alignment_size&quot;:268435456
      &quot;active_volatile_size&quot;:273535729664,
      &quot;active_persistent_size&quot;:0,
      &quot;next_volatile_size&quot;:0,
      &quot;next_persistent_size&quot;:0,
    }
  }
]</pre> <p>-A, --alert-config</p>
<p>Include alert configuration in the memdev listing. Example listing:</p>
 <pre># cxl list -m mem0 -A
[
  {
    &quot;memdev&quot;:&quot;mem0&quot;,
    &quot;pmem_size&quot;:0,
    &quot;ram_size&quot;:273535729664,
    &quot;alert_config&quot;:{
      &quot;life_used_prog_warn_threshold_valid&quot;:false,
      &quot;dev_over_temperature_prog_warn_threshold_valid&quot;:false,
      &quot;dev_under_temperature_prog_warn_threshold_valid&quot;:false,
      &quot;corrected_volatile_mem_err_prog_warn_threshold_valid&quot;:true,
      &quot;corrected_pmem_err_prog_warn_threshold_valid&quot;:false,
      &quot;life_used_prog_warn_threshold_writable&quot;:false,
      &quot;dev_over_temperature_prog_warn_threshold_writable&quot;:false,
      &quot;dev_under_temperature_prog_warn_threshold_writable&quot;:false,
      &quot;corrected_volatile_mem_err_prog_warn_threshold_writable&quot;:true,
      &quot;corrected_pmem_err_prog_warn_threshold_writable&quot;:false,
      &quot;life_used_crit_alert_threshold&quot;:0,
      &quot;life_used_prog_warn_threshold&quot;:0,
      &quot;dev_over_temperature_crit_alert_threshold&quot;:0,
      &quot;dev_under_temperature_crit_alert_threshold&quot;:0,
      &quot;dev_over_temperature_prog_warn_threshold&quot;:0,
      &quot;dev_under_temperature_prog_warn_threshold&quot;:0,
      &quot;corrected_volatile_mem_err_prog_warn_threshold&quot;:0,
      &quot;corrected_pmem_err_prog_warn_threshold&quot;:0
    },
  }
]</pre> <p>-B, --buses</p>
<p>Include <i>bus</i> / CXL root object(s) in the listing. Typically, on ACPI systems the bus object is a singleton associated with the ACPI0017 device, but there are test scenarios where there may be multiple CXL memory hierarchies.</p>
 <pre># cxl list -B
[
  {
    &quot;bus&quot;:&quot;root3&quot;,
    &quot;provider&quot;:&quot;cxl_test&quot;
  },
  {
    &quot;bus&quot;:&quot;root0&quot;,
    &quot;provider&quot;:&quot;ACPI.CXL&quot;
  }
]</pre> <p>-b, --bus=</p>
<p>Specify CXL root device name(s), device id(s), and / or CXL bus provider names to filter the listing. The supported provider names are &quot;ACPI.CXL&quot; and &quot;cxl_test&quot;.</p>
<p>-P, --ports</p>
<p>Include port objects (CXL / PCIe root ports + Upstream Switch Ports) in the listing.</p>
<p>-p, --port=</p>
<p>Specify CXL Port device name(s) (&quot;port2&quot;), device id(s) (&quot;2&quot;), host device name(s) (&quot;pci0000:34&quot;), and / or port type name(s) to filter the listing. The supported port type names are &quot;root&quot; and &quot;switch&quot;. Note that a bus object is also a port, so the following two syntaxes are equivalent:</p>
 <pre># cxl list -B
# cxl list -P -p root -S</pre>  <pre>...where the '-S/--single' is required since descendant ports are always
included in a port listing and '-S/--single' stops after listing the
bus.  Additionally, endpoint objects are ports so the following commands
are equivalent, and no '-S/--single' is required as endpoint ports are
terminal:</pre>  <pre># cxl list -E
# cxl list -P -p endpoint</pre>  <pre>By default, only 'switch' ports are listed, i.e.</pre>  <pre># cxl list -P
# cxl list -P -p switch</pre>  <pre>...are equivalent.</pre> <p>-S, --single</p>
<p>Specify whether the listing should emit all the objects that are descendants of a port that matches the port filter, or only direct descendants of the individual ports that match the filter. By default all descendant objects are listed.</p>
<p>-E, --endpoints</p>
<p>Include endpoint objects (CXL Memory Device decoders) in the listing.</p>
 <pre># cxl list -E
[
  {
    &quot;endpoint&quot;:&quot;endpoint2&quot;,
    &quot;host&quot;:&quot;mem0&quot;
  }
]</pre> <p>-e, --endpoint</p>
<p>Specify CXL endpoint device name(s), or device id(s) to filter the emitted endpoint(s).</p>
<p>-D, --decoders</p>
<p>Include decoder objects (CXL Memory decode capability instances in buses, ports, and endpoints) in the listing.</p>
<p>-d, --decoder</p>
<p>Specify CXL decoder device name(s), device id(s), or decoder type names to filter the emitted decoder(s). The format for a decoder name is &quot;decoder&lt;port_id&gt;.&lt;instance_id&gt;&quot;. The possible decoder type names are &quot;root&quot;, &quot;switch&quot;, or &quot;endpoint&quot;, similar to the port filter syntax.</p>
<p>-T, --targets</p>
<p>Extend decoder listings with downstream port target information, port and bus listings with the downstream port information, and / or regions with mapping information.</p>
 <pre># cxl list -BTu -b ACPI.CXL
{
  &quot;bus&quot;:&quot;root0&quot;,
  &quot;provider&quot;:&quot;ACPI.CXL&quot;,
  &quot;nr_dports&quot;:1,
  &quot;dports&quot;:[
    {
      &quot;dport&quot;:&quot;ACPI0016:00&quot;,
      &quot;alias&quot;:&quot;pci0000:34&quot;,
      &quot;id&quot;:&quot;0&quot;
    }
  ]
}</pre> <p>-R, --regions</p>
<p>Include region objects in the listing.</p>
<p>-X, --dax</p>
<p>Append DAX information to region listings</p>
 <pre># cxl list -RXu
{
  &quot;region&quot;:&quot;region4&quot;,
  &quot;resource&quot;:&quot;0xf010000000&quot;,
  &quot;size&quot;:&quot;512.00 MiB (536.87 MB)&quot;,
  &quot;interleave_ways&quot;:2,
  &quot;interleave_granularity&quot;:4096,
  &quot;decode_state&quot;:&quot;commit&quot;,
  &quot;daxregion&quot;:{
    &quot;id&quot;:4,
    &quot;size&quot;:&quot;512.00 MiB (536.87 MB)&quot;,
    &quot;align&quot;:2097152,
    &quot;devices&quot;:[
      {
        &quot;chardev&quot;:&quot;dax4.0&quot;,
        &quot;size&quot;:&quot;512.00 MiB (536.87 MB)&quot;,
        &quot;target_node&quot;:0,
        &quot;align&quot;:2097152,
        &quot;mode&quot;:&quot;system-ram&quot;,
        &quot;online_memblocks&quot;:0,
        &quot;total_memblocks&quot;:4
      }
    ]
  }
}</pre> <p>-r, --region</p>
<p>Specify CXL region device name(s), or device id(s), to filter the listing.</p>
<p>-L, --media-errors</p>
<p>Include media-error information. The poison list is retrieved from the device(s) and media_error records are added to the listing. Apply this option to memdevs and regions where devices support the poison list capability. &quot;offset:&quot; is relative to the region resource when listing by region and is the absolute device DPA when listing by memdev. &quot;source:&quot; is one of: External, Internal, Injected, Vendor Specific, or Unknown, as defined in CXL Specification v3.1 Table 8-140.</p>
<p>The media-errors option is only available with <i>-Dlibtracefs=enabled</i>.</p>
 <pre># cxl list -m mem9 --media-errors -u
{
  &quot;memdev&quot;:&quot;mem9&quot;,
  &quot;pmem_size&quot;:&quot;1024.00 MiB (1073.74 MB)&quot;,
  &quot;pmem_qos_class&quot;:42,
  &quot;ram_size&quot;:&quot;1024.00 MiB (1073.74 MB)&quot;,
  &quot;ram_qos_class&quot;:42,
  &quot;serial&quot;:&quot;0x5&quot;,
  &quot;numa_node&quot;:1,
  &quot;host&quot;:&quot;cxl_mem.5&quot;,
  &quot;media_errors&quot;:[
    {
      &quot;offset&quot;:&quot;0x40000000&quot;,
      &quot;length&quot;:64,
      &quot;source&quot;:&quot;Injected&quot;
    }
  ]
}
# cxl list -r region5 --media-errors -u
{
  &quot;region&quot;:&quot;region5&quot;,
  &quot;resource&quot;:&quot;0xf110000000&quot;,
  &quot;size&quot;:&quot;2.00 GiB (2.15 GB)&quot;,
  &quot;type&quot;:&quot;pmem&quot;,
  &quot;interleave_ways&quot;:2,
  &quot;interleave_granularity&quot;:4096,
  &quot;decode_state&quot;:&quot;commit&quot;,
  &quot;media_errors&quot;:[
    {
      &quot;offset&quot;:&quot;0x1000&quot;,
      &quot;length&quot;:64,
      &quot;source&quot;:&quot;Injected&quot;
    },
    {
      &quot;offset&quot;:&quot;0x2000&quot;,
      &quot;length&quot;:64,
      &quot;source&quot;:&quot;Injected&quot;
    }
  ]
}</pre> <p>-v, --verbose</p>
<p>Increase verbosity of the output. This can be specified multiple times to be even more verbose on the informational and miscellaneous output, and can be used to override omitted flags for showing specific information. Note that cxl list --verbose --verbose is equivalent to cxl list -vv.</p>
<p>•<b>-v</b> Enable --memdevs, --regions, --buses, --ports, --decoders, and --targets.</p>

<p>•<b>-vv</b> Everything <b>-v</b> provides, plus include disabled devices with --idle.</p>

<p>•<b>-vvv</b> Everything <b>-vv</b> provides, plus enable --health, --partition, and --media-errors.</p> <p>--debug</p>
<p>If the cxl tool was built with debug enabled, turn on debug messages.</p>
<p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-list/">ndctl-list</a>(1)</p>
