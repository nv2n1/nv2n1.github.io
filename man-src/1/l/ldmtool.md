---

title: "ldmtool(1)"
name: "ldmtool"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldmtool/"
description: "ldmtool – A tool to manage Microsoft Windows dynamic disks"
---

<p>ldmtool – A tool to manage Microsoft Windows dynamic disks</p> <h2>SYNOPSIS</h2>
<p>ldmtool [options]</p><p>ldmtool [options] scan [device...]</p><p>ldmtool [options] show diskgroup {disk group GUID}</p><p>ldmtool [options] show {volume | partition | disk} {disk group GUID} {object name}</p><p>ldmtool [options] {create | remove} all</p><p>ldmtool [options] {create | remove} volume {disk group GUID} {volume name}</p><h2>OPTIONS</h2>
<p><b>-d|--device</b> <i>device</i></p>
<p>Automatically scan <i>device</i>.</p> <h2>DESCRIPTION</h2>
<p><b>ldmtool</b> is a tool for managing Microsoft Windows dynamic disks, which use Microsoft's LDM metadata. It can inspect them, and also create and remove device-mapper block devices which can be mounted.</p>
<p>Although a filesystem can be mounted read-write and its contents modified, <b>ldmtool</b> is not able to modify the LDM metadata itself. That is, it cannot create, remove or edit dynamic disks.</p>
<p>It is also not able to mount RAID5 volumes which have a partition missing, although it can mount mirrored volumes with a partition missing. However, mounting a volume with a missing partition is not recommended, as ldmtool does not update the LDM metadata in any way. This means Windows will have no way to determine that the partitions are not synchronised when it subsequently mounted, which may result in corruption.</p> <h2>INVOCATION</h2>
<p><b>ldmtool</b> can be invoked either as a shell to run multiple actions, or to run a single action and return. If an action is given on the command line it will run in single action mode. If no action is given it will launch a shell.</p> <h3>Shell mode</h3>
<p>When invoked as a shell, <b>ldmtool</b> will not scan any block devices by default. If any block devices are given on the command line with the <b>-d</b> option, these will be scanned. Otherwise, block devices must be scanned explicitly with the <b>scan</b> action.</p>
<p>Exit shell mode by sending an EOF, or with the quit or exit actions.</p> <h3>Single action mode</h3>
<p>When invoked to run a single action all block devices will be scanned by default. In this case, if any block devices are specified with the <b>-d</b> option, only those block devices will be scanned.</p> <h2>RESULTS</h2>
<p><b>ldmtool</b> returns results as JSON-formatted data. The precise data returned is described in detail below. If a command fails it will not return any JSON data, but will instead display an error message. In shell mode, failure can be detected by the lack of a JSON-formatted result. In single action mode the caller can additionally check the exit code of the command.</p> <h2>ACTIONS</h2> <h3>scan [device...]</h3>
<p>Scan all [device]s for LDM metadata.</p>
<p>Returns a list of all known disk group GUIDs. Note that it doesn't just return newly discovered disk groups.</p> <h3>show diskgroup {<i>GUID</i>}</h3>
<p>Return detailed information about a single disk group.</p>
<p><b>Returns:</b></p>
<p>name</p>
<p>The human-readable name of the disk group</p>
<p>guid</p>
<p>The Windows-assigned GUID of the disk group</p>
<p>volumes</p>
<p>A list of the names of all volumes in the disk group</p>
<p>disks</p>
<p>A list of the name of all disks in the disk group</p> <h3>show volume {<i>disk group GUID</i>} {<i>volume name</i>}</h3>
<p>Return detailed information about a volume.</p>
<p><b>Returns:</b></p>
<p>name</p>
<p>The name of the volume</p>
<p>guid</p>
<p>The Windows-assigned GUID of the volume</p>
<p>type</p>
<p>The volume type. One of: simple , spanned , striped , mirrored , raid5</p>
<p>size</p>
<p>The size of the volume in sectors</p>
<p>chunk-size</p>
<p>The chunk size, in sectors, used by striped and raid5 volumes. For other volume types it will be 0.</p>
<p>hint</p>
<p>The volume mounting hint. This value specifies how Windows expects the volume to be mounted. For a volume with an assigned drive letter, it might be 'E:'.</p>
<p>device</p>
<p>The host device-mapper device which was created for this volume if any (e.g. /dev/mapper/ldm_vol_Machine-Dg0_Volume1)</p>
<p>partitions</p>
<p>A list of the names of the partitions which constitute this volume.</p> <h3>show partition {<i>disk group GUID</i>} {<i>partition name</i>}</h3>
<p>Return detailed information about a partition.</p>
<p><b>Returns:</b></p>
<p>name</p>
<p>The name of the partition</p>
<p>start</p>
<p>The offset, in sectors, of the start of the partition from the beginning of the disk</p>
<p>size</p>
<p>The size of the partition in sectors</p>
<p>disk</p>
<p>The name of the disk the partition is on</p> <h3>show disk {<i>disk group GUID</i>} {<i>disk name</i>}</h3>
<p>Return detailed information about a disk.</p>
<p><b>Returns:</b></p>
<p>name</p>
<p>The human-readable name of the disk</p>
<p>guid</p>
<p>The GUID of the disk</p>
<p>present</p>
<p>Whether the disk has been discovered during scanning: true or false</p>
<p><b>If the disk is present, additionally returns:</b></p>
<p>device</p>
<p>The name of the host device (e.g. /dev/sda)</p>
<p>data-start</p>
<p>The start sector of the data portion of the disk</p>
<p>data-size</p>
<p>The size, in sectors, of the data portion of the disk</p>
<p>metadata-start</p>
<p>The start sector of the metadata portion of the disk</p>
<p>metadata-size</p>
<p>The size, in sectors, of the metadata portion of the disk</p> <h3>create {volume { <i>disk group GUID</i> } { <i>volume name</i> } | all}</h3>
<p>Create a device-mapper device for either the specified volume or all volumes in all detected disk groups.</p>
<p>Returns a list of the device-mapper device names which were created by this action. Note that if a device already existed for a volume it will not be returned in this list.</p> <h3>remove {volume { <i>disk group GUID</i> } { <i>volume name</i> } | all}</h3>
<p>Remove device-mapper devices for either the specified volume or all volumes in all detected disk groups.</p>
<p>Returns a list of the device-mapper device names which were removed by this action. Note that if no device existed for a volume it will not be returned in this list.</p> <h2>EXAMPLES</h2>
<p>The following examples form a sequence from a single session of ldmtool running in shell mode.</p>
<p>Scan all loop devices for LDM metadata:</p>
 <pre>ldm&gt; scan /dev/loop[0-9]*
