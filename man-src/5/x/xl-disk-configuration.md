---
title: "xl-disk-configuration(5)"
name: "xl-disk-configuration"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xl-disk-configuration/"
description: "xl-disk-configuration – XL Disk Configuration Syntax"
---

<p>xl-disk-configuration – XL Disk Configuration Syntax</p> <h2>SYNTAX</h2>
<p>This document specifies the xl config file format disk configuration option. It has the following form:</p>

<pre>   disk = [ 'DISKSPEC', 'DISKSPEC', ... ]
</pre>
<p>where each &quot;DISKSPEC&quot; is in this form:</p>

<pre>   [&lt;key&gt;=&lt;value&gt;|&lt;flag&gt;,]*,
     [&lt;target&gt;, [&lt;format&gt;, [&lt;vdev&gt;, [&lt;access&gt;]]]],
     [&lt;key&gt;=&lt;value&gt;|&lt;flag&gt;,]*
     [target=&lt;target&gt;]
</pre>
<p>For example, these strings are equivalent:</p>

<pre>    /dev/vg/guest-volume,,hda
    /dev/vg/guest-volume,raw,hda,rw
    format=raw, vdev=hda, access=rw, target=/dev/vg/guest-volume
    raw:/dev/vg/guest-volume,hda,w  (deprecated, see below)
</pre>
<p>As are these:</p>

<pre>    /root/image.iso,,hdc,cdrom
    /root/image.iso,,hdc,,cdrom
    /root/image.iso,raw,hdc,devtype=cdrom
    format=raw, vdev=hdc, access=ro, devtype=cdrom, target=/root/image.iso
    raw:/root/image.iso,hdc:cdrom,ro   (deprecated, see below)
</pre>
<p>These might be specified in the domain config file like this:</p>

