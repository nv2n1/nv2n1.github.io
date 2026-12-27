---
title: "dracut.kernel(7)"
name: "dracut-kernel"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dracut-kernel/"
description: "dracut.cmdline – dracut kernel command line options"
---

<p>dracut.cmdline – dracut kernel command line options</p> <h2>DESCRIPTION</h2>
<p>The root device used by the kernel is specified in the boot configuration file on the kernel command line, as always.</p>
<p>The traditional <i>root=/dev/sda1</i> style device specification is allowed, but not encouraged. The root device should better be identified by LABEL or UUID. If a label is used, as in <i>root=LABEL=&lt;label_of_root&gt;</i> the initramfs will search all available devices for a filesystem with the appropriate label, and mount that device as the root filesystem. <i>root=UUID=&lt;uuidnumber&gt;</i> will mount the partition with that UUID as the root filesystem.</p>
<p>In the following all kernel command line parameters, which are processed by dracut, are described.</p>
<p>&quot;rd.*&quot; parameters mentioned without &quot;=&quot; are boolean parameters. They can be turned on/off by setting them to {0|1}. If the assignment with &quot;=&quot; is missing &quot;=1&quot; is implied. For example <i>rd.info</i> can be turned off with <i>rd.info=0</i> or turned on with <i>rd.info=1</i> or <i>rd.info</i>. The last value in the kernel command line is the value, which is honored.</p> <h3>Standard</h3>
<p><b>init=</b><i>&lt;path to real init&gt;</i></p>
<p>specify the path to the init program to be started after the initramfs has finished</p>
<p><b>root=</b><i>&lt;path to blockdevice&gt;</i></p>
<p>specify the block device to use as the root filesystem.</p><p><b>Example</b></p>
 <pre>root=/dev/sda1
root=/dev/disk/by-path/pci-0000:00:1f.1-scsi-0:0:1:0-part1
root=/dev/disk/by-label/Root
root=LABEL=Root
root=/dev/disk/by-uuid/3f5ad593-4546-4a94-a374-bcfb68aa11f7
root=UUID=3f5ad593-4546-4a94-a374-bcfb68aa11f7
root=PARTUUID=3f5ad593-4546-4a94-a374-bcfb68aa11f7</pre> <p><b>rootfstype=</b><i>&lt;filesystem type&gt;</i></p>
<p>&quot;auto&quot; if not specified.</p><p><b>Example</b></p>
 <pre>rootfstype=ext4</pre> <p><b>rootflags=</b><i>&lt;mount options&gt;</i></p>
<p>specify additional mount options for the root filesystem. If not set, <i>/etc/fstab</i> of the real root will be parsed for special mount options and mounted accordingly.</p>
<p><b>ro</b></p>
<p>force mounting <i>/</i> and <i>/usr</i> (if it is a separate device) read-only. If none of ro and rw is present, both are mounted according to <i>/etc/fstab</i>.</p>
<p><b>rw</b></p>
<p>force mounting <i>/</i> and <i>/usr</i> (if it is a separate device) read-write. See also ro option.</p>
<p><b>rootfallback=</b><i>&lt;path to blockdevice&gt;</i></p>
<p>specify the block device to use as the root filesystem, if the normal root cannot be found. This can only be a simple block device with a simple file system, for which the filesystem driver is either compiled in, or added manually to the initramfs. This parameter can be specified multiple times.</p>
<p><b>rd.auto</b> <b>rd.auto=1</b></p>
<p>enable autoassembly of special devices like cryptoLUKS, dmraid, mdraid or lvm. Default is off as of dracut version &gt;= 024.</p>
<p><b>rd.hostonly=0</b></p>
<p>removes all compiled in configuration of the host system the initramfs image was built on. This helps booting, if any disk layout changed, especially in combination with rd.auto or other parameters specifying the layout.</p>
<p><b>rd.cmdline=ask</b></p>
<p>prompts the user for additional kernel command line parameters</p>
<p><b>rd.fstab=0</b></p>
<p>do not honor special mount options for the root filesystem found in <i>/etc/fstab</i> of the real root.</p>
<p><b>resume=</b><i>&lt;path to resume partition&gt;</i></p>
<p>resume from a swap partition</p><p><b>Example</b></p>
 <pre>resume=/dev/disk/by-path/pci-0000:00:1f.1-scsi-0:0:1:0-part1
resume=/dev/disk/by-uuid/3f5ad593-4546-4a94-a374-bcfb68aa11f7
resume=UUID=3f5ad593-4546-4a94-a374-bcfb68aa11f7</pre> <p><b>rd.skipfsck</b></p>
<p>skip fsck for rootfs and <i>/usr</i>. If you’re mounting <i>/usr</i> read-only and the init system performs fsck before remount, you might want to use this option to avoid duplication.</p> <h3>iso-scan/filename</h3>
<p>Mount all mountable devices and search for ISO pointed by the argument. When the ISO is found set it up as a loop device. Device containing this ISO image will stay mounted at /run/initramfs/isoscandev. Using iso-scan/filename with a Fedora/Red Hat/CentOS Live iso should just work by copying the original kernel cmdline parameters. Requires the dracut <i>dmsquash-live</i> module.</p>
<p><b>Example</b></p>
 <pre>menuentry 'Live' --class gnu-linux --class gnu --class os {
    set isolabel=Live-x86_64
    set isofile=&quot;/boot/iso/Live-x86_64.iso&quot;
    loopback loop $isofile
    linux (loop)/isolinux/vmlinuz0 boot=isolinux iso-scan/filename=$isofile root=live:LABEL=$isolabel ro rd.live.image quiet
    initrd (loop)/isolinux/initrd0.img
}</pre> <h3>Misc</h3>
<p><b>rd.emergency=</b><i>[reboot|poweroff|halt]</i></p>
<p>specify, what action to execute in case of a critical failure. rd.shell=0 must also be specified.</p>
<p><b>rd.driver.blacklist=</b><i>&lt;drivername&gt;</i>[,<i>&lt;drivername&gt;</i>,...]</p>
<p>do not load kernel module &lt;drivername&gt;. This parameter can be specified multiple times.</p>
<p><b>rd.driver.pre=</b><i>&lt;drivername&gt;</i>[,<i>&lt;drivername&gt;</i>,...]</p>
<p>force loading kernel module &lt;drivername&gt;. This parameter can be specified multiple times.</p>
<p><b>rd.driver.post=</b><i>&lt;drivername&gt;</i>[,<i>&lt;drivername&gt;</i>,...]</p>
<p>force loading kernel module &lt;drivername&gt; after all automatic loading modules have been loaded. This parameter can be specified multiple times.</p>
<p><b>rd.driver.export</b></p>
<p>making all drivers from initramfs available to rootfs after switch_root. This parameter can be set to <i>force</i> for exporting over existing modules. Requires the dracut <i>kernel-modules-export</i> module.</p>
<p><b>rd.retry=</b><i>&lt;seconds&gt;</i></p>
<p>specify how long dracut should retry the initqueue to configure devices. The default is 180 seconds. After 2/3 of the time, degraded raids are force started. If you have hardware, which takes a very long time to announce its drives, you might want to extend this value. Requires the dracut <i>initqueue</i> module.</p>
<p><b>rd.timeout=</b><i>&lt;seconds&gt;</i></p>
<p>specify how long dracut should wait for devices to appear. The default is <i>0</i>, which means <i>forever</i>. Note that this timeout should be longer than rd.retry to allow for proper configuration.</p>
<p><b>rd.noverifyssl</b></p>
<p>accept self-signed certificates for ssl downloads. Requires the dracut <i>url-lib</i> module.</p>
<p><b>rd.ctty=</b><i>&lt;terminal device&gt;</i></p>
<p>specify the controlling terminal for the console. This is useful, if you have multiple &quot;console=&quot; arguments.</p>
<p><b>rd.shutdown.timeout.umount=</b><i>&lt;seconds&gt;</i></p>
<p>specify how long dracut should wait for an individual umount to finish during shutdown. This avoids the system from blocking when unmounting a file system cannot complete and waits indefinitely. Value <i>0</i> means to wait <i>forever</i>. The default is 90 seconds. Requires the dracut <i>shutdown</i> module.</p> <h3>Debug</h3>
<p>If you are dropped to an emergency shell, the file <i>/run/initramfs/rdsosreport.txt</i> is created, which can be saved to a (to be mounted by hand) partition (usually /boot) or a USB stick. Additional debugging info can be produced by adding <b>rd.debug</b> to the kernel command line. <i>/run/initramfs/rdsosreport.txt</i> contains all logs and the output of some tools. It should be attached to any report about dracut problems.</p>
<p><b>rd.info</b></p>
<p>print informational output though &quot;quiet&quot; is set</p>
<p><b>rd.shell</b></p>
<p>allow dropping to a shell, if root mounting fails</p>
<p><b>rd.debug</b></p>
<p>set -x for the dracut shell. If systemd is active in the initramfs, all output is logged to the systemd journal, which you can inspect with &quot;journalctl -ab&quot;. If systemd is not active, the logs are written to dmesg and <i>/run/initramfs/init.log</i>. If &quot;quiet&quot; is set, it also logs to the console.</p>
<p><b>rd.memdebug=[0-5]</b></p>
<p>Print memory usage info at various points, set the verbose level from 0 to 5.</p> <pre>Higher level means more debugging output:</pre>  <pre>    0 - no output
    1 - partial /proc/meminfo
    2 - /proc/meminfo
    3 - /proc/meminfo + /proc/slabinfo
    4 - /proc/meminfo + /proc/slabinfo + memstrack summary
        NOTE: memstrack is a memory tracing tool that tracks the total memory
              consumption, and peak memory consumption of each kernel modules
              and userspace progress during the whole initramfs runtime, report
              is generated and the end of initramfs run.
    5 - /proc/meminfo + /proc/slabinfo + memstrack (with top memory stacktrace)
        NOTE: memstrack (with top memory stacktrace) will print top memory
              allocation stack traces during the whole initramfs runtime.</pre> <p><b>rd.break</b></p>
