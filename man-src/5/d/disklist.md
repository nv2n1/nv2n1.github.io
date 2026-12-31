---
title: "disklist(5)"
name: "disklist"
section: "5"
letter: "d"
url: "/docs/linux/man/5-disklist/"
description: "disklist – List of partitions to back up for Amanda"
---

<p>disklist – List of partitions to back up for Amanda</p> <h2>DESCRIPTION</h2>
<p>The <i>disklist</i> file determines which disks will be backed up by Amanda. The file contains <b>includefile</b> directive or disklist entry (<b>DLE</b>).</p>
<p><b>includefile</b> <i>string</i></p>
<p>Default: <i>no default</i>. The name of a disklist file to include within the current file. Useful for sharing disklist among several configurations. Relative pathnames are relative to the configuration directory.</p>
<p>A <b>DLE</b> usually contains one line per disk:</p>
<pre><i>hostname diskname</i> [<i>diskdevice</i>] <i>dumptype</i> [<i>spindle</i> [<i>interface</i>] ]</pre>
<p>All pairs [ <i>hostname diskname</i> ] must be unique.</p>
<p>Lines starting with # are ignored, as are blank lines. The fields have the following meanings:</p>
<p><i>hostname</i></p>
<p>The name of the host to be backed up. If <b>diskdevice</b> refers to a PC share, this is the host Amanda will run the Samba <b>smbclient</b> program on to back up the share.</p>
<p><i>diskname</i></p>
<p>The name of the disk (a label). In most case, you set your <b>diskname</b> to the <b>diskdevice</b> and you don't set the <b>diskdevice.</b> If you want multiple entries with the same <b>diskdevice</b>, you must set a different <b>diskname</b> for each entry. It's the <b>diskname</b> that you use on the commandline for any Amanda command. Look at the example/disklist file for example.</p>
<p><i>diskdevice</i></p>
<p>Default: same as diskname. The name of the disk device to be backed up. It may be a full device name, a device name without the /dev/ prefix, e.g. <i>sd0a</i>, or a mount point such as /usr.</p><p>It may also refer to a PC share by starting the name with two (forward) slashes, e.g. //some-pc/home. In this case, the <b>program</b> option in the associated <b>dumptype</b> must be entered as <b>GNUTAR</b>. It is the combination of the double slash disk name and <b>program GNUTAR</b> in the <b>dumptype</b> that triggers the use of Samba.</p> <p><i>dumptype</i></p>
<p>Refers to a <b>dumptype</b> defined in the <b>amanda.conf</b> file. <i>Dumptype</i>s specify backup related parameters, such as whether to compress the backups, whether to record backup results in /var/lib/dumpdates, the disk's relative priority, etc.</p>
<p><i>spindle</i></p>
<p>Default: <b>-1</b>. A number used to balance backup load on a host. Amanda will not run multiple backups at the same time on the same spindle, unless the spindle number is -1, which means there is no spindle restriction.</p>
<p><i>interface</i></p>
<p>Default: <i>local</i>. The name of a network interface definition in the <b>amanda.conf</b> file, used to balance network load.</p>
<p>Instead of naming a <b>dumptype</b>, it is possible to define one in-line, enclosing <b>dumptype</b> options within curly braces, one per line, just like a <b>dumptype</b> definition in <b>amanda.conf</b>. Since pre-existing <b>dumptype</b>s are valid option names, this syntax may be used to customize <b>dumptype</b>s for particular disks.</p>
<p>A line break <b>must</b> follow the left curly bracket.</p>
<p>For instance, if a <b>dumptype</b> named <i>normal</i> is used for most disks, but use of the holding disk needs to be disabled for the file system that holds it, this would work instead of defining a new dumptype:</p>
<pre><i>hostname diskname</i> [ <i>diskdevice</i> ] {
  normal
  holdingdisk never
} [ <i>spindle</i> [ <i>interface</i> ] ]</pre>
<p>The { must appear at the end of a line, and the } on its own line possibly followed by the spindle and interface.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
