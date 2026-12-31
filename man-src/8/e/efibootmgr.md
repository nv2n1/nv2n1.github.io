---
title: "efibootmgr(8)"
name: "efibootmgr"
section: "8"
letter: "e"
url: "/docs/linux/man/8-efibootmgr/"
description: "efibootmgr – change the UEFI Boot Manager configuration"
---

<p>efibootmgr – change the UEFI Boot Manager configuration</p> <h2>SYNOPSIS</h2>
<pre><code>efibootmgr [ -a ] [ -A ] [ -b XXXX ] [ -B ] [ -c ] [ -d DISK ] [ -D ] [ -e 1|3|-1 ] [ -E NUM ] [ --full-dev-path | --file-dev-path ] [ -f ] [ -F ] [ -g ] [ -i NAME ] [ -l NAME ] [ -L LABEL ] [ -m t|f ] [ -M X ] [ -n XXXX ] [ -N ] [ -o XXXX,YYYY,ZZZZ ... ] [ -O ] [ -p PART ] [ -q ] [ -r | -y ] [ -t seconds ] [ -T ] [ -u ] [ -v ] [ -V ] [ -w ] [ -@ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>efibootmgr</b> is a userspace application used to modify the UEFI Boot Manager. This application can create and destroy boot entries, change the boot order, change the next running boot option, and more.</p>
<p>Details on the UEFI Boot Manager are available from the UEFI Specification, v1.02 or later, available from: http://www.uefi.org</p>

<p><b>Note:</b> efibootmgr requires that the kernel support access to EFI non-volatile variables through <i>/sys/firmware/efi/vars</i> or <i>/sys/firmware/efi/efivars/</i>.</p> <h2>OPTIONS</h2>
<p>The following is a list of options accepted by efibootmgr:</p>
<dl> 
<dt><b>-a | --active</b></dt> 
<dd>Set bootnum active.</dd> 
<dt><b>-A | --inactive</b></dt> 
<dd>Set bootnum inactive.</dd> 
<dt><b>-b | --bootnum </b><i>XXXX</i><b></b></dt> 
<dd>Modify Boot<i>XXXX</i> (hex).</dd> 
<dt><b>-B | --delete-bootnum</b></dt> 
<dd>Delete bootnum.</dd> 
<dt><b>-c | --create</b></dt> 
<dd>Create new variable bootnum and add to bootorder.</dd> 
<dt><b>-C | --create-only</b></dt> 
<dd>Create new variable bootnum and and do not add to bootorder.</dd> 
<dt><b>-d | --disk </b><i>DISK</i><b></b></dt> 
<dd>The disk containing the loader (defaults to <i>/dev/sda</i>).</dd> 
<dt><b>-D | --remove-dups</b></dt> 
<dd>Remove duplicated entries from BootOrder.</dd> 
<dt><b>-e | --edd </b><i>1|3</i><b></b></dt> 
<dd>Force EDD 1.0 or 3.0 creation variables. <p>Use <b>-e 1</b> together with <b>-E</b> if you are using a very old system which uses UEFI to boot, but requires legacy CSM (BIOS) device drivers for storage devices.</p> <p><b>-e 3</b> is now deprecated, and is an alias for <b>--full-dev-path</b>.</p> </dd> 
<dt><b>-E | --edd-device </b><i>NUM</i><b></b></dt> 
<dd>EDD 1.0 device number (defaults to 0x80). See <b>--edd</b>.</dd> 
<dt><b>--full-dev-path</b></dt> 
<dd>Force creation of boot entries use a full UEFI device path, starting at the PCIe root or equivalent on the current platform. The default is to use a hard disk based HD() abbreviated path. <p>You shouldn't need to use this option unless the system firmware won't boot off of your device using an abbreviated HD() device path.</p> <p>Note that forcing a full path will fail if we don't know what the system device root is, how the specified device is connected to it, or how to encode any one of those.</p> </dd> 
<dt><b>--file-dev-path</b></dt> 
<dd>Force creation of boot entries use an abbreviated UEFI device path which starts with the File() portion of the path. The default is to use a hard disk based HD() abbreviated path.</dd> 
<dt><b>-f | --reconnect </b></dt> 
<dd>Re-connect devices after driver is loaded. Only applicable for driver entries.</dd> 
<dt><b>-F | --do-not-reconnect </b></dt> 
<dd>Do not reconnect devices after driver is loaded. Only applicable for driver entries.</dd> 
<dt><b>-g | --gpt</b></dt> 
<dd>Force disk with invalid PMBR to be treated as GPT.</dd> 
<dt><b>-i | --iface </b><i>NAME</i><b></b></dt> 
<dd>Create a netboot entry for the named interface.</dd> 
<dt><b>-k | --keep </b><i>NAME</i><b></b></dt> 
<dd>Keep old entries when adjusting order.</dd> 
<dt><b>-l | --loader </b><i>NAME</i><b></b></dt> 
<dd>Specify a loader (defaults to <i>\EFI\ubuntu\grub.efi</i>).</dd> 
<dt><b>-L | --label </b><i>LABEL</i><b></b></dt> 
<dd>Boot manager display label (defaults to &quot;Linux&quot;).</dd> 
<dt><b>-m | --mirror-below-4G </b><i>t|f</i><b></b></dt> 
<dd>Set t if you want to mirror memory below 4GB.</dd> 
<dt><b>-M | --mirror-above-4G </b><i>X</i><b></b></dt> 
<dd>X percentage memory to mirror above 4GB. Floating-point value with up to 2 decimal places is accepted.</dd> 
<dt><b>-n | --bootnext </b><i>XXXX</i><b></b></dt> 
<dd>Set BootNext to XXXX (hex).</dd> 
<dt><b>-N | --delete-bootnext</b></dt> 
<dd>Delete BootNext.</dd> 
<dt><b>-o | --bootorder </b><i>XXXX</i><b>,</b><i>YYYY</i><b>,</b><i>ZZZZ</i><b></b></dt> 
<dd>Explicitly set BootOrder (hex). Any value from 0 to FFFF is accepted so long as it corresponds to an existing Boot#### variable, and zero padding is not required.</dd> 
<dt><b>-O | --delete-bootorder</b></dt> 
<dd>Delete BootOrder.</dd> 
<dt><b>-p | --part </b><i>PART</i><b></b></dt> 
<dd>Partition number containing the bootloader (defaults to 1).</dd> 
<dt><b>-q | --quiet</b></dt> 
<dd>Quiet mode - suppresses output.</dd> 
<dt><b>-r | --driver</b></dt> 
<dd>Operate on Driver#### variables instead of Boot#### variables.</dd> 
<dt><b>-t | --timeout </b><i>seconds</i><b></b></dt> 
<dd>Boot Manager timeout, in <i>seconds</i>.</dd> 
<dt><b>-T | --delete-timeout</b></dt> 
<dd>Delete Timeout variable.</dd> 
<dt><b>-u | --unicode | --UCS-2 </b></dt> 
<dd>Handle extra command line arguments as UCS-2 (default is ASCII).</dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Verbose mode - prints additional information.</dd> 
<dt><b>-V | --version</b></dt> 
<dd>Just print version string and exit.</dd> 
<dt><b>-w | --write-signature</b></dt> 
<dd>Write unique signature to the MBR if needed.</dd> 
<dt><b>-y | --sysprep</b></dt> 
<dd>Operate on SysPrep#### variables instead of Boot#### variables.</dd> 
<dt><b>-@ | --append-binary-args </b></dt> 
<dd>Append extra variable args from file (use - to read from stdin). Data in file is appended as command line arguments to the boot loader command, with no modification to the data, so you can pass any binary or text data necessary.</dd>
</dl> <h2>EXAMPLES</h2>
 <h3>Displaying the current settings (must be root):</h3>

<pre><b>
[root@localhost ~]# efibootmgr</b>
BootCurrent: 0004
BootNext: 0003
BootOrder: 0004,0000,0001,0002,0003
Timeout: 30 seconds
Boot0000* Diskette Drive(device:0)
Boot0001* CD-ROM Drive(device:FF)
Boot0002* Hard Drive(Device:80)/HD(Part1,Sig00112233)
Boot0003* PXE Boot: MAC(00D0B7C15D91)
Boot0004* Linux</pre>
<p>Each of the above are boot variables, which are defined as follows:</p> <dl> 
<dt>•</dt> 
<dd>BootCurrent - the boot entry used to start the currently running system</dd> 
<dt>•</dt> 
<dd>BootOrder - the boot order as would appear in the boot manager. The boot manager tries to boot the first active entry in this list. If unsuccessful, it tries the next entry, and so on.</dd> 
<dt>•</dt> 
<dd>BootNext - the boot entry which is scheduled to be run on next boot. This supersedes BootOrder for one boot only, and is deleted by the boot manager after first use. This allows you to change the next boot behavior without changing BootOrder.</dd> 
<dt>•</dt> 
<dd>Timeout - the time in seconds between when the boot manager appears on the screen until when it automatically chooses the startup value from BootNext or BootOrder.</dd> 
<dt>•</dt> 
<dd>Five boot entries (0000 - 0004), along with the active/inactive flag (* means active) and the name displayed on the screen.</dd>
</dl> <h3>Creating a new boot option</h3>
<p>An OS installer would call <b>efibootmgr -c</b>. This assumes that <i>/dev/sda1</i> is your EFI System Partition, and is mounted at <i>/boot/efi</i>. This creates a new boot option, called &quot;Linux&quot;, and puts it at the top of the boot order list. Options may be passed to modify the default behavior. The default OS Loader is <i>\EFI\ubuntu\grub.efi</i>.</p> <h3>Changing the boot order</h3>
<p>Assuming the configuration in the first example, <b>efibootmgr -o 3,4</b> could be called to specify PXE boot first, then Linux boot.</p> <h3>Changing the boot order for the next boot only</h3>
<p>Assuming the configuration in the first example, <b>efibootmgr -n 4</b> could be called to specify that the Linux entry be taken on next boot.</p> <h3>Deleting a boot option</h3>
<p>Assuming the configuration in the first example, <b>efibootmgr -b 4 -B</b> could be called to delete entry 4 and remove it from the BootOrder.</p> <h3>Creating network boot entries</h3>
<p>A system administrator wants to create a boot option to network boot. You create the boot entry with: <b>efibootmgr -c -i eth0 -L netboot [ -l '\filename.efi' ]</b></p> <h2>BUGS</h2>
<p>Please direct any bugs, features, patches, etc. to the Red Hat bootloader team at https://github.com/rhboot/efibootmgr .</p> <h2>AUTHOR</h2>
<p>This man page was generated by dann frazier &lt;dannf@debian.org&gt; for the Debian GNU/Linux operating system and updated by Robert Bisewski &lt;contact@ibiscybernetics.com&gt;, but may be used by others.</p>
<p>It has subsequently been modified by Robbie Harwood &lt;rharwood@redhat.com&gt; for the efibootmgr project.</p>
