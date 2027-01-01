---
title: "rear(8)"
name: "rear"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rear/"
description: "rear – bare metal disaster recovery and system migration tool"
---

<p>rear – bare metal disaster recovery and system migration tool</p> <h2>SYNOPSIS</h2>
<pre><code>rear [-h|--help] [-V|--version] [-dsSv] [-D|--debugscripts SET] [-c DIR] [-C CONFIG] [-r KERNEL] [-n|--non-interactive] [-e|--expose-secrets] [--] COMMAND [ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p>Relax-and-Recover (abbreviated ReaR) is the de facto standard disaster recovery framework on Linux.</p>
<p>It is in particular used on enterprise Linux distributions like Red Hat Enterprise Linux (RHEL) and SUSE Linux Enterprise Server (SLES).</p>
<p>ReaR is a system administrator tool and framework to create a bootable disaster recovery system image for bare metal disaster recovery with data backup restore on physical or virtual replacement hardware.</p>
<p>For bare metal disaster recovery the ReaR recovery system is booted on pristine replacement hardware. On replacement hardware first the storage setup/layout is recreated (disk partitioning, filesystems, mount points), then a backup restore program is called to restore the data (system files) into the recreated storage, and finally a boot loader is installed.</p>
<p>System administrators use the ReaR framework to set up a disaster recovery procedure as part of their disaster recovery policy (which complements their existing backup policy).</p>
<p>ReaR complements backup and restore of data with bare metal disaster recovery. ReaR can also act as local backup software, but ReaR is not a a backup management software. In many enterprise environmentments, data backup and restore happens via dedicated backup software which is integrated by ReaR and used to restore the data onto a replacement system as part of the automated disaster recovery procedure implemented by ReaR.</p>
<p>ReaR has support for built-in backup methods using 'tar' and 'rsync' that are used for backup and restore.</p>
<p>ReaR integrates supports the following 3rd party, also commercial, tools for restoring a backup.</p>
<p>The complete list of backup methods (<b>BACKUP=...</b>) is:</p>

<p>•<b>AVA</b> Dell EMC Avamar / EMC Avamar</p>

<p>•<b>BACULA</b> Bacula</p>

<p>•<b>BAREOS</b> Bareos</p>

<p>•<b>BLOCKCLONE</b> block device cloning via dd</p>

<p>•<b>BORG</b> Borg Backup</p>

<p>•<b>CDM</b> Rubrik Cloud Data Management</p>

<p>•<b>DP</b> OpenText Data Protector</p>

<p>•<b>DUPLICITY</b> Duplicity / Duply</p>

<p>•<b>EXTERNAL</b> External custom restore method</p>

<p>•<b>FDRUPSTREAM</b> FDR/Upstream</p>

<p>•<b>GALAXY11</b> Commvault Galaxy 11 / Commvault Simpana</p>

<p>•<b>NBKDC</b> NovaStor DataCenter</p>

<p>•<b>NBU</b> Veritas NetBackup / Symantec NetBackup</p>

<p>•<b>NETFS</b> ReaR built-in backup and restore via rsync or tar to a network file system or to a locally attached backup disk (USB, eSATA, ...)</p>

<p>•<b>NFS4SERVER</b> NFS4 server to push data <b>to</b> the rescue system</p>

<p>•<b>NSR</b> Dell EMC NetWorker / EMC NetWorker / Legato NetWorker</p>

<p>•<b>OBDR</b> One Button Disaster Recovery via tape</p>

<p>•<b>PPDM</b> Dell PowerProtect Data Manager</p>

<p>•<b>RBME</b> Rsync Backup Made Easy</p>

<p>•<b>REQUESTRESTORE</b> Request restore from a human operator</p>

<p>•<b>RSYNC</b> ReaR built-in backup using rsync via rsync or ssh protocol</p>

<p>•<b>SESAM</b> SEP Sesam</p>

<p>•<b>TSM</b> IBM Storage Protect / Tivoli Storage Manager / IBM Spectrum Protect</p>

<p>•<b>VEEAM</b> Veeam Backup</p>
<p>ReaR integrates well with Disaster Recovery Linux Manager (DRLM, see <i></i> &lt;https://drlm.org&gt;), which can act as a central management tool for ReaR deployments.</p>
<p>Professional services and support are available, see <i></i> &lt;https://relax-and-recover.org/support/&gt;</p> <h2>OPTIONS</h2> <h3>GLOBAL OPTIONS</h3>
<p>-h --help</p>
<p>usage information</p>
<p>-c DIR</p>
<p>alternative config directory instead of /etc/rear</p>
<p>-C CONFIG</p>
<p>additional config files (absolute path or relative to config directory)</p>
<p>-d</p>
<p><b>debug mode</b>: run many commands verbosely with debug messages in the log file (also sets -v)</p>
<p>-D</p>
<p><b>debugscript mode</b>: log executed commands via 'set -x' (also sets -v and -d)</p>
<p>--debugscripts SET</p>
<p>same as -D but <b>debugscript mode</b> with 'set -SET'</p>
<p>-r KERNEL</p>
<p>kernel version to use (by default the version of the running kernel)</p>
<p>-s</p>
<p><b>simulation mode</b>: show what scripts are run without executing them</p>
<p>-S</p>
<p><b>step-by-step mode</b>: acknowledge each script individually</p>
<p>-v</p>
<p><b>verbose mode</b>: show messages what ReaR is doing on the terminal</p>
<p>-n --non-interactive</p>
<p><b>non-interactive mode</b>: abort in UserInput() if default input does not make ReaR proceed (experimental)</p>
<p>-e --expose-secrets</p>
<p>do not suppress output of confidential values (passwords, encryption keys) in particular in the log file</p>
<p>-p --portable</p>
<p>allow running any ReaR workflow, especially recover, from a git checkout or rear source archive</p>
<p>-V --version</p>
<p>version information</p> <h3>COMMANDS</h3>
<p><b>checklayout</b></p>
<p>check if the disk layout has changed since the last run of mkbackup/mkrescue</p>
<p><b>dump</b></p>
<p>dump configuration and system information; run this to verify your setup</p>
<p><b>format</b></p>
<p>format and label USB or tape media to be used with rear; first argument is the USB or tape device to use, eg. <i>/dev/sdX</i> or <i>/dev/stX</i></p>
<p><b>help</b></p>
<p>print full list of commands and options</p>
<p><b>mkbackup</b></p>
<p>create rescue media and backup the system (only for internal backup methods)</p>
<p><b>mkbackuponly</b></p>
<p>backup the system (only for internal backup methods) without creating rescue media</p>
<p><b>mkrescue</b></p>
<p>create rescue media only</p>
<p><b>mountonly</b></p>
<p>use ReaR as live media to mount and repair the system</p>
<p><b>recover</b></p>
<p>recover the system; can be used only when running from the rescue media</p>
<p><b>restoreonly</b></p>
<p>only restore the backup; can be used only when running from the rescue media</p>
<p><b>mkopalpba</b></p>
<p>create a pre-boot authentication (PBA) image to boot from TCG Opal 2-compliant self-encrypting disks</p>
<p><b>opaladmin</b></p>
<p>administrate TCG Opal 2-compliant self-encrypting disks</p>
<p><b>validate</b></p>
<p>submit validation information</p>
<p>Use 'rear -v help' for more advanced commands.</p> <h2>BACKGROUND INFORMATION</h2>
<p>The process of bare metal disaster recovery consists of two parts:</p>

<p>•Recreate the system layout</p>

<p>•Restore the data to the system</p>
<p>Most backup software solutions are very good at restoring data but do not support recreating the system layout. Relax-and-Recover is very good at recreating the system layout but works best when used together with supported backup software.</p>
<p>In this combination Relax-and-Recover recreates the system layout and calls the backup software to restore the actual data. Thus there is no unnecessary duplicate data storage and the Relax-and-Recover rescue media can be very small.</p>
<p>For demonstration and special use purposes Relax-and-Recover also includes an internal backup method, NETFS, which can be used to create a simple tar.gz archive of the system. For all permanent setups we recommend using something more professional for backup, either a traditional backup software (open source or commercial) or rsync with hardlink based solutions, e.g. RSYNC BACKUP MADE EASY.</p> <h2>RESCUE IMAGE CONFIGURATION</h2>
<p>The OUTPUT variable defines from where our bootable rescue image will be booted and the OUTPUT_URL variable defines where the rescue image should be send to. Possible OUTPUT settings are:</p>
<p>OUTPUT=<b>RAMDISK</b></p>
<p>Create only the Relax-and-Recover initramfs.</p>
<p>OUTPUT=<b>ISO</b></p>
<p><b>(Default)</b> Create a bootable ISO9660 image on disk as <i>rear-$(hostname).iso</i></p>
<p>OUTPUT=<b>PXE</b></p>
<p>Create on a remote PXE/NFS server the required files (such as configuration file, kernel and initrd image)</p>
<p>OUTPUT=<b>OBDR</b></p>
<p>Create a bootable OBDR tape (optionally including the backup archive). Specify the OBDR tape device by using TAPE_DEVICE.</p>
<p>OUTPUT=<b>USB</b></p>
<p>Create a bootable USB disk.</p>
<p>OUTPUT=<b>RAWDISK</b></p>
<p>Create a bootable image file named &quot;rear-$(hostname).raw.gz&quot;, which</p>
<p>•supports UEFI boot if syslinux/EFI or Grub 2/EFI is installed,</p>

<p>•supports Legacy BIOS boot if syslinux is installed,</p>

<p>•supports UEFI/Legacy BIOS dual boot if syslinux <b>and</b> one of the supported EFI bootloaders are installed.</p> <p>OUTPUT=<b>PORTABLE</b></p>
<p>Create a portable ReaR archive that can be used on any rescue system to run any ReaR workflow, especially recover. Assumes that all required software is installed and usable there. This is experimental, please report any issues.</p>
<p>When using OUTPUT=ISO, RAMDISK, OBDR, USB, PORTABLE or RAWDISK you should provide the backup target location through the OUTPUT_URL variable. Possible OUTPUT_URL settings are:</p>
<p>OUTPUT_URL=<b>file://</b></p>
<p>Write the image to disk. The default is in <i>/var/lib/rear/output/</i>.</p>
<p>OUTPUT_URL=<b>nfs://</b></p>
<p>Write the image by mounting the target filesystem via NFS.</p>
<p>OUTPUT_URL=<b>cifs://</b></p>
<p>Write the image by mounting the target filesystem via CIFS.</p>
<p>OUTPUT_URL=<b>fish://</b></p>
<p>Write the image using lftp and the FISH protocol.</p>
<p>OUTPUT_URL=<b>ftp://</b></p>
<p>Write the image using lftp and the FTP protocol.</p>
<p>OUTPUT_URL=<b>ftps://</b></p>
<p>Write the image using lftp and the FTPS protocol.</p>
<p>OUTPUT_URL=<b>hftp://</b></p>
<p>Write the image using lftp and the HFTP protocol.</p>
<p>OUTPUT_URL=<b>http://</b></p>
<p>Write the image using lftp and the HTTP (PUT) protocol.</p>
<p>OUTPUT_URL=<b>https://</b></p>
<p>Write the image using lftp and the HTTPS (PUT) protocol.</p>
<p>OUTPUT_URL=<b>sftp://</b></p>
<p>Write the image using lftp and the secure FTP (SFTP) protocol.</p>
<p>OUTPUT_URL=<b>rsync://</b></p>
<p>Write the image using rsync and the RSYNC protocol.</p>
<p>OUTPUT_URL=<b>sshfs://</b></p>
<p>Write the image using sshfs and the SSH protocol.</p>
<p>OUTPUT_URL=<b>null</b></p>
<p>Do not copy the rescue image from <i>/var/lib/rear/output/</i> to a remote output location. OUTPUT_URL=null is useful when another program (e.g. an <i>external</i> backup program) is used to save the rescue image from the local system to a remote place, or with BACKUP_URL=iso:///backup when the backup is included in the rescue image to avoid a (big) copy of the rescue image at a remote output location. In the latter case the rescue image must be manually saved from the local system to a remote place. OUTPUT_URL=null is only supported together with BACKUP=NETFS.</p>
<p>If you do not specify OUTPUT_URL variable then by default it will be aligned to what was defined by variable BACKUP_URL. And, the rescue image will then be copied to the same location as your backup of the system disk(s).</p>
<p>The ISO_DEFAULT variable defines what default boot option is used on the rescue image. Possible values are manual, boothd or automatic. Manual will make you boot into the shell directly by default, boothd will boot to the first disk (default) or automatic will automatically start in recovery mode.</p> <h2>RESCUE IMAGE KERNEL COMMAND LINE OPTIONS</h2>
<p>When booting the rescue image you can edit the kernel command line. There are some Relax-and-Recover specific kernel command line options:</p>
<p><b>debug</b></p>
<p>The rescue system start up scripts in /etc/scripts/system-setup.d/ are run one by one each one after pressing 'Enter' and the scripts are run with 'set -x' which prints commands and their arguments as they are executed.</p>
<p><b>auto_recover</b> or <b>automatic</b></p>
<p>Launch 'rear recover' automatically (without automated reboot). Together with 'debug' it runs 'rear recover' in debugscript mode.</p>
<p><b>unattended</b></p>
<p>Launch 'rear recover' automatically as with 'auto_recover' plus automated reboot after successful 'rear recover'.</p>
<p><b>ip= nm= netdev= gw=</b></p>
<p>When IP address plus optionally netmask (default 255.255.255.0), network device (default eth0), and default gateway are specified, then only that single network device is set up. Example:</p>
 <pre>ip=192.168.100.2 nm=255.255.255.0 netdev=eth0 gw=192.168.100.1</pre> <p><b>noip</b></p>
<p>Skip network devices setup by the rescue system start up scripts (overrides ip= nm= netdev= gw=).</p> <h2>BACKUP SOFTWARE INTEGRATION</h2>
<p>Currently Relax-and-Recover supports the below listed backup methods.</p>
<p>There is a distinction between Relax-and-Recover support for 3rd party backup software and Relax-and-Recover built-in backup methods. The latter also creates a backup of your data while the former will only integrate Relax-and-Recover with the backup software to restore the data with the help of the backup software without actually creating backups. This means that for all non-built-in backup software you <b>must</b> take care of creating backups yourself (unless otherwise noted).</p>
<p>Especially the rear mkbackup command can be confusing as it is only useful for the built-in backup methods and has usually no function at all with the other (3rd party / external) backup methods where the rear mkrescue command applies.</p>
<p>See the full list of supported backup methods above for reference and consult '/usr/share/rear/conf/default.conf' for the full list of supported options for each backup method. Also, 'rear dump' will show you the current settings for BACKUP and OUTPUT methods including all available options.</p>
<p>The default <b>BACKUP</b> method is <b>REQUESTRESTORE</b> which is not a backup method at all but simply halts the recovery and requests that somebody will restore the data to the appropriate location (e.g. via SSH). This method works especially well with an rsync based backup that is pushed back to the backup client.</p>
<p>If your favourite backup software is missing from this list, please submit a patch or ask us to implement it for you.</p>
<p>When using BACKUP=NETFS you must provide the backup target location through the BACKUP_URL variable. Possible BACKUP_URL settings are:</p>
<p>BACKUP_URL=<b>file://</b></p>
<p>To backup to local disk, use BACKUP_URL=file:///directory/path/</p>
<p>BACKUP_URL=<b>nfs://</b></p>
<p>To backup to NFS disk, use BACKUP_URL=nfs://nfs-server-name/share/path</p>
<p>BACKUP_URL=<b>tape://</b></p>
<p>To backup to tape device, use BACKUP_URL=tape:///dev/nst0 or alternatively, simply define TAPE_DEVICE=/dev/nst0</p>
<p>BACKUP_URL=<b>rsync://</b></p>
<p>When backup method BACKUP=RSYNC is chosen then we need to define a corresponding BACKUP_URL rule:</p> <pre>BACKUP_URL=rsync://[user@]host[:port]/path
BACKUP_URL=rsync://[user@]host[:port]::/path</pre> <p>BACKUP_URL=<b>cifs://</b></p>
<p>To backup to a Samba share (CIFS), use BACKUP_URL=cifs://cifs-server-name/share/path. To provide credentials for CIFS mounting use a <i>/etc/rear/cifs</i> credentials file and define BACKUP_OPTIONS=&quot;cred=/etc/rear/cifs&quot; and pass along:</p> <pre>username=_username_
password=_secret password_
domain=_domain_</pre> <p>BACKUP_URL=<b>usb://</b></p>
<p>To backup to USB storage device, use BACKUP_URL=usb:///dev/disk/by-label/REAR-000 or use a partition device node or a specific filesystem label. Alternatively, you may specify the partition device using USB_DEVICE=/dev/disk/by-label/REAR-000 if needed.</p><p>If you combine this with OUTPUT=USB you will end up with a bootable USB device.</p> <p>BACKUP_URL=<b>sshfs://</b></p>
<p>To backup to a remote server via sshfs (SSH protocol), use BACKUP_URL=sshfs://user@remote-system.name.org/home/user/backup-dir/</p><p>It is advisable to add <b>ServerAliveInterval 15</b> in the /root/.ssh/config file for the remote system (remote-system.name.org).</p> <p>BACKUP_URL=<b>iso://</b></p>
<p>To include the backup within the ISO image. It is important that the BACKUP_URL and OUTPUT_URL variables are different. E.g.</p> <pre>BACKUP_URL=iso:///backup/
OUTPUT_URL=nfs://server/path/</pre> <p>When using BACKUP=NETFS and BACKUP_PROG=tar there is an option to select BACKUP_TYPE=incremental or BACKUP_TYPE=differential to let rear make incremental or differential backups until the next full backup day e.g. via FULLBACKUPDAY=&quot;Mon&quot; is reached or when the last full backup is too old after FULLBACKUP_OUTDATED_DAYS has passed. Incremental or differential backup is currently only known to work with BACKUP_URL=nfs. Other BACKUP_URL schemes may work but at least BACKUP_URL=usb requires USB_SUFFIX to be set to work with incremental or differential backup.</p> <h2>SUPPORT FOR SELF-ENCRYPTING DISKS</h2>
<p>Relax-and-Recover supports self-encrypting disks (SEDs) compliant with the TCG Opal 2 specification if the sedutil-cli executable is installed.</p>
<p>Self-encrypting disk support includes</p>

<p>•recovery (saving and restoring the system’s SED configuration),</p>

<p>•setting up SEDs, including assigning a disk password,</p>

<p>•providing a pre-boot authentication (PBA) system to unlock SEDs at boot time.</p>
<p>To prepare booting from an SED, run rear mkopalpba, then create the rescue system.</p>
<p>To set up an SED, boot the Relax-and-Recover rescue system and run rear opaladmin setupERASE DEVICE (<i>DEVICE</i> being the disk device path like /dev/sda).</p>
<p>For complete information, consult the section &quot;Support for TCG Opal 2-compliant Self-Encrypting Disks&quot; in the Relax-and-Recover user guide.</p> <h2>CONFIGURATION</h2>
<p>To configure Relax-and-Recover you have to edit the configuration files in <i>/etc/rear/</i>. All <i>*.conf</i> files there are part of the configuration, but only <i>site.conf</i> and <i>local.conf</i> are intended for the user configuration. All other configuration files hold defaults for various distributions and should not be changed.</p>
<p>In <i>/etc/rear/templates/</i> there are also some template files which are used by Relax-and-Recover to create configuration files (mostly for the boot environment). Modify the templates to adjust the information contained in the emails produced by Relax-and-Recover. You can use these templates to prepend your own configurations to the configuration files created by Relax-and-Recover, for example you can edit <i>PXE_pxelinux.cfg</i> to add some general pxelinux configuration you use.</p>
<p>In almost all circumstances you have to configure two main settings and their parameters: The backup method and the output method.</p>
<p>The backup method defines, how your data is to be saved and whether Relax-and-Recover should backup your data as part of the mkbackup workflow for internal backup methods or whether you use 3rd party backup software to archive your data.</p>
<p>The output method defines how the rescue system is written to disk and how you plan to boot the failed computer from the rescue system.</p>
<p>See the default configuration file <i>/usr/share/rear/conf/default.conf</i> for an overview of the possible methods and their options.</p>
<p>An example to use TSM for backup and ISO for output would be to add these lines to <i>/etc/rear/local.conf</i> (no need to define a BACKUP_URL when using an external backup solution):</p>
 <pre>BACKUP=TSM
OUTPUT=ISO</pre> <p>And if all your systems use NTP for time synchronisation, you can also add these lines to <i>/etc/rear/site.conf</i></p>
 <pre>TIMESYNC=NTP</pre> <p>Do not forget to distribute the <i>site.conf</i> to all your systems.</p>
<p>The resulting ISO image will be created in <i>/var/lib/rear/output/</i>. You can now modify the behaviour by copying the appropriate configuration variables from <i>default.conf</i> to <i>local.conf</i> and changing them to suit your environment.</p> <h2>EXIT STATUS</h2>
<p>0</p>
<p>Successful program execution.</p>
<p>&gt;0</p>
<p>Usage, syntax or execution errors. Check the log file in <i>/var/log/rear/</i> for more information.</p> <h2>EXAMPLES</h2>
<p>To print out the current settings for BACKUP and OUTPUT methods and some system information. This command can be used to see the supported features for the given release and platform.</p>
 <pre># rear dump</pre> <p>To create a new rescue environment. Do not forget to copy the resulting rescue system away so that you can use it in the case of a system failure.</p>
 <pre># rear -v mkrescue</pre> <p>To create a new rescue image together with a complete archive of your local system run the command:</p>
 <pre># rear -v mkbackup</pre> <h2>FILES</h2>
<p>/usr/sbin/rear</p>
<p>The program itself.</p>
<p>/etc/rear/local.conf</p>
<p>System specific configuration can be set here.</p>
<p>/etc/rear/site.conf</p>
<p>Site specific configuration can be set here (not created by default).</p>
<p>/var/log/rear/</p>
<p>Directory holding the log files.</p>
<p>/tmp/rear.####</p>
<p>Relax-and-Recover working directory. If Relax-and-Recover exits with an error, you must remove this directory manually.</p>
<p>/usr/share/rear</p>
<p>Relax-and-Recover script components.</p>
<p>/usr/share/rear/conf/default.conf</p>
<p>Relax-and-Recover default values. Contains a complete set of parameters and its explanation. Do not edit or modify things therein but use <i>local.conf</i> or <i>site.conf</i> for specific settings.</p> <h2>BUGS</h2>
<p>Feedback is welcome, please report issues or improvements to our issue-tracker at: <i></i> &lt;http://github.com/rear/issues/&gt;</p>
<p>Furthermore, we welcome pull requests via GitHub.</p> <h2>SEE ALSO</h2>
<p>Relax-and-Recover comes with extensive documentation located in <i>/usr/share/doc</i>.</p> <h2>AUTHORS</h2>
<p>The ReaR project was initiated in 2006 by Schlomo Schapiro (<i></i> &lt;https://github.com/schlomo&gt;) and Gratien D’haese (<i></i> &lt;https://github.com/gdha&gt;) and has since then seen a lot of contributions by many authors. As ReaR deals with bare metal disaster recovery, there is a large amount of code that was contributed by owners and users of specialized hardware and software. Without their combined efforts and contributions ReaR would not be the universal Linux bare metal disaster recovery solution that it is today.</p>
<p>As time passed the project was lucky to get the support of additional developers to also help as maintainers: Dag Wieers (<i></i> &lt;https://github.com/dagwieers&gt;), Jeroen Hoekx (<i></i> &lt;https://github.com/jhoekx&gt;), Johannes Meixner (<i></i> &lt;https://github.com/jsmeix&gt;), Vladimir Gozora (<i></i> &lt;https://github.com/gozora&gt;), Sebastien Chabrolles (<i></i> &lt;https://github.com/schabrolles&gt;), Renaud Metrich (<i></i> &lt;https://github.com/rmetrich&gt;) and Pavel Cahyna (<i></i> &lt;https://github.com/pcahyna&gt;). We hope that ReaR continues to prove useful and to attract more developers who agree to be maintainers. Refer to the MAINTAINERS (<i></i> &lt;https://github.com/rear/rear/blob/master/MAINTAINERS&gt;) file for the list of active and past maintainers.</p>
<p>To see the full list of authors and their contributions look at the git history (<i></i> &lt;https://github.com/rear/rear/graphs/contributors&gt;). We are very thankful to all authors and encourage anybody interested to take a look at our source code and to contribute what you find important.</p>
<p>Relax-and-Recover is a developed with a collaborative process using Github at <i></i> &lt;http://github.com/rear/&gt;</p>
<p>The Relax-and-Recover website is located at: <i></i> &lt;http://relax-and-recover.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) 2006-2022</p>
<p>The copyright is held by the original authors of the respective code pieces as can be seen in the git history at <i></i> &lt;https://github.com/rear/rear/graphs/contributors&gt;</p>
<p>Relax-and-Recover comes with ABSOLUTELY NO WARRANTY; for details see the GNU General Public License at <i></i> &lt;http://www.gnu.org/licenses/gpl.html&gt;</p>