<p>drop to a shell at the end</p>
<p><b>rd.break=</b><i>{cmdline|pre-udev|pre-trigger|initqueue|pre-mount|mount|pre-pivot|cleanup}</i></p>
<p>drop to a shell before the defined breakpoint starts. This parameter can be specified multiple times.</p>
<p><b>rd.udev.log_level=</b><i>{err|info|debug}</i></p>
<p>set udev log level. The default is <i>err</i>.</p> <h3>I18N</h3>
<p>Requires the dracut <i>i18n</i> module.</p>
<p><b>rd.vconsole.keymap=</b><i>&lt;keymap base file name&gt;</i></p>
<p>keyboard translation table loaded by loadkeys; taken from keymaps directory; will be written as KEYMAP to <i>/etc/vconsole.conf</i> in the initramfs.</p><p><b>Example</b></p>
 <pre>rd.vconsole.keymap=de-latin1-nodeadkeys</pre> <p><b>rd.vconsole.keymap.ext=</b><i>&lt;list of keymap base file names&gt;</i></p>
<p>list of extra keymaps to bo loaded (sep. by space); will be written as EXT_KEYMAP to <i>/etc/vconsole.conf</i> in the initramfs</p>
<p><b>rd.vconsole.unicode</b></p>
<p>boolean, indicating UTF-8 mode; will be written as UNICODE to <i>/etc/vconsole.conf</i> in the initramfs</p>
<p><b>rd.vconsole.font=</b><i>&lt;font base file name&gt;</i></p>
<p>console font; taken from consolefonts directory; will be written as FONT to <i>/etc/vconsole.conf</i> in the initramfs.</p><p><b>Example</b></p>
 <pre>rd.vconsole.font=eurlatgr</pre> <p><b>rd.vconsole.font.map=</b><i>&lt;console map base file name&gt;</i></p>
<p>see description of <i>-m</i> parameter in setfont manual; taken from consoletrans directory; will be written as FONT_MAP to <i>/etc/vconsole.conf</i> in the initramfs</p>
<p><b>rd.vconsole.font.unimap=</b><i>&lt;unicode table base file name&gt;</i></p>
<p>see description of <i>-u</i> parameter in setfont manual; taken from unimaps directory; will be written as FONT_UNIMAP to <i>/etc/vconsole.conf</i> in the initramfs</p>
<p><b>rd.locale.LANG=</b><i>&lt;locale&gt;</i></p>
<p>taken from the environment; if no UNICODE is defined we set its value in basis of LANG value (whether it ends with &quot;.utf8&quot; (or similar) or not); will be written as LANG to <i>/etc/locale.conf</i> in the initramfs.</p><p><b>Example</b></p>
 <pre>rd.locale.LANG=pl_PL.utf8</pre> <p><b>rd.locale.LC_ALL=</b><i>&lt;locale&gt;</i></p>
<p>taken from the environment; will be written as LC_ALL to <i>/etc/locale.conf</i> in the initramfs</p> <h3>LVM</h3>
<p>Requires the dracut <i>lvm</i> module.</p>
<p><b>rd.lvm=0</b></p>
<p>disable LVM detection</p>
<p><b>rd.lvm.vg=</b><i>&lt;volume group name&gt;</i></p>
<p>only activate all logical volumes in the the volume groups with the given name. rd.lvm.vg can be specified multiple times on the kernel command line.</p>
<p><b>rd.lvm.lv=</b><i>&lt;volume group name&gt;/&lt;logical volume name&gt;</i></p>
<p>only activate the logical volumes with the given name. rd.lvm.lv can be specified multiple times on the kernel command line.</p>
<p><b>rd.lvm.conf=0</b></p>
<p>remove any <i>/etc/lvm/lvm.conf</i>, which may exist in the initramfs</p> <h3>crypto LUKS</h3>
<p>Requires the dracut <i>crypt</i> module.</p>
<p><b>rd.luks=0</b></p>
<p>disable crypto LUKS detection</p>
<p><b>rd.luks.uuid=</b><i>&lt;luks uuid&gt;</i></p>
<p>only activate the LUKS partitions with the given UUID. Any &quot;luks-&quot; of the LUKS UUID is removed before comparing to <i>&lt;luks uuid&gt;</i>. The comparisons also matches, if <i>&lt;luks uuid&gt;</i> is only the beginning of the LUKS UUID, so you don’t have to specify the full UUID. This parameter can be specified multiple times. <i>&lt;luks uuid&gt;</i> may be prefixed by the keyword keysource:, see <i>rd.luks.key</i> below.</p>
<p><b>rd.luks.allow-discards=</b><i>&lt;luks uuid&gt;</i></p>
<p>Allow using of discards (TRIM) requests for LUKS partitions with the given UUID. Any &quot;luks-&quot; of the LUKS UUID is removed before comparing to <i>&lt;luks uuid&gt;</i>. The comparisons also matches, if <i>&lt;luks uuid&gt;</i> is only the beginning of the LUKS UUID, so you don’t have to specify the full UUID. This parameter can be specified multiple times.</p>
<p><b>rd.luks.allow-discards</b></p>
<p>Allow using of discards (TRIM) requests on all LUKS partitions.</p>
<p><b>rd.luks.crypttab=0</b></p>
<p>do not check, if LUKS partition is in <i>/etc/crypttab</i></p>
<p><b>rd.luks.timeout=</b><i>&lt;seconds&gt;</i></p>
<p>specify how long dracut should wait when waiting for the user to enter the password. This avoid blocking the boot if no password is entered. It does not apply to luks key. The default is <i>0</i>, which means <i>forever</i>.</p> <h3>crypto LUKS - key on removable device support</h3>
<p>NB: If systemd is included in the dracut initrd, dracut’s built in removable device keying support won’t work. systemd will prompt for a password from the console even if you’ve supplied <b>rd.luks.key</b>. You may be able to use standard systemd man:fstab[5,external] syntax to get the same effect. If you do need <b>rd.luks.key</b> to work, you will have to exclude the &quot;systemd&quot; dracut module and any modules that depend on it. See man:dracut.conf[5] and <i></i> &lt;https://bugzilla.redhat.com/show_bug.cgi?id=905683&gt; for more information.</p>
<p><b>rd.luks.key=</b><i>&lt;keypath&gt;[:&lt;keydev&gt;[:&lt;luksdev&gt;]]</i></p>
<p><i>&lt;keypath&gt;</i> is the pathname of a key file, relative to the root of the filesystem on some device. It’s REQUIRED. When <i>&lt;keypath&gt;</i> ends with <i>.gpg</i> it’s considered to be key encrypted symmetrically with GPG. You will be prompted for the GPG password on boot. GPG support requires the <i>crypt-gpg</i> dracut module, which needs to be added explicitly.</p><p><i>&lt;keydev&gt;</i> identifies the device on which the key file resides. It may be the kernel name of the device (should start with &quot;/dev/&quot;), a UUID (prefixed with &quot;UUID=&quot;) or a label (prefix with &quot;LABEL=&quot;). You don’t have to specify a full UUID. Just its beginning will suffice, even if its ambiguous. All matching devices will be probed. This parameter is recommended, but not required. If it’s not present, all block devices will be probed, which may significantly increase boot time.</p>
<p>If <i>&lt;luksdev&gt;</i> is given, the specified key will only be used for the specified LUKS device. Possible values are the same as for <i>&lt;keydev&gt;</i>. Unless you have several LUKS devices, you don’t have to specify this parameter. The simplest usage is:</p>
<p><b>Example</b></p>
 <pre>rd.luks.key=/foo/bar.key</pre> <p>As you see, you can skip colons in such a case.</p> 
<p><br/>
<b>Note</b></p><p>Your LUKS partition must match your key file.</p>
<p>dracut provides keys to cryptsetup with <i>-d</i> (an older alias for <i>--key-file</i>). This uses the entire binary content of the key file as part of the secret. If you pipe a password into cryptsetup <b>without</b> <i>-d</i> or <i>--key-file</i>, it will be treated as text user input, and only characters before the first newline will be used. Therefore, when you’re creating an encrypted partition for dracut to mount, and you pipe a key into <i>cryptsetup luksFormat</i>,you must use <i>-d -</i>.</p>
<p>Here is an example for a key encrypted with GPG (warning: <i>--batch-mode</i> will overwrite the device without asking for confirmation):</p>
 <pre>gpg --quiet --decrypt rootkey.gpg | \
cryptsetup --batch-mode --key-file - \
           luksFormat /dev/sda47</pre> <p>If you use unencrypted key files, just use the key file pathname instead of the standard input. For a random key with 256 bits of entropy, you might use:</p>
 <pre>head -32c /dev/urandom &gt; rootkey.key
cryptsetup --batch-mode --key-file rootkey.key \
           luksFormat /dev/sda47</pre> <p>You can also use regular key files on an encrypted <i>keydev</i>.</p>
<p>Compared to using GPG encrypted keyfiles on an unencrypted device this provides the following advantages:</p>

<p>•you can unlock your disk(s) using multiple passphrases</p>

<p>•better security by not losing the key stretching mechanism</p>
<p>To use an encrypted <i>keydev</i> you <b>must</b> ensure that it becomes available by using the keyword keysource, e.g. rd.luks.uuid=keysource:aaaa <i>aaaa</i> being the uuid of the encrypted <i>keydev</i>.</p>
<p>Example:</p>
<p>Lets assume you have three disks <i>A</i>, <i>B</i> and <i>C</i> with the uuids <i>aaaa</i>, <i>bbbb</i> and <i>cccc</i>. <br/> You want to unlock <i>A</i> and <i>B</i> using keyfile <i>keyfile</i>. <br/> The unlocked volumes be <i>A'</i>, <i>B'</i> and <i>C'</i> with the uuids <i>AAAA</i>, <i>BBBB</i> and <i>CCCC</i>. <br/> <i>keyfile</i> is saved on <i>C'</i> as <i>/keyfile</i>.</p>
<p>One luks keyslot of each <i>A</i>, <i>B</i> and <i>C</i> is setup with a passphrase. <br/> Another luks keyslot of each <i>A</i> and <i>B</i> is setup with <i>keyfile</i>.</p>
<p>To boot this configuration you could use:</p>
 <pre>rd.luks.uuid=aaaa
