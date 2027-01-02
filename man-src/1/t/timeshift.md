---
title: "timeshift(1)"
name: "timeshift"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timeshift/"
description: "Timeshift – manual page for Timeshift 25.12.4"
---

<p>Timeshift – manual page for Timeshift 25.12.4</p> <h2>DESCRIPTION</h2>
<p>Timeshift v25.12.4 by Tony George (teejeetech@gmail.com)</p>
<p>Syntax:</p>
<dl> 
 
<dd>timeshift <b>--check</b> timeshift <b>--create</b> [OPTIONS] timeshift <b>--restore</b> [OPTIONS] timeshift <b>--delete-[all]</b> [OPTIONS] timeshift <b>--list-</b>{snapshots|devices} [OPTIONS]</dd>
</dl> <h2>OPTIONS</h2> <h3>List:</h3>
<dl> 
<dt><b>--list[-snapshots]</b></dt> 
<dd>List snapshots</dd> 
<dt><b>--list-devices</b></dt> 
<dd>List devices</dd>
</dl> <h3>Backup:</h3>
<dl> 
<dt><b>--check</b></dt> 
<dd>Create snapshot if scheduled</dd> 
<dt><b>--create</b></dt> 
<dd>Create snapshot (even if not scheduled)</dd> 
<dt><b>--comments</b> &lt;string&gt;</dt> 
<dd>Set snapshot description</dd> 
<dt><b>--tags</b> {O,B,H,D,W,M}</dt> 
<dd>Add tags to snapshot (default: O)</dd>
</dl> <h3>Restore:</h3>
<dl> 
<dt><b>--restore</b></dt> 
<dd>Restore snapshot</dd> 
<dt><b>--snapshot</b> &lt;name&gt;</dt> 
<dd>Specify snapshot to restore</dd>
</dl>
<p><b>--target[-device]</b> &lt;device&gt; Specify target device</p>
<dl> 
<dt><b>--grub[-device]</b> &lt;device&gt;</dt> 
<dd>Specify device for installing GRUB2 bootloader</dd> 
<dt><b>--skip-grub</b></dt> 
<dd>Skip GRUB2 reinstall</dd>
</dl> <h3>Delete:</h3>
<dl> 
<dt><b>--delete</b></dt> 
<dd>Delete snapshot</dd> 
<dt><b>--delete-all</b></dt> 
<dd>Delete all snapshots</dd>
</dl> <h3>Global:</h3>
<p><b>--snapshot-device</b> &lt;device&gt; Specify backup device (default: config)</p>
<dl> 
<dt><b>--yes</b></dt> 
<dd>Answer YES to all confirmation prompts</dd> 
<dt><b>--btrfs</b></dt> 
<dd>Switch to BTRFS mode (default: config)</dd> 
<dt><b>--rsync</b></dt> 
<dd>Switch to RSYNC mode (default: config)</dd> 
<dt><b>--debug</b></dt> 
<dd>Show additional debug messages</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show rsync output (default)</dd> 
<dt><b>--quiet</b></dt> 
<dd>Hide rsync output</dd> 
<dt><b>--scripted</b></dt> 
<dd>Run in non-interactive mode</dd> 
<dt><b>--help</b></dt> 
<dd>Show all options</dd> 
<dt><b>--version</b></dt> 
<dd>Print version number</dd>
</dl> <h2>EXAMPLES</h2>
<p>timeshift --list timeshift --list --snapshot-device /dev/sda1 timeshift --create --comments &quot;after update&quot; --tags D timeshift --restore timeshift --restore --snapshot '2014-10-12_16-29-08' --target /dev/sda1 timeshift --delete --snapshot '2014-10-12_16-29-08' timeshift --delete-all</p>
<p>Notes:</p>
<dl> 
 
<dd>1) --create will always create a new snapshot 2) --check will create a snapshot only if a scheduled snapshot is due 3) Use --restore without other options to select options interactively 4) UUID can be specified instead of device name 5) Default values will be loaded from app config if options are not specified</dd>
</dl>
