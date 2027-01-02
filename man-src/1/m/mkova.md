---
title: "mkova(1)"
name: "mkova"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkova/"
description: "mkova – Legacy way to create Open Virtual Appliance (OVA) templates with configurable hardware options"
---

<p>mkova – Legacy way to create Open Virtual Appliance (OVA) templates with configurable hardware options</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkova [options] OVA_NAME TEMPLATE_OR_HW VMDK_FILES...</code></pre><h2>DESCRIPTION</h2>
<p><b>mkova</b> is a helper script that creates Open Virtual Appliances (OVAs) based on predefined OVF templates and virtual disk files (.vmdk).</p>
<p>By default, the OVA will be created with:</p>
<dl> 
<dt>•</dt> 
<dd>2 CPUs</dd> 
<dt>•</dt> 
<dd>1024 MB memory</dd> 
<dt>•</dt> 
<dd>EFI firmware (for hardware version ≥ 11)  </dd>
</dl>
<dl> 
<dt>These defaults can be changed using command line options or environment variables.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--num-cpus</b>N</dt> 
<dd>Number of CPUs to assign to the OVA template. Default: <b>2</b>  </dd> 
<dt><b>--mem-size N</b></dt> 
<dd>Memory size in MB for the OVA template. Default: <b>1024</b>  </dd> 
<dt><b>--firmware {efi|bios}</b></dt> 
<dd>Firmware type for the OVA template. Default: <b>efi</b> For hardware versions 7 and 10, only <b>bios</b> is supported.  </dd> 
<dt><b>--h N</b></dt> 
<dd>Specify the hardware version to use. If omitted, the latest available template is used.  </dd> 
<dt><b>--template PATH</b></dt> 
<dd>Specify the path to a specific OVF template file.  </dd> 
<dt><b>--ovf</b></dt> 
<dd>Create only the unpacked OVF directory instead of a full OVA archive.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables can override defaults:</p>

<dl> 
<dt><b>NUM_CPUS</b></dt> 
<dd>Default number of CPUs.  </dd> 
<dt><b>MEM_SIZE</b></dt> 
<dd>Default memory size in MB.  </dd> 
<dt><b>FIRMWARE</b></dt> 
<dd>Default firmware (efi or bios).  </dd> 
<dt>Values from these variables can be defined in <i>/etc/open-vmdk.conf</i>.</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Create an OVA with specific hardware version and custom resources:</dt> 
<dd> <pre>$ mkova --num-cpus 4 --mem-size 4096 --firmware bios --hw 20 ova_name disk1.vmdk
    </pre>  </dd> 
<dt>Create an OVA using a specific template file:</dt> 
<dd> <pre>$ mkova --num-cpus 4 --mem-size 4096 --firmware bios \
  --template /usr/share/open-vmdk/template-hw20.ovf \
  ova_name disk1.vmdk
    </pre>  </dd> 
<dt>Create an unpacked OVF directory instead of a .ova archive:</dt> 
<dd> <pre>$ mkova --ovf ova_name template-hw20.ovf disk1.vmdk
    </pre>  </dd> 
<dt>Create an OVA with multiple disks:</dt> 
<dd> <pre>$ mkova ova_name template-hw20.ovf disk1.vmdk disk2.vmdk disk3.vmdk
    </pre> <p>At most 15 disks can be added per OVA.</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/open-vmdk.conf</i></dt> 
<dd>Optional configuration file. Shell-style definitions of default parameters: <pre>NUM_CPUS=2
MEM_SIZE=1024
FIRMWARE=efi
    </pre>  </dd> 
<dt><i>/usr/share/open-vmdk/</i></dt> 
<dd>Contains OVF templates for various hardware versions: <pre>template-hw7.ovf
template-hw10.ovf
template-hw11.ovf
template-hw13.ovf
template-hw14.ovf
template-hw15.ovf
template-hw17.ovf
template-hw18.ovf
template-hw19.ovf
template-hw20.ovf
    </pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vmdk-convert (1),</b> <b>ova-compose (1),</b> <b>ovfenv (1)</b></p>
 <h2>AUTHOR</h2>
<p>Written by Mégane Vilain for the Debian project.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Mégane Vilain. Licensed under the Apache License, Version 2.0.</p>
