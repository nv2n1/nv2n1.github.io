---

title: "dislocker-file(1)"
name: "dislocker-file"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dislocker-file/"
description: "Dislocker-file – Read BitLocker encrypted volumes under Linux, OSX and FreeBSD."
---

<p>Dislocker-file – Read BitLocker encrypted volumes under Linux, OSX and FreeBSD.</p> <h2>SYNOPSIS</h2>
<p>dislocker-file [-hqrsv] [-l LOG_FILE] [-O OFFSET] [-V VOLUME DECRYPTMETHOD -F[N]] [--] NTFS_FILE</p><p>Where DECRYPTMETHOD = {-p[RECOVERY_PASSWORD] | -f BEK_FILE | -u[USER_PASSWORD] | -k FVEK_FILE | -K VMK_FILE | -c}</p><h2>DESCRIPTION</h2>
<p>Given a decryption mean, the program is used to decrypt BitLocker encrypted volumes.</p>
<p>This process may take a very long time, depending on the initial volume size, as the program will decrypt the encrypted partition linearly. About this size, note that the created NTFS file will be of the same size as the BitLocker encrypted partition, so you may want to check that you have enough free space on the volume where you put the NTFS file.</p>
<p>This NTFS file won't have any link with the original BitLocker encrypted partition, so you may modify it to suit your needs.</p> <h2>OPTIONS</h2>
<p>For program's options description, see <a href="/docs/linux/man/1-dislocker-fuse/">dislocker-fuse</a>(1). The only change in the command line is the last argument, which in this case is the <i>NTFS_FILE</i> argument:</p>
<dl> 
<dt><b>NTFS_FILE</b></dt> 
<dd>the newly created file where NTFS data will be put to, once decrypted from the BitLocker encrypted volume.</dd>
</dl> <h2>EXAMPLES</h2>
<p>These are examples you can run directly.</p>
<p>Dislock the BitLocker encrypted volume:</p>
<dl> 
 
<dd><b>% dislocker-file -V /dev/sda2 -p563200-557084-108284-218900-019151-415437-694144-239976 -- decrypted.ntfs</b></dd> 
 
<dd>This will decrypt <b>/dev/sda2</b> into <b>decrypted.ntfs</b> using the recovery password method.</dd>
</dl>
<dl> 
<dt>To mount the partition once decrypted, use this sort of line:</dt> 
<dd><b>% mount -o loop decrypted.ntfs /mnt/clear</b></dd>
</dl>
<p>--</p>
<dl> 
<dt>You may have to unmount the NTFS partition before halting the system. In order to do so, you may run this command (replacing your mount point):</dt> 
<dd><b>% umount /mnt/clear</b></dd>
</dl>
<p>--</p>
<p>Note that these are <b>examples</b> and, as such, you may need to modify the given command lines. For example, you may want to change the decryption method used in them.</p> <h2>AUTHOR</h2>
<p>This tool is developed by Romain Coltel on behalf of HSC (<b>http://www.hsc.fr/</b>)</p>
<p>Feel free to send bugs report to &lt;dislocker __AT__ hsc __DOT__ fr&gt;</p>