rd.luks.uuid=bbbb
rd.luks.uuid=keysource:cccc
rd.luks.key=/keyfile:UUID=CCCC</pre> <p>Dracut asks for the passphrase for <i>C</i> and uses the keyfile to unlock <i>A</i> and <i>B</i>. <br/> If getting the passphrase for <i>C</i> fails it falls back to asking for the passphrases for <i>A</i> and <i>B</i>.</p>
<p>If you want <i>C'</i> to stay unlocked, specify a luks name for it, e.g. rd.luks.name=cccc=mykeys, otherwise it gets closed when not needed anymore.</p>
 <p><b>rd.luks.key.tout=0</b></p>
<p>specify how many times dracut will try to read the keys specified in rd.luks.key. This gives a chance to the removable device containing the key to initialize.</p> <h3>MD RAID</h3>
<p>Requires the dracut <i>mdraid</i> module.</p>
<p><b>rd.md=0</b></p>
<p>disable MD RAID detection</p>
<p><b>rd.md.imsm=0</b></p>
<p>disable MD RAID for imsm/isw raids, use DM RAID instead</p>
<p><b>rd.md.ddf=0</b></p>
<p>disable MD RAID for SNIA ddf raids, use DM RAID instead</p>
<p><b>rd.md.conf=0</b></p>
<p>ignore mdadm.conf included in initramfs</p>
<p><b>rd.md.waitclean=1</b></p>
<p>wait for any resync, recovery, or reshape activity to finish before continuing</p>
<p><b>rd.md.uuid=</b><i>&lt;md raid uuid&gt;</i></p>
<p>only activate the raid sets with the given UUID. This parameter can be specified multiple times.</p> <h3>DM RAID</h3>
<p>Requires the dracut <i>dmraid</i> module.</p>
<p><b>rd.dm=0</b></p>
<p>disable DM RAID detection</p>
<p><b>rd.dm.uuid=</b><i>&lt;dm raid uuid&gt;</i></p>
<p>only activate the raid sets with the given UUID. This parameter can be specified multiple times.</p> <h3>MULTIPATH</h3>
<p>Requires the dracut <i>multipath</i> module.</p>
<p><b>rd.multipath=0</b></p>
<p>disable multipath detection</p>
<p><b>rd.multipath=default</b></p>
<p>use default multipath settings</p> <h3>FIPS</h3>
<p>Requires the dracut <i>fips</i> module.</p>
<p><b>rd.fips</b></p>
<p>enable FIPS</p>
<p><b>boot=</b><i>&lt;boot device&gt;</i></p>
<p>specify the device, where /boot is located.</p><p><b>Example</b></p>
 <pre>boot=/dev/sda1
boot=/dev/disk/by-path/pci-0000:00:1f.1-scsi-0:0:1:0-part1
boot=UUID=&lt;uuid&gt;
boot=LABEL=&lt;label&gt;</pre> <p><b>rd.fips.skipkernel</b></p>
<p>skip checksum check of the kernel image. Useful, if the kernel image is not in a separate boot partition.</p> <h3>Network</h3>
<p><br/>
<b>Important</b></p><p>It is recommended to either bind an interface to a MAC with the <b>ifname</b> <br/> argument, or to use the systemd-udevd predictable network interface names.</p>
<p>Predictable network interface device names based on:</p>

<p>•firmware/bios-provided index numbers for on-board devices</p>

<p>•firmware-provided pci-express hotplug slot index number</p>

<p>•physical/geographical location of the hardware</p>

<p>•the interface’s MAC address</p>
<p>See: <i></i> &lt;http://www.freedesktop.org/wiki/Software/systemd/PredictableNetworkInterfaceNames&gt;</p>
<p>Two character prefixes based on the type of interface:</p>
<p>en</p>
<p>ethernet</p>
<p>wl</p>
<p>wlan</p>
<p>ww</p>
<p>wwan</p>
<p>Type of names:</p>
<p>o&lt;index&gt;</p>
<p>on-board device index number</p>
<p>s&lt;slot&gt;[f&lt;function&gt;][d&lt;dev_id&gt;]</p>
<p>hotplug slot index number</p>
<p>x&lt;MAC&gt;</p>
<p>MAC address</p>
<p>[P&lt;domain&gt;]p&lt;bus&gt;s&lt;slot&gt;[f&lt;function&gt;][d&lt;dev_id&gt;]</p>
<p>PCI geographical location</p>
<p>[P&lt;domain&gt;]p&lt;bus&gt;s&lt;slot&gt;[f&lt;function&gt;][u&lt;port&gt;][..][c&lt;config&gt;][i&lt;interface&gt;]</p>
<p>USB port number chain</p>
<p>All multi-function PCI devices will carry the [f&lt;function&gt;] number in the device name, including the function 0 device.</p>
<p>When using PCI geography, The PCI domain is only prepended when it is not 0.</p>
<p>For USB devices the full chain of port numbers of hubs is composed. If the name gets longer than the maximum number of 15 characters, the name is not exported. The usual USB configuration == 1 and interface == 0 values are suppressed.</p>
<p>PCI ethernet card with firmware index &quot;1&quot;</p> 
<p>•eno1</p> <p>PCI ethernet card in hotplug slot with firmware index number</p> 
<p>•ens1</p> <p>PCI ethernet multi-function card with 2 ports</p> 
<p>•enp2s0f0</p>

<p>•enp2s0f1</p> <p>PCI wlan card</p> 
<p>•wlp3s0</p> <p>USB built-in 3G modem</p> 
<p>•wwp0s29u1u4i6</p> <p>USB Android phone</p> 
<p>•enp0s29u1u2</p>  <p>The following options are supported by the <i>network-legacy</i> dracut module. Other network modules might support a slightly different set of options; refer to the documentation of the specific network module in use. For NetworkManager, see man:nm-initrd-generator[8].</p>
<p><b>ip=</b><i>{dhcp|on|any|dhcp6|auto6|either6|link6|single-dhcp}</i></p> <p>dhcp|on|any</p>
<p>get ip from dhcp server from all interfaces. If netroot=dhcp, loop sequentially through all interfaces (eth0, eth1, ...) and use the first with a valid DHCP root-path.</p>
<p>single-dhcp</p>
<p>Send DHCP on all available interfaces in parallel, as opposed to one after another. After the first DHCP response is received, stop DHCP on all other interfaces. This gives the fastest boot time by using the IP on interface for which DHCP succeeded first during early boot. Caveat: Does not apply to Network Manager.</p>
<p>auto6</p>
<p>IPv6 autoconfiguration</p>
<p>dhcp6</p>
<p>IPv6 DHCP</p>
<p>either6</p>
<p>if auto6 fails, then dhcp6</p>
<p>link6</p>
<p>bring up interface for IPv6 link-local addressing</p> <p><b>ip=</b><i>&lt;interface&gt;</i>:<i>{dhcp|on|any|dhcp6|auto6|link6}</i>[:[<i>&lt;mtu&gt;</i>][:<i>&lt;macaddr&gt;</i>]]</p>
<p>This parameter can be specified multiple times.</p> <p>dhcp|on|any|dhcp6</p>
<p>get ip from dhcp server on a specific interface</p>
<p>auto6</p>
<p>do IPv6 autoconfiguration</p>
<p>link6</p>
<p>bring up interface for IPv6 link local address</p>
<p>&lt;macaddr&gt;</p>
<p>optionally <b>set</b> &lt;macaddr&gt; on the &lt;interface&gt;. This cannot be used in conjunction with the <b>ifname</b> argument for the same &lt;interface&gt;.</p> <p><b>ip=</b><i>&lt;client-IP&gt;</i>:[<i>&lt;peer&gt;</i>]:<i>&lt;gateway-IP&gt;</i>:<i>&lt;netmask&gt;</i>:<i>&lt;client_hostname&gt;</i>:<i>&lt;interface&gt;</i>:<i>{none|off|dhcp|on|any|dhcp6|auto6|ibft}</i>[:[<i>&lt;mtu&gt;</i>][:<i>&lt;macaddr&gt;</i>]]</p>
<p>explicit network configuration. If you want do define a IPv6 address, put it in brackets (e.g. [2001:DB8::1]). This parameter can be specified multiple times. <i>&lt;peer&gt;</i> is optional and is the address of the remote endpoint for pointopoint interfaces and it may be followed by a slash and a decimal number, encoding the network prefix length.</p> <p>&lt;macaddr&gt;</p>
<p>optionally <b>set</b> &lt;macaddr&gt; on the &lt;interface&gt;. This cannot be used in conjunction with the <b>ifname</b> argument for the same &lt;interface&gt;.</p> <p><b>ip=</b><i>&lt;client-IP&gt;</i>:[<i>&lt;peer&gt;</i>]:<i>&lt;gateway-IP&gt;</i>:<i>&lt;netmask&gt;</i>:<i>&lt;client_hostname&gt;</i>:<i>&lt;interface&gt;</i>:<i>{none|off|dhcp|on|any|dhcp6|auto6|ibft}</i>[:[<i>&lt;dns1&gt;</i>][:<i>&lt;dns2&gt;</i>]]</p>
<p>explicit network configuration. If you want do define a IPv6 address, put it in brackets (e.g. [2001:DB8::1]). This parameter can be specified multiple times. <i>&lt;peer&gt;</i> is optional and is the address of the remote endpoint for pointopoint interfaces and it may be followed by a slash and a decimal number, encoding the network prefix length.</p>
<p><b>ifname=</b><i>&lt;interface&gt;</i>:<i>&lt;MAC&gt;</i></p>
<p>Assign network device name &lt;interface&gt; (i.e. &quot;bootnet&quot;) to the NIC with MAC &lt;MAC&gt;.</p>
<p><br/>
<b>Warning</b></p><p>Do <b>not</b> use the default kernel naming scheme for the interface name, <br/> as it can conflict with the kernel names. So, don’t use &quot;eth[0-9]+&quot; for the interface name. Better name it &quot;bootnet&quot; or &quot;bluesocket&quot;.</p>
 <p><b>rd.route=</b><i>&lt;net&gt;</i>/<i>&lt;netmask&gt;</i>:<i>&lt;gateway&gt;</i>[:<i>&lt;interface&gt;</i>]</p>
