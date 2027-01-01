---
title: "xen-vbd-interface(7)"
name: "xen-vbd-interface"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xen-vbd-interface/"
description: "xen-vbd-interface – The dp syntax is not supported by xm/xend."
---

<h3>Name</h3>
<p>xen-vbd-interface - Xen paravirtualised block device protocol</p> <h3>Xen guest interface</h3>
<p>A Xen guest can be provided with block devices. These are always provided as Xen VBDs; for HVM guests they may also be provided as emulated IDE, AHCI or SCSI disks.</p>
<p>The abstract interface involves specifying, for each block device:</p>
<dl> 
<dt>•</dt> 
<dd>Nominal disk type: Xen virtual disk (aka xvd<i>, the default); SCSI</i> <i>(sd</i>); IDE or AHCI (hd*).</dd>
</dl> <p>For HVM guests, each whole-disk hd* and and sd* device is made available <i>both</i> via emulated IDE resp. SCSI controller, <i>and</i> as a Xen VBD. The HVM guest is entitled to assume that the IDE or SCSI disks available via the emulated IDE controller target the same underlying devices as the corresponding Xen VBD (ie, multipath). In hd* case with hdtype=ahci, disk will be AHCI via emulated ich9 disk controller.</p>
<p>For PV guests every device is made available to the guest only as a Xen VBD. For these domains the type is advisory, for use by the guest’s device naming scheme.</p>
<p>The Xen interface does not specify what name a device should have in the guest (nor what major/minor device number it should have in the guest, if the guest has such a concept).</p> <ul> <li>Disk number, which is a nonnegative integer, conventionally starting at 0 for the first disk.</li> <li>Partition number, which is a nonnegative integer where by convention partition 0 indicates the “whole disk”.</li>
</ul> <p>Normally for any disk <i>either</i> partition 0 should be supplied in which case the guest is expected to treat it as they would a native whole disk (for example by putting or expecting a partition table or disk label on it);</p>
<p><i>Or</i> only non-0 partitions should be supplied in which case the guest should expect storage management to be done by the host and treat each vbd as it would a partition or slice or LVM volume (for example by putting or expecting a filesystem on it).</p>
<p>Non-whole disk devices cannot be passed through to HVM guests via the emulated IDE or SCSI controllers.</p> <h3>Configuration file syntax</h3>
<p>The config file syntaxes are, for example</p>
<dl> 
 
<dd> <pre>   d0 d0p0  xvda     Xen virtual disk 0 partition 0 (whole disk)
   d1p2     xvdb2    Xen virtual disk 1 partition 2
   d536p37  xvdtq37  Xen virtual disk 536 partition 37
   sdb3              SCSI disk 1 partition 3
   hdc2              IDE disk 2 partition 2
    </pre> </dd>
</dl>
<p>The d<i>p</i> syntax is not supported by xm/xend.</p>
<p>To cope with guests which predate this specification we preserve the existing facility to specify the xenstore numerical value directly by putting a single number (hex, decimal or octal) in the domain config file instead of the disk identifier; this number is written directly to xenstore (after conversion to the canonical decimal format).</p> <h3>Concrete encoding in the VBD interface (in xenstore)</h3>
<p>The information above is encoded in the concrete interface as an integer (in a canonical decimal format in xenstore), whose value encodes the information above as follows:</p>
<dl> 
 
<dd> <pre> 1 &lt;&lt; 28 | disk &lt;&lt; 8 | partition      xvd, disks or partitions 16 onwards
202 &lt;&lt; 8 | disk &lt;&lt; 4 | partition      xvd, disks and partitions up to 15
  8 &lt;&lt; 8 | disk &lt;&lt; 4 | partition      sd, disks and partitions up to 15
  3 &lt;&lt; 8 | disk &lt;&lt; 6 | partition      hd, disks 0..1, partitions 0..63
 22 &lt;&lt; 8 | (disk-2) &lt;&lt; 6 | partition  hd, disks 2..3, partitions 0..63
 2 &lt;&lt; 28 onwards                      reserved for future use
other values less than 1 &lt;&lt; 28        deprecated / reserved
    </pre> </dd>
</dl>
<p>The 1&lt;&lt;28 format handles disks up to (1&lt;&lt;20)-1 and partitions up to 255. It will be used only where the 202&lt;&lt;8 format does not have enough bits.</p>
<p>Guests MAY support any subset of the formats above except that if they support 1&lt;&lt;28 they MUST also support 202&lt;&lt;8. PV-on-HVM drivers MUST support at least one of 3&lt;&lt;8 or 8&lt;&lt;8; 3&lt;&lt;8 is recommended.</p>
<p>Some software has used or understood Linux-specific encodings for SCSI disks beyond disk 15 partition 15, and IDE disks beyond disk 3 partition 63. These vbds, and the corresponding encoded integers, are deprecated.</p>
<p>Guests SHOULD ignore numbers that they do not understand or recognise. They SHOULD check supplied numbers for validity.</p> <h3>Notes on Linux as a guest</h3>
<p>Very old Linux guests (PV and PV-on-HVM) are able to “steal” the device numbers and names normally used by the IDE and SCSI controllers, so that writing “hda1” in the config file results in /dev/hda1 in the guest. These systems interpret the xenstore integer as major &lt;&lt; 8 | minor where major and minor are the Linux-specific device numbers. Some old configurations may depend on deprecated high-numbered SCSI and IDE disks. This does not work in recent versions of Linux.</p>
<p>So for Linux PV guests, users are recommended to supply xvd* devices only. Modern PV drivers will map these to identically-named devices in the guest.</p>
<p>For Linux HVM guests using PV-on-HVM drivers, users are recommended to supply as few hd* devices as possible, and for the rest of the disks, to use pure xvd* devices starting at xvde. Modern PV-on-HVM drivers will map provided hd* devices to the corresponding /dev/xvd* (for example, hda is presented also as /dev/xvda).</p>
<p>Some Linux HVM guests with broken PV-on-HVM drivers do not cope properly if both hda and hdc are supplied, nor with both hda and xvda, because they directly map the bottom 8 bits of the xenstore integer directly to the Linux guest’s device number and throw away the rest; they can crash due to minor number clashes. With these guests, the workaround is not to supply problematic combinations of devices.</p> <h3>Other frontend and backend options</h3>
<p>See xen/include/public/io/blkif.h for the full list of options.</p>