[
  &quot;03c0c4fc-8b6f-402b-9431-4be2e5823b1c&quot;,
  &quot;06495a84-fbfd-11e1-8cf9-52540061f5db&quot;
]
    </pre> <p>Two disk groups were detected. The list contains their GUIDs.</p>
<p>Show detailed information about one of the disk groups:</p>
 <pre>ldm&gt; show diskgroup 06495a84-fbfd-11e1-8cf9-52540061f5db
{
  &quot;name&quot; : &quot;WIN-ERRDJSBDAVF-Dg0&quot;,
  &quot;guid&quot; : &quot;06495a84-fbfd-11e1-8cf9-52540061f5db&quot;,
  &quot;volumes&quot; : [
    &quot;Volume4&quot;,
    &quot;Volume1&quot;,
    &quot;Volume2&quot;,
    &quot;Volume3&quot;,
    &quot;Volume5&quot;
  ],
  &quot;disks&quot; : [
    &quot;Disk1&quot;,
    &quot;Disk2&quot;,
    &quot;Disk3&quot;,
    &quot;Disk4&quot;,
    &quot;Disk5&quot;,
    &quot;Disk6&quot;,
    &quot;Disk7&quot;,
    &quot;Disk8&quot;,
    &quot;Disk9&quot;
  ]
}
    </pre> <p>Show detailed information about one of the volumes in the disk group:</p>
 <pre>ldm&gt; show volume 06495a84-fbfd-11e1-8cf9-52540061f5db Volume1
{
  &quot;name&quot; : &quot;Volume1&quot;,
  &quot;guid&quot; : &quot;c08309e9-1d30-43e5-8dc3-fcec8be76fcc&quot;,
  &quot;type&quot; : &quot;spanned&quot;,
  &quot;size&quot; : 129024,
  &quot;chunk-size&quot; : 0,
  &quot;hint&quot; : &quot;E:&quot;,
  &quot;device&quot; : &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume1&quot;,
  &quot;partitions&quot; : [
    &quot;Disk1-01&quot;,
    &quot;Disk2-01&quot;
  ]
}
    </pre> <p>Show detailed information about one of the partitions in the volume:</p>
 <pre>ldm&gt; show partition 06495a84-fbfd-11e1-8cf9-52540061f5db Disk1-01
{
  &quot;name&quot; : &quot;Disk1-01&quot;,
  &quot;start&quot; : 65,
  &quot;size&quot; : 96256,
  &quot;disk&quot; : &quot;Disk1&quot;
}
    </pre> <p>Show detailed information about the disk containing the partition:</p>
 <pre>ldm&gt; show disk 06495a84-fbfd-11e1-8cf9-52540061f5db Disk1
{
  &quot;name&quot; : &quot;Disk1&quot;,
  &quot;guid&quot; : &quot;06495a85-fbfd-11e1-8cf9-52540061f5db&quot;,
  &quot;present&quot; : true,
  &quot;device&quot; : &quot;/dev/loop15&quot;,
  &quot;data-start&quot; : 63,
  &quot;data-size&quot; : 100289,
  &quot;metadata-start&quot; : 100352,
  &quot;metadata-size&quot; : 2048
}
    </pre> <p>Create a device-mapper device for a volume:</p>
 <pre>ldm&gt; create volume 06495a84-fbfd-11e1-8cf9-52540061f5db Volume1