<p>Add a static route with route options, which are separated by a colon. IPv6 addresses have to be put in brackets.</p><p><b>Example</b></p>
 <pre>    rd.route=192.168.200.0/24:192.168.100.222:ens10
    rd.route=192.168.200.0/24:192.168.100.222
    rd.route=192.168.200.0/24::ens10
    rd.route=[2001:DB8:3::/8]:[2001:DB8:2::1]:ens10</pre> <p><b>bootdev=</b><i>&lt;interface&gt;</i></p>
<p>specify network interface to use routing and netroot information from. Required if multiple ip= lines are used.</p>
<p><b>BOOTIF=</b><i>&lt;MAC&gt;</i></p>
<p>specify network interface to use routing and netroot information from.</p>
<p><b>rd.bootif=0</b></p>
<p>Disable BOOTIF parsing, which is provided by PXE</p>
<p><b>nameserver=</b><i>&lt;IP&gt;</i> [<b>nameserver=</b><i>&lt;IP&gt;</i> ...]</p>
<p>specify nameserver(s) to use</p>
<p><b>rd.peerdns=0</b></p>
<p>Disable DNS setting of DHCP parameters.</p>
<p><b>biosdevname=0</b></p>
<p>boolean, turn off biosdevname network interface renaming</p>
<p><b>rd.neednet=1</b></p>
<p>boolean, bring up network even without netroot set</p>
<p><b>vlan=</b><i>&lt;vlanname&gt;</i>:<i>&lt;phydevice&gt;</i></p>
<p>Setup vlan device named &lt;vlanname&gt; on &lt;phydevice&gt;. We support the four styles of vlan names: VLAN_PLUS_VID (vlan0005), VLAN_PLUS_VID_NO_PAD (vlan5), DEV_PLUS_VID (eth0.0005), DEV_PLUS_VID_NO_PAD (eth0.5)</p>
<p><b>bond=</b><i>&lt;bondname&gt;</i>[:<i>&lt;bondslaves&gt;</i>:[:<i>&lt;options&gt;</i>[:&lt;mtu&gt;]]]</p>
<p>Setup bonding device &lt;bondname&gt; on top of &lt;bondslaves&gt;. &lt;bondslaves&gt; is a comma-separated list of physical (ethernet) interfaces. &lt;options&gt; is a comma-separated list on bonding options (modinfo bonding for details) in format compatible with initscripts. If &lt;options&gt; includes multi-valued arp_ip_target option, then its values should be separated by semicolon. if the mtu is specified, it will be set on the bond master. Bond without parameters assumes bond=bond0:eth0,eth1:mode=balance-rr</p>
<p><b>team=</b><i>&lt;teammaster&gt;</i>:<i>&lt;teamslaves&gt;</i>[:<i>&lt;teamrunner&gt;</i>]</p>
<p>Setup team device &lt;teammaster&gt; on top of &lt;teamslaves&gt;. &lt;teamslaves&gt; is a comma-separated list of physical (ethernet) interfaces. &lt;teamrunner&gt; is the runner type to be used (see man:teamd.conf[5,external]); defaults to activebackup. Team without parameters assumes team=team0:eth0,eth1:activebackup</p>
<p><b>bridge=</b><i>&lt;bridgename&gt;</i>:<i>&lt;ethnames&gt;</i></p>
<p>Setup bridge &lt;bridgename&gt; with &lt;ethnames&gt;. &lt;ethnames&gt; is a comma-separated list of physical (ethernet) interfaces. Bridge without parameters assumes bridge=br0:eth0</p> <h3>NTP</h3>
<p>Requires the dracut <i>chrony</i> module.</p>
<p><b>rd.ntp=</b><i>{server|pool|peer}</i>:<i>&lt;hostname-or-ip&gt;</i>[:<i>&lt;option&gt;</i>[,&lt;option&gt;...]]</p>
<p>This parameter can be specified multiple times. IPv6 addresses have to be put in brackets. See man:chrony.conf[5,external] for more information about server, pool and peer options.</p><p><b>Examples</b></p>
 <pre>    rd.ntp=pool:2.europe.pool.ntp.org:iburst
    rd.ntp=server:185.177.150.95:iburst,prefer
    rd.ntp=server:[2600:1f18:631e:db00:363d:d9d7:5c80:d560]:iburst,maxdelay,0.3</pre> <p><b>rd.ntp.nodhcp</b></p>
<p>Disable using NTP sources from DHCP.</p> <h3>NFS</h3>
<p>Requires the dracut <i>nfs</i> module.</p>
<p><b>root=</b><i>_&lt;root-dir&gt;_</i>[:<i>&lt;nfs-options&gt;</i>]</p>
<p>mount nfs share from &lt;server-ip&gt;:/&lt;root-dir&gt;, if no server-ip is given, use dhcp next_server. If server-ip is an IPv6 address it has to be put in brackets, e.g. [2001:DB8::1]. NFS options can be appended with the prefix &quot;:&quot; or &quot;,&quot; and are separated by &quot;,&quot;.</p>
<p><b>root=</b>nfs:[<i>&lt;server-ip&gt;</i>:]<i>_&lt;root-dir&gt;_</i>[:<i>&lt;nfs-options&gt;</i>], <b>root=</b>nfs4:[<i>&lt;server-ip&gt;</i>:]<i>_&lt;root-dir&gt;_</i>[:<i>&lt;nfs-options&gt;</i>], <b>root=</b><i>{dhcp|dhcp6}</i></p>
<p>netroot=dhcp alone directs initrd to look at the DHCP root-path where NFS options can be specified.</p><p><b>Example</b></p>
 <pre>    root-path=&lt;server-ip&gt;:&lt;root-dir&gt;[,&lt;nfs-options&gt;]
    root-path=nfs:&lt;server-ip&gt;:&lt;root-dir&gt;[,&lt;nfs-options&gt;]
    root-path=nfs4:&lt;server-ip&gt;:&lt;root-dir&gt;[,&lt;nfs-options&gt;]</pre> <p><b>root=</b><i>/dev/nfs</i> nfsroot=<i>_&lt;root-dir&gt;_</i>[:<i>&lt;nfs-options&gt;</i>]</p>
<p><i>Deprecated!</i> kernel Documentation_/filesystems/nfsroot.txt_ defines this method. This is supported by dracut, but not recommended.</p>
<p><b>rd.nfs.domain=</b><i>&lt;NFSv4 domain name&gt;</i></p>
<p>Set the NFSv4 domain name. Will override the settings in <i>/etc/idmap.conf</i>.</p>
<p><b>rd.net.dhcp.retry=</b><i>&lt;cnt&gt;</i></p>
<p>If this option is set, dracut will try to connect via dhcp &lt;cnt&gt; times before failing. Default is 1.</p>
<p><b>rd.net.timeout.dhcp=</b><i>&lt;arg&gt;</i></p>
<p>If this option is set, dhclient is called with &quot;--timeout &lt;arg&gt;&quot;.</p>
<p><b>rd.net.timeout.iflink=</b><i>&lt;seconds&gt;</i></p>
<p>Wait &lt;seconds&gt; until link shows up. Default is 60 seconds.</p>
<p><b>rd.net.timeout.ifup=</b><i>&lt;seconds&gt;</i></p>
<p>Wait &lt;seconds&gt; until link has state &quot;UP&quot;. Default is 20 seconds.</p>
<p><b>rd.net.timeout.route=</b><i>&lt;seconds&gt;</i></p>
<p>Wait &lt;seconds&gt; until route shows up. Default is 20 seconds.</p>
<p><b>rd.net.timeout.ipv6dad=</b><i>&lt;seconds&gt;</i></p>
<p>Wait &lt;seconds&gt; until IPv6 DAD is finished. Default is 50 seconds.</p>
<p><b>rd.net.timeout.ipv6auto=</b><i>&lt;seconds&gt;</i></p>
<p>Wait &lt;seconds&gt; until IPv6 automatic addresses are assigned. Default is 40 seconds.</p>
<p><b>rd.net.timeout.carrier=</b><i>&lt;seconds&gt;</i></p>
<p>Wait &lt;seconds&gt; until carrier is recognized. Default is 10 seconds.</p> <h3>CIFS</h3>
<p>Requires the dracut <i>cifs</i> module.</p>
<p><b>root=</b>cifs://[<i>&lt;username&gt;</i>[:<i>&lt;password&gt;</i>]@]<i>&lt;server-ip&gt;</i>:<i>&lt;root-dir&gt;</i></p>
<p><br/> mount cifs share from &lt;server-ip&gt;:/&lt;root-dir&gt;, if no server-ip is given, use dhcp next_server. if server-ip is an IPv6 address it has to be put in brackets, e.g. [2001:DB8::1]. If a username or password are not specified as part of the root, then they must be passed on the command line through cifsuser/cifspass.</p>
<p><br/>
<b>Warning</b></p><p>Passwords specified on the kernel command line are visible for all <br/> users via the file <i>/proc/cmdline</i> and via dmesg or can be sniffed on the network, when using DHCP with DHCP root-path.</p>
 <p><b>cifsuser</b>=<i>&lt;username&gt;</i></p>
