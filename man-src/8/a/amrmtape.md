---
title: "amrmtape(8)"
name: "amrmtape"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amrmtape/"
description: "amrmtape – remove a tape from the Amanda database"
---

<p>amrmtape – remove a tape from the Amanda database</p> <h2>SYNOPSIS</h2>
<pre><code>amrmtape [--changer changer-name] [--cleanup] [--dryrun] [-n] [--erase] [--external-copy] [--keep-label] [--list-retention] [--list-no-retention] [--remove-no-retention] [--quiet] [-q] [--verbose] [-v] config [label]*</code></pre><h2>DESCRIPTION</h2>
<p><b>Amrmtape</b> invalidates the contents of an existing backup tape in the configuration database. This is meant as a recovery mechanism when a good backup is damaged either by faulty hardware or user error, e.g. the tape is eaten by the drive or is overwritten.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>--changer </b><b></b><i>changer-name</i><b> </b></p>
<p>Specify which changer to use when erasing <i>label</i></p>
<p><b>--cleanup</b></p>
<p>Remove logs and indexes associated with <i>label</i>. Otherwise, they'll remain until the next run of amdump.</p>
<p><b>--dryrun</b>, <b>-n</b></p>
<p>Generate new <b><a href="/docs/linux/man/5-tapelist/">tapelist</a></b>(5) and database files with <i>label</i> removed, but leave them in /tmp and do not update the original copies.</p>
<p><b>--erase</b></p>
<p>Attempt to erase the data contained on the volume with the given label. This requires that Amanda be able to find that volume using the tape changer. Erasure is not supported by all Amanda devices, and the erasure is not &quot;secure&quot; in the sense that the data can most likely be recovered by someone with the right tools.</p>
<p><b>--external-copy</b></p>
<p>The volume is erased but the <i>label</i> is kept in the tapelist and the log file. This function must be used if you manually made a copy of the volume that you can manually restore.</p><p>You should also mark the label as noreuse.</p> <p><b>--keep-label</b></p>
<p>Do not remove <i>label</i> from the tapelist. The volume become like a new labelled tape and can be reused by any storage using the same tape-pool.</p>
<p><b>--list-retention</b></p>
<p>List all labels that are required for the policy of each storage.</p>
<p><b>--list-no-retention</b></p>
<p>List all labels that are not required for the policy of each storage. They are the volumes that can be reused.</p>
<p><b>--remove-no-retention</b></p>
<p>Remove all labels that are not required for the policy of each storage. Useful with <b>--keep-label</b> and/or <b>--erase</b>.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>List backups of hosts and disks that are being discarded. Enabled by default.</p>
<p><b>--quiet</b>, <b>-q</b></p>
<p>Opposite of <b>-v</b>.</p> <h2>EXAMPLE</h2>
<p>Remove tape labeled <i>DAILY034</i> and <i>DAILY035</i> from the <i>DailySet1</i> configuration.</p>
<pre># amrmtape DailySet1 DAILY034 DAILY035</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Adrian T. Filipi-Martin</b> &lt;atf3r@cs.virginia.edu&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
