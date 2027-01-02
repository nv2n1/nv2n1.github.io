---
title: "tgtimg(8)"
name: "tgtimg"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tgtimg/"
description: "tgtimg – Linux SCSI Target Framework Image File Utility"
---

<p>tgtimg – Linux SCSI Target Framework Image File Utility</p> <h2>SYNOPSIS</h2>
<p>tgtimg [-o --op &lt;operation&gt;] [-Y --device-type &lt;device-type&gt;] [-b --barcode &lt;barcode&gt;] [-s --size &lt;size&gt;] [-t --type &lt;media-type&gt;] [-f --file &lt;path&gt;] [-T --thin-provisioning]</p><p>tgtimg --help</p><h2>DESCRIPTION</h2>
<p>Tgtimg is a utility to create and manage the image files used by the TGTD device emulation.</p>
<p>This command is used to initialize device image files with the additional metadata, such as barcode, list of blocks, total size, etc that the TGTD emulation needs.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show a help screen and exit.</p>
<p><b>-o, --op {new|show}</b></p>
<p>Operation. Is either new to create a new image file or show to show the content of an existing image file.</p>
<p><b>-Y, --device-type &lt;type&gt;</b></p>
<p>This specifies the type of image file.</p>
 <pre>Supported device types are :
    cd   : to create media for a dvd device
    disk : to create media for a disk device
    tape : to create media for a tape device
      </pre> <p><b>-t, --type &lt;media-type&gt;</b></p>
<p>When creating a new image, this specifies the type of media to emulate. The available mediatypes depend on the type of the device.</p>
 <pre>Supported media types for cd devices are :
    dvd+r : create a blank writeable DVD+R disk
Supported media types for disk devices are :
    disk  : create an empty disk
Supported media types for tape devices are :
    data  : create a normal data tape
    clean : create a cleaning tape
    worm  : create a worm
      </pre> <p><b>-b, --barcode &lt;barcode&gt;</b></p>
<p>When creating a new image, this argument specifies the barcode to use with this image file. Backup application software often uses barcodes to identify specific tapes. When emulating a VTL, make sure that all tape images use unique barcodes.</p>
<p><b>-s, --size &lt;size&gt;</b></p>
<p>When creating a new image, this specifies the size in megabytes for the virtual tape image.</p>
<p><b>-f, --file &lt;path&gt;</b></p>
<p>The filename of the image file.</p>
<p><b>-T, --thin-provisioning</b></p>
<p>This argument makes the allocation of the image format use thin-provisioning. This means that the file created will be a sparse file that will allocate blocks from the filesystem on demand.</p><p>Be careful when using thin-provisioning. If the filesystem fills up a iSCSI write to a thin-provisioned LUN can fail. Initiators generally do not handle &quot;out of space&quot; errors gracefully.</p>
<p>Thin-provisioning uses FALLOC_FL_PUNCH_HOLE which is only available on some linux filesystems. Thin-provisioning can only be used for DISK images.</p> <h2>EXAMPLES</h2>
<p>To create a new 100MByte disk</p>
 <pre>      tgtimg --op new --device-type disk --type disk --size 100 --file /data/hd001.raw
    </pre> <p>To create a new tape image</p>
 <pre>      tgtimg --op new --device-type tape --barcode 12345 --size 100 --type data --file /data/tape001.img
    </pre> <p>To view the content of an existing image</p>
 <pre>      tgtimg --op show --device-type tape --file /data/tape001.img
    </pre> <p>To create a new blank DVD+R image</p>
 <pre>      tgtimg --op new --device-type cd --type dvd+r --file /data/dvd001.iso
    </pre> <h2>SEE ALSO</h2>
<p>tgtd(8), tgtadm(8), tgt-admin(8), tgt-setup-lun(8). <b>https://github.com/fujita/tgt</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;stgt@vger.kernel.org&gt;</p>