<p>Set the cifs username, if not specified as part of the root.</p>
<p><b>cifspass</b>=<i>&lt;password&gt;</i></p>
<p>Set the cifs password, if not specified as part of the root.</p>
<p><br/>
<b>Warning</b></p><p>Passwords specified on the kernel command line are visible for all <br/> users via the file <i>/proc/cmdline</i> and via dmesg or can be sniffed on the network, when using DHCP with DHCP root-path.</p>
 <h3>iSCSI</h3>
<p>Requires the dracut <i>iscsi</i> module.</p>
<p><b>root=</b>iscsi:[<i>&lt;username&gt;</i>:<i>&lt;password&gt;</i>[:<i>&lt;reverse&gt;</i>:<i>&lt;password&gt;</i>]@][<i>&lt;servername&gt;</i>]:[<i>&lt;protocol&gt;</i>]:[<i>&lt;port&gt;</i>][:[<i>&lt;iscsi_iface_name&gt;</i>]:[<i>&lt;netdev_name&gt;</i>]]:[<i>&lt;LUN&gt;</i>]:<i>&lt;targetname&gt;</i></p>
<p>protocol defaults to &quot;6&quot;, LUN defaults to &quot;0&quot;. If the &quot;servername&quot; field is provided by BOOTP or DHCP, then that field is used in conjunction with other associated fields to contact the boot server in the Boot stage. However, if the &quot;servername&quot; field is not provided, then the &quot;targetname&quot; field is then used in the Discovery Service stage in conjunction with other associated fields. See <i>rfc4173</i> &lt;http://tools.ietf.org/html/rfc4173#section-5&gt;.</p>
<p><br/>
<b>Warning</b></p><p>Passwords specified on the kernel command line are visible for all <br/> users via the file <i>/proc/cmdline</i> and via dmesg or can be sniffed on the network, when using DHCP with DHCP root-path.</p>
 <p><b>Example</b></p>
 <pre>root=iscsi:192.168.50.1::::iqn.2009-06.dracut:target0</pre> <p>If servername is an IPv6 address, it has to be put in brackets:</p>
<p><b>Example</b></p>
 <pre>root=iscsi:[2001:DB8::1]::::iqn.2009-06.dracut:target0</pre> <p><b>root=</b><i>???</i> <b>netroot=</b>iscsi:[<i>&lt;username&gt;</i>:<i>&lt;password&gt;</i>[:<i>&lt;reverse&gt;</i>:<i>&lt;password&gt;</i>]@][<i>&lt;servername&gt;</i>]:[<i>&lt;protocol&gt;</i>]:[<i>&lt;port&gt;</i>][:[<i>&lt;iscsi_iface_name&gt;</i>]:[<i>&lt;netdev_name&gt;</i>]]:[<i>&lt;LUN&gt;</i>]:<i>&lt;targetname&gt;</i> ...</p>
<p>multiple netroot options allow setting up multiple iscsi disks:</p><p><b>Example</b></p>
 <pre>root=UUID=12424547
netroot=iscsi:192.168.50.1::::iqn.2009-06.dracut:target0
netroot=iscsi:192.168.50.1::::iqn.2009-06.dracut:target1</pre> <p>If servername is an IPv6 address, it has to be put in brackets:</p>
<p><b>Example</b></p>
 <pre>netroot=iscsi:[2001:DB8::1]::::iqn.2009-06.dracut:target0</pre> 
<p><br/>
<b>Warning</b></p><p>Passwords specified on the kernel command line are visible for all <br/> users via the file <i>/proc/cmdline</i> and via dmesg or can be sniffed on the network, when using DHCP with DHCP root-path. You may want to use rd.iscsi.firmware.</p>
 <p><b>root=</b><i>???</i> <b>rd.iscsi.initiator=</b><i>&lt;initiator&gt;</i> <b>rd.iscsi.target.name=</b><i>&lt;target name&gt;</i> <b>rd.iscsi.target.ip=</b><i>&lt;target ip&gt;</i> <b>rd.iscsi.target.port=</b><i>&lt;target port&gt;</i> <b>rd.iscsi.target.group=</b><i>&lt;target group&gt;</i> <b>rd.iscsi.username=</b><i>&lt;username&gt;</i> <b>rd.iscsi.password=</b><i>&lt;password&gt;</i> <b>rd.iscsi.in.username=</b><i>&lt;in username&gt;</i> <b>rd.iscsi.in.password=</b><i>&lt;in password&gt;</i></p>
<p>manually specify all iscsistart parameter (see <b></b>iscsistart --help<b></b>)</p>
<p><br/>
<b>Warning</b></p><p>Passwords specified on the kernel command line are visible for all <br/> users via the file <i>/proc/cmdline</i> and via dmesg or can be sniffed on the network, when using DHCP with DHCP root-path. You may want to use rd.iscsi.firmware.</p>
 <p><b>root=</b><i>???</i> <b>netroot=</b>iscsi <b>rd.iscsi.firmware=1</b></p>
<p>will read the iscsi parameter from the BIOS firmware</p>
<p><b>rd.iscsi.login_retry_max=</b><i>&lt;num&gt;</i></p>
<p>maximum number of login retries</p>
<p><b>rd.iscsi.param=</b><i>&lt;param&gt;</i></p>
<p>&lt;param&gt; will be passed as &quot;--param &lt;param&gt;&quot; to iscsistart. This parameter can be specified multiple times.</p><p><b>Example</b></p>
 <pre>&quot;netroot=iscsi rd.iscsi.firmware=1 rd.iscsi.param=node.session.timeo.replacement_timeout=30&quot;</pre> <p>will result in</p>
 <pre>iscsistart -b --param node.session.timeo.replacement_timeout=30</pre> <p><b>rd.iscsi.ibft</b> <b>rd.iscsi.ibft=1</b>: Turn on iBFT autoconfiguration for the interfaces</p>
<p><b>rd.iscsi.mp</b> <b>rd.iscsi.mp=1</b>: Configure all iBFT interfaces, not only used for booting (multipath)</p>
<p><b>rd.iscsi.waitnet=0</b>: Turn off waiting for all interfaces to be up before trying to login to the iSCSI targets.</p>
<p><b>rd.iscsi.testroute=0</b>: Turn off checking, if the route to the iSCSI target IP is possible before trying to login.</p>
<p><b>rd.iscsi.transport=</b><i>&lt;transport_name&gt;</i></p>
<p>Set the iSCSI transport name (see man:iscsiadm[8,external]). iSCSI offload transports like <b>bnx2i</b> don’t need the network to be up in order to bring up iSCSI connections. This parameter indicates that network setup can be skipped in the initramfs, which makes booting with iSCSI offload cards faster and more reliable. This parameter currently only has an effect for <i>&lt;transport_name&gt;=bnx2i</i> or <i>&lt;transport_name&gt;=qedi</i>.</p> <h3>FCoE</h3>
<p>Requires the dracut <i>fcoe</i> module.</p>
<p><b>rd.fcoe=0</b></p>
<p>disable FCoE and lldpad</p>
<p><b>fcoe=</b><i>&lt;edd|interface|MAC&gt;</i>:<i>{dcb|nodcb}</i>:<i>{fabric|vn2vn}</i></p>
<p>Try to connect to a FCoE SAN through the NIC specified by <i>&lt;interface&gt;</i> or <i>&lt;MAC&gt;</i> or EDD settings. The second argument specifies if DCB should be used. The optional third argument specifies whether fabric or VN2VN mode should be used. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>letters in the MAC-address must be lowercase!</p>
 <h3>NVMf</h3>
<p>Requires the dracut <i>nvmf</i> module.</p>
<p><b>rd.nonvmf</b></p>
<p>Disable NVMf</p>
<p><b>rd.nvmf.nonbft</b></p>
<p>Disable connecting to targets from the NVMe Boot Firmware Table. Without this parameter, NBFT connections will take precedence over <i>rd.nvmf.discover</i>.</p>
<p><b>rd.nvmf.nostatic</b></p>
<p>Disable connecting to targets that have been statically configured when the initramfs was built. Targets specified with rd.nvmf.discover on the kernel command line will still be tried.</p>
<p><b>rd.nvmf.nm</b></p>
<p>Rely on NetworkManagers nm-initrd-generator tool to set up network interfaces from the NVMe Boot Firmware Table (NBFT). This has the effect that the network interfaces generated from the NBFT will have regular interface names rather than nbft0 etc. <b>This requires NetworkManager</b> <b>1.54.0 or higher</b>.</p>
<p><b>rd.nvmf.hostnqn=</b><i>&lt;hostNQN&gt;</i></p>
<p>NVMe host NQN to use</p>
<p><b>rd.nvmf.hostid=</b><i>&lt;hostID&gt;</i></p>
<p>NVMe host id to use</p>
<p><b>rd.nvmf.discover=</b><i>{rdma|fc|tcp}</i>,<i>&lt;traddr&gt;</i>,[<i>&lt;host_traddr&gt;</i>],[<i>&lt;trsvcid&gt;</i>]</p>
<p>Discover and connect to a NVMe-over-Fabric controller specified by <i>&lt;traddr&gt;</i> and the optionally <i>&lt;host_traddr&gt;</i> or <i>&lt;trsvcid&gt;</i>. The first argument specifies the transport to use; currently only <i>rdma</i>, <i>fc</i>, or <i>tcp</i> are supported. This parameter can be specified multiple times.</p><p><b>Examples</b></p>
 <pre>rd.nvmf.discover=tcp,192.168.10.10,,4420
