---
title: "timeshift-launcher(1)"
name: "timeshift-launcher"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timeshift-launcher/"
description: "timeshift-launcher – a system restore utility"
---

<p>timeshift-launcher – a system restore utility</p> <h2>SYNOPSIS</h2>
<pre><code>timeshift --check
timeshift --create[OPTIONS]
timeshift --restore[OPTIONS]
timeshift --delete-[all][OPTIONS]
timeshift --list-{snapshots|devices}[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>timeshift</b> is a system restore utility which takes snapshots of the system at regular intervals. These snapshots can be restored at a later date to undo system changes. Creates incremental snapshots using rsync or BTRFS snapshots using BTRFS tools.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt>List:</dt> 
<dd><b>--list[-snapshots]</b> List snapshots. <br/> <b>--list-devices</b> List devices.</dd> 
<dt>Backup:</dt> 
<dd><b>--check</b> Create snapshot if scheduled. <br/> <b>--create</b> Create snapshot (even if not scheduled). <br/> <b>--comments &lt;string&gt;</b> Set snapshot description. <br/> <b>--tags {O,B,H,D,W,M}</b> Add tags to snapshot (default: O).</dd> 
<dt>Restore:</dt> 
<dd><b>--restore</b> Restore snapshot. <br/> <b>--clone</b> Clone current system. <br/> <b>--snapshot &lt;name&gt;</b> Specify snapshot to restore. <br/> <b>--target[-device] &lt;device&gt;</b> Specify target device. <br/> <b>--grub[-device] &lt;device&gt;</b> Specify device for installing GRUB2 bootloader. <br/> <b>--skip-grub</b> Skip GRUB2 reinstall.</dd> 
<dt>Delete:</dt> 
<dd><b>--delete</b> Delete snapshot. <br/> <b>--delete-all</b> Delete all snapshots.</dd> 
<dt>Global:</dt> 
<dd><b>--snapshot-device &lt;device&gt;</b> Specify backup device (default: config). <br/> <b>--yes</b> Answer YES to all confirmation prompts. <br/> <b>--btrfs</b> Switch to BTRFS mode (default: config). <br/> <b>--rsync</b> Switch to RSYNC mode (default: config). <br/> <b>--debug</b> Show additional debug messages. <br/> <b>--verbose</b> Show rsync output (default). <br/> <b>--quiet</b> Hide rsync output. <br/> <b>--scripted</b> Run in non-interactive mode. <br/> <b>--help</b> Show all options.</dd>
</dl> <h2>EXAMPLES</h2>
<p>timeshift --list <br/> timeshift --list --snapshot-device /dev/sda1 <br/> timeshift --create --comments &quot;after update&quot; --tags D <br/> timeshift --restore <br/> timeshift --restore --snapshot '2014-10-12_16-29-08' --target /dev/sda1 <br/> timeshift --delete --snapshot '2014-10-12_16-29-08' <br/> timeshift --delete-all</p> <h2>NOTES</h2>
<p>1) --create will always create a new snapshot <br/> 2) --check will create a snapshot only if a scheduled snapshot is due <br/> 3) Use --restore without other options to select options interactively <br/> 4) UUID can be specified instead of device name <br/> 5) Default values will be loaded from app config if options are not specified</p> <h2>AUTHOR</h2>
<p>Written by Tony George.</p>
