---
title: "geom_fox(4)"
name: "geom_fox"
section: "4"
letter: "g"
url: "/docs/linux/man/4-geom_fox/"
description: "geom_fox – GEOM based basic disk multipathing"
---

<p><code>geom_fox</code> – GEOM based basic disk multipathing</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>options GEOM_FOX</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>geom_fox_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver is obsolete. Users are advised to use gmultipath(8) instead. This driver will be removed in FreeBSD 12.</p>
<p>The intent of the <code>geom_fox</code> framework is to provide basic multipathing support to access direct access devices. Basic in the above sentence should be read as: <code>geom_fox</code> only provides path failover functionality, not load balancing over the available paths etc. Using suitable hardware like SCSI or FibreChannel disks it is possible to have multiple (typically 2) host bus adapters access the same physical disk drive.</p>
<p>Without a multipathing driver the FreeBSD kernel would probe the disks multiple times, resulting in the creation of multiple /dev entries for the same underlying physical device. A unique label written in the GEOM label area allows <code>geom_fox</code> to detect multiple paths. Using this information it creates a unique da#.fox device.</p>
<p>The <code>geom_fox</code> device is subsequently used by the FreeBSD kernel to access the disks. Multiple physical access paths ensure that even in case of a path failure the FreeBSD kernel can continue to access the data.</p>
<p>The <code>geom_fox</code> driver will disallow write operations to the underlying devices once the fox device has been opened for writing.</p> <h2>EXAMPLES</h2>
<ul> <li><code>geom_fox</code> needs a label on the disk as follows in order to work properly: <pre>&quot;0123456789abcdef0123456789abcdef&quot;
&quot;GEOM::FOX       &lt;--unique--id--&gt;&quot;</pre> <p>For the unique ID 16 bytes are available. The “<code>GEOM::FOX</code>” is the magic to mark a <code>geom_fox</code> device.</p> <p>The actual labelling is accomplished by</p> <pre>echo &quot;GEOM::FOX       someid&quot; | dd of=/dev/da2 conv=sync</pre> <p>For FibreChannel devices it is suggested to use the Node World Wide Name (Node WWN) as this is guaranteed by the FibreChannel standard to be worldwide unique. The use of the Port WWN not recommended as each port of a given device has a different WWN, thereby confusing things.</p> <p>The Node WWN can be obtained from a verbose boot as in for example</p> <pre>isp1: Target 1 (Loop 0x1) Port ID 0xe8 (role Target) Arrived
 Port WWN 0x21000004cfc8aca2
 Node WWN 0x20000004cfc8aca2</pre> <p>This Node WWN would then be used like so:</p> <pre>echo &quot;GEOM::FOX       20000004cfc8aca2&quot; | dd of=/dev/da2 conv=sync</pre> <p>For non-FibreChannel devices you could for example use the serial number of the device. Regardless of what you use, make sure the label is unique.</p> <p>Once the labelling has been performed and assuming the <code>geom_fox</code> module is loaded the kernel will inform you that it has found a new <code>geom_fox</code> device with a message similar to</p> <pre>Creating new fox (da2)
fox da2.fox lock 0xfffffc0000fdba20</pre>  </li> <li>To check which physical devices match a given <code>geom_fox</code> device: <pre># geom fox list
Geom name: da2.fox
Providers:
1. Name: da2.fox
   Mediasize: 73407865344 (68G)
   Sectorsize: 512
   Mode: r0w0e0
Consumers:
1. Name: da2
   Mediasize: 73407865856 (68G)
   Sectorsize: 512
   Mode: r0w0e0
2. Name: da6
   Mediasize: 73407865856 (68G)
   Sectorsize: 512
   Mode: r0w0e0</pre>  </li> <li>To check the status of the <code>geom_fox</code> components: <pre># geom fox status
   Name  Status  Components
da2.fox     N/A  da2
                 da6</pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>GEOM(4), geom(8), gmultipath(8)</p> <h2>AUTHORS</h2>
<p>The <code>geom_fox</code> driver was written by Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;. This manual page was written by Wilko Bulte &lt;<a href="mailto:wilko@FreeBSD.org">wilko@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>geom_fox</code> driver depends on the underlying hardware drivers to do the right thing in case of a path failure. If for example a hardware driver continues to retry forever, <code>geom_fox</code> is not able to re-initiate the I/O to an alternative physical path.</p>
<p>You have to be very sure to provide a unique label for each of the <code>geom_fox</code> devices. Safety belts are not provided. For FibreChannel devices it is suggested to use the Port WWN of the device. The World Wide Name is guaranteed to be worldwide unique per the FibreChannel standard.</p> <h2>BUGS</h2>
<p>The <code>geom_fox</code> framework has only seen light testing. There definitely might be dragons here.</p>
<p>The name <code>geom_fox</code> is completely obscure. Just remember that any sly fox has multiple exits from its hole.</p>
<p>The examples provided are too FibreChannel-centric.</p>