rd.nvmf.discover=fc,nn-0x201700a05634f5bf:pn-0x201900a05634f5bf,nn-0x200000109b579ef3:pn-0x100000109b579ef3</pre> <p><b>rd.nvmf.discover=fc,auto</b></p>
<p>This special syntax determines that Fibre Channel autodiscovery is to be used rather than regular NVMe discovery. It takes precedence over all other <i>rd.nvmf.discover=</i> arguments.</p> <h3>NBD</h3>
<p>Requires the dracut <i>nbd</i> module.</p>
<p><b>root=</b>??? <b>netroot=</b>nbd:<i>&lt;server&gt;</i>:<i>&lt;port/exportname&gt;</i>[:<i>&lt;fstype&gt;</i>[:<i>&lt;mountopts&gt;</i>[:<i>&lt;nbdopts&gt;</i>]]]</p>
<p>mount nbd share from &lt;server&gt;.</p><p>NOTE: If &quot;exportname&quot; instead of &quot;port&quot; is given the standard port is used. Newer versions of nbd are only supported with &quot;exportname&quot;.</p> <p><b>root=/dev/root netroot=dhcp</b> with <b>dhcp</b> <b>root-path=</b>nbd:<i>&lt;server&gt;</i>:<i>&lt;port/exportname&gt;</i>[:<i>&lt;fstype&gt;</i>[:<i>&lt;mountopts&gt;</i>[:<i>&lt;nbdopts&gt;</i>]]]</p>
<p>netroot=dhcp alone directs initrd to look at the DHCP root-path where NBD options can be specified. This syntax is only usable in cases where you are directly mounting the volume as the rootfs.</p><p>NOTE: If &quot;exportname&quot; instead of &quot;port&quot; is given the standard port is used. Newer versions of nbd are only supported with &quot;exportname&quot;.</p> <h3>VIRTIOFS</h3>
<p>Requires the dracut <i>virtiofs</i> module.</p>
<p><b>root=</b>virtiofs:<i>&lt;mount-tag&gt;</i></p>
<p>mount virtiofs share using the tag &lt;mount-tag&gt;. The tag name is arbitrary and must match the tag given in the qemu <i>-device</i> command.</p>
<p><b>rootfstype=</b>virtiofs <b>root=</b><i>&lt;mount-tag&gt;</i></p>
<p>mount virtiofs share using the tag &lt;mount-tag&gt;. The tag name is arbitrary and must match the tag given in the qemu <i>-device</i> command.</p>
<p>Both formats are supported by the <i>virtiofs</i> dracut module. See <i></i> &lt;https://gitlab.com/virtio-fs/virtiofsd&gt; for more information.</p>
<p><b>Example</b></p>
 <pre>root=virtiofs:host rw</pre> <h3>DASD</h3>
<p>Requires the dracut <i>dasd</i> module.</p>
<p><b>rd.dasd=</b>....</p>
<p>same syntax as the kernel module parameter (s390 only). For more details on the syntax see the IBM book &quot;Linux on IBM Z and IBM LinuxONE - Device Drivers, Features, and Commands&quot; <i></i> &lt;https://www.ibm.com/docs/en/linux-on-systems?topic=overview-device-drivers-features-commands&gt;. This parameter can be specified multiple times.</p><p>NOTE: This parameter is no longer handled by dracut itself but with the exact same syntax by <i></i> &lt;https://github.com/ibm-s390-linux/s390-tools/tree/master/zdev/dracut/95zdev&gt;.</p> <h3>ZFCP</h3>
<p>Requires the dracut <i>zfcp</i> module.</p>
<p><b>rd.zfcp=</b><i>&lt;zfcp adaptor device bus ID&gt;</i>,<i>&lt;WWPN&gt;</i>,<i>&lt;FCPLUN&gt;</i></p>
<p>rd.zfcp can be specified multiple times on the kernel command line.</p><p>NOTE: This parameter is no longer handled by dracut itself but with the exact same syntax by <i></i> &lt;https://github.com/ibm-s390-linux/s390-tools/tree/master/zdev/dracut/95zdev&gt;.</p> <p><b>rd.zfcp=</b><i>&lt;zfcp adaptor device bus ID&gt;</i></p>
<p>If NPIV is enabled and the <i>allow_lun_scan</i> parameter to the zfcp module is set to <i>Y</i> then the zfcp driver will be initiating a scan internally and the &lt;WWPN&gt; and &lt;FCPLUN&gt; parameters can be omitted.</p><p>NOTE: This parameter is no longer handled by dracut itself but with the exact same syntax by <i></i> &lt;https://github.com/ibm-s390-linux/s390-tools/tree/master/zdev/dracut/95zdev&gt;.</p>
<p><b>Example</b></p>
 <pre>rd.zfcp=0.0.4000,0x5005076300C213e9,0x5022000000000000
rd.zfcp=0.0.4000</pre> <p><b>rd.zfcp.conf=0</b></p>
<p>ignore zfcp.conf included in the initramfs</p> <h3>ZNET</h3>
<p>Requires the dracut <i>znet</i> module.</p>
<p><b>rd.znet=</b><i>&lt;nettype&gt;</i>,<i>&lt;subchannels&gt;</i>,<i>&lt;options&gt;</i></p>
<p>Activates a channel-attached network interface on s390 architecture. &lt;nettype&gt; is one of: qeth, lcs, ctc. &lt;subchannels&gt; is a comma-separated list of ccw device bus-IDs. The list consists of 3 entries with nettype qeth, and 2 for other nettype. &lt;options&gt; is a comma-separated list of &lt;name&gt;=&lt;value&gt; pairs, where &lt;name&gt; refers to a device sysfs attribute to which &lt;value&gt; gets written. rd.znet can be specified multiple times on the kernel command line.</p>
<p><b>rd.znet_ifname=</b><i>&lt;ifname&gt;</i>:<i>&lt;subchannels&gt;</i></p>
<p>Assign network device name &lt;interface&gt; (i.e. &quot;bootnet&quot;) to the NIC corresponds to the subchannels. This is useful when dracut’s default &quot;ifname=&quot; doesn’t work due to device having a changing MAC address.</p><p><b>Example</b></p>
 <pre>rd.znet=qeth,0.0.0600,0.0.0601,0.0.0602,layer2=1,portname=foo
rd.znet=ctc,0.0.0600,0.0.0601,protocol=bar</pre> <h3>OverlayFS</h3>
<p>Requires the dracut <i>overlayfs</i> module.</p>
<p><b>rd.overlay</b></p>
<p>Enables the use of the <b>OverlayFS</b> kernel module, if available, to provide a copy-on-write union directory for the root filesystem. OverlayFS overlays are directories of the files that have changed on the read-only base (lower) filesystem. The root filesystem is provided through a special overlay type mount that merges at least two directories, designated the lower and the upper. If an OverlayFS upper directory is not present on the boot device, a tmpfs directory will be created at /run/overlayfs to provide temporary storage. Persistent storage can be provided on vfat or msdos formatted devices by supplying the OverlayFS upper directory within an embedded filesystem that supports the creation of trusted.* extended attributes and provides a valid d_type in readdir responses, such as with btrfs, ext4, f2fs, &amp; xfs. On non-vfat-formatted devices, a persistent OverlayFS overlay can extend the available root filesystem storage up to the capacity of the LiveOS disk device.</p><p>The <b>rd.overlay.readonly</b> option, which allows a persistent overlayfs to be mounted read-only through a higher level transient overlay directory, has been implemented through the multiple lower layers feature of OverlayFS.</p> <p><b>rd.overlay=</b><i>tmpfs:[size=&lt;size&gt;][,nr_blocks=&lt;n&gt;][,nr_inodes=&lt;n&gt;]</i></p>
<p>Mounts a dedicated tmpfs with the specified options for the OverlayFS upper directory, instead of using the default /run tmpfs. This allows controlling the size of the writable overlay at boot time, which is useful for deployments where the available RAM is known in advance (e.g. MAAS ephemeral environments).</p><p>Supported options (comma-separated):</p>

<p>•<i>size=&lt;size&gt;</i> - Maximum size of the tmpfs (e.g. 4G, 512M, 25%). Accepts the same values as the tmpfs size= mount option.</p>

<p>•<i>nr_blocks=&lt;n&gt;</i> - Maximum number of blocks allocated to the tmpfs.</p>

<p>•<i>nr_inodes=&lt;n&gt;</i> - Maximum number of inodes in the tmpfs.</p>
<p><b>Examples</b></p>
 <pre>rd.overlay=tmpfs:size=4G
rd.overlay=tmpfs:size=25%
rd.overlay=tmpfs:size=512M,nr_inodes=100000</pre> <p><b>rd.overlay=</b><i>{LABEL=&lt;label&gt;|UUID=&lt;uuid&gt;|PARTUUID=&lt;uuid&gt;|PARTLABEL=&lt;label&gt;|/dev/&lt;device&gt;}</i></p>
<p>Specifies the storage device for persistent overlay (for both live images and regular OverlayFS). When a block device is specified, it will be mounted and used for persistent overlay storage. For live images with LABEL= specification, if the labeled partition does not exist, it will be automatically created using available free space on the device.</p><p>Supported device specifications:</p>

<p>•<i>LABEL=&lt;label&gt;</i> - Use the device with the specified filesystem label.</p>

<p>•<i>UUID=&lt;uuid&gt;</i> - Use the device with the specified UUID.</p>

<p>•<i>PARTUUID=&lt;uuid&gt;</i> - Use the device with the specified partition UUID.</p>

<p>•<i>PARTLABEL=&lt;label&gt;</i> - Use the device with the specified partition label.</p>

<p>•<i>/dev/&lt;device&gt;</i> - Use the specified device path directly.</p>
<p><b>Examples</b></p>
 <pre>rd.overlay=LABEL=persist
