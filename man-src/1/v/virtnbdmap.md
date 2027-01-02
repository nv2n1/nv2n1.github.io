---
title: "virtnbdmap(1)"
name: "virtnbdmap"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virtnbdmap/"
description: "virtnbdmap – map virtnbdbackup image files to nbd devices"
---

<p>virtnbdmap – map virtnbdbackup image files to nbd devices</p> <h2>DESCRIPTION</h2>
<p>usage: virtnbdmap [-h] <b>-f</b> FILE [-b BLOCKSIZE] [-d DEVICE] [-e EXPORT_NAME]</p>
<dl> 
 
<dd>[-t THREADS] [-l LISTEN_ADDRESS] [-p LISTEN_PORT] [-n] [-L LOGFILE] [--nocolor] [-r] [-H] [-v] [-V]</dd>
</dl>
<p>Map backup image(s) to block device</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>General options:</h3>
<dl> 
<dt><b>-f</b>, <b>--file</b> FILE</dt> 
<dd>List of Backup files to map</dd> 
<dt><b>-b</b>, <b>--blocksize</b> BLOCKSIZE</dt> 
<dd>Maximum blocksize passed to nbdkit. (default: 4096)</dd> 
<dt><b>-d</b>, <b>--device</b> DEVICE</dt> 
<dd>Target device. (default: <i>/dev/nbd0</i>)</dd> 
<dt><b>-e</b>, <b>--export-name</b> EXPORT_NAME</dt> 
<dd>Export name passed to nbdkit. (default: sda)</dd> 
<dt><b>-t</b>, <b>--threads</b> THREADS</dt> 
<dd>Amount of threads passed to nbdkit process. (default: 1)</dd> 
<dt><b>-l</b>, <b>--listen-address</b> LISTEN_ADDRESS</dt> 
<dd>IP Address for nbdkit process to listen on. (default: 127.0.0.1)</dd> 
<dt><b>-p</b>, <b>--listen-port</b> LISTEN_PORT</dt> 
<dd>Port for nbdkit process to listen on. (default: 10809)</dd> 
<dt><b>-n</b>, <b>--noprogress</b></dt> 
<dd>Disable progress bar</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-L</b>, <b>--logfile</b> LOGFILE</dt> 
<dd>Path to Logfile (default: <i>/home/abi/virtnbdmap.log</i>)</dd> 
<dt><b>--nocolor</b></dt> 
<dd>Disable colored output (default: False)</dd>
</dl> <h3>Debug options:</h3>
<dl> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>Map image readonly (default: False)</dd> 
<dt><b>-H</b>, <b>--hexdump</b></dt> 
<dd>Hexdump data to logfile for debugging (default: False)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable debug output</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Map full backup to device /dev/nbd0:</dd> 
 
<dd>virtnbdmap -f /backup/sda.full.data</dd> 
 
<dd># Map full backup to device /dev/nbd2:</dd> 
 
<dd>virtnbdmap -f /backup/sda.full.data -d /dev/nbd2</dd> 
 
<dd># Map sequence of full and incremental to device /dev/nbd2:</dd> 
 
<dd>virtnbdmap -f /backup/sda.full.data,/backup/sda.inc.1.data -d /dev/nbd2</dd>
</dl>
