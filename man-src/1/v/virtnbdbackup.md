---
title: "virtnbdbackup(1)"
name: "virtnbdbackup"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virtnbdbackup/"
description: "virtnbdbackup – backup utility for libvirt"
---

<p>virtnbdbackup – backup utility for libvirt</p> <h2>DESCRIPTION</h2>
<p>usage: virtnbdbackup [-h] <b>-d</b> DOMAIN [-l {copy,full,inc,diff,auto}]</p>
<dl> 
<dt>[-t {stream,raw}] [-r] <b>-o</b> OUTPUT [-C CHECKPOINTDIR]</dt> 
<dd>[--scratchdir SCRATCHDIR] [-S] [--pause] [-i INCLUDE] [-x EXCLUDE] [-f SOCKETFILE] [-n] [-z [COMPRESS]] [-w WORKER] [-F FREEZE_MOUNTPOINT] [-e] [--no-sparse-detection] [-T THRESHOLD] [-U URI] [--user USER] [--ssh-user SSH_USER] [--ssh-port SSH_PORT] [--ssh-private-key SSH_PRIVATE_KEY] [--password PASSWORD] [-P NBD_PORT] [-I NBD_IP] [--tls] [--tls-cert TLS_CERT] [-L] [--quiet] [--nocolor] [-q] [-s] [-k] [-p] [-v] [-V]</dd>
</dl>
<p>Backup libvirt/qemu virtual machines</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>General options:</h3>
<dl> 
<dt><b>-d</b>, <b>--domain</b> DOMAIN</dt> 
<dd>Domain to backup</dd> 
<dt><b>-l</b>, <b>--level</b> {copy,full,inc,diff,auto}</dt> 
<dd>Backup level. (default: copy)</dd> 
<dt><b>-t</b>, <b>--type</b> {stream,raw}</dt> 
<dd>Output type: stream or raw. (default: stream)</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Include full provisioned disk images in backup. (default: False)</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>Output target directory</dd> 
<dt><b>-C</b>, <b>--checkpointdir</b> CHECKPOINTDIR</dt> 
<dd>Persistent libvirt checkpoint storage directory</dd> 
<dt><b>--scratchdir</b> SCRATCHDIR</dt> 
<dd>Target dir for temporary scratch file. (default: <i>/var/tmp</i>)</dd> 
<dt><b>-S</b>, <b>--start-domain</b></dt> 
<dd>Start virtual machine if it is offline. (default: False)</dd> 
<dt><b>--pause</b></dt> 
<dd>Pause virtual machine while starting backup job. (default: False)</dd> 
<dt><b>-i</b>, <b>--include</b> INCLUDE</dt> 
<dd>Backup only disk with target dev name (<b>-i</b> vda)</dd> 
<dt><b>-x</b>, <b>--exclude</b> EXCLUDE</dt> 
<dd>Exclude disk(s) with target dev name (<b>-x</b> vda,vdb)</dd> 
<dt><b>-f</b>, <b>--socketfile</b> SOCKETFILE</dt> 
<dd>Use specified file for NBD Server socket (default: <i>/var/tmp/virtnbdbackup.685309</i>)</dd> 
<dt><b>-n</b>, <b>--noprogress</b></dt> 
<dd>Disable progress bar</dd> 
<dt><b>-z</b>, <b>--compress</b> [COMPRESS]</dt> 
<dd>Compress with lz4 compression level. (default: False)</dd> 
<dt><b>-w</b>, <b>--worker</b> WORKER</dt> 
<dd>Amount of concurrent workers used to backup multiple disks. (default: amount of disks)</dd> 
<dt><b>-F</b>, <b>--freeze-mountpoint</b> FREEZE_MOUNTPOINT</dt> 
<dd>If qemu agent available, freeze only filesystems on specified mountpoints within virtual machine (default: all)</dd> 
<dt><b>-e</b>, <b>--strict</b></dt> 
<dd>Change exit code if warnings occur during backup operation. (default: False)</dd> 
<dt><b>--no-sparse-detection</b></dt> 
<dd>Skip detection of sparse ranges during incremental or differential backup. (default: False)</dd> 
<dt><b>-T</b>, <b>--threshold</b> THRESHOLD</dt> 
<dd>Execute backup only if threshold is reached.</dd>
</dl> <h3>Remote Backup options:</h3>
<dl> 
<dt><b>-U</b>, <b>--uri</b> URI</dt> 
<dd>Libvirt connection URI. (default: qemu:///session)</dd> 
<dt><b>--user</b> USER</dt> 
<dd>User to authenticate against libvirtd. (default: None)</dd> 
<dt><b>--ssh-user</b> SSH_USER</dt> 
<dd>User to authenticate against remote sshd: used for remote copy of files. (default: abi)</dd> 
<dt><b>--ssh-port</b> SSH_PORT</dt> 
<dd>Port to connect to remote sshd: used for remote copy of files. (default: 22)</dd> 
<dt><b>--ssh-private-key</b> SSH_PRIVATE_KEY</dt> 
<dd>Path to private key file for SSH authentication (equivalent to ssh <b>-i</b>). (default: None)</dd> 
<dt><b>--password</b> PASSWORD</dt> 
<dd>Password to authenticate against libvirtd. (default: None)</dd> 
<dt><b>-P</b>, <b>--nbd-port</b> NBD_PORT</dt> 
<dd>Port used by remote NBD Service, should be unique for each started backup. (default: 10809)</dd> 
<dt><b>-I</b>, <b>--nbd-ip</b> NBD_IP</dt> 
<dd>IP used to bind remote NBD service on (default: hostname returned by libvirtd)</dd> 
<dt><b>--tls</b></dt> 
<dd>Enable and use TLS for NBD connection. (default: False)</dd> 
<dt><b>--tls-cert</b> TLS_CERT</dt> 
<dd>Path to TLS certificates used during offline backup and restore. (default: /etc/pki/qemu/)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-L</b>, <b>--syslog</b></dt> 
<dd>Additionally send log messages to syslog (default: False)</dd> 
<dt><b>--quiet</b></dt> 
<dd>Disable logging to stderr (default: False)</dd> 
<dt><b>--nocolor</b></dt> 
<dd>Disable colored output (default: False)</dd>
</dl> <h3>Debug options:</h3>
<dl> 
<dt><b>-q</b>, <b>--qemu</b></dt> 
<dd>Use Qemu tools to query extents.</dd> 
<dt><b>-s</b>, <b>--startonly</b></dt> 
<dd>Only initialize backup job via libvirt, do not backup any data</dd> 
<dt><b>-k</b>, <b>--killonly</b></dt> 
<dd>Kill any running block job</dd> 
<dt><b>-p</b>, <b>--printonly</b></dt> 
<dd>Quit after printing estimated checkpoint size.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable debug output</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># full backup of domain 'webvm' with all attached disks:</dd> 
 
<dd>virtnbdbackup -d webvm -l full -o /backup/</dd> 
 
<dd># incremental backup:</dd> 
 
<dd>virtnbdbackup -d webvm -l inc -o /backup/</dd> 
 
<dd># differential backup:</dd> 
 
<dd>virtnbdbackup -d webvm -l diff -o /backup/</dd> 
 
<dd># full backup, exclude disk 'vda':</dd> 
 
<dd>virtnbdbackup -d webvm -l full -x vda -o /backup/</dd> 
 
<dd># full backup, backup only disk 'vdb':</dd> 
 
<dd>virtnbdbackup -d webvm -l full -i vdb -o /backup/</dd> 
 
<dd># full backup, compression enabled:</dd> 
 
<dd>virtnbdbackup -d webvm -l full -z -o /backup/</dd> 
 
<dd># full backup, create archive:</dd> 
 
<dd>virtnbdbackup -d webvm -l full -o - &gt; backup.zip</dd> 
 
<dd># full backup of vm operating on remote libvirtd:</dd> 
 
<dd>virtnbdbackup -U qemu+ssh://root@remotehost/system --ssh-user root -d webvm -l full -o /backup/</dd>
</dl>