rd.overlay=UUID=12345678-1234-1234-1234-123456789abc
rd.overlay=/dev/sdb1</pre> <p><b>rd.overlay.crypt=</b><i>&lt;device&gt;</i>[<b>,</b><i>&lt;option&gt;</i>]...</p>
<p>Requires the dracut <i>overlayfs-crypt</i> module.</p><p>Specifies an encrypted (LUKS) device for persistent overlay storage. If the device already contains a valid LUKS volume, the user will be prompted for the passphrase interactively (via Plymouth if available, otherwise via TTY). Otherwise, the device will be wiped, formatted with LUKS using a randomly generated passphrase, and a new filesystem will be created on it. The random passphrase is stored in /run/initramfs/overlayfs.passwd for the duration of the boot.</p>
<p>The device is specified as the first argument, followed by optional comma-separated options:</p>

<p>•<i>&lt;device&gt;</i> - (Required) Device specification: LABEL=, UUID=, PARTLABEL=, PARTUUID=, or /dev/&lt;device&gt;.</p>

<p>•<i>mapname=&lt;name&gt;</i> - Device mapper name (default: overlay-crypt).</p>

<p>•<i>fstype=&lt;type&gt;</i> - Filesystem type: ext2, ext3, or ext4 (default: ext4).</p>

<p>•<i>mkfs=&lt;0|1&gt;</i> - Filesystem creation behavior: 0=never create (require existing LUKS), 1=create if needed (default).</p>

<p>•<i>timeout=&lt;seconds&gt;</i> - Time to wait for the device to appear. By default, the global rd.timeout value is used. Set to 0 to skip waiting entirely.</p>
<p><b>Examples</b></p>
 <pre>rd.overlay.crypt=LABEL=CRYPTOVL
rd.overlay.crypt=UUID=12345678-1234-1234-1234-123456789abc,fstype=ext3</pre> <h3>Booting live images</h3>
<p>Requires the dracut <i>dmsquash-live</i> module. Dracut offers multiple options for live booted images:</p>
 <p>SquashFS (read-only) base filesystem image</p>
<p>Note — There are 3 separate overlay types available:</p>
<p>•Device-mapper snapshots (the original offering),</p>

<p>•Device-mapper thin provisioning snapshots (see <i>rd.live.overlay.thin</i>, a later offering), and</p>

<p>•OverlayFS based overlay mounts (a more recent offering).</p>
<p>Using one of these technologies, the system will provide a writable overlay for the base, read-only SquashFS root filesystem. These methods enable a relatively fast boot and lower RAM usage.</p>
<p>With the original Device-mapper snapshot overlay, users <b>must be careful</b> to avoid writing too many blocks to the snapshot device. Once the blocks of the snapshot overlay are exhausted, the whole root filesystem becomes read-only leading to application failures. The snapshot overlay device is marked <i>Overflow</i>, and a difficult recovery is required to repair and enlarge the overlay offline.</p>
<p>When <i>rd.overlay=</i> is not specified for persistent overlay storage, or the specified file is not found or writable, a Device-mapper snapshot based non-persistent or temporary overlay is automatically created as a sparse file in RAM of the initramfs. This file will only consume content space as required blocks are allocated. This snapshot based overlay defaults to an apparent size of 32 GiB in RAM, and can be adjusted with the <i>rd.live.overlay.size=</i> kernel command line option. This file is hidden (and appears deleted) when the boot process switches out of the initramfs to the main root filesystem but its loop device remains connected to the Device-mapper snapshot.</p>
<p>Even with large Device-mapper overlay files for write space, the available root filesystem capacity is limited by the total allocated size of the base root filesystem, which often provide only a small number of gigabytes of free space.</p>
<p>This shortage could be remedied by building the root filesystem with more allocated free space, or the OverlayFS based overlay mount method can be used.</p>
<p>When the <i>rd.overlay</i> option is specified or when <i>rd.overlay=</i> points to an appropriate directory with a sister at /../ovlwork, then an OverlayFS based overlay mount is employed. Such a persistent OverlayFS overlay can extend the available root filesystem storage up to the capacity of the LiveOS disk device.</p>
<p>For non-persistent OverlayFS overlays, the /run/overlayfs directory in the /run tmpfs is used for temporary storage. This filesystem is typically sized to one half of the RAM total in the system. <br/> The command: mount -o remount,size=&lt;nbytes&gt; /run will resize this virtual filesystem after booting.</p>
<p>The internal SquashFS structure is traditionally expected to be:</p>
 <pre>squashfs.img          |  SquashFS from LiveCD .iso
   !(mount)
   /LiveOS
       |- rootfs.img  |  Usually a ext4 filesystem image to mount read-only
            !(mount)
            /bin      |  Base Live root filesystem
            /boot     |
            /dev      |
            ...       |</pre> <p>For OverlayFS mount overlays, the internal SquashFS structure may be a direct compression of the root filesystem:</p>
 <pre>squashfs.img          |  SquashFS from LiveCD .iso
   !(mount)
   /bin               |  Base Live root filesystem
   /boot              |
   /dev               |
   ...                |</pre> <p>Dracut uses one of the overlay methods of live booting by default. No additional command line options are required other than <b>root=</b>live:<i>&lt;path to blockdevice&gt;</i> or <b>root=</b>live:<i>&lt;URL&gt;</i> to specify the location of your squashed root filesystem.</p>

<p>•The compressed SquashFS image can be copied during boot to RAM at /run/initramfs/squashed.img by using the <b>rd.live.ram=1</b> option.</p>

<p>•A device with a persistent overlay can be booted read-only by using the <b>rd.live.overlay.readonly</b> option on the kernel command line. This will either cause a temporary, writable overlay to be stacked over a read-only snapshot of the root filesystem or the OverlayFS mount will use an additional lower layer with the root filesystem.</p> <p>Uncompressed live filesystem image</p>
<p>When the live system was installed with the <i>--skipcompress</i> option of the <i>livecd-iso-to-disk</i> installation script for Live USB devices, the root filesystem image, <i>rootfs.img</i>, is expanded on installation and no SquashFS is involved during boot.</p>
<p>•If <b>rd.live.ram=1</b> is used in this situation, the full, uncompressed root filesystem is copied during boot to /run/initramfs/rootfs.img in the /run tmpfs.</p>

<p>•If <b>rd.overlay=none</b> is provided as a kernel command line option, a writable, linear Device-mapper target is created on boot with no overlay.</p> <p>Writable filesystem image</p>
<p>The system will retrieve a compressed filesystem image, extract it to /run/initramfs/fsimg/rootfs.img, connect it to a loop device, create a writable, linear Device-mapper target at /dev/mapper/live-rw, and mount that as a writable volume at /. More RAM is required during boot but the live filesystem is easier to manage if it becomes full. Users can make a filesystem image of any size and that size will be maintained when the system boots. There is no persistence of root filesystem changes between boots with this option.</p><p>The filesystem structure is expected to be:</p>
 <pre>rootfs.tgz            |  Compressed tarball containing filesystem image
   !(unpack)
   /rootfs.img        |  Filesystem image at /run/initramfs/fsimg/
      !(mount)
      /bin            |  Live filesystem
      /boot           |
      /dev            |
      ...             |</pre> <p>To use this boot option, ensure that <b>rd.writable.fsimg=1</b> is in your kernel command line and add the <b>root=live:&lt;URL&gt;</b> to specify the location of your compressed filesystem image tarball or SquashFS image.</p> <p><b>rd.writable.fsimg=</b>1</p>
<p>Enables writable filesystem support. The system will boot with a fully writable (but non-persistent) filesystem without snapshots <i>(see notes above</i> <i>about available live boot options)</i>. You can use the <b>rootflags</b> option to set mount options for the live filesystem as well <i>(see documentation about</i> <i>rootflags in the </i><b>Standard</b><i> section above)</i><b>.</b> <b>This implies that the whole image is copied to RAM before the boot continues.</b></p>
<p><br/>
<b>Note</b></p><p>There must be enough free RAM available to hold the complete image.</p>
 <p>This method is very suitable for diskless boots.</p> <p><b>rd.minmem=</b><i>&lt;megabyte&gt;</i></p>
<p>Specify minimum free RAM in MB after copying a live disk image into memory. The default is 1024.</p><p>This parameter only applies together with the parameters rd.writable.fsimg or rd.live.ram.</p> <p><b>root=</b>live:<i>&lt;url&gt;</i></p>
<p>Boots a live image retrieved from <i>&lt;url&gt;</i>. Requires the dracut <i>livenet</i> module. Valid handlers: <i>http, https, ftp, torrent, tftp</i>.</p><p><b>Examples</b></p>
 <pre>root=live:http://example.com/liveboot.img
root=live:ftp://ftp.example.com/liveboot.img
root=live:torrent://example.com/liveboot.img.torrent</pre> <p><b>root=</b><i>&lt;http-url&gt;</i></p>
<p>This is an alias for <b>root=</b>live:<i>&lt;url&gt;</i>. Boots a live image retrieved from <i>&lt;http-url&gt;</i>. Requires the dracut <i>livenet</i> module. Valid handlers: <i>http, https</i>.</p><p><b>Examples</b></p>
 <pre>root=http://example.com/root.squashfs
root=https://example.com/live.sqfs</pre> <p><b>rd.live.debug=</b>1</p>
<p>Enables debug output from the live boot process.</p>
<p><b>rd.live.dir=</b><i>&lt;path&gt;</i></p>
<p>Specifies the directory within the boot device where the squashfs.img or rootfs.img can be found. By default, this is /LiveOS.</p>
<p><b>rd.live.squashimg=</b><i>&lt;filename of SquashFS image&gt;</i></p>
<p>Specifies the filename for a SquashFS image of the root filesystem. By default, this is <i>squashfs.img</i>.</p>
<p><b>rd.live.ram=</b>1</p>
<p>Copy the complete image to RAM and use this for booting. This is useful when the image resides on, e.g., a DVD which needs to be ejected later on.</p>
<p><b>rd.overlay={</b><i>&lt;devspec&gt;</i>[:<i>{&lt;pathspec&gt;|auto}</i>]|<i>none</i>}</p>
<p>Manage the usage of a persistent overlay for live images.</p>
<p>•<i>&lt;devspec&gt;</i> specifies the path to a device with a mountable filesystem.</p>

