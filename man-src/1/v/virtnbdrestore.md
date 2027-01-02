---
title: "virtnbdrestore(1)"
name: "virtnbdrestore"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virtnbdrestore/"
description: "virtnbdrestore – restore utility for libvirt"
---

<p>virtnbdrestore – restore utility for libvirt</p> <h2>DESCRIPTION</h2>
<p>usage: virtnbdrestore [-h] [-a {dump,restore,verify}] <b>-i</b> INPUT <b>-o</b> OUTPUT</p>
<dl> 
<dt>[-u UNTIL] [-s SEQUENCE] [-d DISK] [-n] [-f SOCKETFILE]</dt> 
<dd>[-r] [-c] [-D] [-C CONFIG_FILE] [-N NAME] [-B BUFFSIZE] [-A] [--compress] [-U URI] [--user USER] [--ssh-user SSH_USER] [--ssh-port SSH_PORT] [--ssh-private-key SSH_PRIVATE_KEY] [--password PASSWORD] [-P NBD_PORT] [-I NBD_IP] [--tls] [--tls-cert TLS_CERT] [-L LOGFILE] [--nocolor] [-v] [-V]</dd>
</dl>
<p>Restore virtual machine disks</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>General options:</h3>
<dl> 
<dt><b>-a</b>, <b>--action</b> {dump,restore,verify}</dt> 
<dd>Action to perform: (default: restore)</dd> 
<dt><b>-i</b>, <b>--input</b> INPUT</dt> 
<dd>Directory including a backup set</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>Restore target directory</dd> 
<dt><b>-u</b>, <b>--until</b> UNTIL</dt> 
<dd>Restore only until checkpoint, point in time restore.</dd> 
<dt><b>-s</b>, <b>--sequence</b> SEQUENCE</dt> 
<dd>Restore image based on specified backup files.</dd> 
<dt><b>-d</b>, <b>--disk</b> DISK</dt> 
<dd>Process only disk matching target dev name. (default: None)</dd> 
<dt><b>-n</b>, <b>--noprogress</b></dt> 
<dd>Disable progress bar</dd> 
<dt><b>-f</b>, <b>--socketfile</b> SOCKETFILE</dt> 
<dd>Use specified file for NBD Server socket (default: <i>/var/tmp/virtnbdbackup.685314</i>)</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Copy raw images as is during restore. (default: False)</dd> 
<dt><b>-c</b>, <b>--adjust-config</b></dt> 
<dd>Adjust vm configuration during restore. (default: False)</dd> 
<dt><b>-D</b>, <b>--define</b></dt> 
<dd>Register/define VM after restore. (default: False)</dd> 
<dt><b>-C</b>, <b>--config-file</b> CONFIG_FILE</dt> 
<dd>Name of the vm config file used for restore. (default: vmconfig.xml)</dd> 
<dt><b>-N</b>, <b>--name</b> NAME</dt> 
<dd>Define restored domain with specified name</dd> 
<dt><b>-B</b>, <b>--buffsize</b> BUFFSIZE</dt> 
<dd>Buffer size to use during verify (default: 8192)</dd> 
<dt><b>-A</b>, <b>--preallocate</b></dt> 
<dd>Preallocate restored qcow images. (default: False)</dd> 
<dt><b>--compress</b></dt> 
<dd>Use compression driver during restore. (default: False)</dd>
</dl> <h3>Remote Restore options:</h3>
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
<dt><b>-L</b>, <b>--logfile</b> LOGFILE</dt> 
<dd>Path to Logfile (default: <i>/home/abi/virtnbdrestore.log</i>)</dd> 
<dt><b>--nocolor</b></dt> 
<dd>Disable colored output (default: False)</dd>
</dl> <h3>Debug options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable debug output</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Dump backup metadata:</dd> 
 
<dd>virtnbdrestore -i /backup/ -o dump</dd> 
 
<dd># Verify checksums for existing data files in backup:</dd> 
 
<dd>virtnbdrestore -i /backup/ -o verify</dd> 
 
<dd># Complete restore with all disks:</dd> 
 
<dd>virtnbdrestore -i /backup/ -o /target</dd> 
 
<dd># Complete restore, adjust config and redefine vm after restore:</dd> 
 
<dd>virtnbdrestore -cD -i /backup/ -o /target</dd> 
 
<dd># Complete restore, adjust config and redefine vm with name 'foo':</dd> 
 
<dd>virtnbdrestore -cD --name foo -i /backup/ -o /target</dd> 
 
<dd># Restore only disk 'vda':</dd> 
 
<dd>virtnbdrestore -i /backup/ -o /target -d vda</dd> 
 
<dd># Point in time restore:</dd> 
 
<dd>virtnbdrestore -i /backup/ -o /target --until virtnbdbackup.2</dd> 
 
<dd># Restore and process specific file sequence:</dd> 
 
<dd>virtnbdrestore -i /backup/ -o /target --sequence vdb.full.data,vdb.inc.virtnbdbackup.1.data</dd> 
 
<dd># Restore to remote system:</dd> 
 
<dd>virtnbdrestore -U qemu+ssh://root@remotehost/system --ssh-user root -i /backup/ -o /remote_target</dd>
</dl>