<pre>    disk = [ '/dev/vg/guest-volume,,hda', '/root/image.iso,,hdc,cdrom' ]
</pre>
<p>More formally, the string is a series of comma-separated keyword/value pairs, flags and positional parameters. Parameters which are not bare keywords and which do not contain &quot;=&quot; symbols are assigned to the so-far-unspecified positional parameters, in the order below. The positional parameters may also be specified explicitly by name.</p>
<p>Each parameter may be specified at most once, either as a positional parameter or a named parameter. Default values apply if the parameter is not specified, or if it is specified with an empty value (whether positionally or explicitly).</p>
<p>Whitespace may appear before each parameter and will be ignored.</p> <h2>Positional Parameters</h2>
<dl> 
<dt><b>target</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Block device or image file path. When this is used as a path, <i>/dev</i> will be prepended if the path doesn't start with a '/'.</dd> 
<dt>Supported values</dt> 
<dd>N/A</dd> 
<dt>Deprecated values</dt> 
<dd>N/A</dd> 
<dt>Default value</dt> 
<dd>None. While a path is provided in most cases there is an exception: for a cdrom device, lack of this attribute would imply an empty cdrom drive.</dd> 
<dt>Special syntax</dt> 
<dd>When this parameter is specified by name, ie with the &quot;target=&quot; syntax in the configuration file, it consumes the whole rest of the &quot;DISKSPEC&quot; including trailing whitespaces. Therefore in that case it must come last. This is permissible even if an empty value for the target was already specified as a positional parameter. This is the only way to specify a target string containing metacharacters such as commas and (in some cases) colons, which would otherwise be misinterpreted. <p>Future parameter and flag names will start with an ascii letter and contain only ascii alphanumerics, hyphens and underscores, and will not be legal as vdevs. Targets which might match that syntax should not be specified as positional parameters.</p> </dd>
</dl> 
<dl> 
<dt><b>format</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the format of image file.</dd> 
<dt>Supported values</dt> 
<dd>raw, qcow, qcow2, vhd, qed</dd> 
<dt>Deprecated values</dt> 
<dd>None</dd> 
<dt>Default value</dt> 
<dd>raw</dd>
</dl> 
<dl> 
<dt><b>vdev</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Virtual device as seen by the guest (also referred to as guest drive designation in some specifications). See <b>xen-vbd-interface</b>(7).</dd> 
<dt>Supported values</dt> 
<dd>hd[x], xvd[x], sd[x] etc. Please refer to the above specification for further details.</dd> 
<dt>Deprecated values</dt> 
<dd>None</dd> 
<dt>Default Value</dt> 
<dd>None, this parameter is mandatory.</dd>
</dl> 
<dl> 
<dt><b>access</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specified access control information. Whether or not the block device is provided to the guest in read-only or read-write mode depends on this attribute.</dd> 
<dt>Supported values</dt> 
<dd>&quot;ro&quot;, &quot;r&quot; (specifies read-only) <p>&quot;rw&quot;, &quot;w&quot; (specifies read/write)</p> </dd> 
<dt>Deprecated values</dt> 
<dd>None</dd> 
<dt>Default value</dt> 
<dd>&quot;rw&quot; unless devtype=cdrom, in which case &quot;r&quot;</dd>
</dl>  <h2>Other Parameters And Flags</h2>
<dl> 
<dt><b>devtype</b>=<i>DEVTYPE</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Qualifies virtual device type.</dd> 
<dt>Supported values</dt> 
<dd>cdrom</dd> 
<dt>Deprecated values</dt> 
<dd>None</dd> 
<dt>Mandatory</dt> 
<dd>No</dd>
</dl> 
<dl> 
<dt><b>cdrom</b></dt> 
<dd>Convenience alias for &quot;devtype=cdrom&quot;.</dd> 
<dt><b>backend</b>=<i>DOMAIN-NAME</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Designates a backend domain for the device</dd> 
<dt>Supported values</dt> 
<dd>Valid domain names</dd> 
<dt>Mandatory</dt> 
<dd>No</dd>
</dl> <p>Specifies the backend domain which this device should attach to. This defaults to domain 0. Specifying another domain requires setting up a driver domain which is outside the scope of this document.</p> <dl> 
<dt><b>backendtype</b>=<i>TYPE</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the backend implementation to use</dd> 
<dt>Supported values</dt> 
<dd>phy, qdisk, standalone, tap</dd> 
<dt>Mandatory</dt> 
<dd>No</dd> 
<dt>Default value</dt> 
<dd>Automatically determine which backend to use.</dd>
</dl> <p>It controls which software implementation of the backend driver is used. Depending on the &quot;specification&quot; option this may affect the guest's view of the device.</p>
<p>Not all backend drivers support all combinations of other options. For example, &quot;phy&quot; and &quot;standalone&quot; do not support formats other than &quot;raw&quot; and &quot;standalone&quot; does not support specifications other than &quot;virtio&quot;. Normally this option should not be specified, in which case libxl will automatically determine the most suitable backend.</p>
<p>&quot;tap&quot; needs blktap's tapback to be running.</p> <dl> 
<dt><b>script</b>=<i>SCRIPT</i></dt> 
<dd>Specifies that <b>target</b> is not a normal host path, but rather information to be interpreted by the executable program <i>SCRIPT</i>, (looked for in <i>/etc/xen/scripts</i>, if it doesn't contain a slash). <p>These scripts are normally called &quot;block-<i>SCRIPT</i>&quot;.</p> </dd> 
<dt><b>direct-io-safe</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Disables non-O_DIRECT workaround</dd> 
<dt>Supported values</dt> 
<dd>absent, present</dd> 
<dt>Mandatory</dt> 
<dd>No</dd> 
<dt>Default value</dt> 
<dd>absent (workaround may be enabled)</dd>
</dl> <p>There is a memory lifetime bug in some driver domain (dom0) kernels which can cause crashes when using O_DIRECT. The bug occurs due to a mismatch between the backend-visible lifetime of pages used for the Xen PV network protocol and that expected by the backend kernel's networking subsystem. This can cause crashes when using certain backends with certain underlying storage.</p>
<p>See: <br/> &lt;https://lists.xenproject.org/archives/html/xen-devel/2012-12/msg01154.html&gt;</p>
<p>For this reason, (this version of) the Xen libxl toolstack disables O_DIRECT when using the qemu-based Xen PV backend (&quot;qdisk&quot;).</p>
<p>However, this workaround has performance and scaling implications, and it is only necessary if the underlying device is a network filesystem. If the underlying device is not, then it is good to disable it; that is what this option is for.</p>
<p>This option simply requests that the workaround be disabled. (However, not all backends versions which use the workaround understand this option, so this is on a best effort basis.)</p>
<p>It's important to note that if you are storing the VM disk on a network filesystem or a network block device (NFS or ISCSI) it might not be safe to use this option. Otherwise specifying it is safe and can give better performances.</p>
<p>If in the future the bug is fixed properly this option will then be silently ignored.</p> <dl> 
<dt><b>discard</b> / <b>no-discard</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Request that backend advertise discard support to frontend</dd> 
<dt>Supported values</dt> 
<dd>discard, no-discard</dd> 
<dt>Mandatory</dt> 
<dd>No</dd> 
<dt>Default value</dt> 
<dd>discard</dd>
</dl> <p>An advisory setting for the backend driver, specifying whether to advertise discard support (TRIM, UNMAP) to the frontend. The real benefit of this option is to be able to force it off rather than on. It can be used to disable &quot;hole punching&quot; for file based backends which were intentionally created non-sparse to avoid fragmentation of the file.</p> <dl> 
<dt><b>trusted</b> / <b>untrusted</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Reports whether the backend should be trusted by the frontend</dd> 
<dt>Supported values</dt> 
<dd>trusted, untrusted</dd> 
<dt>Mandatory</dt> 
<dd>No</dd> 
<dt>Default value</dt> 
<dd>trusted</dd>
</dl> <p>An advisory setting for the frontend driver on whether the backend should be trusted. The frontend should deploy whatever protections it has available to prevent an untrusted backend from accessing guest data not related to the I/O processing or causing malfunction to the frontend or the whole domain.</p>
<p>Note frontends can ignore such recommendation.</p> <dl> 
<dt><b>specification</b>=<i>SPECIFICATION</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the communication protocol (specification) to use for the chosen &quot;backendtype&quot; option</dd> 
<dt>Supported values</dt> 
<dd>xen, virtio</dd> 
<dt>Mandatory</dt> 
<dd>No</dd> 
<dt>Default value</dt> 
<dd>xen</dd>
</dl> <p>Besides forcing toolstack to use specific backend implementation, this also affects the guest's view of the device. For example, &quot;virtio&quot; requires Virtio frontend driver (virtio-blk) to be used. Please note, the virtual device (vdev) is not passed to the guest in that case, but it still must be specified for the internal purposes.</p> <dl> 
<dt><b>grant_usage=BOOLEAN</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the usage of Xen grants for accessing guest memory. Only applicable to specification &quot;virtio&quot;.</dd> 
<dt>Supported values</dt> 
<dd>1, 0</dd> 
<dt>Mandatory</dt> 
<dd>No</dd> 
<dt>Default value</dt> 
<dd>If this option is missing, then the default grant setting will be used, i.e. &quot;grant_usage=1&quot; if backend-domid != 0 or &quot;grant_usage=0&quot; otherwise.</dd>
</dl>  <h2>COLO Parameters</h2>
<dl> 
<dt><b>colo</b></dt> 
<dd>Enable COLO HA for disk. For better understanding block replication on QEMU, please refer to: &lt;https://wiki.qemu.org/Features/BlockReplication&gt; Note that the COLO configuration settings should be considered unstable. They may change incompatibly in future versions of Xen.</dd> 
<dt><b>colo-host</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Secondary host's address</dd> 
<dt>Mandatory</dt> 
<dd>Yes when COLO enabled</dd>
</dl> 
<dl> 
<dt><b>colo-port</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Secondary port. We will run a nbd server on secondary host, and the nbd server will listen this port.</dd> 
<dt>Mandatory</dt> 
<dd>Yes when COLO enabled</dd>
</dl> 
<dl> 
<dt><b>colo-export</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>We will run a nbd server on secondary host, exportname is the nbd server's disk export name.</dd> 
<dt>Mandatory</dt> 
<dd>Yes when COLO enabled</dd>
</dl> 
<dl> 
<dt><b>active-disk</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>This is used by secondary. Secondary guest's write will be buffered in this disk.</dd> 
<dt>Mandatory</dt> 
<dd>Yes when COLO enabled</dd>
</dl> 
<dl> 
<dt><b>hidden-disk</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>This is used by secondary. It buffers the original content that is modified by the primary VM.</dd> 
<dt>Mandatory</dt> 
<dd>Yes when COLO enabled</dd>
</dl>  <h2>Deprecated Parameters, Prefixes And Syntaxes</h2>
<p>Deprecated forms are acceptable and are intended work compatibly with xend and xl from xen 4.1. In future they may print a warning. Support for deprecated parameters and syntaxes are likely to be dropped in future versions of xl.</p>
<p>There is support for a deprecated old syntax for &quot;DISKSPEC&quot;:</p>

<pre>  [&lt;format&gt;:][&lt;target&gt;],&lt;vdev&gt;[:&lt;devtype&gt;],&lt;access&gt;   (deprecated)
</pre>
<p>This syntax also supports deprecated prefixes, described below. These are found prepended to the format parameter - eg &quot;tap:aio:qcow:&quot;.</p>
<dl> 
<dt><b>format</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the format (deprecated)</dd> 
<dt>Supported values</dt> 
<dd>raw: qcow2: vhd:</dd>
</dl> <p>In xend and old versions of libxl it was necessary to specify the format with a prefix. For compatibility, these three prefixes are recognised as specifying the corresponding format. They are equivalent to &quot;format=FORMAT&quot; or the specification of <b>format</b> (without a colon) as a positional parameter.</p> <dl> 
<dt><b>script</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the script (deprecated)</dd> 
<dt>Supported values</dt> 
<dd>iscsi: nbd: enbd: drbd:</dd>
</dl> <p>In xend and old versions of libxl it was necessary to specify the &quot;script&quot; (see above) with a prefix. For compatibility, these four prefixes are recognised as specifying the corresponding script. They are equivalent to &quot;script=block-SCRIPT&quot;.</p> <dl> 
<dt><b>deprecated-prefix</b></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Deprecated prefix, ignored</dd> 
<dt>Supported values</dt> 
<dd>tapdisk: tap2: aio: ioemu: file: phy:</dd>
</dl> <p>Various prefixes were required by xend and older versions of libxl to make the block devices work. In some cases these options would override the backend type, but in other cases they would be ignored in favour of &quot;making it work&quot;; in yet other cases it would be necessary to specify several of these, for example:</p>

<pre>  tap:aio:/some/path...
</pre>
<p>All of these prefixes are now stripped and ignored.</p> <h3>Missing format and empty target</h3>
<p>The following syntax is also supported:</p>

<pre>  ,&lt;vdev&gt;:&lt;devtype&gt;,&lt;access&gt;   (deprecated)
</pre>
<p>This is solely for compatibility with xend's syntax for empty cdroms, which is (for example) &quot;,hdc:cdrom,r&quot;.</p>