<p>•<i>&lt;pathspec&gt;</i> is a path within the <i>&lt;devspec&gt;</i> filesystem to either</p>
<p>•a file (that is loop mounted for a Device-mapper overlay) or</p>

<p>•a directory (that is symbolically linked to /run/overlayfs for a OverlayFS mount overlay). (A required sister directory /&lt;pathspec&gt;/../ovlwork is automatically made.)</p> 
<p>•<i>none</i> (the word itself) specifies that no overlay will be used, such as when an uncompressed, writable live root filesystem is available.</p>
<p>The above method shall be used to persist the changes made to the root filesystem specified within the <br/> <b>root=</b>live:<i>&lt;path to blockdevice&gt;</i> or <b>root=</b>live:<i>&lt;url&gt;</i> device.</p>
<p>The default <i>pathspec</i>, when <b>:auto</b> or no <b>:</b><i>&lt;pathspec&gt;</i> is given, is /&lt;rd.live.dir&gt;/overlay-&lt;label&gt;-&lt;uuid&gt;, where <i>&lt;label&gt;</i> and <i>&lt;uuid&gt;</i> are the LABEL and UUID of the filesystem specified by the <b>root=</b>live:<i>&lt;path|url&gt;</i> device.</p>
<p>If a persistent overlay <i>is detected</i> at the standard LiveOS path, and <i>rd.overlay</i> is not set to 1, the overlay type (either Device-mapper or OverlayFS) will be detected and it will be used.</p>
<p><b>Examples</b></p>
 <pre>rd.overlay=/dev/sdb1:/persistent-overlay.img
rd.overlay=UUID=99440c1f-8daa-41bf-b965-b7240a8996f4</pre> <p><b>rd.live.overlay.cowfs=</b><i>[btrfs|ext4|xfs]</i></p>
<p>Specifies the filesystem to use when formatting the overlay partition. The default is ext4.</p>
<p><b>rd.live.overlay.size=</b><i>&lt;size_MiB&gt;</i></p>
<p>Specifies a non-persistent Device-mapper overlay size in MiB. The default is <i>32768</i>.</p>
<p><b>rd.live.overlay.readonly=</b>1</p>
<p>This is used to boot in a read-only mode with a normally read-write persistent overlay. With this option,</p>
<p>•Device-mapper overlays will have an additional, non-persistent, writable snapshot overlay stacked over a read-only snapshot (/dev/mapper/live‑ro) of the base root filesystem and the persistent overlay, or</p>

<p>•for writable rootfs.img images, the above over a read-only loop device, or</p>

<p>•an OverlayFS mount will link the persistent overlay directory at /run/overlayfs‑r as an additional read-only lower layer stacked over the base root filesystem, and /run/overlayfs becomes the temporary, writable, upper directory overlay, to complete the bootable root filesystem.</p> <p><b>rd.live.overlay.nouserconfirmprompt=</b></p>
<p>Suppresses the <i>Using temporary overlay</i> blocking prompt that asks for a user confirmation before proceeding to boot. This allows the boot process to continue to completion without user interation.</p>
<p><b>rd.overlay.reset=</b>1</p>
<p>Specifies that a persistent overlay should be reset on boot. All previous root filesystem changes are vacated by this action.</p>
<p><b>rd.live.overlay.thin=</b>1</p>
<p>Enables the usage of thin snapshots instead of classic dm snapshots. The advantage of thin snapshots is that they support discards, and will free blocks that are not claimed by the filesystem. In this use case, this means that memory is given back to the kernel when the filesystem does not claim it anymore.</p> <h3>ZIPL</h3>
<p>Requires the dracut <i>zipl</i> module.</p>
<p><b>rd.zipl=</b><i>&lt;path to blockdevice&gt;</i></p>
<p>Update the dracut commandline with the values found in the <i>dracut-cmdline.conf</i> file on the given device. The values are merged into the existing commandline values and the udev events are regenerated.</p><p><b>Example</b></p>
 <pre>rd.zipl=UUID=0fb28157-99e3-4395-adef-da3f7d44835a</pre> <h3>CIO_IGNORE</h3>
<p>Requires the dracut <i>cio_ignore</i> module.</p>
<p><b>rd.cio_accept=</b><i>&lt;device-ids&gt;</i></p>
<p>Remove the devices listed in &lt;device-ids&gt; from the default cio_ignore kernel command-line settings. &lt;device-ids&gt; is a list of comma-separated CCW device ids. The default for this value is taken from the <i>/boot/zipl/active_devices.txt</i> file.</p><p><b>Example</b></p>
 <pre>rd.cio_accept=0.0.0180,0.0.0800,0.0.0801,0.0.0802</pre> <h3>Plymouth Boot Splash</h3>
<p>Requires the dracut <i>plymouth</i> module.</p>
<p><b>plymouth.enable=0</b></p>
<p>disable the plymouth bootsplash completely.</p>
<p><b>rd.plymouth=0</b></p>
<p>disable the plymouth bootsplash only for the initramfs.</p> <h3>Kernel keys</h3>
<p><b>masterkey=</b><i>&lt;kernel master key path name&gt;</i></p>
<p>Set the path name of the kernel master key.</p><p><b>Example</b></p>
 <pre>masterkey=/etc/keys/kmk-trusted.blob</pre> <p><b>masterkeytype=</b><i>&lt;kernel master key type&gt;</i></p>
<p>Set the type of the kernel master key.</p><p><b>Example</b></p>
 <pre>masterkeytype=trusted</pre> <p><b>evmkey=</b><i>&lt;EVM HMAC key path name&gt;</i></p>
<p>Set the path name of the EVM HMAC key.</p><p><b>Example</b></p>
 <pre>evmkey=/etc/keys/evm-trusted.blob</pre> <p><b>evmx509=</b><i>&lt;EVM X.509 cert path name&gt;</i></p>
<p>Set the path name of the EVM X.509 certificate.</p><p><b>Example</b></p>
 <pre>evmx509=/etc/keys/x509_evm.der</pre> <p><b>ecryptfskey=</b><i>&lt;eCryptfs key path name&gt;</i></p>
<p>Set the path name of the eCryptfs key.</p><p><b>Example</b></p>
 <pre>ecryptfskey=/etc/keys/ecryptfs-trusted.blob</pre> <h3>Deprecated, renamed Options</h3>
<p>Here is a list of options and their new replacement.</p>
<p>rd_NO_DM</p>
<p>rd.dm=0 (since version 008)</p>
<p>rd_NO_MDADMCONF</p>
<p>rd.md.conf=0 (since version 008)</p>
<p>rd_NO_MDIMSM</p>
<p>rd.md.imsm=0 (since version 008)</p>
<p>rd_NO_MD</p>
<p>rd.md=0 (since version 008)</p>
<p>rd_MD_UUID</p>
<p>rd.md.uuid (since version 008)</p>
<p>iscsi_initiator</p>
<p>rd.iscsi.initiator (since version 008)</p>
<p>iscsi_target_name</p>
<p>rd.iscsi.target.name (since version 008)</p>
<p>iscsi_target_ip</p>
<p>rd.iscsi.target.ip (since version 008)</p>
<p>iscsi_target_port</p>
<p>rd.iscsi.target.port (since version 008)</p>
<p>iscsi_target_group</p>
<p>rd.iscsi.target.group (since version 008)</p>
<p>iscsi_username</p>
<p>rd.iscsi.username (since version 008)</p>
<p>iscsi_password</p>
<p>rd.iscsi.password (since version 008)</p>
<p>iscsi_in_username</p>
<p>rd.iscsi.in.username (since version 008)</p>
<p>iscsi_in_password</p>
<p>rd.iscsi.in.password (since version 008)</p>
<p>iscsi_firmware</p>
<p>rd.iscsi.firmware=0 (since version 008)</p>
<p>rdudevdebug</p>
<p>rd.udev.udev_log=debug (since version 102)</p>
<p>rdudevinfo</p>
<p>rd.udev.udev_log=info (since version 102)</p>
<p>rd.udev.debug</p>
<p>rd.udev.udev_log=debug (since version 102)</p>
<p>rd.udev.info</p>
<p>rd.udev.udev_log=info (since version 102)</p>
<p>KEYMAP</p>
<p>vconsole.keymap (since version 008)</p>
<p>KEYTABLE</p>
<p>vconsole.keymap (since version 008)</p>
<p>SYSFONT</p>
<p>vconsole.font (since version 008)</p>
<p>CONTRANS</p>
<p>vconsole.font.map (since version 008)</p>
<p>UNIMAP</p>
<p>vconsole.font.unimap (since version 008)</p>
<p>UNICODE</p>
<p>vconsole.unicode (since version 008)</p>
<p>EXT_KEYMAP</p>
<p>vconsole.keymap.ext (since version 008)</p>
<p>rd.live.overlay.overlayfs</p>
<p>rd.overlay (since version 110)</p>
<p>rd.live.overlay.readonly</p>
<p>rd.overlay.readonly (since version 110)</p>
<p>rd.live.overlay</p>
<p>rd.overlay (since version 110)</p>
<p>rd.live.overlay.reset</p>
<p>rd.overlay.reset (since version 110)</p> <h3>Configuration in the Initramfs</h3>
<p><i>/etc/conf.d/</i></p>
<p>Any files found in <i>/etc/conf.d/</i> will be sourced in the initramfs to set initial values. Command line options will override these values set in the configuration files.</p>
<p><i>/etc/cmdline</i></p>
<p>Can contain additional command line options. Deprecated, better use /etc/cmdline.d/*.conf.</p>
<p><i>/etc/cmdline.d/*.conf</i></p>
<p>Can contain additional command line options.</p> <h2>AUTHOR</h2>
<p>Harald Hoyer</p> <h2>SEE ALSO</h2>
<p>man:dracut[8] man:dracut.conf[5]</p>