[
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume1&quot;
]
    </pre> <p>A new device-mapper device has been created, called ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume1. Depending on how udev is configured, it will probably now be available as /dev/mapper/ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume1.</p>
<p>Note that returned name of the created device-mapper device is unmangled and thus can contains not-whitelisted characters. User-space device-mapper tools (like dmsetup) and libdevmapper library accept unmangled names (if properly configured) but take extra care composing path to a created device yourself. Consider using &quot;device&quot; field of the <b>show volume</b> command output.</p>
<p>Create device-mapper devices for all volumes in both disk groups:</p>
 <pre>ldm&gt; create all
[
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume2&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume1&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume4&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Stripe1&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Raid1&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume3&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume4&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume2&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume3&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume5&quot;
]
    </pre> <p>Note that ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume1 is not in the list of devices which were created as it already existed.</p>
<p>Remove the device-mapper device for a single volume:</p>
 <pre>ldm&gt; remove volume 06495a84-fbfd-11e1-8cf9-52540061f5db Volume2
[
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume2&quot;
]
    </pre>  <pre>ldm&gt; remove all
[
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume2&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume1&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume4&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Stripe1&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Raid1&quot;,
  &quot;ldm_vol_Red-nzv8x6obywgDg0_Volume3&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume4&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume1&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume3&quot;,
  &quot;ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume5&quot;
]
    </pre> <p>Note that ldm_vol_WIN-ERRDJSBDAVF-Dg0_Volume2 is not in the list of devices which were removed, as it was removed previously.</p> <h2>AUTHOR</h2>
<p><b>Matthew Booth</b> &lt;mbooth@redhat.com&gt;</p>
