---

title: "dislocker-fuse(1)"
name: "dislocker-fuse"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dislocker-fuse/"
description: "Dislocker-fuse – Read/write BitLocker encrypted volumes under Linux, OSX and FreeBSD."
---

<p>Dislocker-fuse – Read/write BitLocker encrypted volumes under Linux, OSX and FreeBSD.</p> <h2>SYNOPSIS</h2>
<p>dislocker-fuse [-hqrsv] [-l LOG_FILE] [-O OFFSET] [-V VOLUME DECRYPTMETHOD -F[N]] [-- ARGS...]</p><p>Where DECRYPTMETHOD = {-p[RECOVERY_PASSWORD] | -f BEK_FILE | -u[USER_PASSWORD] | -k FVEK_FILE | -K VMK_FILE | -c}</p><h2>DESCRIPTION</h2>
<p>Given a decryption mean, the program is used to read or write BitLocker encrypted volumes. Technically, the program will create a virtual NTFS partition that you can mount as any other NTFS partition.</p>
<p>The virtual partition is linked to the underlying BitLocker volume, so any write to this volume is put on the BitLocker volume as well. However, you can use <a href="/docs/linux/man/1-dd/">dd</a>(1) to get rid of this limitation -- if it's a limitation for you. An example is provided in the EXAMPLES section of this man page.</p> <h2>OPTIONS</h2>
<p>Program's options are described below:</p>
<dl> 
<dt><b>-c, --clearkey</b></dt> 
<dd>decrypt volume using a clear key which is searched on the volume (default)</dd> 
<dt><b>-f, --bekfile <i>BEK_FILE</i></b></dt> 
<dd>decrypt volume using the bek file (present on a USB key)</dd> 
<dt><b>-F, --force-block=[<i>N</i><b>]</b></b></dt> 
<dd>force use of metadata block number <i>N</i> (1, 2 or 3). Without <i>N</i>, the first block is forced. Without this option, the program will try each block until a valid one is found</dd> 
<dt><b>-h</b></dt> 
<dd>print the help and exit</dd> 
<dt><b>-k, --fvek <i>FVEK_FILE</i></b></dt> 
<dd>decrypt volume using the FVEK directly. See the FVEK FILE section below to understand what is to be put into this <i>FVEK_FILE</i></dd> 
<dt><b>-K, --vmk <i>VMK_FILE</i></b></dt> 
<dd>decrypt volume using the VMK directly. See the VMK FILE section below to understand what is to be put into this <i>VMK_FILE</i></dd> 
<dt><b>-l, --logfile <i>LOG_FILE</i></b></dt> 
<dd>put messages into this file (stdout by default)</dd> 
<dt><b>-O, --offset <i>OFFSET</i></b></dt> 
<dd>BitLocker partition offset, in bytes, in base 10 (default is 0). Protip: in your shell, you probably can pass <b>-O $((</b><i>0xdeadbeef</i><b>))</b> if you have a 16-based number and are too lazy to convert it in another way.</dd> 
<dt><b>-p, --recovery-password=[<i>RECOVERY_PASSWORD</i><b>]</b></b></dt> 
<dd>decrypt volume using the recovery password method. If no recovery-password is provided, it will be asked afterward; this has the advantage that the program will validate each block one by one, on the fly, as you type it and not to leak the password on the commandline</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>do NOT display any information. This option has priority on any previous `<b>-v</b>'. One probably wants to check the return value of the program when using this option</dd> 
<dt><b>-r, --readonly</b></dt> 
<dd>do not allow one to write on the BitLocker volume (read only mode)</dd> 
<dt><b>-s, --stateok</b></dt> 
<dd>do not check the volume's state, assume it's ok to mount it. Do not use this if you don't know what you're doing</dd> 
<dt><b>-u, --user-password=[<i>USER_PASSWORD</i><b>]</b></b></dt> 
<dd>decrypt the volume using the user password method. If no user-password is provided, it will be asked afterward; this has the advantage not to leak the password on the commandline</dd> 
<dt><b>-v, --verbosity</b></dt> 
<dd>increase verbosity (CRITICAL level by default), see also `<b>-q</b>'</dd> 
<dt><b>-V, --volume <i>VOLUME</i></b></dt> 
<dd>volume to get metadata and encrypted keys from</dd> 
<dt><b>--</b></dt> 
<dd>mark the end of program's options and the beginning of FUSE's ones (useful if you want to pass something like -d to FUSE)</dd>
</dl>
<p><b>ARGS</b> are any arguments you want to pass to FUSE. Note that you need to pass at least the mount-point.</p> <h2>FVEK FILE</h2>
<dl> 
<dt>The FVEK file option expects a specific format from the file. The file is split into two major parts:</dt> 
<dd>- 2 bytes describing the encryption in use, from 0x8000 to 0x8003 for AES 128 or 256 bits, with or without diffuser. <p>- 64 bytes (512 bits) which are the FVEK as in the FVEK key protector once decrypted.</p> </dd>
</dl>
<p>The file is therefore 66 bytes long, not more nor less. Note that you may have to deal with endianness.</p> <h2>EXAMPLES</h2>
<p>These are examples you can run directly. First, you may want to copy the BitLocker volume:</p>
<dl> 
 
<dd><b>% dd if=/dev/sda2 of=encrypted.bitlocker</b></dd> 
 
<dd>This will copy the entire volume located into <b>/dev/sda2</b> to <b>encrypted.bitlocker</b>. You're not forced to do this step, but this will ensure no write whatsoever is performed on the BitLocker volume.</dd>
</dl>
<p>Then dislock it:</p>
<dl> 
 
<dd><b>% dislocker -V encrypted.bitlocker -f /path/to/usb/file.BEK -- /mnt/ntfs</b></dd> 
 
<dd>This will create a file into <b>/mnt/ntfs</b> named dislocker-file.</dd>
</dl>
<dl> 
<dt>To mount partitions once decrypted, use this sort of line:</dt> 
<dd><b>% mount -o loop /mnt/ntfs/dislocker-file /mnt/clear</b></dd>
</dl>
<p>--</p>
<dl> 
<dt>It seems that you have to unmount the NTFS partition and the dislocker one before halting the system, or you will run into unexpected behaviour. In order to do so, you may run these commands (replacing your mount points):</dt> 
<dd><b>% umount /mnt/clear &amp;&amp; umount /mnt/ntfs/dislocker-file</b></dd>
</dl>
<p>--</p>
<p>Note that these are <b>examples</b> and, as such, may need to be modified. For instance, you may want to change the decryption method used in them.</p> <h2>AUTHOR</h2>
<p>This tool is developed by Romain Coltel on behalf of HSC (<b>http://www.hsc.fr/</b>)</p>
<p>Feel free to send bugs report to &lt;dislocker __AT__ hsc __DOT__ fr&gt;</p>
