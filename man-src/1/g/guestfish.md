---

title: "guestfish(1)"
name: "guestfish"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfish/"
description: "guestfish – the guest filesystem shell"
---

<p>guestfish – the guest filesystem shell</p> <h2>SYNOPSIS</h2>
<pre><code> guestfish [--options] [commands]
 guestfish
 guestfish [--ro|--rw] -a disk.img
 guestfish [--ro|--rw] -a disk.img -m dev[:mountpoint]
 guestfish -d libvirt-domain
 guestfish [--ro|--rw] -a disk.img -i
 guestfish -d libvirt-domain -i</code></pre><h2>WARNING</h2>
<p>Using &quot;guestfish&quot; in write mode on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p>
<p>Use the <i>--ro</i> (read-only) option to use &quot;guestfish&quot; safely if the disk image or virtual machine might be live. You may see strange or inconsistent results if running concurrently with other changes, but with this option you won't risk disk corruption.</p> <h2>DESCRIPTION</h2>
<p>Guestfish is a shell and command-line tool for examining and modifying virtual machine filesystems. It uses libguestfs and exposes all of the functionality of the guestfs API, see <b>guestfs</b>(3).</p>
<p>Guestfish gives you structured access to the libguestfs API, from shell scripts or the command line or interactively. If you want to rescue a broken virtual machine image, you should look at the <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1) command.</p> <h2>EXAMPLES</h2> <h3>As an interactive shell</h3>
<pre> $ guestfish
 
 Welcome to guestfish, the guest filesystem shell for
 editing virtual machine filesystems.
 
 Type: 'help' for a list of commands
       'man' to read the manual
       'quit' to quit the shell
 
 &gt;&lt;fs&gt; add-ro disk.img
 &gt;&lt;fs&gt; run
 &gt;&lt;fs&gt; list-filesystems
 /dev/sda1: ext4
 /dev/vg_guest/lv_root: ext4
 /dev/vg_guest/lv_swap: swap
 &gt;&lt;fs&gt; mount /dev/vg_guest/lv_root /
 &gt;&lt;fs&gt; cat /etc/fstab
 # /etc/fstab
 # Created by anaconda
 [...]
 &gt;&lt;fs&gt; exit
</pre> <h3>From shell scripts</h3>
<p>Create a new <i>/etc/motd</i> file in a guest or disk image:</p>

<pre> guestfish &lt;&lt;_EOF_
 add disk.img
 run
 mount /dev/vg_guest/lv_root /
 write /etc/motd &quot;Welcome, new users&quot;
 _EOF_
</pre>
<p>List the LVM logical volumes in a disk image:</p>

<pre> guestfish -a disk.img --ro &lt;&lt;_EOF_
 run
 lvs
 _EOF_
</pre>
<p>List all the filesystems in a disk image:</p>

<pre> guestfish -a disk.img --ro &lt;&lt;_EOF_
 run
 list-filesystems
 _EOF_
</pre> <h3>On one command line</h3>
<p>Update <i>/etc/resolv.conf</i> in a guest:</p>

<pre> guestfish \
   add disk.img : run : mount /dev/vg_guest/lv_root / : \
   write /etc/resolv.conf &quot;nameserver 1.2.3.4&quot;
</pre>
<p>Edit <i>/boot/grub/grub.conf</i> interactively:</p>

<pre> guestfish --rw --add disk.img \
   --mount /dev/vg_guest/lv_root \
   --mount /dev/sda1:/boot \
   edit /boot/grub/grub.conf
</pre> <h3>Mount disks automatically</h3>
<p>Use the <i>-i</i> option to automatically mount the disks from a virtual machine:</p>

<pre> guestfish --ro -a disk.img -i cat /etc/group
 guestfish --ro -d libvirt-domain -i cat /etc/group
</pre>
<p>Another way to edit <i>/boot/grub/grub.conf</i> interactively is:</p>

<pre> guestfish --rw -a disk.img -i edit /boot/grub/grub.conf
</pre> <h3>As a script interpreter</h3>
<p>Create a 100MB disk containing an ext2-formatted partition:</p>

<pre> #!/usr/bin/guestfish -f
 sparse test1.img 100M
 run
 part-disk /dev/sda mbr
 mkfs ext2 /dev/sda1
</pre> <h3>Start with a prepared disk</h3>
<p>Create a 1G disk called <i>test1.img</i> containing a single ext2-formatted partition:</p>

<pre> guestfish -N fs
</pre>
<p>To list what is available do:</p>

<pre> guestfish -N help | less
</pre> <h3>Remote drives</h3>
<p>Access a remote disk using ssh:</p>

<pre> guestfish -a ssh://example.com/path/to/disk.img
</pre> <h3>Remote control</h3>
<pre> eval &quot;`guestfish --listen`&quot;
 guestfish --remote add-ro disk.img
 guestfish --remote run
 guestfish --remote lvs
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Displays general help on options.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--cmd-help</b></dt> 
<dd>Lists all available guestfish commands.</dd> 
<dt><b>-h</b> CMD</dt> 
 
<dt><b>--cmd-help</b> CMD</dt> 
<dd>Displays detailed help on a single command &quot;cmd&quot;.</dd> 
<dt><b>-a</b> IMAGE</dt> 
 
<dt><b>--add</b> IMAGE</dt> 
<dd>Add a block device or virtual machine image to the shell. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> <p>Using this flag is mostly equivalent to using the &quot;add&quot; command, with &quot;readonly:true&quot; if the <i>--ro</i> flag was given, and with &quot;format:...&quot; if the <i>--format=...</i> flag was given.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot;.</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>When used in conjunction with the <i>-d</i> option, this specifies the libvirt URI to use. The default is to use the default libvirt connection.</dd> 
<dt><b>--csh</b></dt> 
<dd>If using the <i>--listen</i> option and a csh-like shell, use this option. See section &quot;REMOTE CONTROL AND CSH&quot; below.</dd> 
<dt><b>-d</b> LIBVIRT-DOMAIN</dt> 
 
<dt><b>--domain</b> LIBVIRT-DOMAIN</dt> 
<dd>Add disks from the named libvirt domain. If the <i>--ro</i> option is also used, then any libvirt domain can be used. However in write mode, only libvirt domains which are shut down can be named here. <p>Domain UUIDs can be used instead of names.</p> <p>Using this flag is mostly equivalent to using the &quot;add-domain&quot; command, with &quot;readonly:true&quot; if the <i>--ro</i> flag was given, and with &quot;format:...&quot; if the <i>--format=...</i> flag was given.</p> </dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, guestfish normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>-f</b> FILE</dt> 
 
<dt><b>--file</b> FILE</dt> 
<dd>Read commands from &quot;FILE&quot;. To write pure guestfish scripts, use:  <pre> #!/usr/bin/guestfish -f
    </pre> </dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> guestfish --format=raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> guestfish --format=raw -a disk.img --format -a another.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851). See also &quot;add&quot;.</p> </dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--inspector</b></dt> 
<dd>Using <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) code, inspect the disks looking for an operating system and mount filesystems as they would be mounted on the real virtual machine. <p>Typical usage is either:</p>  <pre> guestfish -d myguest -i
    </pre> <p>(for an inactive libvirt domain called <i>myguest</i>), or:</p>  <pre> guestfish --ro -d myguest -i
    </pre> <p>(for active domains, readonly), or specify the block device directly:</p>  <pre> guestfish --rw -a /dev/Guests/MyGuest -i
    </pre> <p>Note that the command line syntax changed slightly over older versions of guestfish. You can still use the old syntax:</p>  <pre> guestfish [--ro] -i disk.img
 guestfish [--ro] -i libvirt-domain
    </pre> <p>Using this flag is mostly equivalent to using the &quot;inspect-os&quot; command and then using other commands to mount the filesystems that were found.</p> </dd> 
<dt><b>--key</b> SELECTOR</dt> 
<dd>Specify a key for LUKS, to automatically open a LUKS device when using the inspection.</dd>
</dl> <dl> 
<dt><b>--key</b> NAME<b>:key:</b>KEY_STRING</dt> 
 
<dt><b>--key</b> UUID<b>:key:</b>KEY_STRING</dt> 
 
<dt><b>--key</b> <b>all:key:</b>KEY_STRING</dt> 
<dd>&quot;NAME&quot; is the libguestfs device name (eg. &quot;/dev/sda1&quot;). &quot;UUID&quot; is the device UUID. &quot;all&quot; means try the key against any encrypted device. <p>Use the specified &quot;KEY_STRING&quot; as passphrase.</p> </dd> 
<dt><b>--key</b> NAME<b>:file:</b>FILENAME</dt> 
 
<dt><b>--key</b> UUID<b>:file:</b>FILENAME</dt> 
 
<dt><b>--key</b> <b>all:file:</b>FILENAME</dt> 
<dd>Read the passphrase from <i>FILENAME</i>.</dd> 
<dt><b>--key</b> NAME<b>:clevis</b></dt> 
 
<dt><b>--key</b> UUID<b>:clevis</b></dt> 
 
<dt><b>--key</b> <b>all:clevis</b></dt> 
<dd>Attempt passphrase-less unlocking for the device with Clevis, over the network. Please refer to &quot;ENCRYPTED DISKS&quot; in <b>guestfs</b>(3) for more information on network-bound disk encryption (NBDE). <p>Note that if any such option is present on the command line, QEMU user networking will be automatically enabled for the libguestfs appliance.</p> </dd>
</dl> 
<dl> 
<dt><b>--keys-from-stdin</b></dt> 
<dd>Read key or passphrase parameters from stdin. The default is to try to read passphrases from the user by opening <i>/dev/tty</i>. <p>If there are multiple encrypted devices then you may need to supply multiple keys on stdin, one per line.</p> </dd> 
<dt><b>--listen</b></dt> 
<dd>Fork into the background and listen for remote commands. See section &quot;REMOTE CONTROL GUESTFISH OVER A SOCKET&quot; below.</dd> 
<dt><b>-m</b> dev[:mountpoint[:options[:fstype]]]</dt> 
 
<dt><b>--mount</b> dev[:mountpoint[:options[:fstype]]]</dt> 
<dd>Mount the named partition or logical volume on the given mountpoint. <p>If the mountpoint is omitted, it defaults to <i>/</i>.</p> <p>You have to mount something on <i>/</i> before most commands will work.</p> <p>If any <i>-m</i> or <i>--mount</i> options are given, the guest is automatically launched.</p> <p>If you don’t know what filesystems a disk image contains, you can either run guestfish without this option, then list the partitions, filesystems and LVs available (see &quot;list-partitions&quot;, &quot;list-filesystems&quot; and &quot;lvs&quot; commands), or you can use the <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) program.</p> <p>The third (and rarely used) part of the mount parameter is the list of mount options used to mount the underlying filesystem. If this is not given, then the mount options are either the empty string or &quot;ro&quot; (the latter if the <i>--ro</i> flag is used). By specifying the mount options, you override this default choice. Probably the only time you would use this is to enable ACLs and/or extended attributes if the filesystem can support them:</p>  <pre> -m /dev/sda1:/:acl,user_xattr
    </pre> <p>Using this flag is equivalent to using the &quot;mount-options&quot; command.</p> <p>The fourth part of the parameter is the filesystem driver to use, such as &quot;ext3&quot; or &quot;ntfs&quot;. This is rarely needed, but can be useful if multiple drivers are valid for a filesystem (eg: &quot;ext2&quot; and &quot;ext3&quot;), or if libguestfs misidentifies a filesystem.</p> </dd> 
<dt><b>--network</b></dt> 
<dd>Enable QEMU user networking in the guest.</dd> 
<dt><b>-N</b> [FILENAME=]TYPE</dt> 
 
<dt><b>--new</b> [FILENAME=]TYPE</dt> 
 
<dt><b>-N</b> <b>help</b></dt> 
<dd>Prepare a fresh disk image formatted as &quot;TYPE&quot;. This is an alternative to the <i>-a</i> option: whereas <i>-a</i> adds an existing disk, <i>-N</i> creates a preformatted disk with a filesystem and adds it. See &quot;PREPARED DISK IMAGES&quot; below.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--no-sync</b></dt> 
<dd>Disable autosync. This is enabled by default. See the discussion of autosync in the <b>guestfs</b>(3) manpage.</dd> 
<dt><b>--no-dest-paths</b></dt> 
<dd>Don’t tab-complete paths on the guest filesystem. It is useful to be able to hit the tab key to complete paths on the guest filesystem, but this causes extra &quot;hidden&quot; guestfs calls to be made, so this option is here to allow this feature to be disabled.</dd> 
<dt><b>--pipe-error</b></dt> 
<dd>If writes fail to pipe commands (see &quot;PIPES&quot; below), then the command returns an error. <p>The default (also for historical reasons) is to ignore such errors so that:</p>  <pre> &gt;&lt;fs&gt; command_with_lots_of_output | head
    </pre> <p>doesn't give an error.</p> </dd> 
<dt><b>--progress-bars</b></dt> 
<dd>Enable progress bars, even when guestfish is used non-interactively. <p>Progress bars are enabled by default when guestfish is used as an interactive shell.</p> </dd> 
<dt><b>--no-progress-bars</b></dt> 
<dd>Disable progress bars.</dd> 
<dt><b>--remote</b></dt> 
 
<dt><b>--remote=</b>PID</dt> 
<dd>Send remote commands to $GUESTFISH_PID or &quot;pid&quot;. See section &quot;REMOTE CONTROL GUESTFISH OVER A SOCKET&quot; below.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--ro</b></dt> 
<dd>This changes the <i>-a</i>, <i>-d</i> and <i>-m</i> options so that disks are added and mounts are done read-only. <p>The option must always be used if the disk image or virtual machine might be running, and is generally recommended in cases where you don't need write access to the disk.</p> <p>Note that prepared disk images created with <i>-N</i> are not affected by this option. Also commands like &quot;add&quot; are not affected - you have to specify the &quot;readonly:true&quot; option explicitly if you need it.</p> <p>See also &quot;OPENING DISKS FOR READ AND WRITE&quot; below.</p> </dd> 
<dt><b>--selinux</b></dt> 
<dd>This option is provided for backwards compatibility and does nothing.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable very verbose messages. This is particularly useful if you find a bug.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the guestfish / libguestfs version number and exit.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--rw</b></dt> 
<dd>This changes the <i>-a</i>, <i>-d</i> and <i>-m</i> options so that disks are added and mounts are done read-write. <p>See &quot;OPENING DISKS FOR READ AND WRITE&quot; below.</p> </dd> 
<dt><b>-x</b></dt> 
<dd>Echo each command before executing it.</dd>
</dl> <h2>COMMANDS ON COMMAND LINE</h2>
<p>Any additional (non-option) arguments are treated as commands to execute.</p>
<p>Commands to execute should be separated by a colon (&quot;:&quot;), where the colon is a separate parameter. Thus:</p>

<pre> guestfish cmd [args...] : cmd [args...] : cmd [args...] ...
</pre>
<p>If there are no additional arguments, then we enter a shell, either an interactive shell with a prompt (if the input is a terminal) or a non-interactive shell.</p>
<p>In either command line mode or non-interactive shell, the first command that gives an error causes the whole shell to exit. In interactive mode (with a prompt) if a command fails, you can continue to enter commands.</p>
<p>Note that arguments of the commands will be considered as guestfish options if they start with a dash (&quot;-&quot;): you can always separate the guestfish options and the rest of the commands (with their arguments) using a double dash (&quot;--&quot;). For example:</p>

<pre> guestfish -- disk_create overlay.qcow2 qcow2 -1 backingfile:image.img
</pre> <h2>USING launch (OR run)</h2>
<p>As with <b>guestfs</b>(3), you must first configure your guest by adding disks, then launch it, then mount any disks you need, and finally issue actions/commands. So the general order of the day is:</p>
<ul> <li>add or -a/--add</li> <li>launch (aka run)</li> <li>mount or -m/--mount</li> <li>any other commands</li>
</ul>
<p>&quot;run&quot; is a synonym for &quot;launch&quot;. You must &quot;launch&quot; (or &quot;run&quot;) your guest before mounting or performing any other commands.</p>
<p>The only exception is that if any of the <i>-i</i>, <i>-m</i>, <i>--mount</i>, <i>-N</i> or <i>--new</i> options were given then &quot;run&quot; is done automatically, simply because guestfish can't perform the action you asked for without doing this.</p> <h2>OPENING DISKS FOR READ AND WRITE</h2>
<p>The guestfish, <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) and <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1) options <i>--ro</i> and <i>--rw</i> affect whether the other command line options <i>-a</i>, <i>-c</i>, <i>-d</i>, <i>-i</i> and <i>-m</i> open disk images read-only or for writing.</p>
<p>In libguestfs ≤ 1.10, guestfish, guestmount and virt-rescue defaulted to opening disk images supplied on the command line for write. To open a disk image read-only you have to do <i>-a image --ro</i>.</p>
<p>This matters: If you accidentally open a live VM disk image writable then you will cause irreversible disk corruption.</p>
<p>In a future libguestfs we intend to change the default the other way. Disk images will be opened read-only. You will have to either specify <i>guestfish --rw</i>, <i>guestmount --rw</i>, <i>virt-rescue --rw</i>, or change the configuration file in order to get write access for disk images specified by those other command line options.</p>
<p>This version of guestfish, guestmount and virt-rescue has a <i>--rw</i> option which does nothing (it is already the default). However it is highly recommended that you use this option to indicate that you need write access, and prepare your scripts for the day when this option will be required for write access.</p>
<p><b>Note:</b> This does <i>not</i> affect commands like &quot;add&quot; and &quot;mount&quot;, or any other libguestfs program apart from guestfish and guestmount.</p> <h2>QUOTING</h2>
<p>You can quote ordinary parameters using either single or double quotes. For example:</p>

<pre> add &quot;file with a space.img&quot;
 rm '/file name'
 rm '/&quot;'
</pre>
<p>A few commands require a list of strings to be passed. For these, use a whitespace-separated list, enclosed in quotes. Strings containing whitespace to be passed through must be enclosed in single quotes. A literal single quote must be escaped with a backslash.</p>

<pre> vgcreate VG &quot;/dev/sda1 /dev/sdb1&quot;
 command &quot;/bin/echo 'foo      bar'&quot;
 command &quot;/bin/echo \'foo\'&quot;
</pre> <h3>ESCAPE SEQUENCES IN DOUBLE QUOTED ARGUMENTS</h3>
<p>In double-quoted arguments (only) use backslash to insert special characters:</p>
<dl> 
<dt>&quot;\a&quot;</dt> 
<dd>Alert (bell) character.</dd> 
<dt>&quot;\b&quot;</dt> 
<dd>Backspace character.</dd> 
<dt>&quot;\f&quot;</dt> 
<dd>Form feed character.</dd> 
<dt>&quot;\n&quot;</dt> 
<dd>Newline character.</dd> 
<dt>&quot;\r&quot;</dt> 
<dd>Carriage return character.</dd> 
<dt>&quot;\t&quot;</dt> 
<dd>Horizontal tab character.</dd> 
<dt>&quot;\v&quot;</dt> 
<dd>Vertical tab character.</dd> 
<dt>&quot;\&quot;&quot;</dt> 
<dd>A literal double quote character.</dd> 
<dt>&quot;\ooo&quot;</dt> 
<dd>A character with octal value <i>ooo</i>. There must be precisely 3 octal digits (unlike C).</dd> 
<dt>&quot;\xhh&quot;</dt> 
<dd>A character with hex value <i>hh</i>. There must be precisely 2 hex digits. <p>In the current implementation &quot;\000&quot; and &quot;\x00&quot; cannot be used in strings.</p> </dd> 
<dt>&quot;\\&quot;</dt> 
<dd>A literal backslash character.</dd>
</dl> <h2>OPTIONAL ARGUMENTS</h2>
<p>Some commands take optional arguments. These arguments appear in this documentation as &quot;[argname:..]&quot;. You can use them as in these examples:</p>

<pre> add filename
 add filename readonly:true
 add filename format:qcow2 readonly:false
</pre>
<p>Each optional argument can appear at most once. All optional arguments must appear after the required ones.</p> <h2>NUMBERS</h2>
<p>This section applies to all commands which can take integers as parameters.</p> <h3>SIZE SUFFIX</h3>
<p>When the command takes a parameter measured in bytes, you can use one of the following suffixes to specify kilobytes, megabytes and larger sizes:</p>
<dl> 
<dt><b>k</b> or <b>K</b> or <b>KiB</b></dt> 
<dd>The size in kilobytes (multiplied by 1024).</dd> 
<dt><b>KB</b></dt> 
<dd>The size in SI 1000 byte units.</dd> 
<dt><b>M</b> or <b>MiB</b></dt> 
<dd>The size in megabytes (multiplied by 1048576).</dd> 
<dt><b>MB</b></dt> 
<dd>The size in SI 1000000 byte units.</dd> 
<dt><b>G</b> or <b>GiB</b></dt> 
<dd>The size in gigabytes (multiplied by 2**30).</dd> 
<dt><b>GB</b></dt> 
<dd>The size in SI 10**9 byte units.</dd> 
<dt><b>T</b> or <b>TiB</b></dt> 
<dd>The size in terabytes (multiplied by 2**40).</dd> 
<dt><b>TB</b></dt> 
<dd>The size in SI 10**12 byte units.</dd> 
<dt><b>P</b> or <b>PiB</b></dt> 
<dd>The size in petabytes (multiplied by 2**50).</dd> 
<dt><b>PB</b></dt> 
<dd>The size in SI 10**15 byte units.</dd> 
<dt><b>E</b> or <b>EiB</b></dt> 
<dd>The size in exabytes (multiplied by 2**60).</dd> 
<dt><b>EB</b></dt> 
<dd>The size in SI 10**18 byte units.</dd> 
<dt><b>Z</b> or <b>ZiB</b></dt> 
<dd>The size in zettabytes (multiplied by 2**70).</dd> 
<dt><b>ZB</b></dt> 
<dd>The size in SI 10**21 byte units.</dd> 
<dt><b>Y</b> or <b>YiB</b></dt> 
<dd>The size in yottabytes (multiplied by 2**80).</dd> 
<dt><b>YB</b></dt> 
<dd>The size in SI 10**24 byte units.</dd>
</dl>
<p>For example:</p>

<pre> truncate-size /file 1G
</pre>
<p>would truncate the file to 1 gigabyte.</p>
<p>Be careful because a few commands take sizes in kilobytes or megabytes (eg. the parameter to &quot;memsize&quot; is specified in megabytes already). Adding a suffix will probably not do what you expect.</p> <h3>OCTAL AND HEXADECIMAL NUMBERS</h3>
<p>For specifying the radix (base) use the C convention: 0 to prefix an octal number or &quot;0x&quot; to prefix a hexadecimal number. For example:</p>

<pre> 1234      decimal number 1234
 02322     octal number, equivalent to decimal 1234
 0x4d2     hexadecimal number, equivalent to decimal 1234
</pre>
<p>When using the &quot;chmod&quot; command, you almost always want to specify an octal number for the mode, and you must prefix it with 0 (unlike the Unix <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) program):</p>

<pre> chmod 0777 /public  # OK
 chmod 777 /public   # WRONG! This is mode 777 decimal = 01411 octal.
</pre>
<p>Commands that return numbers usually print them in decimal, but some commands print numbers in other radices (eg. &quot;umask&quot; prints the mode in octal, preceded by 0).</p> <h2>WILDCARDS AND GLOBBING</h2>
<p>Neither guestfish nor the underlying guestfs API performs wildcard expansion (globbing) by default. So for example the following will not do what you expect:</p>

<pre> rm-rf /home/*
</pre>
<p>Assuming you don’t have a directory called literally <i>/home/*</i> then the above command will return an error.</p>
<p>To perform wildcard expansion, use the &quot;glob&quot; command.</p>

<pre> glob rm-rf /home/*
</pre>
<p>runs &quot;rm-rf&quot; on each path that matches (ie. potentially running the command many times), equivalent to:</p>

<pre> rm-rf /home/jim
 rm-rf /home/joe
 rm-rf /home/mary
</pre>
<p>&quot;glob&quot; only works on simple guest paths and not on device names.</p>
<p>If you have several parameters, each containing a wildcard, then glob will perform a Cartesian product.</p> <h2>COMMENTS</h2>
<p>Any line which starts with a <i>#</i> character is treated as a comment and ignored. The <i>#</i> can optionally be preceded by whitespace, but <b>not</b> by a command. For example:</p>

<pre> # this is a comment
         # this is a comment
 foo # NOT a comment
</pre>
<p>Blank lines are also ignored.</p> <h2>RUNNING COMMANDS LOCALLY</h2>
<p>Any line which starts with a <i>!</i> character is treated as a command sent to the local shell (<i>/bin/sh</i> or whatever <b><a href="/docs/linux/man/3-system/">system</a></b>(3) uses). For example:</p>

<pre> !mkdir local
 tgz-out /remote local/remote-data.tar.gz
</pre>
<p>will create a directory &quot;local&quot; on the host, and then export the contents of <i>/remote</i> on the mounted filesystem to <i>local/remote-data.tar.gz</i>. (See &quot;tgz-out&quot;).</p>
<p>To change the local directory, use the &quot;lcd&quot; command. &quot;!cd&quot; will have no effect, due to the way that subprocesses work in Unix.</p> <h3>LOCAL COMMANDS WITH INLINE EXECUTION</h3>
<p>If a line starts with <i>&lt;!</i> then the shell command is executed (as for <i>!</i>), but subsequently any output (stdout) of the shell command is parsed and executed as guestfish commands.</p>
<p>Thus you can use shell script to construct arbitrary guestfish commands which are then parsed by guestfish.</p>
<p>For example it is tedious to create a sequence of files (eg. <i>/foo.1</i> through <i>/foo.100</i>) using guestfish commands alone. However this is simple if we use a shell script to create the guestfish commands for us:</p>

<pre> &lt;! for n in `seq 1 100`; do echo write /foo.$n $n; done
</pre>
<p>or with names like <i>/foo.001</i>:</p>

<pre> &lt;! for n in `seq 1 100`; do printf &quot;write /foo.%03d %d\n&quot; $n $n; done
</pre>
<p>When using guestfish interactively it can be helpful to just run the shell script first (ie. remove the initial &quot;&lt;&quot; character so it is just an ordinary <i>!</i> local command), see what guestfish commands it would run, and when you are happy with those prepend the &quot;&lt;&quot; character to run the guestfish commands for real.</p> <h2>PIPES</h2>
<p>Use &quot;command &lt;space&gt; | command&quot; to pipe the output of the first command (a guestfish command) to the second command (any host command). For example:</p>

<pre> cat /etc/passwd | awk -F: '$3 == 0 { print }'
</pre>
<p>(where &quot;cat&quot; is the guestfish cat command, but &quot;awk&quot; is the host awk program). The above command would list all accounts in the guest filesystem which have UID 0, ie. root accounts including backdoors. Other examples:</p>

<pre> hexdump /bin/ls | head
 list-devices | tail -1
 tgz-out / - | tar ztf -
</pre>
<p>The space before the pipe symbol is required, any space after the pipe symbol is optional. Everything after the pipe symbol is just passed straight to the host shell, so it can contain redirections, globs and anything else that makes sense on the host side.</p>
<p>To use a literal argument which begins with a pipe symbol, you have to quote it, eg:</p>

<pre> echo &quot;|&quot;
</pre> <h2>HOME DIRECTORIES</h2>
<p>If a parameter starts with the character &quot;~&quot; then the tilde may be expanded as a home directory path (either &quot;~&quot; for the current user's home directory, or &quot;~user&quot; for another user).</p>
<p>Note that home directory expansion happens for users known <i>on the</i> <i>host</i>, not in the guest filesystem.</p>
<p>To use a literal argument which begins with a tilde, you have to quote it, eg:</p>

<pre> echo &quot;~&quot;
</pre> <h2>ENCRYPTED DISKS</h2>
<p>Libguestfs has some support for Linux guests encrypted according to the Linux Unified Key Setup (LUKS) standard, which includes nearly all whole disk encryption systems used by modern Linux guests, and Windows BitLocker.</p>
<p>Identify encrypted block devices and partitions using &quot;vfs-type&quot;:</p>

<pre> &gt;&lt;fs&gt; vfs-type /dev/sda2
 crypto_LUKS
</pre>
<p>or:</p>

<pre> &gt;&lt;fs&gt; vfs-type /dev/sda2
 BitLocker
</pre>
<p>Then open those devices using &quot;cryptsetup-open&quot;. This creates a device-mapper device called <i>/dev/mapper/name</i>.</p>

<pre> &gt;&lt;fs&gt; cryptsetup-open /dev/sda2 name
 Enter key or passphrase (&quot;key&quot;): &lt;enter the passphrase&gt;
</pre>
<p>For Linux guests you have to tell LVM to scan for volume groups on the newly created mapper device:</p>

<pre> vgscan
 vg-activate-all true
</pre>
<p>The filesystems or logical volumes can now be mounted in the usual way.</p>
<p>Before closing an encrypted device you must unmount any logical volumes on it and deactivate the volume groups by calling &quot;vg-activate false VG&quot; on each one. Then you can close the mapper device:</p>

<pre> vg-activate false /dev/VG
 cryptsetup-close /dev/mapper/name
</pre> <h2>WINDOWS PATHS</h2>
<p>If a path is prefixed with &quot;win:&quot; then you can use Windows-style drive letters and paths (with some limitations). The following commands are equivalent:</p>

<pre> file /WINDOWS/system32/config/system.LOG
 file win:\windows\system32\config\system.log
 file WIN:C:\Windows\SYSTEM32\CONFIG\SYSTEM.LOG
</pre>
<p>The parameter is rewritten &quot;behind the scenes&quot; by looking up the position where the drive is mounted, prepending that to the path, changing all backslash characters to forward slash, then resolving the result using &quot;case-sensitive-path&quot;. For example if the E: drive was mounted on <i>/e</i> then the parameter might be rewritten like this:</p>

<pre> win:e:\foo\bar =&gt; /e/FOO/bar
</pre>
<p>This only works in argument positions that expect a path.</p> <h2>UPLOADING AND DOWNLOADING FILES</h2>
<p>For commands such as &quot;upload&quot;, &quot;download&quot;, &quot;tar-in&quot;, &quot;tar-out&quot; and others which upload from or download to a local file, you can use the special filename &quot;-&quot; to mean &quot;from stdin&quot; or &quot;to stdout&quot;. For example:</p>

<pre> upload - /foo
</pre>
<p>reads stdin and creates from that a file <i>/foo</i> in the disk image, and:</p>

<pre> tar-out /etc - | tar tf -
</pre>
<p>writes the tarball to stdout and then pipes that into the external &quot;tar&quot; command (see &quot;PIPES&quot;).</p>
<p>When using &quot;-&quot; to read from stdin, the input is read up to the end of stdin. You can also use a special &quot;heredoc&quot;-like syntax to read up to some arbitrary end marker:</p>

<pre> upload -&lt;&lt;END /foo
 input line 1
 input line 2
 input line 3
 END
</pre>
<p>Any string of characters can be used instead of &quot;END&quot;. The end marker must appear on a line of its own, without any preceding or following characters (not even spaces).</p>
<p>Note that the &quot;-&lt;&lt;&quot; syntax only applies to parameters used to upload local files (so-called &quot;FileIn&quot; parameters in the generator).</p> <h2>EXIT ON ERROR BEHAVIOUR</h2>
<p>By default, guestfish will ignore any errors when in interactive mode (ie. taking commands from a human over a tty), and will exit on the first error in non-interactive mode (scripts, commands given on the command line).</p>
<p>If you prefix a command with a <i>-</i> character, then that command will not cause guestfish to exit, even if that (one) command returns an error.</p> <h2>REMOTE CONTROL GUESTFISH OVER A SOCKET</h2>
<p>Guestfish can be remote-controlled over a socket. This is useful particularly in shell scripts where you want to make several different changes to a filesystem, but you don't want the overhead of starting up a guestfish process each time.</p>
<p>Start a guestfish server process using:</p>

<pre> eval &quot;`guestfish --listen`&quot;
</pre>
<p>and then send it commands by doing:</p>

<pre> guestfish --remote cmd [...]
</pre>
<p>To cause the server to exit, send it the exit command:</p>

<pre> guestfish --remote exit
</pre>
<p>Note that the server will normally exit if there is an error in a command. You can change this in the usual way. See section &quot;EXIT ON ERROR BEHAVIOUR&quot;.</p> <h3>CONTROLLING MULTIPLE GUESTFISH PROCESSES</h3>
<p>The &quot;eval&quot; statement sets the environment variable $GUESTFISH_PID, which is how the <i>--remote</i> option knows where to send the commands. You can have several guestfish listener processes running using:</p>

<pre> eval &quot;`guestfish --listen`&quot;
 pid1=$GUESTFISH_PID
 eval &quot;`guestfish --listen`&quot;
 pid2=$GUESTFISH_PID
 ...
 guestfish --remote=$pid1 cmd
 guestfish --remote=$pid2 cmd
</pre> <h3>REMOTE CONTROL AND CSH</h3>
<p>When using csh-like shells (csh, tcsh etc) you have to add the <i>--csh</i> option:</p>

<pre> eval &quot;`guestfish --listen --csh`&quot;
</pre> <h3>REMOTE CONTROL DETAILS</h3>
<p>Remote control happens over a Unix domain socket called <i>/tmp/.guestfish-$UID/socket-$PID</i>, where $UID is the effective user ID of the process, and $PID is the process ID of the server.</p>
<p>Guestfish client and server versions must match exactly.</p>
<p>Older versions of guestfish were vulnerable to CVE-2013-4419 (see &quot;CVE-2013-4419&quot; in <b>guestfs</b>(3)). This is fixed in the current version.</p> <h3>USING REMOTE CONTROL ROBUSTLY FROM SHELL SCRIPTS</h3>
<p>From Bash, you can use the following code which creates a guestfish instance, correctly quotes the command line, handles failure to start, and cleans up guestfish when the script exits:</p>

<pre> #!/bin/bash -
 
 set -e
 
 guestfish[0]=&quot;guestfish&quot;
 guestfish[1]=&quot;--listen&quot;
 guestfish[2]=&quot;--ro&quot;
 guestfish[3]=&quot;-a&quot;
 guestfish[4]=&quot;disk.img&quot;
 
 GUESTFISH_PID=
 eval $(&quot;${guestfish[@]}&quot;)
 if [ -z &quot;$GUESTFISH_PID&quot; ]; then
     echo &quot;error: guestfish didn't start up, see error messages above&quot;
     exit 1
 fi
 
 cleanup_guestfish ()
 {
     guestfish --remote -- exit &gt;/dev/null 2&gt;&amp;1 ||:
 }
 trap cleanup_guestfish EXIT ERR
 
 guestfish --remote -- run
 
 # ...
</pre> <h3>REMOTE CONTROL DOES NOT WORK WITH <i>-a</i> ETC. OPTIONS</h3>
<p>Options such as <i>-a</i>, <i>--add</i>, <i>-N</i>, <i>--new</i> etc don’t interact properly with remote support. They are processed locally, and not sent through to the remote guestfish. In particular this won't do what you expect:</p>

<pre> guestfish --remote --add disk.img
</pre>
<p>Don’t use these options. Use the equivalent commands instead, eg:</p>

<pre> guestfish --remote add-drive disk.img
</pre>
<p>or:</p>

<pre> guestfish --remote
 &gt;&lt;fs&gt; add disk.img
</pre> <h3>REMOTE CONTROL RUN COMMAND HANGING</h3>
<p>Using the &quot;run&quot; (or &quot;launch&quot;) command remotely in a command substitution context hangs, ie. don't do (note the backquotes):</p>

<pre> a=`guestfish --remote run`
</pre>
<p>Since the &quot;run&quot; command produces no output on stdout, this is not useful anyway. For further information see https://bugzilla.redhat.com/show_bug.cgi?id=592910.</p> <h2>PREPARED DISK IMAGES</h2>
<p>Use the <i>-N [filename=]type</i> or <i>--new [filename=]type</i> parameter to select one of a set of preformatted disk images that guestfish can make for you to save typing. This is particularly useful for testing purposes. This option is used instead of the <i>-a</i> option, and like <i>-a</i> can appear multiple times (and can be mixed with <i>-a</i>).</p>
<p>The new disk is called <i>test1.img</i> for the first <i>-N</i>, <i>test2.img</i> for the second and so on. Existing files in the current directory are <i>overwritten</i>. You can use a different filename by specifying &quot;filename=&quot; before the type (see examples below).</p>
<p>The type briefly describes how the disk should be sized, partitioned, how filesystem(s) should be created, and how content should be added. Optionally the type can be followed by extra parameters, separated by &quot;:&quot; (colon) characters. For example, <i>-N fs</i> creates a default 1G, sparsely-allocated disk, containing a single partition, with the partition formatted as ext2. <i>-N fs:ext4:2G</i> is the same, but for an ext4 filesystem on a 2GB disk instead.</p>
<p>Note that the prepared filesystem is not mounted. You would usually have to use the &quot;mount /dev/sda1 /&quot; command or add the <i>-m /dev/sda1</i> option.</p>
<p>If any <i>-N</i> or <i>--new</i> options are given, the libguestfs appliance is automatically launched.</p> <h3>EXAMPLES</h3>
<p>Create a 1G disk with an ext4-formatted partition, called <i>test1.img</i> in the current directory:</p>

<pre> guestfish -N fs:ext4
</pre>
<p>Create a 32MB disk with a VFAT-formatted partition, and mount it:</p>

<pre> guestfish -N fs:vfat:32M -m /dev/sda1
</pre>
<p>Create a blank 200MB disk:</p>

<pre> guestfish -N disk:200M
</pre>
<p>Create a blank 200MB disk called <i>blankdisk.img</i> (instead of <i>test1.img</i>):</p>

<pre> guestfish -N blankdisk.img=disk:200M
</pre> <h3><b>-N disk</b> - create a blank disk</h3>
<p>&quot;guestfish -N [<i>filename</i>=]disk[:<i>size</i>]&quot;</p>
<p>Create a blank disk, size 1G (by default).</p>
<p>The default size can be changed by supplying an optional parameter.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 size          1G            the size of the disk image
</pre> <h3><b>-N part</b> - create a partitioned disk</h3>
<p>&quot;guestfish -N [<i>filename</i>=]part[:<i>size</i>[:<i>partition</i>]]&quot;</p>
<p>Create a disk with a single partition. By default the size of the disk is 1G (the available space in the partition will be a tiny bit smaller) and the partition table will be MBR (old DOS-style).</p>
<p>These defaults can be changed by supplying optional parameters.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 size          1G            the size of the disk image
 partition     mbr           partition table type
</pre> <h3><b>-N fs</b> - create a filesystem</h3>
<p>&quot;guestfish -N [<i>filename</i>=]fs[:<i>filesystem</i>[:<i>size</i>[:<i>partition</i>]]]&quot;</p>
<p>Create a disk with a single partition, with the partition containing an empty filesystem. This defaults to creating a 1G disk (the available space in the filesystem will be a tiny bit smaller) with an MBR (old DOS-style) partition table and an ext2 filesystem.</p>
<p>These defaults can be changed by supplying optional parameters.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 filesystem    ext2          the type of filesystem to use
 size          1G            the size of the disk image
 partition     mbr           partition table type
</pre> <h3><b>-N lv</b> - create a disk with logical volume</h3>
<p>&quot;guestfish -N [<i>filename</i>=]lv[:<i>name</i>[:<i>size</i>[:<i>partition</i>]]]&quot;</p>
<p>Create a disk with a single partition, set up the partition as an LVM2 physical volume, and place a volume group and logical volume on there. This defaults to creating a 1G disk with the VG and LV called &quot;/dev/VG/LV&quot;. You can change the name of the VG and LV by supplying an alternate name as the first optional parameter.</p>
<p>Note this does not create a filesystem. Use 'lvfs' to do that.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 name          /dev/VG/LV    the name of the VG and LV to use
 size          1G            the size of the disk image
 partition     mbr           partition table type
</pre> <h3><b>-N lvfs</b> - create a disk with logical volume and filesystem</h3>
<p>&quot;guestfish -N [<i>filename</i>=]lvfs[:<i>name</i>[:<i>filesystem</i>[:<i>size</i>[:<i>partition</i>]]]]&quot;</p>
<p>Create a disk with a single partition, set up the partition as an LVM2 physical volume, and place a volume group and logical volume on there. Then format the LV with a filesystem. This defaults to creating a 1G disk with the VG and LV called &quot;/dev/VG/LV&quot;, with an ext2 filesystem.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 name          /dev/VG/LV    the name of the VG and LV to use
 filesystem    ext2          the type of filesystem to use
 size          1G            the size of the disk image
 partition     mbr           partition table type
</pre> <h3><b>-N bootroot</b> - create a boot and root filesystem</h3>
<p>&quot;guestfish -N [<i>filename</i>=]bootroot[:<i>bootfs</i>[:<i>rootfs</i>[:<i>size</i>[:<i>bootsize</i>[:<i>partition</i>]]]]]&quot;</p>
<p>Create a disk with two partitions, for boot and root filesystem. Format the two filesystems independently. There are several optional parameters which control the exact layout and filesystem types.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 bootfs        ext2          the type of filesystem to use for boot
 rootfs        ext2          the type of filesystem to use for root
 size          1G            the size of the disk image
 bootsize      128M          the size of the boot filesystem
 partition     mbr           partition table type
</pre> <h3><b>-N bootrootlv</b> - create a boot and root filesystem using LVM</h3>
<p>&quot;guestfish -N [<i>filename</i>=]bootrootlv[:<i>name</i>[:<i>bootfs</i>[:<i>rootfs</i>[:<i>size</i>[:<i>bootsize</i>[:<i>partition</i>]]]]]]&quot;</p>
<p>This is the same as &quot;bootroot&quot; but the root filesystem (only) is placed on a logical volume, named by default &quot;/dev/VG/LV&quot;. There are several optional parameters which control the exact layout.</p>
<p>The optional parameters are:</p>

<pre> Name          Default value
 name          /dev/VG/LV    the name of the VG and LV for root
 bootfs        ext2          the type of filesystem to use for boot
 rootfs        ext2          the type of filesystem to use for root
 size          1G            the size of the disk image
 bootsize      128M          the size of the boot filesystem
 partition     mbr           partition table type
</pre> <h2>ADDING REMOTE STORAGE</h2>
<p><i>For API-level documentation on this topic, see</i> <i>&quot;guestfs_add_drive_opts&quot; in </i><b><i>guestfs</i></b><i>(3) and</i> <i>&quot;REMOTE STORAGE&quot; in </i><b><i>guestfs</i></b><i>(3)</i>.</p>
<p>On the command line, you can use the <i>-a</i> option to add network block devices using a URI-style format, for example:</p>

<pre> guestfish -a ssh://root@example.com/disk.img
</pre>
<p>URIs <i>cannot</i> be used with the &quot;add&quot; command. The equivalent command using the API directly is:</p>

<pre> &gt;&lt;fs&gt; add /disk.img protocol:ssh server:tcp:example.com username:root
</pre>
<p>The possible <i>-a URI</i> formats are described below.</p> <h3><b>-a disk.img</b></h3> <h3><b>-a file:///path/to/disk.img</b></h3>
<p>Add the local disk image (or device) called <i>disk.img</i>.</p> <h3><b>-a ftp://[user@]example.com[:port]/disk.img</b></h3> <h3><b>-a ftps://[user@]example.com[:port]/disk.img</b></h3> <h3><b>-a http://[user@]example.com[:port]/disk.img</b></h3> <h3><b>-a https://[user@]example.com[:port]/disk.img</b></h3>
<p>Add a disk located on a remote FTP or HTTP server.</p>
<p>The equivalent API command would be:</p>

<pre> &gt;&lt;fs&gt; add /disk.img protocol:(ftp|...) server:tcp:example.com
</pre> <h3><b>-a iscsi://example.com[:port]/target-iqn-name[/lun]</b></h3>
<p>Add a disk located on an iSCSI server.</p>
<p>The equivalent API command would be:</p>

<pre> &gt;&lt;fs&gt; add target-iqn-name/lun protocol:iscsi server:tcp:example.com
</pre> <h3><b>-a nbd://example.com[:port]</b></h3> <h3><b>-a nbd://example.com[:port]/exportname</b></h3> <h3><b>-a nbd://?socket=/socket</b></h3> <h3><b>-a nbd:///exportname?socket=/socket</b></h3>
<p>Add a disk located on Network Block Device (nbd) storage.</p>
<p>The <i>exportname</i> part of the URI specifies an NBD export name, but is usually left empty.</p>
<p>The optional <i>?socket</i> parameter can be used to specify a Unix domain socket that we talk to the NBD server over. Note that you cannot mix server name (ie. TCP/IP) and socket path.</p>
<p>The equivalent API command would be (no export name):</p>

<pre> &gt;&lt;fs&gt; add &quot;&quot; protocol:nbd server:[tcp:example.com|unix:/socket]
</pre> <h3><b>-a rbd:///pool/disk</b></h3> <h3><b>-a rbd://example.com[:port]/pool/disk</b></h3>
<p>Add a disk image located on a Ceph (RBD/librbd) storage volume.</p>
<p>Although libguestfs and Ceph supports multiple servers, only a single server can be specified when using this URI syntax.</p>
<p>The equivalent API command would be:</p>

<pre> &gt;&lt;fs&gt; add pool/disk protocol:rbd server:tcp:example.com:port
</pre> <h3><b>-a ssh://[user@]example.com[:port]/disk.img</b></h3>
<p>Add a disk image located on a remote server, accessed using the Secure Shell (ssh) SFTP protocol. SFTP is supported out of the box by all major SSH servers.</p>
<p>The equivalent API command would be:</p>

<pre> &gt;&lt;fs&gt; add /disk protocol:ssh server:tcp:example.com [username:user]
</pre>
<p>Note that the URIs follow the syntax of RFC 3986: in particular, there are restrictions on the allowed characters for the various components of the URI. Characters such as &quot;:&quot;, &quot;@&quot;, and &quot;/&quot; <b>must</b> be percent-encoded:</p>

<pre> $ guestfish -a ssh://user:pass%40word@example.com/disk.img
</pre>
<p>In this case, the password is &quot;pass@word&quot;.</p> <h2>PROGRESS BARS</h2>
<p>Some (not all) long-running commands send progress notification messages as they are running. Guestfish turns these messages into progress bars.</p>
<p>When a command that supports progress bars takes longer than two seconds to run, and if progress bars are enabled, then you will see one appearing below the command:</p>

<pre> &gt;&lt;fs&gt; copy-size /large-file /another-file 2048M
 / 10% [#####-----------------------------------------] 00:30
</pre>
<p>The spinner on the left hand side moves round once for every progress notification received from the backend. This is a (reasonably) golden assurance that the command is &quot;doing something&quot; even if the progress bar is not moving, because the command is able to send the progress notifications. When the bar reaches 100% and the command finishes, the spinner disappears.</p>
<p>Progress bars are enabled by default when guestfish is used interactively. You can enable them even for non-interactive modes using <i>--progress-bars</i>, and you can disable them completely using <i>--no-progress-bars</i>.</p> <h2>PROMPT</h2>
<p>You can change or add colours to the default prompt (&quot;&gt;&lt;fs&gt;&quot;) by setting the &quot;GUESTFISH_PS1&quot; environment variable. A second string (&quot;GUESTFISH_OUTPUT&quot;) is printed after the command has been entered and before the output, allowing you to control the colour of the output. A third string (&quot;GUESTFISH_INIT&quot;) is printed before the welcome message, allowing you to control the colour of that message. A fourth string (&quot;GUESTFISH_RESTORE&quot;) is printed before guestfish exits.</p>
<p>A simple prompt can be set by setting &quot;GUESTFISH_PS1&quot; to an alternate string:</p>

<pre> $ GUESTFISH_PS1='(type a command) '
 $ export GUESTFISH_PS1
 $ guestfish
 [...]
 (type a command) ▂
</pre>
<p>You can also use special escape sequences, as described in the table below:</p>
<dl> 
<dt>\\</dt> 
<dd>A literal backslash character.</dd> 
<dt>\[</dt> 
 
<dt>\]</dt> 
<dd>(These should only be used in &quot;GUESTFISH_PS1&quot;.) <p>Place non-printing characters (eg. terminal control codes for colours) between &quot;\[...\]&quot;. What this does it to tell the <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) library that it should treat this subsequence as zero-width, so that command-line redisplay, editing etc works.</p> </dd> 
<dt>\a</dt> 
<dd>A bell character.</dd> 
<dt>\e</dt> 
<dd>An ASCII ESC (escape) character.</dd> 
<dt>\n</dt> 
<dd>A newline.</dd> 
<dt>\r</dt> 
<dd>A carriage return.</dd> 
<dt>\NNN</dt> 
<dd>The ASCII character whose code is the octal value NNN.</dd> 
<dt>\xNN</dt> 
<dd>The ASCII character whose code is the hex value NN.</dd>
</dl> <h3>EXAMPLES OF PROMPTS</h3>
<p>Note that these examples require a terminal that supports ANSI escape codes.</p>
<ul> <li>   <pre> GUESTFISH_PS1='\[\e[1;30m\]&gt;&lt;fs&gt;\[\e[0;30m\] '
    </pre> <p>A bold black version of the ordinary prompt.</p> </li> <li>   <pre> GUESTFISH_PS1='\[\e[1;32m\]&gt;&lt;fs&gt;\[\e[0;31m\] '
 GUESTFISH_OUTPUT='\e[0m'
 GUESTFISH_RESTORE=&quot;$GUESTFISH_OUTPUT&quot;
 GUESTFISH_INIT='\e[1;34m'
    </pre> <p>Blue welcome text, green prompt, red commands, black command output.</p> </li>
</ul> <h2>WINDOWS 8</h2>
<p>Windows 8 &quot;fast startup&quot; can prevent guestfish from mounting NTFS partitions. See &quot;WINDOWS HIBERNATION AND WINDOWS 8 FAST STARTUP&quot; in <b>guestfs</b>(3).</p> <h2>GUESTFISH COMMANDS</h2>
<p>The commands in this section are guestfish convenience commands, in other words, they are not part of the <b>guestfs</b>(3) API.</p> <h3>help</h3>
<pre> help
 help cmd
 help -l|--list
</pre>
<p>Without any parameter, this provides general help.</p>
<p>With a &quot;cmd&quot; parameter, this displays detailed help for that command.</p>
<p>With <i>-l</i> or <i>--list</i>, this list all commands.</p> <h3>exit</h3> <h3>quit</h3>
<p>This exits guestfish. You can also use &quot;^D&quot; key.</p> <h3>alloc</h3> <h3>allocate</h3>
<pre> alloc filename size
</pre>
<p>This creates an empty (zeroed) file of the given size, and then adds so it can be further examined.</p>
<p>For more advanced image creation, see &quot;disk-create&quot;.</p>
<p>Size can be specified using standard suffixes, eg. &quot;1M&quot;.</p>
<p>To create a sparse file, use &quot;sparse&quot; instead. To create a prepared disk image, see &quot;PREPARED DISK IMAGES&quot;.</p> <h3>copy-in</h3>
<pre> copy-in local [local ...] /remotedir
</pre>
<p>&quot;copy-in&quot; copies local files or directories recursively into the disk image, placing them in the directory called <i>/remotedir</i> (which must exist). This guestfish meta-command turns into a sequence of &quot;tar-in&quot; and other commands as necessary.</p>
<p>Multiple local files and directories can be specified, but the last parameter must always be a remote directory. Wildcards cannot be used.</p> <h3>copy-out</h3>
<pre> copy-out remote [remote ...] localdir
</pre>
<p>&quot;copy-out&quot; copies remote files or directories recursively out of the disk image, placing them on the host disk in a local directory called &quot;localdir&quot; (which must exist). This guestfish meta-command turns into a sequence of &quot;download&quot;, &quot;tar-out&quot; and other commands as necessary.</p>
<p>Multiple remote files and directories can be specified, but the last parameter must always be a local directory. To download to the current directory, use &quot;.&quot; as in:</p>

<pre> copy-out /home .
</pre>
<p>Wildcards cannot be used in the ordinary command, but you can use them with the help of &quot;glob&quot; like this:</p>

<pre> glob copy-out /home/* .
</pre> <h3>delete-event</h3>
<pre> delete-event name
</pre>
<p>Delete the event handler which was previously registered as &quot;name&quot;. If multiple event handlers were registered with the same name, they are all deleted.</p>
<p>See also the guestfish commands &quot;event&quot; and &quot;list-events&quot;.</p> <h3>display</h3>
<pre> display filename
</pre>
<p>Use &quot;display&quot; (a graphical display program) to display an image file. It downloads the file, and runs &quot;display&quot; on it.</p>
<p>To use an alternative program, set the &quot;GUESTFISH_DISPLAY_IMAGE&quot; environment variable. For example to use the GNOME display program:</p>

<pre> export GUESTFISH_DISPLAY_IMAGE=eog
</pre>
<p>See also <b><a href="/docs/linux/man/1-display/">display</a></b>(1).</p> <h3>echo</h3>
<pre> echo [params ...]
</pre>
<p>This echos the parameters to the terminal.</p> <h3>edit</h3> <h3>vi</h3> <h3>emacs</h3>
<pre> edit filename
</pre>
<p>This is used to edit a file. It downloads the file, edits it locally using your editor, then uploads the result.</p>
<p>The editor is $EDITOR. However if you use the alternate commands &quot;vi&quot; or &quot;emacs&quot; you will get those corresponding editors.</p> <h3>event</h3>
<pre> event name eventset &quot;shell script ...&quot;
</pre>
<p>Register a shell script fragment which is executed when an event is raised. See &quot;guestfs_set_event_callback&quot; in <b>guestfs</b>(3) for a discussion of the event API in libguestfs.</p>
<p>The &quot;name&quot; parameter is a name that you give to this event handler. It can be any string (even the empty string) and is simply there so you can delete the handler using the guestfish &quot;delete-event&quot; command.</p>
<p>The &quot;eventset&quot; parameter is a comma-separated list of one or more events, for example &quot;close&quot; or &quot;close,trace&quot;. The special value &quot;*&quot; means all events.</p>
<p>The third and final parameter is the shell script fragment (or any external command) that is executed when any of the events in the eventset occurs. It is executed using &quot;$SHELL -c&quot;, or if $SHELL is not set then <i>/bin/sh -c</i>.</p>
<p>The shell script fragment receives callback parameters as arguments $1, $2 etc. The actual event that was called is available in the environment variable $EVENT.</p>

<pre> event &quot;&quot; close &quot;echo closed&quot;
 event messages appliance,library,trace &quot;echo $@&quot;
 event &quot;&quot; progress &quot;echo progress: $3/$4&quot;
 event &quot;&quot; * &quot;echo $EVENT $@&quot;
</pre>
<p>See also the guestfish commands &quot;delete-event&quot; and &quot;list-events&quot;.</p> <h3>glob</h3>
<pre> glob command args...
</pre>
<p>Expand wildcards in any paths in the args list, and run &quot;command&quot; repeatedly on each matching path.</p>
<p>See &quot;WILDCARDS AND GLOBBING&quot;.</p> <h3>hexedit</h3>
<pre> hexedit &lt;filename|device&gt;
 hexedit &lt;filename|device&gt; &lt;max&gt;
 hexedit &lt;filename|device&gt; &lt;start&gt; &lt;max&gt;
</pre>
<p>Use hexedit (a hex editor) to edit all or part of a binary file or block device.</p>
<p>This command works by downloading potentially the whole file or device, editing it locally, then uploading it. If the file or device is large, you have to specify which part you wish to edit by using &quot;max&quot; and/or &quot;start&quot; &quot;max&quot; parameters. &quot;start&quot; and &quot;max&quot; are specified in bytes, with the usual modifiers allowed such as &quot;1M&quot; (1 megabyte).</p>
<p>For example to edit the first few sectors of a disk you might do:</p>

<pre> hexedit /dev/sda 1M
</pre>
<p>which would allow you to edit anywhere within the first megabyte of the disk.</p>
<p>To edit the superblock of an ext2 filesystem on <i>/dev/sda1</i>, do:</p>

<pre> hexedit /dev/sda1 0x400 0x400
</pre>
<p>(assuming the superblock is in the standard location).</p>
<p>This command requires the external <b><a href="/docs/linux/man/1-hexedit/">hexedit</a></b>(1) program. You can specify another program to use by setting the &quot;HEXEDITOR&quot; environment variable.</p>
<p>See also &quot;hexdump&quot;.</p> <h3>lcd</h3>
<pre> lcd directory
</pre>
<p>Change the local directory, ie. the current directory of guestfish itself.</p>
<p>Note that &quot;!cd&quot; won't do what you might expect.</p> <h3>list-events</h3>
<pre> list-events
</pre>
<p>List the event handlers registered using the guestfish &quot;event&quot; command.</p> <h3>man</h3> <h3>manual</h3>
<pre>  man
</pre>
<p>Opens the manual page for guestfish.</p> <h3>more</h3> <h3>less</h3>
<pre> more filename
 less filename
</pre>
<p>This is used to view a file.</p>
<p>The default viewer is $PAGER. However if you use the alternate command &quot;less&quot; you will get the &quot;less&quot; command specifically.</p> <h3>not</h3>
<pre> not command [args...]
</pre>
<p>This runs an existing guestfish command and negates the exit code, so if the command fails, then &quot;not command&quot; succeeds.</p>
<p>Note this doesn't reverse the sense of commands which return booleans. (eg. &quot;not exists /foo&quot; doesn't do what you think).</p>
<p>For example &quot;not cat /foo&quot; will check that the file does not exist.</p> <h3>reopen</h3>
<pre>  reopen
</pre>
<p>Close and reopen the libguestfs handle. It is not necessary to use this normally, because the handle is closed properly when guestfish exits. However this is occasionally useful for testing.</p> <h3>setenv</h3>
<pre>  setenv VAR value
</pre>
<p>Set the environment variable &quot;VAR&quot; to the string &quot;value&quot;.</p>
<p>To print the value of an environment variable use a shell command such as:</p>

<pre> !echo $VAR
</pre> <h3>sparse</h3>
<pre> sparse filename size
</pre>
<p>This creates an empty sparse file of the given size, and then adds so it can be further examined.</p>
<p>In all respects it works the same as the &quot;alloc&quot; command, except that the image file is allocated sparsely, which means that disk blocks are not assigned to the file until they are needed. Sparse disk files only use space when written to, but they are slower and there is a danger you could run out of real disk space during a write operation.</p>
<p>For more advanced image creation, see &quot;disk-create&quot;.</p>
<p>Size can be specified using standard suffixes, eg. &quot;1M&quot;.</p>
<p>See also the guestfish &quot;scratch&quot; command.</p> <h3>supported</h3>
<pre> supported
</pre>
<p>This command returns a list of the optional groups known to the daemon, and indicates which ones are supported by this build of the libguestfs appliance.</p>
<p>See also &quot;AVAILABILITY&quot; in <b>guestfs</b>(3).</p> <h3>time</h3>
<pre> time command args...
</pre>
<p>Run the command as usual, but print the elapsed time afterwards. This can be useful for benchmarking operations.</p> <h3>unsetenv</h3>
<pre>  unsetenv VAR
</pre>
<p>Remove &quot;VAR&quot; from the environment.</p> <h2>COMMANDS</h2> <h3>acl-delete-def-file</h3>
<pre> acl-delete-def-file dir
</pre>
<p>This function deletes the default POSIX Access Control List (ACL) attached to directory &quot;dir&quot;.</p>
<p>This command depends on the feature &quot;acl&quot;. See also &quot;feature-available&quot;.</p> <h3>acl-get-file</h3>
<pre> acl-get-file path acltype
</pre>
<p>This function returns the POSIX Access Control List (ACL) attached to &quot;path&quot;. The ACL is returned in &quot;long text form&quot; (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)).</p>
<p>The &quot;acltype&quot; parameter may be:</p>
<dl> 
<dt>&quot;access&quot;</dt> 
<dd>Return the ordinary (access) ACL for any file, directory or other filesystem object.</dd> 
<dt>&quot;default&quot;</dt> 
<dd>Return the default ACL. Normally this only makes sense if &quot;path&quot; is a directory.</dd>
</dl>
<p>This command depends on the feature &quot;acl&quot;. See also &quot;feature-available&quot;.</p> <h3>acl-set-file</h3>
<pre> acl-set-file path acltype acl
</pre>
<p>This function sets the POSIX Access Control List (ACL) attached to &quot;path&quot;.</p>
<p>The &quot;acltype&quot; parameter may be:</p>
<dl> 
<dt>&quot;access&quot;</dt> 
<dd>Set the ordinary (access) ACL for any file, directory or other filesystem object.</dd> 
<dt>&quot;default&quot;</dt> 
<dd>Set the default ACL. Normally this only makes sense if &quot;path&quot; is a directory.</dd>
</dl>
<p>The &quot;acl&quot; parameter is the new ACL in either &quot;long text form&quot; or &quot;short text form&quot; (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)). The new ACL completely replaces any previous ACL on the file. The ACL must contain the full Unix permissions (eg. &quot;u::rwx,g::rx,o::rx&quot;).</p>
<p>If you are specifying individual users or groups, then the mask field is also required (eg. &quot;m::rwx&quot;), followed by the &quot;u:<i>ID</i>:...&quot; and/or &quot;g:<i>ID</i>:...&quot; field(s). A full ACL string might therefore look like this:</p>

<pre> u::rwx,g::rwx,o::rwx,m::rwx,u:500:rwx,g:500:rwx
 \ Unix permissions / \mask/ \      ACL        /
</pre>
<p>You should use numeric UIDs and GIDs. To map usernames and groupnames to the correct numeric ID in the context of the guest, use the Augeas functions (see &quot;aug-init&quot;).</p>
<p>This command depends on the feature &quot;acl&quot;. See also &quot;feature-available&quot;.</p> <h3>add-cdrom</h3>
<pre> add-cdrom filename
</pre>
<p>This function adds a virtual CD-ROM disk image to the guest.</p>
<p>The image is added as read-only drive, so this function is equivalent of &quot;add-drive-ro&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;add-drive-ro&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>add-domain</h3> <h3>domain</h3>
<pre> add-domain dom [libvirturi:..] [readonly:true|false] [iface:..] [live:true|false] [allowuuid:true|false] [readonlydisk:..] [cachemode:..] [discard:..] [copyonread:true|false]
</pre>
<p>This function adds the disk(s) attached to the named libvirt domain &quot;dom&quot;. It works by connecting to libvirt, requesting the domain and domain XML from libvirt, parsing it for disks, and calling &quot;add-drive-opts&quot; on each one.</p>
<p>The number of disks added is returned. This operation is atomic: if an error is returned, then no disks are added.</p>
<p>This function does some minimal checks to make sure the libvirt domain is not running (unless &quot;readonly&quot; is true). In a future version we will try to acquire the libvirt lock on each disk.</p>
<p>Disks must be accessible locally. This often means that adding disks from a remote libvirt connection (see https://libvirt.org/remote.html) will fail unless those disks are accessible via the same device path locally too.</p>
<p>The optional &quot;libvirturi&quot; parameter sets the libvirt URI (see https://libvirt.org/uri.html). If this is not set then we connect to the default libvirt URI (or one set through an environment variable, see the libvirt documentation for full details).</p>
<p>The optional &quot;live&quot; flag is ignored in libguestfs ≥ 1.48.</p>
<p>If the &quot;allowuuid&quot; flag is true (default is false) then a UUID <i>may</i> be passed instead of the domain name. The &quot;dom&quot; string is treated as a UUID first and looked up, and if that lookup fails then we treat &quot;dom&quot; as a name as usual.</p>
<p>The optional &quot;readonlydisk&quot; parameter controls what we do for disks which are marked &lt;readonly/&gt; in the libvirt XML. Possible values are:</p>
<dl> 
<dt>readonlydisk = &quot;error&quot;</dt> 
<dd>If &quot;readonly&quot; is false: <p>The whole call is aborted with an error if any disk with the &lt;readonly/&gt; flag is found.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;read&quot;</dt> 
<dd>If &quot;readonly&quot; is false: <p>Disks with the &lt;readonly/&gt; flag are added read-only. Other disks are added read/write.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;write&quot; (default)</dt> 
<dd>If &quot;readonly&quot; is false: <p>Disks with the &lt;readonly/&gt; flag are added read/write.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;ignore&quot;</dt> 
<dd>If &quot;readonly&quot; is true or false: <p>Disks with the &lt;readonly/&gt; flag are skipped.</p> </dd>
</dl>
<p>If present, the value of &quot;logical_block_size&quot; attribute of &lt;blockio/&gt; tag in libvirt XML will be passed as &quot;blocksize&quot; parameter to &quot;add-drive-opts&quot;.</p>
<p>The other optional parameters are passed directly through to &quot;add-drive-opts&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>add-drive</h3> <h3>add</h3> <h3>add-drive-opts</h3>
<pre> add-drive filename [readonly:true|false] [format:..] [iface:..] [name:..] [label:..] [protocol:..] [server:..] [username:..] [secret:..] [cachemode:..] [discard:..] [copyonread:true|false] [blocksize:N]
</pre>
<p>This function adds a disk image called <i>filename</i> to the handle. <i>filename</i> may be a regular host file or a host device.</p>
<p>When this function is called before &quot;launch&quot; (the usual case) then the first time you call this function, the disk appears in the API as <i>/dev/sda</i>, the second time as <i>/dev/sdb</i>, and so on.</p>
<p>You don't necessarily need to be root when using libguestfs. However you obviously do need sufficient permissions to access the filename for whatever operations you want to perform (ie. read access if you just want to read the image or write access if you want to modify the image).</p>
<p>This call checks that <i>filename</i> exists.</p>
<p><i>filename</i> may be the special string &quot;/dev/null&quot;. See &quot;NULL DISKS&quot; in <b>guestfs</b>(3).</p>
<p>The optional arguments are:</p>
<dl> 
<dt>&quot;readonly&quot;</dt> 
<dd>If true then the image is treated as read-only. Writes are still allowed, but they are stored in a temporary snapshot overlay which is discarded at the end. The disk that you add is not modified.</dd> 
<dt>&quot;format&quot;</dt> 
<dd>This forces the image format. If you omit this (or use &quot;add-drive&quot; or &quot;add-drive-ro&quot;) then the format is automatically detected. Possible formats include &quot;raw&quot; and &quot;qcow2&quot;. <p>Automatic detection of the format opens you up to a potential security hole when dealing with untrusted raw-format images. See CVE-2010-3851 and RHBZ#642934. Specifying the format closes this security hole.</p> </dd> 
<dt>&quot;iface&quot;</dt> 
<dd>This rarely-used option lets you emulate the behaviour of the deprecated &quot;add-drive-with-if&quot; call (q.v.)</dd> 
<dt>&quot;name&quot;</dt> 
<dd>This field used to be passed as a hint for guest inspection, but it is no longer used.</dd> 
<dt>&quot;label&quot;</dt> 
<dd>Give the disk a label. The label should be a unique, short string using <i>only</i> ASCII characters &quot;[a-zA-Z]&quot;. As well as its usual name in the API (such as <i>/dev/sda</i>), the drive will also be named <i>/dev/disk/guestfs/label</i>. <p>See &quot;DISK LABELS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>&quot;protocol&quot;</dt> 
<dd>The optional protocol argument can be used to select an alternate source protocol. <p>See also: &quot;REMOTE STORAGE&quot; in <b>guestfs</b>(3).</p> </dd>
</dl> <dl> 
<dt>&quot;protocol = &quot;file&quot;&quot;</dt> 
<dd><i>filename</i> is interpreted as a local file or device. This is the default if the optional protocol parameter is omitted.</dd> 
<dt>&quot;protocol = &quot;ftp&quot;|&quot;ftps&quot;|&quot;http&quot;|&quot;https&quot;&quot;</dt> 
<dd>Connect to a remote FTP or HTTP server. The &quot;server&quot; parameter must also be supplied - see below. <p>See also: &quot;FTP AND HTTP&quot; in <b>guestfs</b>(3)</p> </dd> 
<dt>&quot;protocol = &quot;iscsi&quot;&quot;</dt> 
<dd>Connect to the iSCSI server. The &quot;server&quot; parameter must also be supplied - see below. The &quot;username&quot; parameter may be supplied. See below. The &quot;secret&quot; parameter may be supplied. See below. <p>See also: &quot;ISCSI&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>&quot;protocol = &quot;nbd&quot;&quot;</dt> 
<dd>Connect to the Network Block Device server. The &quot;server&quot; parameter must also be supplied - see below. <p>See also: &quot;NETWORK BLOCK DEVICE&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>&quot;protocol = &quot;rbd&quot;&quot;</dt> 
<dd>Connect to the Ceph (librbd/RBD) server. The &quot;server&quot; parameter must also be supplied - see below. The &quot;username&quot; parameter may be supplied. See below. The &quot;secret&quot; parameter may be supplied. See below. <p>See also: &quot;CEPH&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>&quot;protocol = &quot;ssh&quot;&quot;</dt> 
<dd>Connect to the Secure Shell (ssh) server. <p>The &quot;server&quot; parameter must be supplied. The &quot;username&quot; parameter may be supplied. See below.</p> <p>See also: &quot;SSH&quot; in <b>guestfs</b>(3).</p> </dd>
</dl> 
<dl> 
<dt>&quot;server&quot;</dt> 
<dd>For protocols which require access to a remote server, this is a list of server(s).  <pre> Protocol       Number of servers required
 --------       --------------------------
 file           List must be empty or param not used at all
 ftp|ftps|http|https  Exactly one
 iscsi          Exactly one
 nbd            Exactly one
 rbd            Zero or more
 ssh            Exactly one
    </pre> <p>Each list element is a string specifying a server. The string must be in one of the following formats:</p>  <pre> hostname
 hostname:port
 tcp:hostname
 tcp:hostname:port
 unix:/path/to/socket
    </pre> <p>If the port number is omitted, then the standard port number for the protocol is used (see <i>/etc/services</i>).</p> </dd> 
<dt>&quot;username&quot;</dt> 
<dd>For the &quot;ftp&quot;, &quot;ftps&quot;, &quot;http&quot;, &quot;https&quot;, &quot;iscsi&quot;, &quot;rbd&quot; and &quot;ssh&quot; protocols, this specifies the remote username. <p>If not given, then the local username is used for &quot;ssh&quot;, and no authentication is attempted for ceph. But note this sometimes may give unexpected results, for example if using the libvirt backend and if the libvirt backend is configured to start the qemu appliance as a special user such as &quot;qemu.qemu&quot;. If in doubt, specify the remote username you want.</p> </dd> 
<dt>&quot;secret&quot;</dt> 
<dd>For the &quot;rbd&quot; protocol only, this specifies the ‘secret’ to use when connecting to the remote device. It must be base64 encoded. <p>If not given, then a secret matching the given username will be looked up in the default keychain locations, or if no username is given, then no authentication will be used.</p> </dd> 
<dt>&quot;cachemode&quot;</dt> 
<dd>Choose whether or not libguestfs will obey sync operations (safe but slow) or not (unsafe but fast). The possible values for this string are:</dd>
</dl> <dl> 
<dt>&quot;cachemode = &quot;writeback&quot;&quot;</dt> 
<dd>This is the default. <p>Write operations in the API do not return until a <b><a href="/docs/linux/man/2-write/">write</a></b>(2) call has completed in the host [but note this does not imply that anything gets written to disk].</p> <p>Sync operations in the API, including implicit syncs caused by filesystem journalling, will not return until an <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) call has completed in the host, indicating that data has been committed to disk.</p> </dd> 
<dt>&quot;cachemode = &quot;unsafe&quot;&quot;</dt> 
<dd>In this mode, there are no guarantees. Libguestfs may cache anything and ignore sync requests. This is suitable only for scratch or temporary disks.</dd>
</dl> 
<dl> 
<dt>&quot;discard&quot;</dt> 
<dd>Enable or disable discard (a.k.a. trim or unmap) support on this drive. If enabled, operations such as &quot;fstrim&quot; will be able to discard / make thin / punch holes in the underlying host file or device. <p>Possible discard settings are:</p> </dd>
</dl> <dl> 
<dt>&quot;discard = &quot;disable&quot;&quot;</dt> 
<dd>Disable discard support. This is the default.</dd> 
<dt>&quot;discard = &quot;enable&quot;&quot;</dt> 
<dd>Enable discard support. Fail if discard is not possible.</dd> 
<dt>&quot;discard = &quot;besteffort&quot;&quot;</dt> 
<dd>Enable discard support if possible, but don't fail if it is not supported. <p>Since not all backends and not all underlying systems support discard, this is a good choice if you want to use discard if possible, but don't mind if it doesn't work.</p> </dd>
</dl> 
<dl> 
<dt>&quot;copyonread&quot;</dt> 
<dd>The boolean parameter &quot;copyonread&quot; enables copy-on-read support. This only affects disk formats which have backing files, and causes reads to be stored in the overlay layer, speeding up multiple reads of the same area of disk. <p>The default is false.</p> </dd> 
<dt>&quot;blocksize&quot;</dt> 
<dd>This parameter sets the sector size of the disk. Possible values are 512 (the default if the parameter is omitted) or 4096. Use 4096 when handling an &quot;Advanced Format&quot; disk that uses 4K sector size (https://en.wikipedia.org/wiki/Advanced_Format). <p>Only a subset of the backends support this parameter (currently only the libvirt and direct backends do).</p> </dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>add-drive-ro</h3> <h3>add-ro</h3>
<pre> add-drive-ro filename
</pre>
<p>This function is the equivalent of calling &quot;add-drive-opts&quot; with the optional parameter &quot;GUESTFS_ADD_DRIVE_OPTS_READONLY&quot; set to 1, so the disk is added read-only, with the format being detected automatically.</p> <h3>add-drive-ro-with-if</h3>
<pre> add-drive-ro-with-if filename iface
</pre>
<p>This is the same as &quot;add-drive-ro&quot; but it allows you to specify the QEMU interface emulation to use at run time. Both the direct and the libvirt backends ignore &quot;iface&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;add-drive&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>add-drive-scratch</h3> <h3>scratch</h3>
<pre> add-drive-scratch size [name:..] [label:..] [blocksize:N]
</pre>
<p>This command adds a temporary scratch drive to the handle. The &quot;size&quot; parameter is the virtual size (in bytes). The scratch drive is blank initially (all reads return zeroes until you start writing to it). The drive is deleted when the handle is closed.</p>
<p>The optional arguments &quot;name&quot;, &quot;label&quot; and &quot;blocksize&quot; are passed through to &quot;add-drive-opts&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>add-drive-with-if</h3>
<pre> add-drive-with-if filename iface
</pre>
<p>This is the same as &quot;add-drive&quot; but it allows you to specify the QEMU interface emulation to use at run time. Both the direct and the libvirt backends ignore &quot;iface&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;add-drive&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>aug-clear</h3>
<pre> aug-clear augpath
</pre>
<p>Set the value associated with &quot;path&quot; to &quot;NULL&quot;. This is the same as the <b><a href="/docs/linux/man/1-augtool/">augtool</a></b>(1) &quot;clear&quot; command.</p> <h3>aug-close</h3>
<pre> aug-close
</pre>
<p>Close the current Augeas handle and free up any resources used by it. After calling this, you have to call &quot;aug-init&quot; again before you can use any other Augeas functions.</p> <h3>aug-defnode</h3>
<pre> aug-defnode name expr val
</pre>
<p>Defines a variable &quot;name&quot; whose value is the result of evaluating &quot;expr&quot;.</p>
<p>If &quot;expr&quot; evaluates to an empty nodeset, a node is created, equivalent to calling &quot;aug-set&quot; &quot;expr&quot;, &quot;val&quot;. &quot;name&quot; will be the nodeset containing that single node.</p>
<p>On success this returns a pair containing the number of nodes in the nodeset, and a boolean flag if a node was created.</p> <h3>aug-defvar</h3>
<pre> aug-defvar name expr
</pre>
<p>Defines an Augeas variable &quot;name&quot; whose value is the result of evaluating &quot;expr&quot;. If &quot;expr&quot; is NULL, then &quot;name&quot; is undefined.</p>
<p>On success this returns the number of nodes in &quot;expr&quot;, or 0 if &quot;expr&quot; evaluates to something which is not a nodeset.</p> <h3>aug-get</h3>
<pre> aug-get augpath
</pre>
<p>Look up the value associated with &quot;path&quot;. If &quot;path&quot; matches exactly one node, the &quot;value&quot; is returned.</p> <h3>aug-init</h3>
<pre> aug-init root flags
</pre>
<p>Create a new Augeas handle for editing configuration files. If there was any previous Augeas handle associated with this guestfs session, then it is closed.</p>
<p>You must call this before using any other &quot;aug-*&quot; commands.</p>
<p>&quot;root&quot; is the filesystem root. &quot;root&quot; must not be NULL, use <i>/</i> instead.</p>
<p>The flags are the same as the flags defined in &lt;augeas.h&gt;, the logical <i>or</i> of the following integers:</p>
<dl> 
<dt>&quot;AUG_SAVE_BACKUP&quot; = 1</dt> 
<dd>Keep the original file with a &quot;.augsave&quot; extension.</dd> 
<dt>&quot;AUG_SAVE_NEWFILE&quot; = 2</dt> 
<dd>Save changes into a file with extension &quot;.augnew&quot;, and do not overwrite original. Overrides &quot;AUG_SAVE_BACKUP&quot;.</dd> 
<dt>&quot;AUG_TYPE_CHECK&quot; = 4</dt> 
<dd>Typecheck lenses. <p>This option is only useful when debugging Augeas lenses. Use of this option may require additional memory for the libguestfs appliance. You may need to set the &quot;LIBGUESTFS_MEMSIZE&quot; environment variable or call &quot;set-memsize&quot;.</p> </dd> 
<dt>&quot;AUG_NO_STDINC&quot; = 8</dt> 
<dd>Do not use standard load path for modules.</dd> 
<dt>&quot;AUG_SAVE_NOOP&quot; = 16</dt> 
<dd>Make save a no-op, just record what would have been changed.</dd> 
<dt>&quot;AUG_NO_LOAD&quot; = 32</dt> 
<dd>Do not load the tree in &quot;aug-init&quot;.</dd>
</dl>
<p>To close the handle, you can call &quot;aug-close&quot;.</p>
<p>To find out more about Augeas, see http://augeas.net/.</p> <h3>aug-insert</h3>
<pre> aug-insert augpath label true|false
</pre>
<p>Create a new sibling &quot;label&quot; for &quot;path&quot;, inserting it into the tree before or after &quot;path&quot; (depending on the boolean flag &quot;before&quot;).</p>
<p>&quot;path&quot; must match exactly one existing node in the tree, and &quot;label&quot; must be a label, ie. not contain <i>/</i>, &quot;*&quot; or end with a bracketed index &quot;[N]&quot;.</p> <h3>aug-label</h3>
<pre> aug-label augpath
</pre>
<p>The label (name of the last element) of the Augeas path expression &quot;augpath&quot; is returned. &quot;augpath&quot; must match exactly one node, else this function returns an error.</p> <h3>aug-load</h3>
<pre> aug-load
</pre>
<p>Load files into the tree.</p>
<p>See &quot;aug_load&quot; in the Augeas documentation for the full gory details.</p> <h3>aug-ls</h3>
<pre> aug-ls augpath
</pre>
<p>This is just a shortcut for listing &quot;aug-match&quot; &quot;path/*&quot; and sorting the resulting nodes into alphabetical order.</p> <h3>aug-match</h3>
<pre> aug-match augpath
</pre>
<p>Returns a list of paths which match the path expression &quot;path&quot;. The returned paths are sufficiently qualified so that they match exactly one node in the current tree.</p> <h3>aug-mv</h3>
<pre> aug-mv src dest
</pre>
<p>Move the node &quot;src&quot; to &quot;dest&quot;. &quot;src&quot; must match exactly one node. &quot;dest&quot; is overwritten if it exists.</p> <h3>aug-rm</h3>
<pre> aug-rm augpath
</pre>
<p>Remove &quot;path&quot; and all of its children.</p>
<p>On success this returns the number of entries which were removed.</p> <h3>aug-save</h3>
<pre> aug-save
</pre>
<p>This writes all pending changes to disk.</p>
<p>The flags which were passed to &quot;aug-init&quot; affect exactly how files are saved.</p> <h3>aug-set</h3>
<pre> aug-set augpath val
</pre>
<p>Set the value associated with &quot;augpath&quot; to &quot;val&quot;.</p>
<p>In the Augeas API, it is possible to clear a node by setting the value to NULL. Due to an oversight in the libguestfs API you cannot do that with this call. Instead you must use the &quot;aug-clear&quot; call.</p> <h3>aug-setm</h3>
<pre> aug-setm base sub val
</pre>
<p>Change multiple Augeas nodes in a single operation. &quot;base&quot; is an expression matching multiple nodes. &quot;sub&quot; is a path expression relative to &quot;base&quot;. All nodes matching &quot;base&quot; are found, and then for each node, &quot;sub&quot; is changed to &quot;val&quot;. &quot;sub&quot; may also be &quot;NULL&quot; in which case the &quot;base&quot; nodes are modified.</p>
<p>This returns the number of nodes modified.</p> <h3>aug-transform</h3>
<pre> aug-transform lens file [remove:true|false]
</pre>
<p>Add an Augeas transformation for the specified &quot;lens&quot; so it can handle &quot;file&quot;.</p>
<p>If &quot;remove&quot; is true (&quot;false&quot; by default), then the transformation is removed.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>available</h3>
<pre> available 'groups ...'
</pre>
<p>This command is used to check the availability of some groups of functionality in the appliance, which not all builds of the libguestfs appliance will be able to provide.</p>
<p>The libguestfs groups, and the functions that those groups correspond to, are listed in &quot;AVAILABILITY&quot; in <b>guestfs</b>(3). You can also fetch this list at runtime by calling &quot;available-all-groups&quot;.</p>
<p>The argument &quot;groups&quot; is a list of group names, eg: &quot;[&quot;inotify&quot;, &quot;augeas&quot;]&quot; would check for the availability of the Linux inotify functions and Augeas (configuration file editing) functions.</p>
<p>The command returns no error if <i>all</i> requested groups are available.</p>
<p>It fails with an error if one or more of the requested groups is unavailable in the appliance.</p>
<p>If an unknown group name is included in the list of groups then an error is always returned.</p>
<p><i>Notes:</i></p>
<ul> <li>&quot;feature-available&quot; is the same as this call, but with a slightly simpler to use API: that call returns a boolean true/false instead of throwing an error.</li> <li>You must call &quot;launch&quot; before calling this function. <p>The reason is because we don't know what groups are supported by the appliance/daemon until it is running and can be queried.</p> </li> <li>If a group of functions is available, this does not necessarily mean that they will work. You still have to check for errors when calling individual API functions even if they are available.</li> <li>It is usually the job of distro packagers to build complete functionality into the libguestfs appliance. Upstream libguestfs, if built from source with all requirements satisfied, will support everything.</li> <li>This call was added in version 1.0.80. In previous versions of libguestfs all you could do would be to speculatively execute a command to find out if the daemon implemented it. See also &quot;version&quot;.</li>
</ul>
<p>See also &quot;filesystem-available&quot;.</p> <h3>available-all-groups</h3>
<pre> available-all-groups
</pre>
<p>This command returns a list of all optional groups that this daemon knows about. Note this returns both supported and unsupported groups. To find out which ones the daemon can actually support you have to call &quot;available&quot; / &quot;feature-available&quot; on each member of the returned list.</p>
<p>See also &quot;available&quot;, &quot;feature-available&quot; and &quot;AVAILABILITY&quot; in <b>guestfs</b>(3).</p> <h3>base64-in</h3>
<pre> base64-in (base64file|-) filename
</pre>
<p>This command uploads base64-encoded data from &quot;base64file&quot; to <i>filename</i>.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>base64-out</h3>
<pre> base64-out filename (base64file|-)
</pre>
<p>This command downloads the contents of <i>filename</i>, writing it out to local file &quot;base64file&quot; encoded as base64.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>blkdiscard</h3>
<pre> blkdiscard device
</pre>
<p>This discards all blocks on the block device &quot;device&quot;, giving the free space back to the host.</p>
<p>This operation requires support in libguestfs, the host filesystem, qemu and the host kernel. If this support isn't present it may give an error or even appear to run but do nothing. You must also set the &quot;discard&quot; attribute on the underlying drive (see &quot;add-drive-opts&quot;).</p>
<p>This command depends on the feature &quot;blkdiscard&quot;. See also &quot;feature-available&quot;.</p> <h3>blkdiscardzeroes</h3>
<pre> blkdiscardzeroes device
</pre>
<p>This call returns true if blocks on &quot;device&quot; that have been discarded by a call to &quot;blkdiscard&quot; are returned as blocks of zero bytes when read the next time.</p>
<p>If it returns false, then it may be that discarded blocks are read as stale or random data.</p>
<p>This command depends on the feature &quot;blkdiscardzeroes&quot;. See also &quot;feature-available&quot;.</p> <h3>blkid</h3>
<pre> blkid device
</pre>
<p>This command returns block device attributes for &quot;device&quot;. The following fields are usually present in the returned hash. Other fields may also be present.</p>
<dl> 
<dt>&quot;UUID&quot;</dt> 
<dd>The uuid of this device.</dd> 
<dt>&quot;LABEL&quot;</dt> 
<dd>The label of this device.</dd> 
<dt>&quot;VERSION&quot;</dt> 
<dd>The version of blkid command.</dd> 
<dt>&quot;TYPE&quot;</dt> 
<dd>The filesystem type or RAID of this device.</dd> 
<dt>&quot;USAGE&quot;</dt> 
<dd>The usage of this device, for example &quot;filesystem&quot; or &quot;raid&quot;.</dd>
</dl> <h3>blockdev-flushbufs</h3>
<pre> blockdev-flushbufs device
</pre>
<p>This tells the kernel to flush internal buffers associated with &quot;device&quot;.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-getbsz</h3>
<pre> blockdev-getbsz device
</pre>
<p>This returns the block size of a device.</p>
<p>Note: this is different from both <i>size in blocks</i> and <i>filesystem block size</i>. Also this setting is not really used by anything. You should probably not use it for anything. Filesystems have their own idea about what block size to choose.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-getro</h3>
<pre> blockdev-getro device
</pre>
<p>Returns a boolean indicating if the block device is read-only (true if read-only, false if not).</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-getsize64</h3>
<pre> blockdev-getsize64 device
</pre>
<p>This returns the size of the device in bytes.</p>
<p>See also &quot;blockdev-getsz&quot;.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-getss</h3>
<pre> blockdev-getss device
</pre>
<p>This returns the size of sectors on a block device. Usually 512, but can be larger for modern devices.</p>
<p>(Note, this is not the size in sectors, use &quot;blockdev-getsz&quot; for that).</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-getsz</h3>
<pre> blockdev-getsz device
</pre>
<p>This returns the size of the device in units of 512-byte sectors (even if the sectorsize isn't 512 bytes ... weird).</p>
<p>See also &quot;blockdev-getss&quot; for the real sector size of the device, and &quot;blockdev-getsize64&quot; for the more useful <i>size in bytes</i>.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-rereadpt</h3>
<pre> blockdev-rereadpt device
</pre>
<p>Reread the partition table on &quot;device&quot;.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-setbsz</h3>
<pre> blockdev-setbsz device blocksize
</pre>
<p>This call does nothing and has never done anything because of a bug in blockdev. <b>Do not use it.</b></p>
<p>If you need to set the filesystem block size, use the &quot;blocksize&quot; option of &quot;mkfs&quot;.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>blockdev-setra</h3>
<pre> blockdev-setra device sectors
</pre>
<p>Set readahead (in 512-byte sectors) for the device.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-setro</h3>
<pre> blockdev-setro device
</pre>
<p>Sets the block device named &quot;device&quot; to read-only.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>blockdev-setrw</h3>
<pre> blockdev-setrw device
</pre>
<p>Sets the block device named &quot;device&quot; to read-write.</p>
<p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> <h3>btrfs-balance-cancel</h3>
<pre> btrfs-balance-cancel path
</pre>
<p>Cancel a running balance on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-balance-pause</h3>
<pre> btrfs-balance-pause path
</pre>
<p>Pause a running balance on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-balance-resume</h3>
<pre> btrfs-balance-resume path
</pre>
<p>Resume a paused balance on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-balance-status</h3>
<pre> btrfs-balance-status path
</pre>
<p>Show the status of a running or paused balance on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-device-add</h3>
<pre> btrfs-device-add 'devices ...' fs
</pre>
<p>Add the list of device(s) in &quot;devices&quot; to the btrfs filesystem mounted at &quot;fs&quot;. If &quot;devices&quot; is an empty list, this does nothing.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-device-delete</h3>
<pre> btrfs-device-delete 'devices ...' fs
</pre>
<p>Remove the &quot;devices&quot; from the btrfs filesystem mounted at &quot;fs&quot;. If &quot;devices&quot; is an empty list, this does nothing.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-filesystem-balance</h3> <h3>btrfs-balance</h3>
<pre> btrfs-filesystem-balance fs
</pre>
<p>Balance the chunks in the btrfs filesystem mounted at &quot;fs&quot; across the underlying devices.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-filesystem-defragment</h3>
<pre> btrfs-filesystem-defragment path [flush:true|false] [compress:..]
</pre>
<p>Defragment a file or directory on a btrfs filesystem. compress is one of zlib or lzo.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-filesystem-resize</h3>
<pre> btrfs-filesystem-resize mountpoint [size:N]
</pre>
<p>This command resizes a btrfs filesystem.</p>
<p>Note that unlike other resize calls, the filesystem has to be mounted and the parameter is the mountpoint not the device (this is a requirement of btrfs itself).</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;size&quot;</dt> 
<dd>The new size (in bytes) of the filesystem. If omitted, the filesystem is resized to the maximum size.</dd>
</dl>
<p>See also <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8).</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-filesystem-show</h3>
<pre> btrfs-filesystem-show device
</pre>
<p>Show all the devices where the filesystems in &quot;device&quot; is spanned over.</p>
<p>If not all the devices for the filesystems are present, then this function fails and the &quot;errno&quot; is set to &quot;ENODEV&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-filesystem-sync</h3>
<pre> btrfs-filesystem-sync fs
</pre>
<p>Force sync on the btrfs filesystem mounted at &quot;fs&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-fsck</h3>
<pre> btrfs-fsck device [superblock:N] [repair:true|false]
</pre>
<p>Used to check a btrfs filesystem, &quot;device&quot; is the device file where the filesystem is stored.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;btrfs-scrub-full&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-image</h3>
<pre> btrfs-image 'source ...' image [compresslevel:N]
</pre>
<p>This is used to create an image of a btrfs filesystem. All data will be zeroed, but metadata and the like is preserved.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-qgroup-assign</h3>
<pre> btrfs-qgroup-assign src dst path
</pre>
<p>Add qgroup &quot;src&quot; to parent qgroup &quot;dst&quot;. This command can group several qgroups into a parent qgroup to share common limit.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-qgroup-create</h3>
<pre> btrfs-qgroup-create qgroupid subvolume
</pre>
<p>Create a quota group (qgroup) for subvolume at &quot;subvolume&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-qgroup-destroy</h3>
<pre> btrfs-qgroup-destroy qgroupid subvolume
</pre>
<p>Destroy a quota group.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-qgroup-limit</h3>
<pre> btrfs-qgroup-limit subvolume size
</pre>
<p>Limit the size of the subvolume with path &quot;subvolume&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-qgroup-remove</h3>
<pre> btrfs-qgroup-remove src dst path
</pre>
<p>Remove qgroup &quot;src&quot; from the parent qgroup &quot;dst&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-qgroup-show</h3>
<pre> btrfs-qgroup-show path
</pre>
<p>Show all subvolume quota groups in a btrfs filesystem, including their usages.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-quota-enable</h3>
<pre> btrfs-quota-enable fs true|false
</pre>
<p>Enable or disable subvolume quota support for filesystem which contains &quot;path&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-quota-rescan</h3>
<pre> btrfs-quota-rescan fs
</pre>
<p>Trash all qgroup numbers and scan the metadata again with the current config.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-replace</h3>
<pre> btrfs-replace srcdev targetdev mntpoint
</pre>
<p>Replace device of a btrfs filesystem. On a live filesystem, duplicate the data to the target device which is currently stored on the source device. After completion of the operation, the source device is wiped out and removed from the filesystem.</p>
<p>The &quot;targetdev&quot; needs to be same size or larger than the &quot;srcdev&quot;. Devices which are currently mounted are never allowed to be used as the &quot;targetdev&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-rescue-chunk-recover</h3>
<pre> btrfs-rescue-chunk-recover device
</pre>
<p>Recover the chunk tree of btrfs filesystem by scanning the devices one by one.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-rescue-super-recover</h3>
<pre> btrfs-rescue-super-recover device
</pre>
<p>Recover bad superblocks from good copies.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-scrub-cancel</h3>
<pre> btrfs-scrub-cancel path
</pre>
<p>Cancel a running scrub on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-scrub-full</h3>
<pre> btrfs-scrub-full path [readonly:true|false]
</pre>
<p>Run a full scrub on a btrfs filesystem and wait for it to finish. If the filesystem has errors this will return an error.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-scrub-resume</h3>
<pre> btrfs-scrub-resume path
</pre>
<p>Resume a previously canceled or interrupted scrub on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-scrub-start</h3>
<pre> btrfs-scrub-start path
</pre>
<p>Reads all the data and metadata on the filesystem, and uses checksums and the duplicate copies from RAID storage to identify and repair any corrupt data.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-scrub-status</h3>
<pre> btrfs-scrub-status path
</pre>
<p>Show status of running or finished scrub on a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-set-seeding</h3>
<pre> btrfs-set-seeding device true|false
</pre>
<p>Enable or disable the seeding feature of a device that contains a btrfs filesystem.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-create</h3> <h3>btrfs-subvolume-create-opts</h3>
<pre> btrfs-subvolume-create dest [qgroupid:..]
</pre>
<p>Create a btrfs subvolume. The &quot;dest&quot; argument is the destination directory and the name of the subvolume, in the form <i>/path/to/dest/name</i>. The optional parameter &quot;qgroupid&quot; represents the qgroup which the newly created subvolume will be added to.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-delete</h3>
<pre> btrfs-subvolume-delete subvolume
</pre>
<p>Delete the named btrfs subvolume or snapshot.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-get-default</h3>
<pre> btrfs-subvolume-get-default fs
</pre>
<p>Get the default subvolume or snapshot of a filesystem mounted at &quot;mountpoint&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-list</h3>
<pre> btrfs-subvolume-list fs
</pre>
<p>List the btrfs snapshots and subvolumes of the btrfs filesystem which is mounted at &quot;fs&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-set-default</h3>
<pre> btrfs-subvolume-set-default id fs
</pre>
<p>Set the subvolume of the btrfs filesystem &quot;fs&quot; which will be mounted by default. See &quot;btrfs-subvolume-list&quot; to get a list of subvolumes.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-show</h3>
<pre> btrfs-subvolume-show subvolume
</pre>
<p>Return detailed information of the subvolume.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfs-subvolume-snapshot</h3> <h3>btrfs-subvolume-snapshot-opts</h3>
<pre> btrfs-subvolume-snapshot source dest [ro:true|false] [qgroupid:..]
</pre>
<p>Create a snapshot of the btrfs subvolume &quot;source&quot;. The &quot;dest&quot; argument is the destination directory and the name of the snapshot, in the form <i>/path/to/dest/name</i>. By default the newly created snapshot is writable, if the value of optional parameter &quot;ro&quot; is true, then a readonly snapshot is created. The optional parameter &quot;qgroupid&quot; represents the qgroup which the newly created snapshot will be added to.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfstune-enable-extended-inode-refs</h3>
<pre> btrfstune-enable-extended-inode-refs device
</pre>
<p>This will Enable extended inode refs.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfstune-enable-skinny-metadata-extent-refs</h3>
<pre> btrfstune-enable-skinny-metadata-extent-refs device
</pre>
<p>This enable skinny metadata extent refs.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>btrfstune-seeding</h3>
<pre> btrfstune-seeding device true|false
</pre>
<p>Enable seeding of a btrfs device, this will force a fs readonly so that you can use it to build other filesystems.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>c-pointer</h3>
<pre> c-pointer
</pre>
<p>In non-C language bindings, this allows you to retrieve the underlying C pointer to the handle (ie. &quot;h *&quot;). The purpose of this is to allow other libraries to interwork with libguestfs.</p> <h3>canonical-device-name</h3>
<pre> canonical-device-name device
</pre>
<p>This utility function is useful when displaying device names to the user. It takes a number of irregular device names and returns them in a consistent format:</p>
<dl> 
<dt><i>/dev/hdX</i></dt> 
 
<dt><i>/dev/vdX</i></dt> 
<dd>These are returned as <i>/dev/sdX</i>. Note this works for device names and partition names. This is approximately the reverse of the algorithm described in &quot;BLOCK DEVICE NAMING&quot; in <b>guestfs</b>(3).</dd> 
<dt><i>/dev/mapper/VG-LV</i></dt> 
 
<dt><i>/dev/dm-N</i></dt> 
<dd>Converted to <i>/dev/VG/LV</i> form using &quot;lvm-canonical-lv-name&quot;.</dd>
</dl>
<p>Other strings are returned unmodified.</p> <h3>cap-get-file</h3>
<pre> cap-get-file path
</pre>
<p>This function returns the Linux capabilities attached to &quot;path&quot;. The capabilities set is returned in text form (see <b><a href="/docs/linux/man/3-cap_to_text/">cap_to_text</a></b>(3)).</p>
<p>If no capabilities are attached to a file, an empty string is returned.</p>
<p>This command depends on the feature &quot;linuxcaps&quot;. See also &quot;feature-available&quot;.</p> <h3>cap-set-file</h3>
<pre> cap-set-file path cap
</pre>
<p>This function sets the Linux capabilities attached to &quot;path&quot;. The capabilities set &quot;cap&quot; should be passed in text form (see <b><a href="/docs/linux/man/3-cap_from_text/">cap_from_text</a></b>(3)).</p>
<p>This command depends on the feature &quot;linuxcaps&quot;. See also &quot;feature-available&quot;.</p> <h3>case-sensitive-path</h3>
<pre> case-sensitive-path path
</pre>
<p>This can be used to resolve case insensitive paths on a filesystem which is case sensitive. The use case is to resolve paths which you have read from Windows configuration files or the Windows Registry, to the true path.</p>
<p>The command handles a peculiarity of the Linux ntfs-3g filesystem driver (and probably others), which is that although the underlying filesystem is case-insensitive, the driver exports the filesystem to Linux as case-sensitive.</p>
<p>One consequence of this is that special directories such as <i>C:\windows</i> may appear as <i>/WINDOWS</i> or <i>/windows</i> (or other things) depending on the precise details of how they were created. In Windows itself this would not be a problem.</p>
<p>Bug or feature? You decide. See the relevant entry in the ntfs-3g FAQ: https://github.com/tuxera/ntfs-3g/wiki/NTFS-3G-FAQ</p>
<p>&quot;case-sensitive-path&quot; attempts to resolve the true case of each element in the path. It will return a resolved path if either the full path or its parent directory exists. If the parent directory exists but the full path does not, the case of the parent directory will be correctly resolved, and the remainder appended unmodified. For example, if the file &quot;/Windows/System32/netkvm.sys&quot; exists:</p>
<dl> 
<dt>&quot;case-sensitive-path&quot; (&quot;/windows/system32/netkvm.sys&quot;)</dt> 
<dd>&quot;Windows/System32/netkvm.sys&quot;</dd> 
<dt>&quot;case-sensitive-path&quot; (&quot;/windows/system32/NoSuchFile&quot;)</dt> 
<dd>&quot;Windows/System32/NoSuchFile&quot;</dd> 
<dt>&quot;case-sensitive-path&quot; (&quot;/windows/system33/netkvm.sys&quot;)</dt> 
<dd><i>ERROR</i></dd>
</dl>
<p><i>Note</i>: Because of the above behaviour, &quot;case-sensitive-path&quot; cannot be used to check for the existence of a file.</p>
<p><i>Note</i>: This function does not handle drive names, backslashes etc.</p>
<p>See also &quot;realpath&quot;.</p> <h3>cat</h3>
<pre> cat path
</pre>
<p>Return the contents of the file named &quot;path&quot;.</p>
<p>Because, in C, this function returns a &quot;char *&quot;, there is no way to differentiate between a &quot;\0&quot; character in a file and end of string. To handle binary files, use the &quot;read-file&quot; or &quot;download&quot; functions.</p> <h3>checksum</h3>
<pre> checksum csumtype path
</pre>
<p>This call computes the MD5, SHAx or CRC checksum of the file named &quot;path&quot;.</p>
<p>The type of checksum to compute is given by the &quot;csumtype&quot; parameter which must have one of the following values:</p>
<dl> 
<dt>&quot;crc&quot;</dt> 
<dd>Compute the cyclic redundancy check (CRC) specified by POSIX for the &quot;cksum&quot; command.</dd> 
<dt>&quot;gost&quot;</dt> 
 
<dt>&quot;gost12&quot;</dt> 
<dd>Compute the checksum using GOST R34.11-94 or GOST R34.11-2012 message digest.</dd> 
<dt>&quot;md5&quot;</dt> 
<dd>Compute the MD5 hash (using the <b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1) program).</dd> 
<dt>&quot;sha1&quot;</dt> 
<dd>Compute the SHA1 hash (using the <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1) program).</dd> 
<dt>&quot;sha224&quot;</dt> 
<dd>Compute the SHA224 hash (using the <b><a href="/docs/linux/man/1-sha224sum/">sha224sum</a></b>(1) program).</dd> 
<dt>&quot;sha256&quot;</dt> 
<dd>Compute the SHA256 hash (using the <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1) program).</dd> 
<dt>&quot;sha384&quot;</dt> 
<dd>Compute the SHA384 hash (using the <b><a href="/docs/linux/man/1-sha384sum/">sha384sum</a></b>(1) program).</dd> 
<dt>&quot;sha512&quot;</dt> 
<dd>Compute the SHA512 hash (using the <b><a href="/docs/linux/man/1-sha512sum/">sha512sum</a></b>(1) program).</dd>
</dl>
<p>The checksum is returned as a printable string.</p>
<p>To get the checksum for a device, use &quot;checksum-device&quot;.</p>
<p>To get the checksums for many files, use &quot;checksums-out&quot;.</p> <h3>checksum-device</h3>
<pre> checksum-device csumtype device
</pre>
<p>This call computes the MD5, SHAx or CRC checksum of the contents of the device named &quot;device&quot;. For the types of checksums supported see the &quot;checksum&quot; command.</p> <h3>checksums-out</h3>
<pre> checksums-out csumtype directory (sumsfile|-)
</pre>
<p>This command computes the checksums of all regular files in <i>directory</i> and then emits a list of those checksums to the local output file &quot;sumsfile&quot;.</p>
<p>This can be used for verifying the integrity of a virtual machine. However to be properly secure you should pay attention to the output of the checksum command (it uses the ones from GNU coreutils). In particular when the filename is not printable, coreutils uses a special backslash syntax. For more information, see the GNU coreutils info file.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>chmod</h3>
<pre> chmod mode path
</pre>
<p>Change the mode (permissions) of &quot;path&quot; to &quot;mode&quot;. Only numeric modes are supported.</p>
<p><i>Note</i>: When using this command from guestfish, &quot;mode&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p>
<p>The mode actually set is affected by the umask.</p> <h3>chown</h3>
<pre> chown owner group path
</pre>
<p>Change the file owner to &quot;owner&quot; and group to &quot;group&quot;.</p>
<p>Only numeric uid and gid are supported. If you want to use names, you will need to locate and parse the password file yourself (Augeas support makes this relatively easy).</p> <h3>clear-backend-setting</h3>
<pre> clear-backend-setting name
</pre>
<p>If there is a backend setting string matching &quot;name&quot; or beginning with &quot;name=&quot;, then that string is removed from the backend settings.</p>
<p>This call returns the number of strings which were removed (which may be 0, 1 or greater than 1).</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> <h3>clevis-luks-unlock</h3>
<pre> clevis-luks-unlock device mapname
</pre>
<p>This command opens a block device that has been encrypted according to the Linux Unified Key Setup (LUKS) standard, using network-bound disk encryption (NBDE).</p>
<p>&quot;device&quot; is the encrypted block device.</p>
<p>The appliance will connect to the Tang servers noted in the tree of Clevis pins that is bound to a keyslot of the LUKS header. The Clevis pin tree may comprise &quot;sss&quot; (redundancy) pins as internal nodes (optionally), and &quot;tang&quot; pins as leaves. &quot;tpm2&quot; pins are not supported. The appliance unlocks the encrypted block device by combining responses from the Tang servers with metadata from the LUKS header; there is no &quot;key&quot; parameter.</p>
<p>This command will fail if networking has not been enabled for the appliance. Refer to &quot;set-network&quot;.</p>
<p>The command creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively. Close the decrypted block device with &quot;cryptsetup-close&quot;.</p>
<p>&quot;mapname&quot; cannot be &quot;control&quot; because that name is reserved by device-mapper.</p>
<p>If this block device contains LVM volume groups, then calling &quot;lvm-scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;list-dm-devices&quot; to list all device mapper devices.</p>
<p>This command depends on the feature &quot;clevisluks&quot;. See also &quot;feature-available&quot;.</p> <h3>command</h3>
<pre> command 'arguments ...'
</pre>
<p>This call runs a command from the guest filesystem. The filesystem must be mounted, and must contain a compatible operating system (ie. something Linux, with the same or compatible processor architecture).</p>
<p>The single parameter is an argv-style list of arguments. The first element is the name of the program to run. Subsequent elements are parameters. The list must be non-empty (ie. must contain a program name). Note that the command runs directly, and is <i>not</i> invoked via the shell (see &quot;sh&quot;).</p>
<p>The return value is anything printed to <i>stdout</i> by the command.</p>
<p>If the command returns a non-zero exit status, then this function returns an error message. The error message string is the content of <i>stderr</i> from the command.</p>
<p>The $PATH environment variable will contain at least <i>/usr/bin</i> and <i>/bin</i>. If you require a program from another location, you should provide the full path in the first parameter.</p>
<p>Shared libraries and data files required by the program must be available on filesystems which are mounted in the correct places. It is the caller’s responsibility to ensure all filesystems that are needed are mounted at the right locations.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>command-lines</h3>
<pre> command-lines 'arguments ...'
</pre>
<p>This is the same as &quot;command&quot;, but splits the result into a list of lines.</p>
<p>See also: &quot;sh-lines&quot;</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>command-out</h3>
<pre> command-out 'arguments ...' (output|-)
</pre>
<p>This is the same as &quot;command&quot;, but streams the output back, handling the case where the output from the command is larger than the protocol limit.</p>
<p>See also: &quot;sh-out&quot;</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>compress-device-out</h3>
<pre> compress-device-out ctype device (zdevice|-) [level:N]
</pre>
<p>This command compresses &quot;device&quot; and writes it out to the local file &quot;zdevice&quot;.</p>
<p>The &quot;ctype&quot; and optional &quot;level&quot; parameters have the same meaning as in &quot;compress-out&quot;.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>compress-out</h3>
<pre> compress-out ctype file (zfile|-) [level:N]
</pre>
<p>This command compresses <i>file</i> and writes it out to the local file <i>zfile</i>.</p>
<p>The compression program used is controlled by the &quot;ctype&quot; parameter. Currently this includes: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot; or &quot;lzop&quot;. Some compression types may not be supported by particular builds of libguestfs, in which case you will get an error containing the substring &quot;not supported&quot;.</p>
<p>The optional &quot;level&quot; parameter controls compression level. The meaning and default for this parameter depends on the compression program being used.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>config</h3>
<pre> config hvparam hvvalue
</pre>
<p>This can be used to add arbitrary hypervisor parameters of the form <i>-param value</i>. Actually it’s not quite arbitrary - we prevent you from setting some parameters which would interfere with parameters that we use.</p>
<p>The first character of &quot;hvparam&quot; string must be a &quot;-&quot; (dash).</p>
<p>&quot;hvvalue&quot; can be NULL.</p> <h3>copy-attributes</h3>
<pre> copy-attributes src dest [all:true|false] [mode:true|false] [xattributes:true|false] [ownership:true|false]
</pre>
<p>Copy the attributes of a path (which can be a file or a directory) to another path.</p>
<p>By default <b>no</b> attribute is copied, so make sure to specify any (or &quot;all&quot; to copy everything).</p>
<p>The optional arguments specify which attributes can be copied:</p>
<dl> 
<dt>&quot;mode&quot;</dt> 
<dd>Copy part of the file mode from &quot;source&quot; to &quot;destination&quot;. Only the UNIX permissions and the sticky/setuid/setgid bits can be copied.</dd> 
<dt>&quot;xattributes&quot;</dt> 
<dd>Copy the Linux extended attributes (xattrs) from &quot;source&quot; to &quot;destination&quot;. This flag does nothing if the <i>linuxxattrs</i> feature is not available (see &quot;feature-available&quot;).</dd> 
<dt>&quot;ownership&quot;</dt> 
<dd>Copy the owner uid and the group gid of &quot;source&quot; to &quot;destination&quot;.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Copy <b>all</b> the attributes from &quot;source&quot; to &quot;destination&quot;. Enabling it enables all the other flags, if they are not specified already.</dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>copy-device-to-device</h3>
<pre> copy-device-to-device src dest [srcoffset:N] [destoffset:N] [size:N] [sparse:true|false] [append:true|false]
</pre>
<p>The four calls &quot;copy-device-to-device&quot;, &quot;copy-device-to-file&quot;, &quot;copy-file-to-device&quot;, and &quot;copy-file-to-file&quot; let you copy from a source (device|file) to a destination (device|file).</p>
<p>Partial copies can be made since you can specify optionally the source offset, destination offset and size to copy. These values are all specified in bytes. If not given, the offsets both default to zero, and the size defaults to copying as much as possible until we hit the end of the source.</p>
<p>The source and destination may be the same object. However overlapping regions may not be copied correctly.</p>
<p>If the destination is a file, it is created if required. If the destination file is not large enough, it is extended.</p>
<p>If the destination is a file and the &quot;append&quot; flag is not set, then the destination file is truncated. If the &quot;append&quot; flag is set, then the copy appends to the destination file. The &quot;append&quot; flag currently cannot be set for devices.</p>
<p>If the &quot;sparse&quot; flag is true then the call avoids writing blocks that contain only zeroes, which can help in some situations where the backing disk is thin-provisioned. Note that unless the target is already zeroed, using this option will result in incorrect copying.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>copy-device-to-file</h3>
<pre> copy-device-to-file src dest [srcoffset:N] [destoffset:N] [size:N] [sparse:true|false] [append:true|false]
</pre>
<p>See &quot;copy-device-to-device&quot; for a general overview of this call.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>copy-file-to-device</h3>
<pre> copy-file-to-device src dest [srcoffset:N] [destoffset:N] [size:N] [sparse:true|false] [append:true|false]
</pre>
<p>See &quot;copy-device-to-device&quot; for a general overview of this call.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>copy-file-to-file</h3>
<pre> copy-file-to-file src dest [srcoffset:N] [destoffset:N] [size:N] [sparse:true|false] [append:true|false]
</pre>
<p>See &quot;copy-device-to-device&quot; for a general overview of this call.</p>
<p>This is <b>not</b> the function you want for copying files. This is for copying blocks within existing files. See &quot;cp&quot;, &quot;cp-a&quot; and &quot;mv&quot; for general file copying and moving functions.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>copy-size</h3>
<pre> copy-size src dest size
</pre>
<p>This command copies exactly &quot;size&quot; bytes from one source device or file &quot;src&quot; to another destination device or file &quot;dest&quot;.</p>
<p>Note this will fail if the source is too short or if the destination is not large enough.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;copy-device-to-device&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>cp</h3>
<pre> cp src dest
</pre>
<p>This copies a file from &quot;src&quot; to &quot;dest&quot; where &quot;dest&quot; is either a destination filename or destination directory.</p> <h3>cp-a</h3>
<pre> cp-a src dest
</pre>
<p>This copies a file or directory from &quot;src&quot; to &quot;dest&quot; recursively using the &quot;cp -a&quot; command.</p> <h3>cp-r</h3>
<pre> cp-r src dest
</pre>
<p>This copies a file or directory from &quot;src&quot; to &quot;dest&quot; recursively using the &quot;cp -rP&quot; command.</p>
<p>Most users should use &quot;cp-a&quot; instead. This command is useful when you don't want to preserve permissions, because the target filesystem does not support it (primarily when writing to DOS FAT filesystems).</p> <h3>cpio-out</h3>
<pre> cpio-out directory (cpiofile|-) [format:..]
</pre>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;cpiofile&quot;.</p>
<p>The optional &quot;format&quot; parameter can be used to select the format. Only the following formats are currently permitted:</p>
<dl> 
<dt>&quot;newc&quot;</dt> 
<dd>New (SVR4) portable format. This format happens to be compatible with the cpio-like format used by the Linux kernel for initramfs. <p>This is the default format.</p> </dd> 
<dt>&quot;crc&quot;</dt> 
<dd>New (SVR4) portable format with a checksum.</dd>
</dl>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>cryptsetup-close</h3>
<pre> cryptsetup-close device
</pre>
<p>This closes an encrypted device that was created earlier by &quot;cryptsetup-open&quot;. The &quot;device&quot; parameter must be the name of the mapping device (ie. <i>/dev/mapper/mapname</i>) and <i>not</i> the name of the underlying block device.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>cryptsetup-open</h3>
<pre> cryptsetup-open device mapname [readonly:true|false] [crypttype:..] [cipher:..]
</pre>
<p>This command opens a block device which has been encrypted according to the Linux Unified Key Setup (LUKS) standard, Windows BitLocker, or some other types.</p>
<p>&quot;device&quot; is the encrypted block device or partition.</p>
<p>The caller must supply one of the keys associated with the encrypted block device, in the &quot;key&quot; parameter.</p>
<p>This creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively.</p>
<p>&quot;mapname&quot; cannot be &quot;control&quot; because that name is reserved by device-mapper.</p>
<p>If the optional &quot;crypttype&quot; parameter is not present then libguestfs tries to guess the correct type (for example LUKS or BitLocker). However you can override this by specifying one of the following types:</p>
<dl> 
<dt>&quot;luks&quot;</dt> 
<dd>A Linux LUKS device.</dd> 
<dt>&quot;bitlk&quot;</dt> 
<dd>A Windows BitLocker device.</dd>
</dl>
<p>The optional &quot;readonly&quot; flag, if set to true, creates a read-only mapping.</p>
<p>The optional &quot;cipher&quot; parameter allows specifying which cipher to use.</p>
<p>If this block device contains LVM volume groups, then calling &quot;lvm-scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;list-dm-devices&quot; to list all device mapper devices.</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>dd</h3>
<pre> dd src dest
</pre>
<p>This command copies from one source device or file &quot;src&quot; to another destination device or file &quot;dest&quot;. Normally you would use this to copy to or from a device or partition, for example to duplicate a filesystem.</p>
<p>If the destination is a device, it must be as large or larger than the source file or device, otherwise the copy will fail. This command cannot do partial copies (see &quot;copy-device-to-device&quot;).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;copy-device-to-device&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>device-index</h3>
<pre> device-index device
</pre>
<p>This function takes a device name (eg. &quot;/dev/sdb&quot;) and returns the index of the device in the list of devices.</p>
<p>Index numbers start from 0. The named device must exist, for example as a string returned from &quot;list-devices&quot;.</p>
<p>See also &quot;list-devices&quot;, &quot;part-to-dev&quot;, &quot;device-name&quot;.</p> <h3>device-name</h3>
<pre> device-name index
</pre>
<p>This function takes a device index and returns the device name. For example index 0 will return the string &quot;/dev/sda&quot;.</p>
<p>The drive index must have been added to the handle.</p>
<p>See also &quot;list-devices&quot;, &quot;part-to-dev&quot;, &quot;device-index&quot;.</p> <h3>df</h3>
<pre> df
</pre>
<p>This command runs the <b><a href="/docs/linux/man/1-df/">df</a></b>(1) command to report disk space used.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string. Use &quot;statvfs&quot; from programs.</p> <h3>df-h</h3>
<pre> df-h
</pre>
<p>This command runs the &quot;df -h&quot; command to report disk space used in human-readable format.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string. Use &quot;statvfs&quot; from programs.</p> <h3>disk-create</h3>
<pre> disk-create filename format size [backingfile:..] [backingformat:..] [preallocation:..] [compat:..] [clustersize:N]
</pre>
<p>Create a blank disk image called <i>filename</i> (a host file) with format &quot;format&quot; (usually &quot;raw&quot; or &quot;qcow2&quot;). The size is &quot;size&quot; bytes.</p>
<p>If used with the optional &quot;backingfile&quot; parameter, then a snapshot is created on top of the backing file. In this case, &quot;size&quot; must be passed as -1. The size of the snapshot is the same as the size of the backing file, which is discovered automatically. You are encouraged to also pass &quot;backingformat&quot; to describe the format of &quot;backingfile&quot;.</p>
<p>If <i>filename</i> refers to a block device, then the device is formatted. The &quot;size&quot; is ignored since block devices have an intrinsic size.</p>
<p>The other optional parameters are:</p>
<dl> 
<dt>&quot;preallocation&quot;</dt> 
<dd>If format is &quot;raw&quot;, then this can be either &quot;off&quot; (or &quot;sparse&quot;) or &quot;full&quot; to create a sparse or fully allocated file respectively. The default is &quot;off&quot;. <p>If format is &quot;qcow2&quot;, then this can be &quot;off&quot; (or &quot;sparse&quot;), &quot;metadata&quot; or &quot;full&quot;. Preallocating metadata can be faster when doing lots of writes, but uses more space. The default is &quot;off&quot;.</p> </dd> 
<dt>&quot;compat&quot;</dt> 
<dd>&quot;qcow2&quot; only: Pass the string 1.1 to use the advanced qcow2 format supported by qemu ≥ 1.1.</dd> 
<dt>&quot;clustersize&quot;</dt> 
<dd>&quot;qcow2&quot; only: Change the qcow2 cluster size. The default is 65536 (bytes) and this setting may be any power of two between 512 and 2097152.</dd>
</dl>
<p>Note that this call does not add the new disk to the handle. You may need to call &quot;add-drive-opts&quot; separately.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>disk-format</h3>
<pre> disk-format filename
</pre>
<p>Detect and return the format of the disk image called <i>filename</i>. <i>filename</i> can also be a host device, etc. If the format of the image could not be detected, then &quot;unknown&quot; is returned.</p>
<p>Note that detecting the disk format can be insecure under some circumstances. See &quot;CVE-2010-3851&quot; in <b>guestfs</b>(3).</p>
<p>See also: &quot;DISK IMAGE FORMATS&quot; in <b>guestfs</b>(3)</p> <h3>disk-has-backing-file</h3>
<pre> disk-has-backing-file filename
</pre>
<p>Detect and return whether the disk image <i>filename</i> has a backing file.</p>
<p>Note that detecting disk features can be insecure under some circumstances. See &quot;CVE-2010-3851&quot; in <b>guestfs</b>(3).</p> <h3>disk-virtual-size</h3>
<pre> disk-virtual-size filename
</pre>
<p>Detect and return the virtual size in bytes of the disk image called <i>filename</i>.</p>
<p>Note that detecting disk features can be insecure under some circumstances. See &quot;CVE-2010-3851&quot; in <b>guestfs</b>(3).</p> <h3>dmesg</h3>
<pre> dmesg
</pre>
<p>This returns the kernel messages (<b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) output) from the guest kernel. This is sometimes useful for extended debugging of problems.</p>
<p>Another way to get the same information is to enable verbose messages with &quot;set-verbose&quot; or by setting the environment variable &quot;LIBGUESTFS_DEBUG=1&quot; before running the program.</p> <h3>download</h3>
<pre> download remotefilename (filename|-)
</pre>
<p>Download file <i>remotefilename</i> and save it as <i>filename</i> on the local machine.</p>
<p><i>filename</i> can also be a named pipe.</p>
<p>See also &quot;upload&quot;, &quot;cat&quot;.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>download-blocks</h3>
<pre> download-blocks device start stop (filename|-) [unallocated:true|false]
</pre>
<p>Download the data units from <i>start</i> address to <i>stop</i> from the disk partition (eg. <i>/dev/sda1</i>) and save them as <i>filename</i> on the local machine.</p>
<p>The use of this API on sparse disk image formats such as QCOW, may result in large zero-filled files downloaded on the host.</p>
<p>The size of a data unit varies across filesystem implementations. On NTFS filesystems data units are referred as clusters while on ExtX ones they are referred as fragments.</p>
<p>If the optional &quot;unallocated&quot; flag is true (default is false), only the unallocated blocks will be extracted. This is useful to detect hidden data or to retrieve deleted files which data units have not been overwritten yet.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;sleuthkit&quot;. See also &quot;feature-available&quot;.</p> <h3>download-inode</h3>
<pre> download-inode device inode (filename|-)
</pre>
<p>Download a file given its inode from the disk partition (eg. <i>/dev/sda1</i>) and save it as <i>filename</i> on the local machine.</p>
<p>It is not required to mount the disk to run this command.</p>
<p>The command is capable of downloading deleted or inaccessible files.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command depends on the feature &quot;sleuthkit&quot;. See also &quot;feature-available&quot;.</p> <h3>download-offset</h3>
<pre> download-offset remotefilename (filename|-) offset size
</pre>
<p>Download file <i>remotefilename</i> and save it as <i>filename</i> on the local machine.</p>
<p><i>remotefilename</i> is read for &quot;size&quot; bytes starting at &quot;offset&quot; (this region must be within the file or device).</p>
<p>Note that there is no limit on the amount of data that can be downloaded with this call, unlike with &quot;pread&quot;, and this call always reads the full amount unless an error occurs.</p>
<p>See also &quot;download&quot;, &quot;pread&quot;.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>drop-caches</h3>
<pre> drop-caches whattodrop
</pre>
<p>This instructs the guest kernel to drop its page cache, and/or dentries and inode caches. The parameter &quot;whattodrop&quot; tells the kernel what precisely to drop, see https://linux-mm.org/Drop_Caches</p>
<p>Setting &quot;whattodrop&quot; to 3 should drop everything.</p>
<p>This automatically calls <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) before the operation, so that the maximum guest memory is freed.</p> <h3>du</h3>
<pre> du path
</pre>
<p>This command runs the &quot;du -s&quot; command to estimate file space usage for &quot;path&quot;.</p>
<p>&quot;path&quot; can be a file or a directory. If &quot;path&quot; is a directory then the estimate includes the contents of the directory and all subdirectories (recursively).</p>
<p>The result is the estimated size in <i>kilobytes</i> (ie. units of 1024 bytes).</p> <h3>e2fsck</h3>
<pre> e2fsck device [correct:true|false] [forceall:true|false] [forceno:true|false]
</pre>
<p>This runs the ext2/ext3 filesystem checker on &quot;device&quot;. It can take the following optional arguments:</p>
<dl> 
<dt>&quot;correct&quot;</dt> 
<dd>Automatically repair the file system. This option will cause e2fsck to automatically fix any filesystem problems that can be safely fixed without human intervention. <p>This option may not be specified at the same time as the &quot;forceall&quot; or &quot;forceno&quot; options.</p> </dd> 
<dt>&quot;forceall&quot;</dt> 
<dd>Assume an answer of ‘yes’ to all questions; allows e2fsck to be used non-interactively. <p>This option may not be specified at the same time as the &quot;correct&quot; or &quot;forceno&quot; options.</p> </dd> 
<dt>&quot;forceno&quot;</dt> 
<dd>Open the filesystem readonly and assume an answer of ‘no’ to all questions; allows e2fsck to be used non-interactively. <p>This option may not be specified at the same time as the &quot;correct&quot; or &quot;forceall&quot; options.</p> </dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>e2fsck-f</h3>
<pre> e2fsck-f device
</pre>
<p>This runs &quot;e2fsck -p -f device&quot;, ie. runs the ext2/ext3 filesystem checker on &quot;device&quot;, noninteractively (<i>-p</i>), even if the filesystem appears to be clean (<i>-f</i>).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;e2fsck&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>echo-daemon</h3>
<pre> echo-daemon 'words ...'
</pre>
<p>This command concatenates the list of &quot;words&quot; passed with single spaces between them and returns the resulting string.</p>
<p>You can use this command to test the connection through to the daemon.</p>
<p>See also &quot;ping-daemon&quot;.</p> <h3>egrep</h3>
<pre> egrep regex path
</pre>
<p>This calls the external <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>egrepi</h3>
<pre> egrepi regex path
</pre>
<p>This calls the external &quot;egrep -i&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>equal</h3>
<pre> equal file1 file2
</pre>
<p>This compares the two files <i>file1</i> and <i>file2</i> and returns true if their content is exactly equal, or false otherwise.</p>
<p>The external <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1) program is used for the comparison.</p> <h3>exists</h3>
<pre> exists path
</pre>
<p>This returns &quot;true&quot; if and only if there is a file, directory (or anything) with the given &quot;path&quot; name.</p>
<p>See also &quot;is-file&quot;, &quot;is-dir&quot;, &quot;stat&quot;.</p> <h3>extlinux</h3>
<pre> extlinux directory
</pre>
<p>Install the SYSLINUX bootloader on the device mounted at <i>directory</i>. Unlike &quot;syslinux&quot; which requires a FAT filesystem, this can be used on an ext2/3/4 or btrfs filesystem.</p>
<p>The <i>directory</i> parameter can be either a mountpoint, or a directory within the mountpoint.</p>
<p>You also have to mark the partition as &quot;active&quot; (&quot;part-set-bootable&quot;) and a Master Boot Record must be installed (eg. using &quot;pwrite-device&quot;) on the first sector of the whole disk. The SYSLINUX package comes with some suitable Master Boot Records. See the <b><a href="/docs/linux/man/1-extlinux/">extlinux</a></b>(1) man page for further information.</p>
<p>Additional configuration can be supplied to SYSLINUX by placing a file called <i>extlinux.conf</i> on the filesystem under <i>directory</i>. For further information about the contents of this file, see <b><a href="/docs/linux/man/1-extlinux/">extlinux</a></b>(1).</p>
<p>See also &quot;syslinux&quot;.</p>
<p>This command depends on the feature &quot;extlinux&quot;. See also &quot;feature-available&quot;.</p> <h3>f2fs-expand</h3>
<pre> f2fs-expand device
</pre>
<p>This expands a f2fs filesystem to match the size of the underlying device.</p>
<p>This command depends on the feature &quot;f2fs&quot;. See also &quot;feature-available&quot;.</p> <h3>fallocate</h3>
<pre> fallocate path len
</pre>
<p>This command preallocates a file (containing zero bytes) named &quot;path&quot; of size &quot;len&quot; bytes. If the file exists already, it is overwritten.</p>
<p>Do not confuse this with the guestfish-specific &quot;alloc&quot; command which allocates a file in the host and attaches it as a device.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;fallocate64&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>fallocate64</h3>
<pre> fallocate64 path len
</pre>
<p>This command preallocates a file (containing zero bytes) named &quot;path&quot; of size &quot;len&quot; bytes. If the file exists already, it is overwritten.</p>
<p>Note that this call allocates disk blocks for the file. To create a sparse file use &quot;truncate-size&quot; instead.</p>
<p>The deprecated call &quot;fallocate&quot; does the same, but owing to an oversight it only allowed 30 bit lengths to be specified, effectively limiting the maximum size of files created through that call to 1GB.</p>
<p>Do not confuse this with the guestfish-specific &quot;alloc&quot; and &quot;sparse&quot; commands which create a file in the host and attach it as a device.</p> <h3>feature-available</h3>
<pre> feature-available 'groups ...'
</pre>
<p>This is the same as &quot;available&quot;, but unlike that call it returns a simple true/false boolean result, instead of throwing an exception if a feature is not found. For other documentation see &quot;available&quot;.</p> <h3>fgrep</h3>
<pre> fgrep pattern path
</pre>
<p>This calls the external <b><a href="/docs/linux/man/1-fgrep/">fgrep</a></b>(1) program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>fgrepi</h3>
<pre> fgrepi pattern path
</pre>
<p>This calls the external &quot;fgrep -i&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>file</h3>
<pre> file path
</pre>
<p>This call uses the standard <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command to determine the type or contents of the file.</p>
<p>This call will also transparently look inside various types of compressed file.</p>
<p>The filename is not prepended to the output (like the file command <i>-b</i> option).</p>
<p>The output depends on the output of the underlying <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command and it can change in future in ways beyond our control. In other words, the output is not guaranteed by the ABI.</p>
<p>See also: <b><a href="/docs/linux/man/1-file/">file</a></b>(1), &quot;vfs-type&quot;, &quot;lstat&quot;, &quot;is-file&quot;, &quot;is-blockdev&quot; (etc), &quot;is-zero&quot;.</p> <h3>file-architecture</h3>
<pre> file-architecture filename
</pre>
<p>This detects the architecture of the binary <i>filename</i>, and returns it if known.</p>
<p>Currently defined architectures are:</p>
<dl> 
<dt>&quot;aarch64&quot;</dt> 
<dd>64 bit ARM.</dd> 
<dt>&quot;arm&quot;</dt> 
<dd>32 bit ARM.</dd> 
<dt>&quot;i386&quot;</dt> 
<dd>This string is returned for all 32 bit i386, i486, i586, i686 binaries irrespective of the precise processor requirements of the binary.</dd> 
<dt>&quot;ia64&quot;</dt> 
<dd>Intel Itanium.</dd> 
<dt>&quot;ppc&quot;</dt> 
<dd>32 bit Power PC.</dd> 
<dt>&quot;ppc64&quot;</dt> 
<dd>64 bit Power PC (big endian).</dd> 
<dt>&quot;ppc64le&quot;</dt> 
<dd>64 bit Power PC (little endian).</dd> 
<dt>&quot;loongarch64&quot;</dt> 
<dd>64 bit LoongArch64 (little endian).</dd> 
<dt>&quot;riscv32&quot;</dt> 
 
<dt>&quot;riscv64&quot;</dt> 
 
<dt>&quot;riscv128&quot;</dt> 
<dd>RISC-V 32-, 64- or 128-bit variants.</dd> 
<dt>&quot;s390&quot;</dt> 
<dd>31 bit IBM S/390.</dd> 
<dt>&quot;s390x&quot;</dt> 
<dd>64 bit IBM S/390.</dd> 
<dt>&quot;sparc&quot;</dt> 
<dd>32 bit SPARC.</dd> 
<dt>&quot;sparc64&quot;</dt> 
<dd>64 bit SPARC V9 and above.</dd> 
<dt>&quot;x86_64&quot;</dt> 
<dd>64 bit x86-64.</dd>
</dl>
<p>Libguestfs may return other architecture strings in future.</p>
<p>The function works on at least the following types of files:</p>
<ul> <li>many types of Un*x and Linux binary</li> <li>many types of Un*x and Linux shared library</li> <li>Windows Win32 and Win64 binaries</li> <li>Windows Win32 and Win64 DLLs <p>Win32 binaries and DLLs return &quot;i386&quot;.</p> <p>Win64 binaries and DLLs return &quot;x86_64&quot;.</p> </li> <li>Linux kernel modules</li> <li>Linux new-style initrd images</li> <li>some non-x86 Linux vmlinuz kernels</li>
</ul>
<p>What it can't do currently:</p>
<ul> <li>static libraries (libfoo.a)</li> <li>Linux old-style initrd as compressed ext2 filesystem (RHEL 3)</li> <li>x86 Linux vmlinuz kernels <p>x86 vmlinuz images (bzImage format) consist of a mix of 16-, 32- and compressed code, and are horribly hard to unpack. If you want to find the architecture of a kernel, use the architecture of the associated initrd or kernel module(s) instead.</p> </li>
</ul> <h3>filesize</h3>
<pre> filesize file
</pre>
<p>This command returns the size of <i>file</i> in bytes.</p>
<p>To get other stats about a file, use &quot;stat&quot;, &quot;lstat&quot;, &quot;is-dir&quot;, &quot;is-file&quot; etc. To get the size of block devices, use &quot;blockdev-getsize64&quot;.</p> <h3>filesystem-available</h3>
<pre> filesystem-available filesystem
</pre>
<p>Check whether libguestfs supports the named filesystem. The argument &quot;filesystem&quot; is a filesystem name, such as &quot;ext3&quot;.</p>
<p>You must call &quot;launch&quot; before using this command.</p>
<p>This is mainly useful as a negative test. If this returns true, it doesn't mean that a particular filesystem can be created or mounted, since filesystems can fail for other reasons such as it being a later version of the filesystem, or having incompatible features, or lacking the right mkfs.&lt;<i>fs</i>&gt; tool.</p>
<p>See also &quot;available&quot;, &quot;feature-available&quot;, &quot;AVAILABILITY&quot; in <b>guestfs</b>(3).</p> <h3>filesystem-walk</h3>
<pre> filesystem-walk device
</pre>
<p>Walk through the internal structures of a disk partition (eg. <i>/dev/sda1</i>) in order to return a list of all the files and directories stored within.</p>
<p>It is not necessary to mount the disk partition to run this command.</p>
<p>All entries in the filesystem are returned. This function can list deleted or unaccessible files. The entries are <i>not</i> sorted.</p>
<p>The &quot;tsk_dirent&quot; structure contains the following fields.</p>
<dl> 
<dt>&quot;tsk_inode&quot;</dt> 
<dd>Filesystem reference number of the node. It might be 0 if the node has been deleted.</dd> 
<dt>&quot;tsk_type&quot;</dt> 
<dd>Basic file type information. See below for a detailed list of values.</dd> 
<dt>&quot;tsk_size&quot;</dt> 
<dd>File size in bytes. It might be -1 if the node has been deleted.</dd> 
<dt>&quot;tsk_name&quot;</dt> 
<dd>The file path relative to its directory.</dd> 
<dt>&quot;tsk_flags&quot;</dt> 
<dd>Bitfield containing extra information regarding the entry. It contains the logical OR of the following values:</dd>
</dl> <dl> 
<dt>0x0001</dt> 
<dd>If set to 1, the file is allocated and visible within the filesystem. Otherwise, the file has been deleted. Under certain circumstances, the function &quot;download_inode&quot; can be used to recover deleted files.</dd> 
<dt>0x0002</dt> 
<dd>Filesystem such as NTFS and Ext2 or greater, separate the file name from the metadata structure. The bit is set to 1 when the file name is in an unallocated state and the metadata structure is in an allocated one. This generally implies the metadata has been reallocated to a new file. Therefore, information such as file type, file size, timestamps, number of links and symlink target might not correspond with the ones of the original deleted entry.</dd> 
<dt>0x0004</dt> 
<dd>The bit is set to 1 when the file is compressed using filesystem native compression support (NTFS). The API is not able to detect application level compression.</dd>
</dl> 
<dl> 
<dt>&quot;tsk_atime_sec&quot;</dt> 
 
<dt>&quot;tsk_atime_nsec&quot;</dt> 
 
<dt>&quot;tsk_mtime_sec&quot;</dt> 
 
<dt>&quot;tsk_mtime_nsec&quot;</dt> 
 
<dt>&quot;tsk_ctime_sec&quot;</dt> 
 
<dt>&quot;tsk_ctime_nsec&quot;</dt> 
 
<dt>&quot;tsk_crtime_sec&quot;</dt> 
 
<dt>&quot;tsk_crtime_nsec&quot;</dt> 
<dd>Respectively, access, modification, last status change and creation time in Unix format in seconds and nanoseconds.</dd> 
<dt>&quot;tsk_nlink&quot;</dt> 
<dd>Number of file names pointing to this entry.</dd> 
<dt>&quot;tsk_link&quot;</dt> 
<dd>If the entry is a symbolic link, this field will contain the path to the target file.</dd>
</dl>
<p>The &quot;tsk_type&quot; field will contain one of the following characters:</p>
<dl> 
<dt>'b'</dt> 
<dd>Block special</dd> 
<dt>'c'</dt> 
<dd>Char special</dd> 
<dt>'d'</dt> 
<dd>Directory</dd> 
<dt>'f'</dt> 
<dd>FIFO (named pipe)</dd> 
<dt>'l'</dt> 
<dd>Symbolic link</dd> 
<dt>'r'</dt> 
<dd>Regular file</dd> 
<dt>'s'</dt> 
<dd>Socket</dd> 
<dt>'h'</dt> 
<dd>Shadow inode (Solaris)</dd> 
<dt>'w'</dt> 
<dd>Whiteout inode (BSD)</dd> 
<dt>'u'</dt> 
<dd>Unknown file type</dd>
</dl>
<p>This command depends on the feature &quot;libtsk&quot;. See also &quot;feature-available&quot;.</p> <h3>fill</h3>
<pre> fill c len path
</pre>
<p>This command creates a new file called &quot;path&quot;. The initial content of the file is &quot;len&quot; octets of &quot;c&quot;, where &quot;c&quot; must be a number in the range &quot;[0..255]&quot;.</p>
<p>To fill a file with zero bytes (sparsely), it is much more efficient to use &quot;truncate-size&quot;. To create a file with a pattern of repeating bytes use &quot;fill-pattern&quot;.</p> <h3>fill-dir</h3>
<pre> fill-dir dir nr
</pre>
<p>This function, useful for testing filesystems, creates &quot;nr&quot; empty files in the directory &quot;dir&quot; with names 00000000 through &quot;nr-1&quot; (ie. each file name is 8 digits long padded with zeroes).</p> <h3>fill-pattern</h3>
<pre> fill-pattern pattern len path
</pre>
<p>This function is like &quot;fill&quot; except that it creates a new file of length &quot;len&quot; containing the repeating pattern of bytes in &quot;pattern&quot;. The pattern is truncated if necessary to ensure the length of the file is exactly &quot;len&quot; bytes.</p> <h3>find</h3>
<pre> find directory
</pre>
<p>This command lists out all files and directories, recursively, starting at <i>directory</i>. It is essentially equivalent to running the shell command &quot;find directory -print&quot; but some post-processing happens on the output, described below.</p>
<p>This returns a list of strings <i>without any prefix</i>. Thus if the directory structure was:</p>

<pre> /tmp/a
 /tmp/b
 /tmp/c/d
</pre>
<p>then the returned list from &quot;find&quot; <i>/tmp</i> would be 4 elements:</p>

<pre> a
 b
 c
 c/d
</pre>
<p>If <i>directory</i> is not a directory, then this command returns an error.</p>
<p>The returned list is sorted.</p> <h3>find0</h3>
<pre> find0 directory (files|-)
</pre>
<p>This command lists out all files and directories, recursively, starting at <i>directory</i>, placing the resulting list in the external file called <i>files</i>.</p>
<p>This command works the same way as &quot;find&quot; with the following exceptions:</p>
<ul> <li>The resulting list is written to an external file.</li> <li>Items (filenames) in the result are separated by &quot;\0&quot; characters. See <b><a href="/docs/linux/man/1-find/">find</a></b>(1) option <i>-print0</i>.</li> <li>The result list is not sorted.</li>
</ul>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>find-inode</h3>
<pre> find-inode device inode
</pre>
<p>Searches all the entries associated with the given inode.</p>
<p>For each entry, a &quot;tsk_dirent&quot; structure is returned. See &quot;filesystem_walk&quot; for more information about &quot;tsk_dirent&quot; structures.</p>
<p>This command depends on the feature &quot;libtsk&quot;. See also &quot;feature-available&quot;.</p> <h3>findfs-label</h3>
<pre> findfs-label label
</pre>
<p>This command searches the filesystems and returns the one which has the given label. An error is returned if no such filesystem can be found.</p>
<p>To find the label of a filesystem, use &quot;vfs-label&quot;.</p> <h3>findfs-partlabel</h3>
<pre> findfs-partlabel label
</pre>
<p>This command searches the partitions and returns the one which has the given label. An error is returned if no such partition can be found.</p>
<p>To find the label of a partition, use &quot;blkid&quot; (&quot;PART_ENTRY_NAME&quot;).</p> <h3>findfs-partuuid</h3>
<pre> findfs-partuuid uuid
</pre>
<p>This command searches the partitions and returns the one which has the given partition UUID. An error is returned if no such partition can be found.</p>
<p>To find the UUID of a partition, use &quot;blkid&quot; (&quot;PART_ENTRY_UUID&quot;).</p> <h3>findfs-uuid</h3>
<pre> findfs-uuid uuid
</pre>
<p>This command searches the filesystems and returns the one which has the given UUID. An error is returned if no such filesystem can be found.</p>
<p>To find the UUID of a filesystem, use &quot;vfs-uuid&quot;.</p> <h3>fsck</h3>
<pre> fsck fstype device
</pre>
<p>This runs the filesystem checker (fsck) on &quot;device&quot; which should have filesystem type &quot;fstype&quot;.</p>
<p>The returned integer is the status. See <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) for the list of status codes from &quot;fsck&quot;.</p>
<p>Notes:</p>
<ul> <li>Multiple status codes can be summed together.</li> <li>A non-zero return code can mean &quot;success&quot;, for example if errors have been corrected on the filesystem.</li> <li>Checking or repairing NTFS volumes is not supported (by linux-ntfs).</li>
</ul>
<p>This command is entirely equivalent to running &quot;fsck -a -t fstype device&quot;.</p> <h3>fstrim</h3>
<pre> fstrim mountpoint [offset:N] [length:N] [minimumfreeextent:N]
</pre>
<p>Trim the free space in the filesystem mounted on &quot;mountpoint&quot;. The filesystem must be mounted read-write.</p>
<p>The filesystem contents are not affected, but any free space in the filesystem is &quot;trimmed&quot;, that is, given back to the host device, thus making disk images more sparse, allowing unused space in qcow2 files to be reused, etc.</p>
<p>This operation requires support in libguestfs, the mounted filesystem, the host filesystem, qemu and the host kernel. If this support isn't present it may give an error or even appear to run but do nothing.</p>
<p>In the case where the kernel vfs driver does not support trimming, this call will fail with errno set to &quot;ENOTSUP&quot;. Currently this happens when trying to trim FAT filesystems.</p>
<p>See also &quot;zero-free-space&quot;. That is a slightly different operation that turns free space in the filesystem into zeroes. It is valid to call &quot;fstrim&quot; either instead of, or after calling &quot;zero-free-space&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;fstrim&quot;. See also &quot;feature-available&quot;.</p> <h3>get-append</h3>
<pre> get-append
</pre>
<p>Return the additional kernel options which are added to the libguestfs appliance kernel command line.</p>
<p>If &quot;NULL&quot; then no options are added.</p> <h3>get-attach-method</h3>
<pre> get-attach-method
</pre>
<p>Return the current backend.</p>
<p>See &quot;set-backend&quot; and &quot;BACKEND&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;get-backend&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>get-autosync</h3>
<pre> get-autosync
</pre>
<p>Get the autosync flag.</p> <h3>get-backend</h3>
<pre> get-backend
</pre>
<p>Return the current backend.</p>
<p>This handle property was previously called the &quot;attach method&quot;.</p>
<p>See &quot;set-backend&quot; and &quot;BACKEND&quot; in <b>guestfs</b>(3).</p> <h3>get-backend-setting</h3>
<pre> get-backend-setting name
</pre>
<p>Find a backend setting string which is either &quot;name&quot; or begins with &quot;name=&quot;. If &quot;name&quot;, this returns the string &quot;1&quot;. If &quot;name=&quot;, this returns the part after the equals sign (which may be an empty string).</p>
<p>If no such setting is found, this function throws an error. The errno (see &quot;last-errno&quot;) will be &quot;ESRCH&quot; in this case.</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> <h3>get-backend-settings</h3>
<pre> get-backend-settings
</pre>
<p>Return the current backend settings.</p>
<p>This call returns all backend settings strings. If you want to find a single backend setting, see &quot;get-backend-setting&quot;.</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> <h3>get-cachedir</h3>
<pre> get-cachedir
</pre>
<p>Get the directory used by the handle to store the appliance cache.</p> <h3>get-direct</h3>
<pre> get-direct
</pre>
<p>Return the direct appliance mode flag.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;internal-get-console-socket&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>get-e2attrs</h3>
<pre> get-e2attrs file
</pre>
<p>This returns the file attributes associated with <i>file</i>.</p>
<p>The attributes are a set of bits associated with each inode which affect the behaviour of the file. The attributes are returned as a string of letters (described below). The string may be empty, indicating that no file attributes are set for this file.</p>
<p>These attributes are only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p>
<p>The characters (file attributes) in the returned string are currently:</p>
<dl> 
<dt>'A'</dt> 
<dd>When the file is accessed, its atime is not modified.</dd> 
<dt>'a'</dt> 
<dd>The file is append-only.</dd> 
<dt>'c'</dt> 
<dd>The file is compressed on-disk.</dd> 
<dt>'D'</dt> 
<dd>(Directories only.) Changes to this directory are written synchronously to disk.</dd> 
<dt>'d'</dt> 
<dd>The file is not a candidate for backup (see <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8)).</dd> 
<dt>'E'</dt> 
<dd>The file has compression errors.</dd> 
<dt>'e'</dt> 
<dd>The file is using extents.</dd> 
<dt>'h'</dt> 
<dd>The file is storing its blocks in units of the filesystem blocksize instead of sectors.</dd> 
<dt>'I'</dt> 
<dd>(Directories only.) The directory is using hashed trees.</dd> 
<dt>'i'</dt> 
<dd>The file is immutable. It cannot be modified, deleted or renamed. No link can be created to this file.</dd> 
<dt>'j'</dt> 
<dd>The file is data-journaled.</dd> 
<dt>'s'</dt> 
<dd>When the file is deleted, all its blocks will be zeroed.</dd> 
<dt>'S'</dt> 
<dd>Changes to this file are written synchronously to disk.</dd> 
<dt>'T'</dt> 
<dd>(Directories only.) This is a hint to the block allocator that subdirectories contained in this directory should be spread across blocks. If not present, the block allocator will try to group subdirectories together.</dd> 
<dt>'t'</dt> 
<dd>For a file, this disables tail-merging. (Not used by upstream implementations of ext2.)</dd> 
<dt>'u'</dt> 
<dd>When the file is deleted, its blocks will be saved, allowing the file to be undeleted.</dd> 
<dt>'X'</dt> 
<dd>The raw contents of the compressed file may be accessed.</dd> 
<dt>'Z'</dt> 
<dd>The compressed file is dirty.</dd>
</dl>
<p>More file attributes may be added to this list later. Not all file attributes may be set for all kinds of files. For detailed information, consult the <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) man page.</p>
<p>See also &quot;set-e2attrs&quot;.</p>
<p>Don't confuse these attributes with extended attributes (see &quot;getxattr&quot;).</p> <h3>get-e2generation</h3>
<pre> get-e2generation file
</pre>
<p>This returns the ext2 file generation of a file. The generation (which used to be called the &quot;version&quot;) is a number associated with an inode. This is most commonly used by NFS servers.</p>
<p>The generation is only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p>
<p>See &quot;set-e2generation&quot;.</p> <h3>get-e2label</h3>
<pre> get-e2label device
</pre>
<p>This returns the ext2/3/4 filesystem label of the filesystem on &quot;device&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;vfs-label&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>get-e2uuid</h3>
<pre> get-e2uuid device
</pre>
<p>This returns the ext2/3/4 filesystem UUID of the filesystem on &quot;device&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;vfs-uuid&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>get-hv</h3>
<pre> get-hv
</pre>
<p>Return the current hypervisor binary.</p>
<p>If it wasn't set already, then this will return the default qemu binary name.</p>
<p>For some backends this may return an error if called before launch since it may not be possible to get the default hypervisor before the appliance is launched.</p> <h3>get-identifier</h3>
<pre> get-identifier
</pre>
<p>Get the handle identifier. See &quot;set-identifier&quot;.</p> <h3>get-libvirt-requested-credential-challenge</h3>
<pre> get-libvirt-requested-credential-challenge index
</pre>
<p>Get the challenge (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a challenge, this returns the empty string &quot;&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <h3>get-libvirt-requested-credential-defresult</h3>
<pre> get-libvirt-requested-credential-defresult index
</pre>
<p>Get the default result (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a default result, this returns the empty string &quot;&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <h3>get-libvirt-requested-credential-prompt</h3>
<pre> get-libvirt-requested-credential-prompt index
</pre>
<p>Get the prompt (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a prompt, this returns the empty string &quot;&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <h3>get-libvirt-requested-credentials</h3>
<pre> get-libvirt-requested-credentials
</pre>
<p>This should only be called during the event callback for events of type &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;.</p>
<p>Return the list of credentials requested by libvirt. Possible values are a subset of the strings provided when you called &quot;set-libvirt-supported-credentials&quot;.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <h3>get-memsize</h3>
<pre> get-memsize
</pre>
<p>This gets the memory size in megabytes allocated to the hypervisor.</p>
<p>If &quot;set-memsize&quot; was not called on this handle, and if &quot;LIBGUESTFS_MEMSIZE&quot; was not set, then this returns the compiled-in default value for memsize.</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p> <h3>get-network</h3>
<pre> get-network
</pre>
<p>This returns the enable network flag.</p> <h3>get-path</h3>
<pre> get-path
</pre>
<p>Return the current search path.</p>
<p>This is always non-NULL. If it wasn't set already, then this will return the default path.</p> <h3>get-pgroup</h3>
<pre> get-pgroup
</pre>
<p>This returns the process group flag.</p> <h3>get-pid</h3> <h3>pid</h3>
<pre> get-pid
</pre>
<p>Return the process ID of the hypervisor. If there is no hypervisor running, then this will return an error.</p>
<p>This is an internal call used for debugging and testing.</p> <h3>get-program</h3>
<pre> get-program
</pre>
<p>Get the program name. See &quot;set-program&quot;.</p> <h3>get-qemu</h3>
<pre> get-qemu
</pre>
<p>Return the current hypervisor binary (usually qemu).</p>
<p>This is always non-NULL. If it wasn't set already, then this will return the default qemu binary name.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;get-hv&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>get-recovery-proc</h3>
<pre> get-recovery-proc
</pre>
<p>Return the recovery process enabled flag.</p> <h3>get-selinux</h3>
<pre> get-selinux
</pre>
<p>This returns the current setting of the selinux flag which is passed to the appliance at boot time. See &quot;set-selinux&quot;.</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;selinux-relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>get-smp</h3>
<pre> get-smp
</pre>
<p>This returns the number of virtual CPUs assigned to the appliance.</p> <h3>get-sockdir</h3>
<pre> get-sockdir
</pre>
<p>Get the directory used by the handle to store temporary socket and PID files.</p>
<p>This is different from &quot;get-tmpdir&quot;, as we need shorter paths for sockets (due to the limited buffers of filenames for UNIX sockets), and &quot;get-tmpdir&quot; may be too long for them. Furthermore, sockets and PID files must be accessible to such background services started by libguestfs that may not have permission to access the temporary directory returned by &quot;get-tmpdir&quot;.</p>
<p>The environment variable &quot;XDG_RUNTIME_DIR&quot; controls the default value: If &quot;XDG_RUNTIME_DIR&quot; is set, then that is the default. Else <i>/tmp</i> is the default.</p> <h3>get-tmpdir</h3>
<pre> get-tmpdir
</pre>
<p>Get the directory used by the handle to store temporary files.</p> <h3>get-trace</h3>
<pre> get-trace
</pre>
<p>Return the command trace flag.</p> <h3>get-umask</h3>
<pre> get-umask
</pre>
<p>Return the current umask. By default the umask is 022 unless it has been set by calling &quot;umask&quot;.</p> <h3>get-verbose</h3>
<pre> get-verbose
</pre>
<p>This returns the verbose messages flag.</p> <h3>getcon</h3>
<pre> getcon
</pre>
<p>This gets the SELinux security context of the daemon.</p>
<p>See the documentation about SELINUX in <b>guestfs</b>(3), and &quot;setcon&quot;</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;selinux-relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;selinux&quot;. See also &quot;feature-available&quot;.</p> <h3>getxattr</h3>
<pre> getxattr path name
</pre>
<p>Get a single extended attribute from file &quot;path&quot; named &quot;name&quot;. This call follows symlinks. If you want to lookup an extended attribute for the symlink itself, use &quot;lgetxattr&quot;.</p>
<p>Normally it is better to get all extended attributes from a file in one go by calling &quot;getxattrs&quot;. However some Linux filesystem implementations are buggy and do not provide a way to list out attributes. For these filesystems (notably ntfs-3g) you have to know the names of the extended attributes you want in advance and call this function.</p>
<p>Extended attribute values are blobs of binary data. If there is no extended attribute named &quot;name&quot;, this returns an error.</p>
<p>See also: &quot;getxattrs&quot;, &quot;lgetxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>getxattrs</h3>
<pre> getxattrs path
</pre>
<p>This call lists the extended attributes of the file or directory &quot;path&quot;.</p>
<p>At the system call level, this is a combination of the <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2) and <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) calls.</p>
<p>See also: &quot;lgetxattrs&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>glob-expand</h3> <h3>glob-expand-opts</h3>
<pre> glob-expand pattern [directoryslash:true|false]
</pre>
<p>This command searches for all the pathnames matching &quot;pattern&quot; according to the wildcard expansion rules used by the shell.</p>
<p>If no paths match, then this returns an empty list (note: not an error).</p>
<p>It is just a wrapper around the C <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) function with flags &quot;GLOB_MARK|GLOB_BRACE&quot;. See that manual page for more details.</p>
<p>&quot;directoryslash&quot; controls whether use the &quot;GLOB_MARK&quot; flag for <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3), and it defaults to true. It can be explicitly set as off to return no trailing slashes in filenames of directories.</p>
<p>Notice that there is no equivalent command for expanding a device name (eg. <i>/dev/sd*</i>). Use &quot;list-devices&quot;, &quot;list-partitions&quot; etc functions instead.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>grep</h3> <h3>grep-opts</h3>
<pre> grep regex path [extended:true|false] [fixed:true|false] [insensitive:true|false] [compressed:true|false]
</pre>
<p>This calls the external <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) program and returns the matching lines.</p>
<p>The optional flags are:</p>
<dl> 
<dt>&quot;extended&quot;</dt> 
<dd>Use extended regular expressions. This is the same as using the <i>-E</i> flag.</dd> 
<dt>&quot;fixed&quot;</dt> 
<dd>Match fixed (don't use regular expressions). This is the same as using the <i>-F</i> flag.</dd> 
<dt>&quot;insensitive&quot;</dt> 
<dd>Match case-insensitive. This is the same as using the <i>-i</i> flag.</dd> 
<dt>&quot;compressed&quot;</dt> 
<dd>Use <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) instead of <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1). This allows the input to be compress- or gzip-compressed.</dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>grepi</h3>
<pre> grepi regex path
</pre>
<p>This calls the external &quot;grep -i&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>grub-install</h3>
<pre> grub-install root device
</pre>
<p>This command installs GRUB 1 (the Grand Unified Bootloader) on &quot;device&quot;, with the root directory being &quot;root&quot;.</p>
<p>Notes:</p>
<ul> <li>There is currently no way in the API to install grub2, which is used by most modern Linux guests. It is possible to run the grub2 command from the guest, although see the caveats in &quot;RUNNING COMMANDS&quot; in <b>guestfs</b>(3).</li> <li>This uses <b><a href="/docs/linux/man/8-grub-install/">grub-install</a></b>(8) from the host. Unfortunately grub is not always compatible with itself, so this only works in rather narrow circumstances. Careful testing with each guest version is advisable.</li> <li>If grub-install reports the error &quot;No suitable drive was found in the generated device map.&quot; it may be that you need to create a <i>/boot/grub/device.map</i> file first that contains the mapping between grub device names and Linux device names. It is usually sufficient to create a file containing:  <pre> (hd0) /dev/vda
    </pre> <p>replacing <i>/dev/vda</i> with the name of the installation device.</p> </li>
</ul>
<p>This command depends on the feature &quot;grub&quot;. See also &quot;feature-available&quot;.</p> <h3>head</h3>
<pre> head path
</pre>
<p>This command returns up to the first 10 lines of a file as a list of strings.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>head-n</h3>
<pre> head-n nrlines path
</pre>
<p>If the parameter &quot;nrlines&quot; is a positive number, this returns the first &quot;nrlines&quot; lines of the file &quot;path&quot;.</p>
<p>If the parameter &quot;nrlines&quot; is a negative number, this returns lines from the file &quot;path&quot;, excluding the last &quot;nrlines&quot; lines.</p>
<p>If the parameter &quot;nrlines&quot; is zero, this returns an empty list.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>hexdump</h3>
<pre> hexdump path
</pre>
<p>This runs &quot;hexdump -C&quot; on the given &quot;path&quot;. The result is the human-readable, canonical hex dump of the file.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>hivex-close</h3>
<pre> hivex-close
</pre>
<p>Close the current hivex handle.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-commit</h3>
<pre> hivex-commit filename
</pre>
<p>Commit (write) changes to the hive.</p>
<p>If the optional <i>filename</i> parameter is null, then the changes are written back to the same hive that was opened. If this is not null then they are written to the alternate filename given and the original hive is left untouched.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-add-child</h3>
<pre> hivex-node-add-child parent name
</pre>
<p>Add a child node to &quot;parent&quot; named &quot;name&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-children</h3>
<pre> hivex-node-children nodeh
</pre>
<p>Return the list of nodes which are subkeys of &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-delete-child</h3>
<pre> hivex-node-delete-child nodeh
</pre>
<p>Delete &quot;nodeh&quot;, recursively if necessary.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-get-child</h3>
<pre> hivex-node-get-child nodeh name
</pre>
<p>Return the child of &quot;nodeh&quot; with the name &quot;name&quot;, if it exists. This can return 0 meaning the name was not found.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-get-value</h3>
<pre> hivex-node-get-value nodeh key
</pre>
<p>Return the value attached to &quot;nodeh&quot; which has the name &quot;key&quot;, if it exists. This can return 0 meaning the key was not found.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-name</h3>
<pre> hivex-node-name nodeh
</pre>
<p>Return the name of &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-parent</h3>
<pre> hivex-node-parent nodeh
</pre>
<p>Return the parent node of &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-set-value</h3>
<pre> hivex-node-set-value nodeh key t val
</pre>
<p>Set or replace a single value under the node &quot;nodeh&quot;. The &quot;key&quot; is the name, &quot;t&quot; is the type, and &quot;val&quot; is the data.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-node-values</h3>
<pre> hivex-node-values nodeh
</pre>
<p>Return the array of (key, datatype, data) tuples attached to &quot;nodeh&quot;.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-open</h3>
<pre> hivex-open filename [verbose:true|false] [debug:true|false] [write:true|false] [unsafe:true|false]
</pre>
<p>Open the Windows Registry hive file named <i>filename</i>. If there was any previous hivex handle associated with this guestfs session, then it is closed.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-root</h3>
<pre> hivex-root
</pre>
<p>Return the root node of the hive.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-value-key</h3>
<pre> hivex-value-key valueh
</pre>
<p>Return the key (name) field of a (key, datatype, data) tuple.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-value-string</h3>
<pre> hivex-value-string valueh
</pre>
<p>This calls &quot;hivex-value-value&quot; (which returns the data field from a hivex value tuple). It then assumes that the field is a UTF-16LE string and converts the result to UTF-8 (or if this is not possible, it returns an error).</p>
<p>This is useful for reading strings out of the Windows registry. However it is not foolproof because the registry is not strongly-typed and fields can contain arbitrary or unexpected data.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-value-type</h3>
<pre> hivex-value-type valueh
</pre>
<p>Return the data type field from a (key, datatype, data) tuple.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-value-utf8</h3>
<pre> hivex-value-utf8 valueh
</pre>
<p>This calls &quot;hivex-value-value&quot; (which returns the data field from a hivex value tuple). It then assumes that the field is a UTF-16LE string and converts the result to UTF-8 (or if this is not possible, it returns an error).</p>
<p>This is useful for reading strings out of the Windows registry. However it is not foolproof because the registry is not strongly-typed and fields can contain arbitrary or unexpected data.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;hivex-value-string&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>hivex-value-value</h3>
<pre> hivex-value-value valueh
</pre>
<p>Return the data field of a (key, datatype, data) tuple.</p>
<p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p>
<p>See also: &quot;hivex-value-utf8&quot;.</p>
<p>This command depends on the feature &quot;hivex&quot;. See also &quot;feature-available&quot;.</p> <h3>initrd-cat</h3>
<pre> initrd-cat initrdpath filename
</pre>
<p>This command unpacks the file <i>filename</i> from the initrd file called <i>initrdpath</i>. The filename must be given <i>without</i> the initial <i>/</i> character.</p>
<p>For example, in guestfish you could use the following command to examine the boot script (usually called <i>/init</i>) contained in a Linux initrd or initramfs image:</p>

<pre> initrd-cat /boot/initrd-&lt;version&gt;.img init
</pre>
<p>See also &quot;initrd-list&quot;.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>initrd-list</h3>
<pre> initrd-list path
</pre>
<p>This command lists out files contained in an initrd.</p>
<p>The files are listed without any initial <i>/</i> character. The files are listed in the order they appear (not necessarily alphabetical). Directory names are listed as separate items.</p>
<p>Old Linux kernels (2.4 and earlier) used a compressed ext2 filesystem as initrd. We <i>only</i> support the newer initramfs format (compressed cpio files).</p> <h3>inotify-add-watch</h3>
<pre> inotify-add-watch path mask
</pre>
<p>Watch &quot;path&quot; for the events listed in &quot;mask&quot;.</p>
<p>Note that if &quot;path&quot; is a directory then events within that directory are watched, but this does <i>not</i> happen recursively (in subdirectories).</p>
<p>Note for non-C or non-Linux callers: the inotify events are defined by the Linux kernel ABI and are listed in <i>/usr/include/sys/inotify.h</i>.</p>
<p>This command depends on the feature &quot;inotify&quot;. See also &quot;feature-available&quot;.</p> <h3>inotify-close</h3>
<pre> inotify-close
</pre>
<p>This closes the inotify handle which was previously opened by inotify_init. It removes all watches, throws away any pending events, and deallocates all resources.</p>
<p>This command depends on the feature &quot;inotify&quot;. See also &quot;feature-available&quot;.</p> <h3>inotify-files</h3>
<pre> inotify-files
</pre>
<p>This function is a helpful wrapper around &quot;inotify-read&quot; which just returns a list of pathnames of objects that were touched. The returned pathnames are sorted and deduplicated.</p>
<p>This command depends on the feature &quot;inotify&quot;. See also &quot;feature-available&quot;.</p> <h3>inotify-init</h3>
<pre> inotify-init maxevents
</pre>
<p>This command creates a new inotify handle. The inotify subsystem can be used to notify events which happen to objects in the guest filesystem.</p>
<p>&quot;maxevents&quot; is the maximum number of events which will be queued up between calls to &quot;inotify-read&quot; or &quot;inotify-files&quot;. If this is passed as 0, then the kernel (or previously set) default is used. For Linux 2.6.29 the default was 16384 events. Beyond this limit, the kernel throws away events, but records the fact that it threw them away by setting a flag &quot;IN_Q_OVERFLOW&quot; in the returned structure list (see &quot;inotify-read&quot;).</p>
<p>Before any events are generated, you have to add some watches to the internal watch list. See: &quot;inotify-add-watch&quot; and &quot;inotify-rm-watch&quot;.</p>
<p>Queued up events should be read periodically by calling &quot;inotify-read&quot; (or &quot;inotify-files&quot; which is just a helpful wrapper around &quot;inotify-read&quot;). If you don't read the events out often enough then you risk the internal queue overflowing.</p>
<p>The handle should be closed after use by calling &quot;inotify-close&quot;. This also removes any watches automatically.</p>
<p>See also <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) for an overview of the inotify interface as exposed by the Linux kernel, which is roughly what we expose via libguestfs. Note that there is one global inotify handle per libguestfs instance.</p>
<p>This command depends on the feature &quot;inotify&quot;. See also &quot;feature-available&quot;.</p> <h3>inotify-read</h3>
<pre> inotify-read
</pre>
<p>Return the complete queue of events that have happened since the previous read call.</p>
<p>If no events have happened, this returns an empty list.</p>
<p><i>Note</i>: In order to make sure that all events have been read, you must call this function repeatedly until it returns an empty list. The reason is that the call will read events up to the maximum appliance-to-host message size and leave remaining events in the queue.</p>
<p>This command depends on the feature &quot;inotify&quot;. See also &quot;feature-available&quot;.</p> <h3>inotify-rm-watch</h3>
<pre> inotify-rm-watch wd
</pre>
<p>Remove a previously defined inotify watch. See &quot;inotify-add-watch&quot;.</p>
<p>This command depends on the feature &quot;inotify&quot;. See also &quot;feature-available&quot;.</p> <h3>inspect-get-arch</h3>
<pre> inspect-get-arch root
</pre>
<p>This returns the architecture of the inspected operating system. The possible return values are listed under &quot;file-architecture&quot;.</p>
<p>If the architecture could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-build-id</h3>
<pre> inspect-get-build-id root
</pre>
<p>This returns the build ID of the system, or the string &quot;unknown&quot; if the system does not have a build ID.</p>
<p>For Windows, this gets the build number. Although it is returned as a string, it is (so far) always a number. See https://en.wikipedia.org/wiki/List_of_Microsoft_Windows_versions for some possible values.</p>
<p>For Linux, this returns the &quot;BUILD_ID&quot; string from <i>/etc/os-release</i>, although this is not often used.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-distro</h3>
<pre> inspect-get-distro root
</pre>
<p>This returns the distro (distribution) of the inspected operating system.</p>
<p>Currently defined distros are:</p>
<dl> 
<dt>&quot;alpinelinux&quot;</dt> 
<dd>Alpine Linux.</dd> 
<dt>&quot;altlinux&quot;</dt> 
<dd>ALT Linux.</dd> 
<dt>&quot;archlinux&quot;</dt> 
<dd>Arch Linux.</dd> 
<dt>&quot;buildroot&quot;</dt> 
<dd>Buildroot-derived distro, but not one we specifically recognize.</dd> 
<dt>&quot;centos&quot;</dt> 
<dd>CentOS.</dd> 
<dt>&quot;circle&quot;</dt> 
<dd>Circle Linux.</dd> 
<dt>&quot;cirros&quot;</dt> 
<dd>Cirros.</dd> 
<dt>&quot;coreos&quot;</dt> 
<dd>CoreOS.</dd> 
<dt>&quot;debian&quot;</dt> 
<dd>Debian.</dd> 
<dt>&quot;fedora&quot;</dt> 
<dd>Fedora.</dd> 
<dt>&quot;freebsd&quot;</dt> 
<dd>FreeBSD.</dd> 
<dt>&quot;freedos&quot;</dt> 
<dd>FreeDOS.</dd> 
<dt>&quot;frugalware&quot;</dt> 
<dd>Frugalware.</dd> 
<dt>&quot;gentoo&quot;</dt> 
<dd>Gentoo.</dd> 
<dt>&quot;kalilinux&quot;</dt> 
<dd>Kali Linux.</dd> 
<dt>&quot;kylin&quot;</dt> 
<dd>Kylin.</dd> 
<dt>&quot;linuxmint&quot;</dt> 
<dd>Linux Mint.</dd> 
<dt>&quot;mageia&quot;</dt> 
<dd>Mageia.</dd> 
<dt>&quot;mandriva&quot;</dt> 
<dd>Mandriva.</dd> 
<dt>&quot;meego&quot;</dt> 
<dd>MeeGo.</dd> 
<dt>&quot;msdos&quot;</dt> 
<dd>Microsoft DOS.</dd> 
<dt>&quot;neokylin&quot;</dt> 
<dd>NeoKylin.</dd> 
<dt>&quot;netbsd&quot;</dt> 
<dd>NetBSD.</dd> 
<dt>&quot;openbsd&quot;</dt> 
<dd>OpenBSD.</dd> 
<dt>&quot;openeuler&quot;</dt> 
<dd>openEuler.</dd> 
<dt>&quot;openmandriva&quot;</dt> 
<dd>OpenMandriva Lx.</dd> 
<dt>&quot;opensuse&quot;</dt> 
<dd>OpenSUSE.</dd> 
<dt>&quot;oraclelinux&quot;</dt> 
<dd>Oracle Linux.</dd> 
<dt>&quot;pardus&quot;</dt> 
<dd>Pardus.</dd> 
<dt>&quot;pldlinux&quot;</dt> 
<dd>PLD Linux.</dd> 
<dt>&quot;redhat-based&quot;</dt> 
<dd>Some Red Hat-derived distro.</dd> 
<dt>&quot;rhel&quot;</dt> 
<dd>Red Hat Enterprise Linux.</dd> 
<dt>&quot;rocky&quot;</dt> 
<dd>Rocky Linux.</dd> 
<dt>&quot;scientificlinux&quot;</dt> 
<dd>Scientific Linux.</dd> 
<dt>&quot;slackware&quot;</dt> 
<dd>Slackware.</dd> 
<dt>&quot;sles&quot;</dt> 
<dd>SuSE Linux Enterprise Server or Desktop.</dd> 
<dt>&quot;suse-based&quot;</dt> 
<dd>Some openSuSE-derived distro.</dd> 
<dt>&quot;ttylinux&quot;</dt> 
<dd>ttylinux.</dd> 
<dt>&quot;ubuntu&quot;</dt> 
<dd>Ubuntu.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The distro could not be determined.</dd> 
<dt>&quot;voidlinux&quot;</dt> 
<dd>Void Linux.</dd> 
<dt>&quot;windows&quot;</dt> 
<dd>Windows does not have distributions. This string is returned if the OS type is Windows.</dd>
</dl>
<p>Future versions of libguestfs may return other strings here. The caller should be prepared to handle any string.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-drive-mappings</h3>
<pre> inspect-get-drive-mappings root
</pre>
<p>This call is useful for Windows which uses a primitive system of assigning drive letters (like <i>C:\</i>) to partitions. This inspection API examines the Windows Registry to find out how disks/partitions are mapped to drive letters, and returns a hash table as in the example below:</p>

<pre> C      =&gt;     /dev/vda2
 E      =&gt;     /dev/vdb1
 F      =&gt;     /dev/vdc1
</pre>
<p>Note that keys are drive letters. For Windows, the key is case insensitive and just contains the drive letter, without the customary colon separator character.</p>
<p>In future we may support other operating systems that also used drive letters, but the keys for those might not be case insensitive and might be longer than 1 character. For example in OS-9, hard drives were named &quot;h0&quot;, &quot;h1&quot; etc.</p>
<p>For Windows guests, currently only hard drive mappings are returned. Removable disks (eg. DVD-ROMs) are ignored.</p>
<p>For guests that do not use drive mappings, or if the drive mappings could not be determined, this returns an empty hash table.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;inspect-get-mountpoints&quot;, &quot;inspect-get-filesystems&quot;.</p> <h3>inspect-get-filesystems</h3>
<pre> inspect-get-filesystems root
</pre>
<p>This returns a list of all the filesystems that we think are associated with this operating system. This includes the root filesystem, other ordinary filesystems, and non-mounted devices like swap partitions.</p>
<p>In the case of a multi-boot virtual machine, it is possible for a filesystem to be shared between operating systems.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;inspect-get-mountpoints&quot;.</p> <h3>inspect-get-format</h3>
<pre> inspect-get-format root
</pre>
<p>Before libguestfs 1.38, there was some unreliable support for detecting installer CDs. This API would return:</p>
<dl> 
<dt>&quot;installed&quot;</dt> 
<dd>This is an installed operating system.</dd> 
<dt>&quot;installer&quot;</dt> 
<dd>The disk image being inspected is not an installed operating system, but a <i>bootable</i> install disk, live CD, or similar.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The format of this disk image is not known.</dd>
</dl>
<p>In libguestfs ≥ 1.38, this only returns &quot;installed&quot;. Use libosinfo directly to detect installer CDs.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>inspect-get-hostname</h3>
<pre> inspect-get-hostname root
</pre>
<p>This function returns the hostname of the operating system as found by inspection of the guest’s configuration files.</p>
<p>If the hostname could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-icon</h3>
<pre> inspect-get-icon root [favicon:true|false] [highquality:true|false]
</pre>
<p>This function returns an icon corresponding to the inspected operating system. The icon is returned as a buffer containing a PNG image (re-encoded to PNG if necessary).</p>
<p>If it was not possible to get an icon this function returns a zero-length (non-NULL) buffer. <i>Callers must check for this case</i>.</p>
<p>Libguestfs will start by looking for a file called <i>/etc/favicon.png</i> or <i>C:\etc\favicon.png</i> and if it has the correct format, the contents of this file will be returned. You can disable favicons by passing the optional &quot;favicon&quot; boolean as false (default is true).</p>
<p>If finding the favicon fails, then we look in other places in the guest for a suitable icon.</p>
<p>If the optional &quot;highquality&quot; boolean is true then only high quality icons are returned, which means only icons of high resolution with an alpha channel. The default (false) is to return any icon we can, even if it is of substandard quality.</p>
<p>Notes:</p>
<ul> <li>Unlike most other inspection API calls, the guest’s disks must be mounted up before you call this, since it needs to read information from the guest filesystem during the call.</li> <li><b>Security:</b> The icon data comes from the untrusted guest, and should be treated with caution. PNG files have been known to contain exploits. Ensure that libpng (or other relevant libraries) are fully up to date before trying to process or display the icon.</li> <li>The PNG image returned can be any size. It might not be square. Libguestfs tries to return the largest, highest quality icon available. The application must scale the icon to the required size.</li> <li>Extracting icons from Windows guests requires the external <b><a href="/docs/linux/man/1-wrestool/">wrestool</a></b>(1) program from the &quot;icoutils&quot; package, and several programs (<b><a href="/docs/linux/man/1-bmptopnm/">bmptopnm</a></b>(1), <b><a href="/docs/linux/man/1-pnmtopng/">pnmtopng</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1)) from the &quot;netpbm&quot; package. These must be installed separately.</li> <li>Operating system icons are usually trademarks. Seek legal advice before using trademarks in applications.</li>
</ul>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>inspect-get-major-version</h3>
<pre> inspect-get-major-version root
</pre>
<p>This returns the major version number of the inspected operating system.</p>
<p>Windows uses a consistent versioning scheme which is <i>not</i> reflected in the popular public names used by the operating system. Notably the operating system known as &quot;Windows 7&quot; is really version 6.1 (ie. major = 6, minor = 1). You can find out the real versions corresponding to releases of Windows by consulting Wikipedia or MSDN.</p>
<p>If the version could not be determined, then 0 is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-minor-version</h3>
<pre> inspect-get-minor-version root
</pre>
<p>This returns the minor version number of the inspected operating system.</p>
<p>If the version could not be determined, then 0 is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;inspect-get-major-version&quot;.</p> <h3>inspect-get-mountpoints</h3>
<pre> inspect-get-mountpoints root
</pre>
<p>This returns a hash of where we think the filesystems associated with this operating system should be mounted. Callers should note that this is at best an educated guess made by reading configuration files such as <i>/etc/fstab</i>. <i>In particular note</i> that this may return filesystems which are non-existent or not mountable and callers should be prepared to handle or ignore failures if they try to mount them.</p>
<p>Each element in the returned hashtable has a key which is the path of the mountpoint (eg. <i>/boot</i>) and a value which is the filesystem that would be mounted there (eg. <i>/dev/sda1</i>).</p>
<p>Non-mounted devices such as swap devices are <i>not</i> returned in this list.</p>
<p>For operating systems like Windows which still use drive letters, this call will only return an entry for the first drive &quot;mounted on&quot; <i>/</i>. For information about the mapping of drive letters to partitions, see &quot;inspect-get-drive-mappings&quot;.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;inspect-get-filesystems&quot;.</p> <h3>inspect-get-osinfo</h3>
<pre> inspect-get-osinfo root
</pre>
<p>This function returns a possible short ID for libosinfo corresponding to the guest.</p>
<p><i>Note:</i> The returned ID is only a guess by libguestfs, and nothing ensures that it actually exists in osinfo-db.</p>
<p>If no ID could not be determined, then the string &quot;unknown&quot; is returned.</p> <h3>inspect-get-package-format</h3>
<pre> inspect-get-package-format root
</pre>
<p>This function and &quot;inspect-get-package-management&quot; return the package format and package management tool used by the inspected operating system. For example for Fedora these functions would return &quot;rpm&quot; (package format), and &quot;yum&quot; or &quot;dnf&quot; (package management).</p>
<p>This returns the string &quot;unknown&quot; if we could not determine the package format <i>or</i> if the operating system does not have a real packaging system (eg. Windows).</p>
<p>Possible strings include: &quot;rpm&quot;, &quot;deb&quot;, &quot;ebuild&quot;, &quot;pisi&quot;, &quot;pacman&quot;, &quot;pkgsrc&quot;, &quot;apk&quot;, &quot;xbps&quot;. Future versions of libguestfs may return other strings.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-package-management</h3>
<pre> inspect-get-package-management root
</pre>
<p>&quot;inspect-get-package-format&quot; and this function return the package format and package management tool used by the inspected operating system. For example for Fedora these functions would return &quot;rpm&quot; (package format), and &quot;yum&quot; or &quot;dnf&quot; (package management).</p>
<p>This returns the string &quot;unknown&quot; if we could not determine the package management tool <i>or</i> if the operating system does not have a real packaging system (eg. Windows).</p>
<p>Possible strings include: &quot;yum&quot;, &quot;dnf&quot;, &quot;up2date&quot;, &quot;apt&quot; (for all Debian derivatives), &quot;portage&quot;, &quot;pisi&quot;, &quot;pacman&quot;, &quot;urpmi&quot;, &quot;zypper&quot;, &quot;apk&quot;, &quot;xbps&quot;. Future versions of libguestfs may return other strings.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-product-name</h3>
<pre> inspect-get-product-name root
</pre>
<p>This returns the product name of the inspected operating system. The product name is generally some freeform string which can be displayed to the user, but should not be parsed by programs.</p>
<p>If the product name could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-product-variant</h3>
<pre> inspect-get-product-variant root
</pre>
<p>This returns the product variant of the inspected operating system.</p>
<p>For Windows guests, this returns the contents of the Registry key &quot;HKLM\Software\Microsoft\Windows NT\CurrentVersion&quot; &quot;InstallationType&quot; which is usually a string such as &quot;Client&quot; or &quot;Server&quot; (other values are possible). This can be used to distinguish consumer and enterprise versions of Windows that have the same version number (for example, Windows 7 and Windows 2008 Server are both version 6.1, but the former is &quot;Client&quot; and the latter is &quot;Server&quot;).</p>
<p>For enterprise Linux guests, in future we intend this to return the product variant such as &quot;Desktop&quot;, &quot;Server&quot; and so on. But this is not implemented at present.</p>
<p>If the product variant could not be determined, then the string &quot;unknown&quot; is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;inspect-get-product-name&quot;, &quot;inspect-get-major-version&quot;.</p> <h3>inspect-get-roots</h3>
<pre> inspect-get-roots
</pre>
<p>This function is a convenient way to get the list of root devices, as returned from a previous call to &quot;inspect-os&quot;, but without redoing the whole inspection process.</p>
<p>This returns an empty list if either no root devices were found or the caller has not called &quot;inspect-os&quot;.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-type</h3>
<pre> inspect-get-type root
</pre>
<p>This returns the type of the inspected operating system. Currently defined types are:</p>
<dl> 
<dt>&quot;linux&quot;</dt> 
<dd>Any Linux-based operating system.</dd> 
<dt>&quot;windows&quot;</dt> 
<dd>Any Microsoft Windows operating system.</dd> 
<dt>&quot;freebsd&quot;</dt> 
<dd>FreeBSD.</dd> 
<dt>&quot;netbsd&quot;</dt> 
<dd>NetBSD.</dd> 
<dt>&quot;openbsd&quot;</dt> 
<dd>OpenBSD.</dd> 
<dt>&quot;hurd&quot;</dt> 
<dd>GNU/Hurd.</dd> 
<dt>&quot;dos&quot;</dt> 
<dd>MS-DOS, FreeDOS and others.</dd> 
<dt>&quot;minix&quot;</dt> 
<dd>MINIX.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The operating system type could not be determined.</dd>
</dl>
<p>Future versions of libguestfs may return other strings here. The caller should be prepared to handle any string.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-windows-current-control-set</h3>
<pre> inspect-get-windows-current-control-set root
</pre>
<p>This returns the Windows CurrentControlSet of the inspected guest. The CurrentControlSet is a registry key name such as &quot;ControlSet001&quot;.</p>
<p>This call assumes that the guest is Windows and that the Registry could be examined by inspection. If this is not the case then an error is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-windows-group-policy</h3>
<pre> inspect-get-windows-group-policy root
</pre>
<p>This returns true if the Windows guest has group policy. Group policy can interfere with device driver installation, preventing libguestfs features like driver injection from working.</p>
<p>Note that the presence of group policy is only an indication that there may be a problem with driver installation. As group policy is extremely complex and covers many different aspects of Windows configuration, and we make no attempt to parse it, presence of group policy should only raise a warning.</p>
<p>This call assumes that the guest is Windows and that the Registry could be examined by inspection. If this is not the case then an error is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-windows-software-hive</h3>
<pre> inspect-get-windows-software-hive root
</pre>
<p>This returns the path to the hive (binary Windows Registry file) corresponding to HKLM\SOFTWARE.</p>
<p>This call assumes that the guest is Windows and that the guest has a software hive file with the right name. If this is not the case then an error is returned. This call does not check that the hive is a valid Windows Registry hive.</p>
<p>You can use &quot;hivex-open&quot; to read or write to the hive.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-windows-system-hive</h3>
<pre> inspect-get-windows-system-hive root
</pre>
<p>This returns the path to the hive (binary Windows Registry file) corresponding to HKLM\SYSTEM.</p>
<p>This call assumes that the guest is Windows and that the guest has a system hive file with the right name. If this is not the case then an error is returned. This call does not check that the hive is a valid Windows Registry hive.</p>
<p>You can use &quot;hivex-open&quot; to read or write to the hive.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-get-windows-systemroot</h3>
<pre> inspect-get-windows-systemroot root
</pre>
<p>This returns the Windows systemroot of the inspected guest. The systemroot is a directory path such as <i>/WINDOWS</i>.</p>
<p>This call assumes that the guest is Windows and that the systemroot could be determined by inspection. If this is not the case then an error is returned.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-is-live</h3>
<pre> inspect-is-live root
</pre>
<p>This is deprecated and always returns &quot;false&quot;.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>inspect-is-multipart</h3>
<pre> inspect-is-multipart root
</pre>
<p>This is deprecated and always returns &quot;false&quot;.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>inspect-is-netinst</h3>
<pre> inspect-is-netinst root
</pre>
<p>This is deprecated and always returns &quot;false&quot;.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>inspect-list-applications</h3>
<pre> inspect-list-applications root
</pre>
<p>Return the list of applications installed in the operating system.</p>
<p><i>Note:</i> This call works differently from other parts of the inspection API. You have to call &quot;inspect-os&quot;, then &quot;inspect-get-mountpoints&quot;, then mount up the disks, before calling this. Listing applications is a significantly more difficult operation which requires access to the full filesystem. Also note that unlike the other &quot;inspect-get-*&quot; calls which are just returning data cached in the libguestfs handle, this call actually reads parts of the mounted filesystems during the call.</p>
<p>This returns an empty list if the inspection code was not able to determine the list of applications.</p>
<p>The application structure contains the following fields:</p>
<dl> 
<dt>&quot;app_name&quot;</dt> 
<dd>The name of the application. For Linux guests, this is the package name.</dd> 
<dt>&quot;app_display_name&quot;</dt> 
<dd>The display name of the application, sometimes localized to the install language of the guest operating system. <p>If unavailable this is returned as an empty string &quot;&quot;. Callers needing to display something can use &quot;app_name&quot; instead.</p> </dd> 
<dt>&quot;app_epoch&quot;</dt> 
<dd>For package managers which use epochs, this contains the epoch of the package (an integer). If unavailable, this is returned as 0.</dd> 
<dt>&quot;app_version&quot;</dt> 
<dd>The version string of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_release&quot;</dt> 
<dd>The release string of the application or package, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_install_path&quot;</dt> 
<dd>The installation path of the application (on operating systems such as Windows which use installation paths). This path is in the format used by the guest operating system, it is not a libguestfs path. <p>If unavailable this is returned as an empty string &quot;&quot;.</p> </dd> 
<dt>&quot;app_trans_path&quot;</dt> 
<dd>The install path translated into a libguestfs path. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_publisher&quot;</dt> 
<dd>The name of the publisher of the application, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_url&quot;</dt> 
<dd>The URL (eg. upstream URL) of the application. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_source_package&quot;</dt> 
<dd>For packaging systems which support this, the name of the source package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_summary&quot;</dt> 
<dd>A short (usually one line) description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app_description&quot;</dt> 
<dd>A longer description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd>
</dl>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;inspect-list-applications2&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>inspect-list-applications2</h3>
<pre> inspect-list-applications2 root
</pre>
<p>Return the list of applications installed in the operating system.</p>
<p><i>Note:</i> This call works differently from other parts of the inspection API. You have to call &quot;inspect-os&quot;, then &quot;inspect-get-mountpoints&quot;, then mount up the disks, before calling this. Listing applications is a significantly more difficult operation which requires access to the full filesystem. Also note that unlike the other &quot;inspect-get-*&quot; calls which are just returning data cached in the libguestfs handle, this call actually reads parts of the mounted filesystems during the call.</p>
<p>This returns an empty list if the inspection code was not able to determine the list of applications.</p>
<p>The application structure contains the following fields:</p>
<dl> 
<dt>&quot;app2_name&quot;</dt> 
<dd>The name of the application. For Linux guests, this is the package name.</dd> 
<dt>&quot;app2_display_name&quot;</dt> 
<dd>The display name of the application, sometimes localized to the install language of the guest operating system. <p>If unavailable this is returned as an empty string &quot;&quot;. Callers needing to display something can use &quot;app2_name&quot; instead.</p> </dd> 
<dt>&quot;app2_epoch&quot;</dt> 
<dd>For package managers which use epochs, this contains the epoch of the package (an integer). If unavailable, this is returned as 0.</dd> 
<dt>&quot;app2_version&quot;</dt> 
<dd>The version string of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_release&quot;</dt> 
<dd>The release string of the application or package, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_arch&quot;</dt> 
<dd>The architecture string of the application or package, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_install_path&quot;</dt> 
<dd>The installation path of the application (on operating systems such as Windows which use installation paths). This path is in the format used by the guest operating system, it is not a libguestfs path. <p>If unavailable this is returned as an empty string &quot;&quot;.</p> </dd> 
<dt>&quot;app2_trans_path&quot;</dt> 
<dd>The install path translated into a libguestfs path. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_publisher&quot;</dt> 
<dd>The name of the publisher of the application, for package managers that use this. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_url&quot;</dt> 
<dd>The URL (eg. upstream URL) of the application. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_source_package&quot;</dt> 
<dd>For packaging systems which support this, the name of the source package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_summary&quot;</dt> 
<dd>A short (usually one line) description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_description&quot;</dt> 
<dd>A longer description of the application or package. If unavailable this is returned as an empty string &quot;&quot;.</dd> 
<dt>&quot;app2_class&quot;</dt> 
<dd>Classification or primary use of this application. Currently the only defined classification is &quot;antivirus&quot; for Windows antivirus software. If unknown this is returned as an empty string &quot;&quot;.</dd>
</dl>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <h3>inspect-os</h3>
<pre> inspect-os
</pre>
<p>This function uses other libguestfs functions and certain heuristics to inspect the disk(s) (usually disks belonging to a virtual machine), looking for operating systems.</p>
<p>The list returned is empty if no operating systems were found.</p>
<p>If one operating system was found, then this returns a list with a single element, which is the name of the root filesystem of this operating system. It is also possible for this function to return a list containing more than one element, indicating a dual-boot or multi-boot virtual machine, with each element being the root filesystem of one of the operating systems.</p>
<p>You can pass the root string(s) returned to other &quot;inspect-get-*&quot; functions in order to query further information about each operating system, such as the name and version.</p>
<p>This function uses other libguestfs features such as &quot;mount-ro&quot; and &quot;umount-all&quot; in order to mount and unmount filesystems and look at the contents. This should be called with no disks currently mounted. The function may also use Augeas, so any existing Augeas handle will be closed.</p>
<p>This function cannot decrypt encrypted disks. The caller must do that first (supplying the necessary keys) if the disk is encrypted.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p>See also &quot;list-filesystems&quot;.</p> <h3>is-blockdev</h3> <h3>is-blockdev-opts</h3>
<pre> is-blockdev path [followsymlinks:true|false]
</pre>
<p>This returns &quot;true&quot; if and only if there is a block device with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a block device also causes the function to return true.</p>
<p>This call only looks at files within the guest filesystem. Libguestfs partitions and block devices (eg. <i>/dev/sda</i>) cannot be used as the &quot;path&quot; parameter of this call.</p>
<p>See also &quot;stat&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>is-chardev</h3> <h3>is-chardev-opts</h3>
<pre> is-chardev path [followsymlinks:true|false]
</pre>
<p>This returns &quot;true&quot; if and only if there is a character device with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a chardev also causes the function to return true.</p>
<p>See also &quot;stat&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>is-config</h3>
<pre> is-config
</pre>
<p>This returns true iff this handle is being configured (in the &quot;CONFIG&quot; state).</p>
<p>For more information on states, see <b>guestfs</b>(3).</p> <h3>is-dir</h3> <h3>is-dir-opts</h3>
<pre> is-dir path [followsymlinks:true|false]
</pre>
<p>This returns &quot;true&quot; if and only if there is a directory with the given &quot;path&quot; name. Note that it returns false for other objects like files.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a directory also causes the function to return true.</p>
<p>See also &quot;stat&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>is-fifo</h3> <h3>is-fifo-opts</h3>
<pre> is-fifo path [followsymlinks:true|false]
</pre>
<p>This returns &quot;true&quot; if and only if there is a FIFO (named pipe) with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a FIFO also causes the function to return true.</p>
<p>See also &quot;stat&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>is-file</h3> <h3>is-file-opts</h3>
<pre> is-file path [followsymlinks:true|false]
</pre>
<p>This returns &quot;true&quot; if and only if there is a regular file with the given &quot;path&quot; name. Note that it returns false for other objects like directories.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a file also causes the function to return true.</p>
<p>See also &quot;stat&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>is-lv</h3>
<pre> is-lv mountable
</pre>
<p>This command tests whether &quot;mountable&quot; is a logical volume, and returns true iff this is the case.</p> <h3>is-socket</h3> <h3>is-socket-opts</h3>
<pre> is-socket path [followsymlinks:true|false]
</pre>
<p>This returns &quot;true&quot; if and only if there is a Unix domain socket with the given &quot;path&quot; name.</p>
<p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a socket also causes the function to return true.</p>
<p>See also &quot;stat&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>is-symlink</h3>
<pre> is-symlink path
</pre>
<p>This returns &quot;true&quot; if and only if there is a symbolic link with the given &quot;path&quot; name.</p>
<p>See also &quot;stat&quot;.</p> <h3>is-whole-device</h3>
<pre> is-whole-device device
</pre>
<p>This returns &quot;true&quot; if and only if &quot;device&quot; refers to a whole block device. That is, not a partition or a logical device.</p> <h3>is-zero</h3>
<pre> is-zero path
</pre>
<p>This returns true iff the file exists and the file is empty or it contains all zero bytes.</p> <h3>is-zero-device</h3>
<pre> is-zero-device device
</pre>
<p>This returns true iff the device exists and contains all zero bytes.</p>
<p>Note that for large devices this can take a long time to run.</p> <h3>isoinfo</h3>
<pre> isoinfo isofile
</pre>
<p>This is the same as &quot;isoinfo-device&quot; except that it works for an ISO file located inside some other mounted filesystem. Note that in the common case where you have added an ISO file as a libguestfs device, you would <i>not</i> call this. Instead you would call &quot;isoinfo-device&quot;.</p> <h3>isoinfo-device</h3>
<pre> isoinfo-device device
</pre>
<p>&quot;device&quot; is an ISO device. This returns a struct of information read from the primary volume descriptor (the ISO equivalent of the superblock) of the device.</p>
<p>Usually it is more efficient to use the <b><a href="/docs/linux/man/1-isoinfo/">isoinfo</a></b>(1) command with the <i>-d</i> option on the host to analyze ISO files, instead of going through libguestfs.</p>
<p>For information on the primary volume descriptor fields, see https://wiki.osdev.org/ISO_9660#The_Primary_Volume_Descriptor</p> <h3>journal-close</h3>
<pre> journal-close
</pre>
<p>Close the journal handle.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-get</h3>
<pre> journal-get
</pre>
<p>Read the current journal entry. This returns all the fields in the journal as a set of &quot;(attrname, attrval)&quot; pairs. The &quot;attrname&quot; is the field name (a string).</p>
<p>The &quot;attrval&quot; is the field value (a binary blob, often but not always a string). Please note that &quot;attrval&quot; is a byte array, <i>not</i> a \0-terminated C string.</p>
<p>The length of data may be truncated to the data threshold (see: &quot;journal-set-data-threshold&quot;, &quot;journal-get-data-threshold&quot;).</p>
<p>If you set the data threshold to unlimited (0) then this call can read a journal entry of any size, ie. it is not limited by the libguestfs protocol.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-get-data-threshold</h3>
<pre> journal-get-data-threshold
</pre>
<p>Get the current data threshold for reading journal entries. This is a hint to the journal that it may truncate data fields to this size when reading them (note also that it may not truncate them). If this returns 0, then the threshold is unlimited.</p>
<p>See also &quot;journal-set-data-threshold&quot;.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-get-realtime-usec</h3>
<pre> journal-get-realtime-usec
</pre>
<p>Get the realtime (wallclock) timestamp of the current journal entry.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-next</h3>
<pre> journal-next
</pre>
<p>Move to the next journal entry. You have to call this at least once after opening the handle before you are able to read data.</p>
<p>The returned boolean tells you if there are any more journal records to read. &quot;true&quot; means you can read the next record (eg. using &quot;journal-get&quot;), and &quot;false&quot; means you have reached the end of the journal.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-open</h3>
<pre> journal-open directory
</pre>
<p>Open the systemd journal located in <i>directory</i>. Any previously opened journal handle is closed.</p>
<p>The contents of the journal can be read using &quot;journal-next&quot; and &quot;journal-get&quot;.</p>
<p>After you have finished using the journal, you should close the handle by calling &quot;journal-close&quot;.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-set-data-threshold</h3>
<pre> journal-set-data-threshold threshold
</pre>
<p>Set the data threshold for reading journal entries. This is a hint to the journal that it may truncate data fields to this size when reading them (note also that it may not truncate them). If you set this to 0, then the threshold is unlimited.</p>
<p>See also &quot;journal-get-data-threshold&quot;.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>journal-skip</h3>
<pre> journal-skip skip
</pre>
<p>Skip forwards (&quot;skip ≥ 0&quot;) or backwards (&quot;skip &lt; 0&quot;) in the journal.</p>
<p>The number of entries actually skipped is returned (note &quot;rskip ≥ 0&quot;). If this is not the same as the absolute value of the skip parameter (&quot;|skip|&quot;) you passed in then it means you have reached the end or the start of the journal.</p>
<p>This command depends on the feature &quot;journal&quot;. See also &quot;feature-available&quot;.</p> <h3>kill-subprocess</h3>
<pre> kill-subprocess
</pre>
<p>This kills the hypervisor.</p>
<p>Do not call this. See: &quot;shutdown&quot; instead.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;shutdown&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>launch</h3> <h3>run</h3>
<pre> launch
</pre>
<p>You should call this after configuring the handle (eg. adding drives) but before performing any actions.</p>
<p>Do not call &quot;launch&quot; twice on the same handle. Although it will not give an error (for historical reasons), the precise behaviour when you do this is not well defined. Handles are very cheap to create, so create a new one for each launch.</p> <h3>lchown</h3>
<pre> lchown owner group path
</pre>
<p>Change the file owner to &quot;owner&quot; and group to &quot;group&quot;. This is like &quot;chown&quot; but if &quot;path&quot; is a symlink then the link itself is changed, not the target.</p>
<p>Only numeric uid and gid are supported. If you want to use names, you will need to locate and parse the password file yourself (Augeas support makes this relatively easy).</p> <h3>ldmtool-create-all</h3>
<pre> ldmtool-create-all
</pre>
<p>This function scans all block devices looking for Windows dynamic disk volumes and partitions, and creates devices for any that were found.</p>
<p>Call &quot;list-ldm-volumes&quot; and &quot;list-ldm-partitions&quot; to return all devices.</p>
<p>Note that you <b>don't</b> normally need to call this explicitly, since it is done automatically at &quot;launch&quot; time.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-diskgroup-disks</h3>
<pre> ldmtool-diskgroup-disks diskgroup
</pre>
<p>Return the disks in a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;ldmtool-scan&quot;.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-diskgroup-name</h3>
<pre> ldmtool-diskgroup-name diskgroup
</pre>
<p>Return the name of a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;ldmtool-scan&quot;.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-diskgroup-volumes</h3>
<pre> ldmtool-diskgroup-volumes diskgroup
</pre>
<p>Return the volumes in a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;ldmtool-scan&quot;.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-remove-all</h3>
<pre> ldmtool-remove-all
</pre>
<p>This is essentially the opposite of &quot;ldmtool-create-all&quot;. It removes the device mapper mappings for all Windows dynamic disk volumes</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-scan</h3>
<pre> ldmtool-scan
</pre>
<p>This function scans for Windows dynamic disks. It returns a list of identifiers (GUIDs) for all disk groups that were found. These identifiers can be passed to other &quot;ldmtool-*&quot; functions.</p>
<p>This function scans all block devices. To scan a subset of block devices, call &quot;ldmtool-scan-devices&quot; instead.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-scan-devices</h3>
<pre> ldmtool-scan-devices 'devices ...'
</pre>
<p>This function scans for Windows dynamic disks. It returns a list of identifiers (GUIDs) for all disk groups that were found. These identifiers can be passed to other &quot;ldmtool-*&quot; functions.</p>
<p>The parameter &quot;devices&quot; is a list of block devices which are scanned. If this list is empty, all block devices are scanned.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-volume-hint</h3>
<pre> ldmtool-volume-hint diskgroup volume
</pre>
<p>Return the hint field of the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;. This may not be defined, in which case the empty string is returned. The hint field is often, though not always, the name of a Windows drive, eg. &quot;E:&quot;.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-volume-partitions</h3>
<pre> ldmtool-volume-partitions diskgroup volume
</pre>
<p>Return the list of partitions in the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>ldmtool-volume-type</h3>
<pre> ldmtool-volume-type diskgroup volume
</pre>
<p>Return the type of the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;.</p>
<p>Possible volume types that can be returned here include: &quot;simple&quot;, &quot;spanned&quot;, &quot;striped&quot;, &quot;mirrored&quot;, &quot;raid5&quot;. Other types may also be returned.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>lgetxattr</h3>
<pre> lgetxattr path name
</pre>
<p>Get a single extended attribute from file &quot;path&quot; named &quot;name&quot;. If &quot;path&quot; is a symlink, then this call returns an extended attribute from the symlink.</p>
<p>Normally it is better to get all extended attributes from a file in one go by calling &quot;getxattrs&quot;. However some Linux filesystem implementations are buggy and do not provide a way to list out attributes. For these filesystems (notably ntfs-3g) you have to know the names of the extended attributes you want in advance and call this function.</p>
<p>Extended attribute values are blobs of binary data. If there is no extended attribute named &quot;name&quot;, this returns an error.</p>
<p>See also: &quot;lgetxattrs&quot;, &quot;getxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>lgetxattrs</h3>
<pre> lgetxattrs path
</pre>
<p>This is the same as &quot;getxattrs&quot;, but if &quot;path&quot; is a symbolic link, then it returns the extended attributes of the link itself.</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>list-9p</h3>
<pre> list-9p
</pre>
<p>This call does nothing and returns an error.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>list-devices</h3>
<pre> list-devices
</pre>
<p>List all the block devices.</p>
<p>The full block device names are returned, eg. <i>/dev/sda</i>.</p>
<p>See also &quot;list-filesystems&quot;.</p> <h3>list-disk-labels</h3>
<pre> list-disk-labels
</pre>
<p>If you add drives using the optional &quot;label&quot; parameter of &quot;add-drive-opts&quot;, you can use this call to map between disk labels, and raw block device and partition names (like <i>/dev/sda</i> and <i>/dev/sda1</i>).</p>
<p>This returns a hashtable, where keys are the disk labels (<i>without</i> the <i>/dev/disk/guestfs</i> prefix), and the values are the full raw block device and partition names (eg. <i>/dev/sda</i> and <i>/dev/sda1</i>).</p> <h3>list-dm-devices</h3>
<pre> list-dm-devices
</pre>
<p>List all device mapper devices.</p>
<p>The returned list contains <i>/dev/mapper/*</i> devices, eg. ones created by a previous call to &quot;luks-open&quot;.</p>
<p>Device mapper devices which correspond to logical volumes are <i>not</i> returned in this list. Call &quot;lvs&quot; if you want to list logical volumes.</p> <h3>list-filesystems</h3>
<pre> list-filesystems
</pre>
<p>This inspection command looks for filesystems on partitions, block devices and logical volumes, returning a list of &quot;mountables&quot; containing filesystems and their type.</p>
<p>The return value is a hash, where the keys are the devices containing filesystems, and the values are the filesystem types. For example:</p>

<pre> &quot;/dev/sda1&quot; =&gt; &quot;ntfs&quot;
 &quot;/dev/sda2&quot; =&gt; &quot;ext2&quot;
 &quot;/dev/vg_guest/lv_root&quot; =&gt; &quot;ext4&quot;
 &quot;/dev/vg_guest/lv_swap&quot; =&gt; &quot;swap&quot;
</pre>
<p>The key is not necessarily a block device. It may also be an opaque ‘mountable’ string which can be passed to &quot;mount&quot;.</p>
<p>The value can have the special value &quot;unknown&quot;, meaning the content of the device is undetermined or empty. &quot;swap&quot; means a Linux swap partition.</p>
<p>In libguestfs ≤ 1.36 this command ran other libguestfs commands, which might have included &quot;mount&quot; and &quot;umount&quot;, and therefore you had to use this soon after launch and only when nothing else was mounted. This restriction is removed in libguestfs ≥ 1.38.</p>
<p>Not all of the filesystems returned will be mountable. In particular, swap partitions are returned in the list. Also this command does not check that each filesystem found is valid and mountable, and some filesystems might be mountable but require special options. Filesystems may not all belong to a single logical operating system (use &quot;inspect-os&quot; to look for OSes).</p> <h3>list-ldm-partitions</h3>
<pre> list-ldm-partitions
</pre>
<p>This function returns all Windows dynamic disk partitions that were found at launch time. It returns a list of device names.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>list-ldm-volumes</h3>
<pre> list-ldm-volumes
</pre>
<p>This function returns all Windows dynamic disk volumes that were found at launch time. It returns a list of device names.</p>
<p>This command depends on the feature &quot;ldm&quot;. See also &quot;feature-available&quot;.</p> <h3>list-md-devices</h3>
<pre> list-md-devices
</pre>
<p>List all Linux md devices.</p> <h3>list-partitions</h3>
<pre> list-partitions
</pre>
<p>List all the partitions detected on all block devices.</p>
<p>The full partition device names are returned, eg. <i>/dev/sda1</i></p>
<p>This does not return logical volumes. For that you will need to call &quot;lvs&quot;.</p>
<p>See also &quot;list-filesystems&quot;.</p> <h3>ll</h3>
<pre> ll directory
</pre>
<p>List the files in <i>directory</i> (relative to the root directory, there is no cwd) in the format of &quot;ls -la&quot;.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string.</p> <h3>llz</h3>
<pre> llz directory
</pre>
<p>List the files in <i>directory</i> in the format of &quot;ls -laZ&quot;.</p>
<p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;lgetxattrs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>ln</h3>
<pre> ln target linkname
</pre>
<p>This command creates a hard link.</p> <h3>ln-f</h3>
<pre> ln-f target linkname
</pre>
<p>This command creates a hard link, removing the link &quot;linkname&quot; if it exists already.</p> <h3>ln-s</h3>
<pre> ln-s target linkname
</pre>
<p>This command creates a symbolic link using the &quot;ln -s&quot; command.</p> <h3>ln-sf</h3>
<pre> ln-sf target linkname
</pre>
<p>This command creates a symbolic link using the &quot;ln -sf&quot; command, The <i>-f</i> option removes the link (&quot;linkname&quot;) if it exists already.</p> <h3>lremovexattr</h3>
<pre> lremovexattr xattr path
</pre>
<p>This is the same as &quot;removexattr&quot;, but if &quot;path&quot; is a symbolic link, then it removes an extended attribute of the link itself.</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>ls</h3>
<pre> ls directory
</pre>
<p>List the files in <i>directory</i> (relative to the root directory, there is no cwd). The &quot;.&quot; and &quot;..&quot; entries are not returned, but hidden files are shown.</p> <h3>ls0</h3>
<pre> ls0 dir (filenames|-)
</pre>
<p>This specialized command is used to get a listing of the filenames in the directory &quot;dir&quot;. The list of filenames is written to the local file <i>filenames</i> (on the host).</p>
<p>In the output file, the filenames are separated by &quot;\0&quot; characters.</p>
<p>&quot;.&quot; and &quot;..&quot; are not returned. The filenames are not sorted.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>lsetxattr</h3>
<pre> lsetxattr xattr val vallen path
</pre>
<p>This is the same as &quot;setxattr&quot;, but if &quot;path&quot; is a symbolic link, then it sets an extended attribute of the link itself.</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>lstat</h3>
<pre> lstat path
</pre>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as &quot;stat&quot; except that if &quot;path&quot; is a symbolic link, then the link is stat-ed, not the file it refers to.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) system call.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;lstatns&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>lstatlist</h3>
<pre> lstatlist path 'names ...'
</pre>
<p>This call allows you to perform the &quot;lstat&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a list of stat structs, with a one-to-one correspondence to the &quot;names&quot; list. If any name did not exist or could not be lstat'd, then the &quot;st_ino&quot; field of that structure is set to -1.</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;lxattrlist&quot; for a similarly efficient call for getting extended attributes.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;lstatnslist&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>lstatns</h3>
<pre> lstatns path
</pre>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as &quot;statns&quot; except that if &quot;path&quot; is a symbolic link, then the link is stat-ed, not the file it refers to.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) system call.</p> <h3>lstatnslist</h3>
<pre> lstatnslist path 'names ...'
</pre>
<p>This call allows you to perform the &quot;lstatns&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a list of stat structs, with a one-to-one correspondence to the &quot;names&quot; list. If any name did not exist or could not be lstat'd, then the &quot;st_ino&quot; field of that structure is set to -1.</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;lxattrlist&quot; for a similarly efficient call for getting extended attributes.</p> <h3>luks-add-key</h3>
<pre> luks-add-key device keyslot
</pre>
<p>This command adds a new key on LUKS device &quot;device&quot;. &quot;key&quot; is any existing key, and is used to access the device. &quot;newkey&quot; is the new key to add. &quot;keyslot&quot; is the key slot that will be replaced.</p>
<p>Note that if &quot;keyslot&quot; already contains a key, then this command will fail. You have to use &quot;luks-kill-slot&quot; first to remove that key.</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-close</h3>
<pre> luks-close device
</pre>
<p>This closes a LUKS device that was created earlier by &quot;luks-open&quot; or &quot;luks-open-ro&quot;. The &quot;device&quot; parameter must be the name of the LUKS mapping device (ie. <i>/dev/mapper/mapname</i>) and <i>not</i> the name of the underlying block device.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;cryptsetup-close&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-format</h3>
<pre> luks-format device keyslot
</pre>
<p>This command erases existing data on &quot;device&quot; and formats the device as a LUKS encrypted device. &quot;key&quot; is the initial key, which is added to key slot &quot;keyslot&quot;. (LUKS supports 8 key slots, numbered 0-7).</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-format-cipher</h3>
<pre> luks-format-cipher device keyslot cipher
</pre>
<p>This command is the same as &quot;luks-format&quot; but it also allows you to set the &quot;cipher&quot; used.</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-kill-slot</h3>
<pre> luks-kill-slot device keyslot
</pre>
<p>This command deletes the key in key slot &quot;keyslot&quot; from the encrypted LUKS device &quot;device&quot;. &quot;key&quot; must be one of the <i>other</i> keys.</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-open</h3>
<pre> luks-open device mapname
</pre>
<p>This command opens a block device which has been encrypted according to the Linux Unified Key Setup (LUKS) standard.</p>
<p>&quot;device&quot; is the encrypted block device or partition.</p>
<p>The caller must supply one of the keys associated with the LUKS block device, in the &quot;key&quot; parameter.</p>
<p>This creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively.</p>
<p>If this block device contains LVM volume groups, then calling &quot;lvm-scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;list-dm-devices&quot; to list all device mapper devices.</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;cryptsetup-open&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-open-ro</h3>
<pre> luks-open-ro device mapname
</pre>
<p>This is the same as &quot;luks-open&quot; except that a read-only mapping is created.</p>
<p>This command has one or more key or passphrase parameters. Guestfish will prompt for these separately.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;cryptsetup-open&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>luks-uuid</h3>
<pre> luks-uuid device
</pre>
<p>This returns the UUID of the LUKS device &quot;device&quot;.</p>
<p>This command depends on the feature &quot;luks&quot;. See also &quot;feature-available&quot;.</p> <h3>lvcreate</h3>
<pre> lvcreate logvol volgroup mbytes
</pre>
<p>This creates an LVM logical volume called &quot;logvol&quot; on the volume group &quot;volgroup&quot;, with &quot;size&quot; megabytes.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvcreate-free</h3>
<pre> lvcreate-free logvol volgroup percent
</pre>
<p>Create an LVM logical volume called <i>/dev/volgroup/logvol</i>, using approximately &quot;percent&quot; % of the free space remaining in the volume group. Most usefully, when &quot;percent&quot; is 100 this will create the largest possible LV.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvm-canonical-lv-name</h3>
<pre> lvm-canonical-lv-name lvname
</pre>
<p>This converts alternative naming schemes for LVs that you might find to the canonical name. For example, <i>/dev/mapper/VG-LV</i> is converted to <i>/dev/VG/LV</i>.</p>
<p>This command returns an error if the &quot;lvname&quot; parameter does not refer to a logical volume. In this case errno will be set to &quot;EINVAL&quot;.</p>
<p>See also &quot;is-lv&quot;, &quot;canonical-device-name&quot;.</p> <h3>lvm-clear-filter</h3>
<pre> lvm-clear-filter
</pre>
<p>This undoes the effect of &quot;lvm-set-filter&quot;. LVM will be able to see every block device.</p>
<p>This command also clears the LVM cache and performs a volume group scan.</p> <h3>lvm-remove-all</h3>
<pre> lvm-remove-all
</pre>
<p>This command removes all LVM logical volumes, volume groups and physical volumes.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvm-scan</h3>
<pre> lvm-scan true|false
</pre>
<p>This scans all block devices and rebuilds the list of LVM physical volumes, volume groups and logical volumes.</p>
<p>If the &quot;activate&quot; parameter is &quot;true&quot; then newly found volume groups and logical volumes are activated, meaning the LV <i>/dev/VG/LV</i> devices become visible.</p>
<p>When a libguestfs handle is launched it scans for existing devices, so you do not normally need to use this API. However it is useful when you have added a new device or deleted an existing device (such as when the &quot;luks-open&quot; API is used).</p> <h3>lvm-set-filter</h3>
<pre> lvm-set-filter 'devices ...'
</pre>
<p>This sets the LVM device filter so that LVM will only be able to &quot;see&quot; the block devices in the list &quot;devices&quot;, and will ignore all other attached block devices.</p>
<p>Where disk image(s) contain duplicate PVs or VGs, this command is useful to get LVM to ignore the duplicates, otherwise LVM can get confused. Note also there are two types of duplication possible: either cloned PVs/VGs which have identical UUIDs; or VGs that are not cloned but just happen to have the same name. In normal operation you cannot create this situation, but you can do it outside LVM, eg. by cloning disk images or by bit twiddling inside the LVM metadata.</p>
<p>This command also clears the LVM cache and performs a volume group scan.</p>
<p>You can filter whole block devices or individual partitions.</p>
<p>You cannot use this if any VG is currently in use (eg. contains a mounted filesystem), even if you are not filtering out that VG.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvremove</h3>
<pre> lvremove device
</pre>
<p>Remove an LVM logical volume &quot;device&quot;, where &quot;device&quot; is the path to the LV, such as <i>/dev/VG/LV</i>.</p>
<p>You can also remove all LVs in a volume group by specifying the VG name, <i>/dev/VG</i>.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvrename</h3>
<pre> lvrename logvol newlogvol
</pre>
<p>Rename a logical volume &quot;logvol&quot; with the new name &quot;newlogvol&quot;.</p> <h3>lvresize</h3>
<pre> lvresize device mbytes
</pre>
<p>This resizes (expands or shrinks) an existing LVM logical volume to &quot;mbytes&quot;. When reducing, data in the reduced part is lost.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvresize-free</h3>
<pre> lvresize-free lv percent
</pre>
<p>This expands an existing logical volume &quot;lv&quot; so that it fills &quot;pc&quot; % of the remaining free space in the volume group. Commonly you would call this with pc = 100 which expands the logical volume as much as possible, using all remaining free space in the volume group.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvs</h3>
<pre> lvs
</pre>
<p>List all the logical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) command.</p>
<p>This returns a list of the logical volume device names (eg. <i>/dev/VolGroup00/LogVol00</i>).</p>
<p>See also &quot;lvs-full&quot;, &quot;list-filesystems&quot;.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvs-full</h3>
<pre> lvs-full
</pre>
<p>List all the logical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) command. The &quot;full&quot; version includes all fields.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>lvuuid</h3>
<pre> lvuuid device
</pre>
<p>This command returns the UUID of the LVM LV &quot;device&quot;.</p> <h3>lxattrlist</h3>
<pre> lxattrlist path 'names ...'
</pre>
<p>This call allows you to get the extended attributes of multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a flat list of xattr structs which must be interpreted sequentially. The first xattr struct always has a zero-length &quot;attrname&quot;. &quot;attrval&quot; in this struct is zero-length to indicate there was an error doing &quot;lgetxattr&quot; for this file, <i>or</i> is a C string which is a decimal number (the number of following attributes for this file, which could be &quot;0&quot;). Then after the first xattr struct are the zero or more attributes for the first named file. This repeats for the second and subsequent files.</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;lstatlist&quot; for a similarly efficient call for getting standard stats.</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>max-disks</h3>
<pre> max-disks
</pre>
<p>Return the maximum number of disks that may be added to a handle (eg. by &quot;add-drive-opts&quot; and similar calls).</p>
<p>This function was added in libguestfs 1.19.7. In previous versions of libguestfs the limit was 25.</p>
<p>See &quot;MAXIMUM NUMBER OF DISKS&quot; in <b>guestfs</b>(3) for additional information on this topic.</p> <h3>md-create</h3>
<pre> md-create name 'devices ...' [missingbitmap:N] [nrdevices:N] [spare:N] [chunk:N] [level:..]
</pre>
<p>Create a Linux md (RAID) device named &quot;name&quot; on the devices in the list &quot;devices&quot;.</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;missingbitmap&quot;</dt> 
<dd>A bitmap of missing devices. If a bit is set it means that a missing device is added to the array. The least significant bit corresponds to the first device in the array. <p>As examples:</p> <p>If &quot;devices = [&quot;/dev/sda&quot;]&quot; and &quot;missingbitmap = 0x1&quot; then the resulting array would be &quot;[&lt;missing&gt;, &quot;/dev/sda&quot;]&quot;.</p> <p>If &quot;devices = [&quot;/dev/sda&quot;]&quot; and &quot;missingbitmap = 0x2&quot; then the resulting array would be &quot;[&quot;/dev/sda&quot;, &lt;missing&gt;]&quot;.</p> <p>This defaults to 0 (no missing devices).</p> <p>The length of &quot;devices&quot; + the number of bits set in &quot;missingbitmap&quot; must equal &quot;nrdevices&quot; + &quot;spare&quot;.</p> </dd> 
<dt>&quot;nrdevices&quot;</dt> 
<dd>The number of active RAID devices. <p>If not set, this defaults to the length of &quot;devices&quot; plus the number of bits set in &quot;missingbitmap&quot;.</p> </dd> 
<dt>&quot;spare&quot;</dt> 
<dd>The number of spare devices. <p>If not set, this defaults to 0.</p> </dd> 
<dt>&quot;chunk&quot;</dt> 
<dd>The chunk size in bytes. <p>The &quot;chunk&quot; parameter does not make sense, and should not be specified, when &quot;level&quot; is &quot;raid1&quot; (which is the default; see below).</p> </dd> 
<dt>&quot;level&quot;</dt> 
<dd>The RAID level, which can be one of: &quot;linear&quot;, &quot;raid0&quot;, 0, &quot;stripe&quot;, &quot;raid1&quot;, 1, &quot;mirror&quot;, &quot;raid4&quot;, 4, &quot;raid5&quot;, 5, &quot;raid6&quot;, 6, &quot;raid10&quot;, 10. Some of these are synonymous, and more levels may be added in future. <p>If not set, this defaults to &quot;raid1&quot;.</p> </dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;mdadm&quot;. See also &quot;feature-available&quot;.</p> <h3>md-detail</h3>
<pre> md-detail md
</pre>
<p>This command exposes the output of &quot;mdadm -DY &lt;md&gt;&quot;. The following fields are usually present in the returned hash. Other fields may also be present.</p>
<dl> 
<dt>&quot;level&quot;</dt> 
<dd>The raid level of the MD device.</dd> 
<dt>&quot;devices&quot;</dt> 
<dd>The number of underlying devices in the MD device.</dd> 
<dt>&quot;metadata&quot;</dt> 
<dd>The metadata version used.</dd> 
<dt>&quot;uuid&quot;</dt> 
<dd>The UUID of the MD device.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the MD device.</dd>
</dl>
<p>This command depends on the feature &quot;mdadm&quot;. See also &quot;feature-available&quot;.</p> <h3>md-stat</h3>
<pre> md-stat md
</pre>
<p>This call returns a list of the underlying devices which make up the single software RAID array device &quot;md&quot;.</p>
<p>To get a list of software RAID devices, call &quot;list-md-devices&quot;.</p>
<p>Each structure returned corresponds to one device along with additional status information:</p>
<dl> 
<dt>&quot;mdstat_device&quot;</dt> 
<dd>The name of the underlying device.</dd> 
<dt>&quot;mdstat_index&quot;</dt> 
<dd>The index of this device within the array.</dd> 
<dt>&quot;mdstat_flags&quot;</dt> 
<dd>Flags associated with this device. This is a string containing (in no specific order) zero or more of the following flags:</dd>
</dl> <dl> 
<dt>&quot;W&quot;</dt> 
<dd>write-mostly</dd> 
<dt>&quot;F&quot;</dt> 
<dd>device is faulty</dd> 
<dt>&quot;S&quot;</dt> 
<dd>device is a RAID spare</dd> 
<dt>&quot;R&quot;</dt> 
<dd>replacement</dd>
</dl> 
<p>This command depends on the feature &quot;mdadm&quot;. See also &quot;feature-available&quot;.</p> <h3>md-stop</h3>
<pre> md-stop md
</pre>
<p>This command deactivates the MD array named &quot;md&quot;. The device is stopped, but it is not destroyed or zeroed.</p>
<p>This command depends on the feature &quot;mdadm&quot;. See also &quot;feature-available&quot;.</p> <h3>mkdir</h3>
<pre> mkdir path
</pre>
<p>Create a directory named &quot;path&quot;.</p> <h3>mkdir-mode</h3>
<pre> mkdir-mode path mode
</pre>
<p>This command creates a directory, setting the initial permissions of the directory to &quot;mode&quot;.</p>
<p>For common Linux filesystems, the actual mode which is set will be &quot;mode &amp; ~umask &amp; 01777&quot;. Non-native-Linux filesystems may interpret the mode in other ways.</p>
<p>See also &quot;mkdir&quot;, &quot;umask&quot;</p> <h3>mkdir-p</h3>
<pre> mkdir-p path
</pre>
<p>Create a directory named &quot;path&quot;, creating any parent directories as necessary. This is like the &quot;mkdir -p&quot; shell command.</p> <h3>mkdtemp</h3>
<pre> mkdtemp tmpl
</pre>
<p>This command creates a temporary directory. The &quot;tmpl&quot; parameter should be a full pathname for the temporary directory name with the final six characters being &quot;XXXXXX&quot;.</p>
<p>For example: &quot;/tmp/myprogXXXXXX&quot; or &quot;/Temp/myprogXXXXXX&quot;, the second one being suitable for Windows filesystems.</p>
<p>The name of the temporary directory that was created is returned.</p>
<p>The temporary directory is created with mode 0700 and is owned by root.</p>
<p>The caller is responsible for deleting the temporary directory and its contents after use.</p>
<p>See also: <b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3)</p> <h3>mke2fs</h3>
<pre> mke2fs device [blockscount:N] [blocksize:N] [fragsize:N] [blockspergroup:N] [numberofgroups:N] [bytesperinode:N] [inodesize:N] [journalsize:N] [numberofinodes:N] [stridesize:N] [stripewidth:N] [maxonlineresize:N] [reservedblockspercentage:N] [mmpupdateinterval:N] [journaldevice:..] [label:..] [lastmounteddir:..] [creatoros:..] [fstype:..] [usagetype:..] [uuid:..] [forcecreate:true|false] [writesbandgrouponly:true|false] [lazyitableinit:true|false] [lazyjournalinit:true|false] [testfs:true|false] [discard:true|false] [quotatype:true|false] [extent:true|false] [filetype:true|false] [flexbg:true|false] [hasjournal:true|false] [journaldev:true|false] [largefile:true|false] [quota:true|false] [resizeinode:true|false] [sparsesuper:true|false] [uninitbg:true|false]
</pre>
<p>&quot;mke2fs&quot; is used to create an ext2, ext3, or ext4 filesystem on &quot;device&quot;.</p>
<p>The optional &quot;blockscount&quot; is the size of the filesystem in blocks. If omitted it defaults to the size of &quot;device&quot;. Note if the filesystem is too small to contain a journal, &quot;mke2fs&quot; will silently create an ext2 filesystem instead.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>mke2fs-J</h3>
<pre> mke2fs-J fstype blocksize device journal
</pre>
<p>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on &quot;journal&quot;. It is equivalent to the command:</p>

<pre> mke2fs -t fstype -b blocksize -J device=&lt;journal&gt; &lt;device&gt;
</pre>
<p>See also &quot;mke2journal&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mke2fs-JL</h3>
<pre> mke2fs-JL fstype blocksize device label
</pre>
<p>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on the journal labeled &quot;label&quot;.</p>
<p>See also &quot;mke2journal-L&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mke2fs-JU</h3>
<pre> mke2fs-JU fstype blocksize device uuid
</pre>
<p>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on the journal with UUID &quot;uuid&quot;.</p>
<p>See also &quot;mke2journal-U&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;linuxfsuuid&quot;. See also &quot;feature-available&quot;.</p> <h3>mke2journal</h3>
<pre> mke2journal blocksize device
</pre>
<p>This creates an ext2 external journal on &quot;device&quot;. It is equivalent to the command:</p>

<pre> mke2fs -O journal_dev -b blocksize device
</pre>
<p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mke2journal-L</h3>
<pre> mke2journal-L blocksize label device
</pre>
<p>This creates an ext2 external journal on &quot;device&quot; with label &quot;label&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mke2journal-U</h3>
<pre> mke2journal-U blocksize uuid device
</pre>
<p>This creates an ext2 external journal on &quot;device&quot; with UUID &quot;uuid&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;linuxfsuuid&quot;. See also &quot;feature-available&quot;.</p> <h3>mkfifo</h3>
<pre> mkfifo mode path
</pre>
<p>This call creates a FIFO (named pipe) called &quot;path&quot; with mode &quot;mode&quot;. It is just a convenient wrapper around &quot;mknod&quot;.</p>
<p>Unlike with &quot;mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This command depends on the feature &quot;mknod&quot;. See also &quot;feature-available&quot;.</p> <h3>mkfs</h3> <h3>mkfs-opts</h3>
<pre> mkfs fstype device [blocksize:N] [features:..] [inode:N] [sectorsize:N] [label:..]
</pre>
<p>This function creates a filesystem on &quot;device&quot;. The filesystem type is &quot;fstype&quot;, for example &quot;ext3&quot;.</p>
<p>The optional arguments are:</p>
<dl> 
<dt>&quot;blocksize&quot;</dt> 
<dd>The filesystem block size. Supported block sizes depend on the filesystem type, but typically they are 1024, 2048 or 4096 for Linux ext2/3 filesystems. <p>For VFAT and NTFS the &quot;blocksize&quot; parameter is treated as the requested cluster size.</p> <p>For UFS block sizes, please see <b>mkfs.ufs</b>(8).</p> </dd> 
<dt>&quot;features&quot;</dt> 
<dd>This passes the <i>-O</i> parameter to the external mkfs program. <p>For certain filesystem types, this allows extra filesystem features to be selected. See <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) and <b>mkfs.ufs</b>(8) for more details.</p> <p>You cannot use this optional parameter with the &quot;gfs&quot; or &quot;gfs2&quot; filesystem type.</p> </dd> 
<dt>&quot;inode&quot;</dt> 
<dd>This passes the <i>-I</i> parameter to the external <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) program which sets the inode size (only for ext2/3/4 filesystems at present).</dd> 
<dt>&quot;sectorsize&quot;</dt> 
<dd>This passes the <i>-S</i> parameter to external <b>mkfs.ufs</b>(8) program, which sets sector size for ufs filesystem.</dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>mkfs-b</h3>
<pre> mkfs-b fstype blocksize device
</pre>
<p>This call is similar to &quot;mkfs&quot;, but it allows you to control the block size of the resulting filesystem. Supported block sizes depend on the filesystem type, but typically they are 1024, 2048 or 4096 only.</p>
<p>For VFAT and NTFS the &quot;blocksize&quot; parameter is treated as the requested cluster size.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mkfs&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mkfs-btrfs</h3>
<pre> mkfs-btrfs 'devices ...' [allocstart:N] [bytecount:N] [datatype:..] [leafsize:N] [label:..] [metadata:..] [nodesize:N] [sectorsize:N]
</pre>
<p>Create a btrfs filesystem, allowing all configurables to be set. For more information on the optional arguments, see <b><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a></b>(8).</p>
<p>Since btrfs filesystems can span multiple devices, this takes a non-empty list of devices.</p>
<p>To create general filesystems, use &quot;mkfs&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;btrfs&quot;. See also &quot;feature-available&quot;.</p> <h3>mklost-and-found</h3>
<pre> mklost-and-found mountpoint
</pre>
<p>Make the &quot;lost+found&quot; directory, normally in the root directory of an ext2/3/4 filesystem. &quot;mountpoint&quot; is the directory under which we try to create the &quot;lost+found&quot; directory.</p> <h3>mkmountpoint</h3>
<pre> mkmountpoint exemptpath
</pre>
<p>&quot;mkmountpoint&quot; and &quot;rmmountpoint&quot; are specialized calls that can be used to create extra mountpoints before mounting the first filesystem.</p>
<p>These calls are <i>only</i> necessary in some very limited circumstances, mainly the case where you want to mount a mix of unrelated and/or read-only filesystems together.</p>
<p>For example, live CDs often contain a &quot;Russian doll&quot; nest of filesystems, an ISO outer layer, with a squashfs image inside, with an ext2/3 image inside that. You can unpack this as follows in guestfish:</p>

<pre> add-ro Fedora-11-i686-Live.iso
 run
 mkmountpoint /cd
 mkmountpoint /sqsh
 mkmountpoint /ext3fs
 mount /dev/sda /cd
 mount-loop /cd/LiveOS/squashfs.img /sqsh
 mount-loop /sqsh/LiveOS/ext3fs.img /ext3fs
</pre>
<p>The inner filesystem is now unpacked under the /ext3fs mountpoint.</p>
<p>&quot;mkmountpoint&quot; is not compatible with &quot;umount-all&quot;. You may get unexpected errors if you try to mix these calls. It is safest to manually unmount filesystems and remove mountpoints after use.</p>
<p>&quot;umount-all&quot; unmounts filesystems by sorting the paths longest first, so for this to work for manual mountpoints, you must ensure that the innermost mountpoints have the longest pathnames, as in the example code above.</p>
<p>For more details see https://bugzilla.redhat.com/show_bug.cgi?id=599503</p>
<p>Autosync [see &quot;set-autosync&quot;, this is set by default on handles] can cause &quot;umount-all&quot; to be called when the handle is closed which can also trigger these issues.</p> <h3>mknod</h3>
<pre> mknod mode devmajor devminor path
</pre>
<p>This call creates block or character special devices, or named pipes (FIFOs).</p>
<p>The &quot;mode&quot; parameter should be the mode, using the standard constants. &quot;devmajor&quot; and &quot;devminor&quot; are the device major and minor numbers, only used when creating block and character special devices.</p>
<p>Note that, just like <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), the mode must be bitwise OR'd with S_IFBLK, S_IFCHR, S_IFIFO or S_IFSOCK (otherwise this call just creates a regular file). These constants are available in the standard Linux header files, or you can use &quot;mknod-b&quot;, &quot;mknod-c&quot; or &quot;mkfifo&quot; which are wrappers around this command which bitwise OR in the appropriate constant for you.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This command depends on the feature &quot;mknod&quot;. See also &quot;feature-available&quot;.</p> <h3>mknod-b</h3>
<pre> mknod-b mode devmajor devminor path
</pre>
<p>This call creates a block device node called &quot;path&quot; with mode &quot;mode&quot; and device major/minor &quot;devmajor&quot; and &quot;devminor&quot;. It is just a convenient wrapper around &quot;mknod&quot;.</p>
<p>Unlike with &quot;mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This command depends on the feature &quot;mknod&quot;. See also &quot;feature-available&quot;.</p> <h3>mknod-c</h3>
<pre> mknod-c mode devmajor devminor path
</pre>
<p>This call creates a char device node called &quot;path&quot; with mode &quot;mode&quot; and device major/minor &quot;devmajor&quot; and &quot;devminor&quot;. It is just a convenient wrapper around &quot;mknod&quot;.</p>
<p>Unlike with &quot;mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p>
<p>The mode actually set is affected by the umask.</p>
<p>This command depends on the feature &quot;mknod&quot;. See also &quot;feature-available&quot;.</p> <h3>mksquashfs</h3>
<pre> mksquashfs path (filename|-) [compress:..] [excludes:..]
</pre>
<p>Create a squashfs filesystem for the specified &quot;path&quot;.</p>
<p>The optional &quot;compress&quot; flag controls compression. If not given, then the output compressed using &quot;gzip&quot;. Otherwise one of the following strings may be given to select the compression type of the squashfs: &quot;gzip&quot;, &quot;lzma&quot;, &quot;lzo&quot;, &quot;lz4&quot;, &quot;xz&quot;.</p>
<p>The other optional arguments are:</p>
<dl> 
<dt>&quot;excludes&quot;</dt> 
<dd>A list of wildcards. Files are excluded if they match any of the wildcards.</dd>
</dl>
<p>Please note that this API may fail when used to compress directories with large files, such as the resulting squashfs will be over 3GB big.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;squashfs&quot;. See also &quot;feature-available&quot;.</p> <h3>mkswap</h3> <h3>mkswap-opts</h3>
<pre> mkswap device [label:..] [uuid:..]
</pre>
<p>Create a Linux swap partition on &quot;device&quot;.</p>
<p>The option arguments &quot;label&quot; and &quot;uuid&quot; allow you to set the label and/or UUID of the new swap partition.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>mkswap-L</h3>
<pre> mkswap-L label device
</pre>
<p>Create a swap partition on &quot;device&quot; with label &quot;label&quot;.</p>
<p>Note that you cannot attach a swap label to a block device (eg. <i>/dev/sda</i>), just to a partition. This appears to be a limitation of the kernel or swap tools.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mkswap&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mkswap-U</h3>
<pre> mkswap-U uuid device
</pre>
<p>Create a swap partition on &quot;device&quot; with UUID &quot;uuid&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;mkswap&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;linuxfsuuid&quot;. See also &quot;feature-available&quot;.</p> <h3>mkswap-file</h3>
<pre> mkswap-file path
</pre>
<p>Create a swap file.</p>
<p>This command just writes a swap file signature to an existing file. To create the file itself, use something like &quot;fallocate&quot;.</p> <h3>mktemp</h3>
<pre> mktemp tmpl [suffix:..]
</pre>
<p>This command creates a temporary file. The &quot;tmpl&quot; parameter should be a full pathname for the temporary directory name with the final six characters being &quot;XXXXXX&quot;.</p>
<p>For example: &quot;/tmp/myprogXXXXXX&quot; or &quot;/Temp/myprogXXXXXX&quot;, the second one being suitable for Windows filesystems.</p>
<p>The name of the temporary file that was created is returned.</p>
<p>The temporary file is created with mode 0600 and is owned by root.</p>
<p>The caller is responsible for deleting the temporary file after use.</p>
<p>If the optional &quot;suffix&quot; parameter is given, then the suffix (eg. &quot;.txt&quot;) is appended to the temporary name.</p>
<p>See also: &quot;mkdtemp&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>modprobe</h3>
<pre> modprobe modulename
</pre>
<p>This loads a kernel module in the appliance.</p>
<p>This command depends on the feature &quot;linuxmodules&quot;. See also &quot;feature-available&quot;.</p> <h3>mount</h3>
<pre> mount mountable mountpoint
</pre>
<p>Mount a guest disk at a position in the filesystem. Block devices are named <i>/dev/sda</i>, <i>/dev/sdb</i> and so on, as they were added to the guest. If those block devices contain partitions, they will have the usual names (eg. <i>/dev/sda1</i>). Also LVM <i>/dev/VG/LV</i>-style names can be used, or ‘mountable’ strings returned by &quot;list-filesystems&quot; or &quot;inspect-get-mountpoints&quot;.</p>
<p>The rules are the same as for <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2): A filesystem must first be mounted on <i>/</i> before others can be mounted. Other filesystems can only be mounted on directories which already exist.</p>
<p>The mounted filesystem is writable, if we have sufficient permissions on the underlying device.</p>
<p>Before libguestfs 1.13.16, this call implicitly added the options &quot;sync&quot; and &quot;noatime&quot;. The &quot;sync&quot; option greatly slowed writes and caused many problems for users. If your program might need to work with older versions of libguestfs, use &quot;mount-options&quot; instead (using an empty string for the first parameter if you don't want any options).</p> <h3>mount-9p</h3>
<pre> mount-9p mounttag mountpoint [options:..]
</pre>
<p>This call does nothing and returns an error.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>mount-local</h3>
<pre> mount-local localmountpoint [readonly:true|false] [options:..] [cachetimeout:N] [debugcalls:true|false]
</pre>
<p>This call exports the libguestfs-accessible filesystem to a local mountpoint (directory) called &quot;localmountpoint&quot;. Ordinary reads and writes to files and directories under &quot;localmountpoint&quot; are redirected through libguestfs.</p>
<p>If the optional &quot;readonly&quot; flag is set to true, then writes to the filesystem return error &quot;EROFS&quot;.</p>
<p>&quot;options&quot; is a comma-separated list of mount options. See <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) for some useful options.</p>
<p>&quot;cachetimeout&quot; sets the timeout (in seconds) for cached directory entries. The default is 60 seconds. See <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) for further information.</p>
<p>If &quot;debugcalls&quot; is set to true, then additional debugging information is generated for every FUSE call.</p>
<p>When &quot;mount-local&quot; returns, the filesystem is ready, but is not processing requests (access to it will block). You have to call &quot;mount-local-run&quot; to run the main loop.</p>
<p>See &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3) for full documentation.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>mount-local-run</h3>
<pre> mount-local-run
</pre>
<p>Run the main loop which translates kernel calls to libguestfs calls.</p>
<p>This should only be called after &quot;mount-local&quot; returns successfully. The call will not return until the filesystem is unmounted.</p>
<p><b>Note</b> you must <i>not</i> make concurrent libguestfs calls on the same handle from another thread.</p>
<p>You may call this from a different thread than the one which called &quot;mount-local&quot;, subject to the usual rules for threads and libguestfs (see &quot;MULTIPLE HANDLES AND MULTIPLE THREADS&quot; in <b>guestfs</b>(3)).</p>
<p>See &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3) for full documentation.</p> <h3>mount-loop</h3>
<pre> mount-loop file mountpoint
</pre>
<p>This command lets you mount <i>file</i> (a filesystem image in a file) on a mount point. It is entirely equivalent to the command &quot;mount -o loop file mountpoint&quot;.</p> <h3>mount-options</h3>
<pre> mount-options options mountable mountpoint
</pre>
<p>This is the same as the &quot;mount&quot; command, but it allows you to set the mount options as for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <i>-o</i> flag.</p>
<p>If the &quot;options&quot; parameter is an empty string, then no options are passed (all options default to whatever the filesystem uses).</p> <h3>mount-ro</h3>
<pre> mount-ro mountable mountpoint
</pre>
<p>This is the same as the &quot;mount&quot; command, but it mounts the filesystem with the read-only (<i>-o ro</i>) flag.</p> <h3>mount-vfs</h3>
<pre> mount-vfs options vfstype mountable mountpoint
</pre>
<p>This is the same as the &quot;mount&quot; command, but it allows you to set both the mount options and the vfstype as for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <i>-o</i> and <i>-t</i> flags.</p> <h3>mountable-device</h3>
<pre> mountable-device mountable
</pre>
<p>Returns the device name of a mountable. In quite a lot of cases, the mountable is the device name.</p>
<p>However this doesn't apply for btrfs subvolumes, where the mountable is a combination of both the device name and the subvolume path (see also &quot;mountable-subvolume&quot; to extract the subvolume path of the mountable if any).</p> <h3>mountable-subvolume</h3>
<pre> mountable-subvolume mountable
</pre>
<p>Returns the subvolume path of a mountable. Btrfs subvolumes mountables are a combination of both the device name and the subvolume path (see also &quot;mountable-device&quot; to extract the device of the mountable).</p>
<p>If the mountable does not represent a btrfs subvolume, then this function fails and the &quot;errno&quot; is set to &quot;EINVAL&quot;.</p> <h3>mountpoints</h3>
<pre> mountpoints
</pre>
<p>This call is similar to &quot;mounts&quot;. That call returns a list of devices. This one returns a hash table (map) of device name to directory where the device is mounted.</p> <h3>mounts</h3>
<pre> mounts
</pre>
<p>This returns the list of currently mounted filesystems. It returns the list of devices (eg. <i>/dev/sda1</i>, <i>/dev/VG/LV</i>).</p>
<p>Some internal mounts are not shown.</p>
<p>See also: &quot;mountpoints&quot;</p> <h3>mv</h3>
<pre> mv src dest
</pre>
<p>This moves a file from &quot;src&quot; to &quot;dest&quot; where &quot;dest&quot; is either a destination filename or destination directory.</p>
<p>See also: &quot;rename&quot;.</p> <h3>nr-devices</h3>
<pre> nr-devices
</pre>
<p>This returns the number of whole block devices that were added. This is the same as the number of devices that would be returned if you called &quot;list-devices&quot;.</p>
<p>To find out the maximum number of devices that could be added, call &quot;max-disks&quot;.</p> <h3>ntfs-3g-probe</h3>
<pre> ntfs-3g-probe true|false device
</pre>
<p>This command runs the <b><a href="/docs/linux/man/8-ntfs-3g-probe/">ntfs-3g.probe</a></b>(8) command which probes an NTFS &quot;device&quot; for mountability. (Not all NTFS volumes can be mounted read-write, and some cannot be mounted at all).</p>
<p>&quot;rw&quot; is a boolean flag. Set it to true if you want to test if the volume can be mounted read-write. Set it to false if you want to test if the volume can be mounted read-only.</p>
<p>The return value is an integer which 0 if the operation would succeed, or some non-zero value documented in the <b><a href="/docs/linux/man/8-ntfs-3g-probe/">ntfs-3g.probe</a></b>(8) manual page.</p>
<p>This command depends on the feature &quot;ntfs3g&quot;. See also &quot;feature-available&quot;.</p> <h3>ntfs-chmod</h3>
<pre> ntfs-chmod device mode path [recursive:true|false]
</pre>
<p>Change file permissions on an NTFS filesystem with a chmod-style permission mask, using <b><a href="/docs/linux/man/8-ntfssecaudit/">ntfssecaudit</a></b>(8). Only numeric modes are supported.</p>
<p><i>Note</i>: When using this command from guestfish, &quot;mode&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p>
<p>The &quot;device&quot; parameter is the NTFS partition device (eg. &quot;/dev/sda5&quot;). This must be unmounted. The &quot;mode&quot; parameter is the permission mode (eg. 0744). The &quot;path&quot; parameter is the file or directory path within the filesystem. If the optional &quot;recursive&quot; flag is set, directory permissions are set recursively.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;ntfs3g&quot;. See also &quot;feature-available&quot;.</p> <h3>ntfscat-i</h3>
<pre> ntfscat-i device inode (filename|-)
</pre>
<p>Download a file given its inode from a NTFS filesystem and save it as <i>filename</i> on the local machine.</p>
<p>This allows to download some otherwise inaccessible files such as the ones within the $Extend folder.</p>
<p>The filesystem from which to extract the file must be unmounted, otherwise the call will fail.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>ntfsclone-in</h3>
<pre> ntfsclone-in (backupfile|-) device
</pre>
<p>Restore the &quot;backupfile&quot; (from a previous call to &quot;ntfsclone-out&quot;) to &quot;device&quot;, overwriting any existing contents of this device.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command depends on the feature &quot;ntfs3g&quot;. See also &quot;feature-available&quot;.</p> <h3>ntfsclone-out</h3>
<pre> ntfsclone-out device (backupfile|-) [metadataonly:true|false] [rescue:true|false] [ignorefscheck:true|false] [preservetimestamps:true|false] [force:true|false]
</pre>
<p>Stream the NTFS filesystem &quot;device&quot; to the local file &quot;backupfile&quot;. The format used for the backup file is a special format used by the <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) tool.</p>
<p>If the optional &quot;metadataonly&quot; flag is true, then <i>only</i> the metadata is saved, losing all the user data (this is useful for diagnosing some filesystem problems).</p>
<p>The optional &quot;rescue&quot;, &quot;ignorefscheck&quot;, &quot;preservetimestamps&quot; and &quot;force&quot; flags have precise meanings detailed in the <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) man page.</p>
<p>Use &quot;ntfsclone-in&quot; to restore the file back to a libguestfs device.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;ntfs3g&quot;. See also &quot;feature-available&quot;.</p> <h3>ntfsfix</h3>
<pre> ntfsfix device [clearbadsectors:true|false]
</pre>
<p>This command repairs some fundamental NTFS inconsistencies, resets the NTFS journal file, and schedules an NTFS consistency check for the first boot into Windows.</p>
<p>This is <i>not</i> an equivalent of Windows &quot;chkdsk&quot;. It does <i>not</i> scan the filesystem for inconsistencies.</p>
<p>The optional &quot;clearbadsectors&quot; flag clears the list of bad sectors. This is useful after cloning a disk with bad sectors to a new disk.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;ntfs3g&quot;. See also &quot;feature-available&quot;.</p> <h3>ntfsresize</h3> <h3>ntfsresize-opts</h3>
<pre> ntfsresize device [size:N] [force:true|false]
</pre>
<p>This command resizes an NTFS filesystem, expanding or shrinking it to the size of the underlying device.</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;size&quot;</dt> 
<dd>The new size (in bytes) of the filesystem. If omitted, the filesystem is resized to fit the container (eg. partition).</dd> 
<dt>&quot;force&quot;</dt> 
<dd>If this option is true, then force the resize of the filesystem even if the filesystem is marked as requiring a consistency check. <p>After the resize operation, the filesystem is always marked as requiring a consistency check (for safety). You have to boot into Windows to perform this check and clear this condition. If you <i>don't</i> set the &quot;force&quot; option then it is not possible to call &quot;ntfsresize&quot; multiple times on a single filesystem without booting into Windows between each resize.</p> </dd>
</dl>
<p>See also <b><a href="/docs/linux/man/8-ntfsresize/">ntfsresize</a></b>(8).</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;ntfsprogs&quot;. See also &quot;feature-available&quot;.</p> <h3>ntfsresize-size</h3>
<pre> ntfsresize-size device size
</pre>
<p>This command is the same as &quot;ntfsresize&quot; except that it allows you to specify the new size (in bytes) explicitly.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;ntfsresize&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;ntfsprogs&quot;. See also &quot;feature-available&quot;.</p> <h3>parse-environment</h3>
<pre> parse-environment
</pre>
<p>Parse the program’s environment and set flags in the handle accordingly. For example if &quot;LIBGUESTFS_DEBUG=1&quot; then the ‘verbose’ flag is set in the handle.</p>
<p><i>Most programs do not need to call this</i>. It is done implicitly when you call &quot;create&quot;.</p>
<p>See &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3) for a list of environment variables that can affect libguestfs handles. See also &quot;guestfs_create_flags&quot; in <b>guestfs</b>(3), and &quot;parse-environment-list&quot;.</p> <h3>parse-environment-list</h3>
<pre> parse-environment-list 'environment ...'
</pre>
<p>Parse the list of strings in the argument &quot;environment&quot; and set flags in the handle accordingly. For example if &quot;LIBGUESTFS_DEBUG=1&quot; is a string in the list, then the ‘verbose’ flag is set in the handle.</p>
<p>This is the same as &quot;parse-environment&quot; except that it parses an explicit list of strings instead of the program's environment.</p> <h3>part-add</h3>
<pre> part-add device prlogex startsect endsect
</pre>
<p>This command adds a partition to &quot;device&quot;. If there is no partition table on the device, call &quot;part-init&quot; first.</p>
<p>The &quot;prlogex&quot; parameter is the type of partition. Normally you should pass &quot;p&quot; or &quot;primary&quot; here, but MBR partition tables also support &quot;l&quot; (or &quot;logical&quot;) and &quot;e&quot; (or &quot;extended&quot;) partition types.</p>
<p>&quot;startsect&quot; and &quot;endsect&quot; are the start and end of the partition in <i>sectors</i>. &quot;endsect&quot; may be negative, which means it counts backwards from the end of the disk (-1 is the last sector).</p>
<p>Creating a partition which covers the whole disk is not so easy. Use &quot;part-disk&quot; to do that.</p> <h3>part-del</h3>
<pre> part-del device partnum
</pre>
<p>This command deletes the partition numbered &quot;partnum&quot; on &quot;device&quot;.</p>
<p>Note that in the case of MBR partitioning, deleting an extended partition also deletes any logical partitions it contains.</p> <h3>part-disk</h3>
<pre> part-disk device parttype
</pre>
<p>This command is simply a combination of &quot;part-init&quot; followed by &quot;part-add&quot; to create a single primary partition covering the whole disk.</p>
<p>&quot;parttype&quot; is the partition table type, usually &quot;mbr&quot; or &quot;gpt&quot;, but other possible values are described in &quot;part-init&quot;.</p> <h3>part-expand-gpt</h3>
<pre> part-expand-gpt device
</pre>
<p>Move backup GPT data structures to the end of the disk. This is useful in case of in-place image expand since disk space after backup GPT header is not usable. This is equivalent to &quot;sgdisk -e&quot;.</p>
<p>See also <b><a href="/docs/linux/man/8-sgdisk/">sgdisk</a></b>(8).</p>
<p>This command depends on the feature &quot;gdisk&quot;. See also &quot;feature-available&quot;.</p> <h3>part-get-bootable</h3>
<pre> part-get-bootable device partnum
</pre>
<p>This command returns true if the partition &quot;partnum&quot; on &quot;device&quot; has the bootable flag set.</p>
<p>See also &quot;part-set-bootable&quot;.</p> <h3>part-get-disk-guid</h3>
<pre> part-get-disk-guid device
</pre>
<p>Return the disk identifier (GUID) of a GPT-partitioned &quot;device&quot;. Behaviour is undefined for other partition types.</p> <h3>part-get-gpt-attributes</h3>
<pre> part-get-gpt-attributes device partnum
</pre>
<p>Return the attribute flags of numbered GPT partition &quot;partnum&quot;. An error is returned for MBR partitions.</p> <h3>part-get-gpt-guid</h3>
<pre> part-get-gpt-guid device partnum
</pre>
<p>Return the GUID of numbered GPT partition &quot;partnum&quot;.</p> <h3>part-get-gpt-type</h3>
<pre> part-get-gpt-type device partnum
</pre>
<p>Return the type GUID of numbered GPT partition &quot;partnum&quot;.</p> <h3>part-get-mbr-id</h3>
<pre> part-get-mbr-id device partnum
</pre>
<p>Returns the MBR type byte (also known as the ID byte) from the numbered partition &quot;partnum&quot;.</p>
<p>Note that only MBR (old DOS-style) partitions have type bytes. You will get undefined results for other partition table types (see &quot;part-get-parttype&quot;).</p> <h3>part-get-mbr-part-type</h3>
<pre> part-get-mbr-part-type device partnum
</pre>
<p>This returns the partition type of an MBR partition numbered &quot;partnum&quot; on device &quot;device&quot;.</p>
<p>It returns &quot;primary&quot;, &quot;logical&quot;, or &quot;extended&quot;.</p> <h3>part-get-name</h3>
<pre> part-get-name device partnum
</pre>
<p>This gets the partition name on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1.</p>
<p>The partition name can only be read on certain types of partition table. This works on &quot;gpt&quot; but not on &quot;mbr&quot; partitions.</p> <h3>part-get-parttype</h3>
<pre> part-get-parttype device
</pre>
<p>This command examines the partition table on &quot;device&quot; and returns the partition table type (format) being used.</p>
<p>Common return values include: &quot;msdos&quot; (a DOS/Windows style MBR partition table), &quot;gpt&quot; (a GPT/EFI-style partition table). Other values are possible, although unusual. See &quot;part-init&quot; for a full list.</p> <h3>part-init</h3>
<pre> part-init device parttype
</pre>
<p>This creates an empty partition table on &quot;device&quot; of one of the partition types listed below. Usually &quot;parttype&quot; should be either &quot;msdos&quot; or &quot;gpt&quot; (for large disks).</p>
<p>Initially there are no partitions. Following this, you should call &quot;part-add&quot; for each partition required.</p>
<p>Possible values for &quot;parttype&quot; are:</p>
<dl> 
<dt>&quot;efi&quot;</dt> 
 
<dt>&quot;gpt&quot;</dt> 
<dd>Intel EFI / GPT partition table. <p>This is recommended for &gt;= 2 TB partitions that will be accessed from Linux and Intel-based Mac OS X. It also has limited backwards compatibility with the &quot;mbr&quot; format.</p> </dd> 
<dt>&quot;mbr&quot;</dt> 
 
<dt>&quot;msdos&quot;</dt> 
<dd>The standard PC &quot;Master Boot Record&quot; (MBR) format used by MS-DOS and Windows. This partition type will <b>only</b> work for device sizes up to 2 TB. For large disks we recommend using &quot;gpt&quot;.</dd>
</dl>
<p>Other partition table types that may work but are not supported include:</p>
<dl> 
<dt>&quot;aix&quot;</dt> 
<dd>AIX disk labels.</dd> 
<dt>&quot;amiga&quot;</dt> 
 
<dt>&quot;rdb&quot;</dt> 
<dd>Amiga &quot;Rigid Disk Block&quot; format.</dd> 
<dt>&quot;bsd&quot;</dt> 
<dd>BSD disk labels.</dd> 
<dt>&quot;dasd&quot;</dt> 
<dd>DASD, used on IBM mainframes.</dd> 
<dt>&quot;dvh&quot;</dt> 
<dd>MIPS/SGI volumes.</dd> 
<dt>&quot;mac&quot;</dt> 
<dd>Old Mac partition format. Modern Macs use &quot;gpt&quot;.</dd> 
<dt>&quot;pc98&quot;</dt> 
<dd>NEC PC-98 format, common in Japan apparently.</dd> 
<dt>&quot;sun&quot;</dt> 
<dd>Sun disk labels.</dd>
</dl> <h3>part-list</h3>
<pre> part-list device
</pre>
<p>This command parses the partition table on &quot;device&quot; and returns the list of partitions found.</p>
<p>The fields in the returned structure are:</p>
<dl> 
<dt>&quot;part_num&quot;</dt> 
<dd>Partition number, counting from 1.</dd> 
<dt>&quot;part_start&quot;</dt> 
<dd>Start of the partition <i>in bytes</i>. To get sectors you have to divide by the device’s sector size, see &quot;blockdev-getss&quot;.</dd> 
<dt>&quot;part_end&quot;</dt> 
<dd>End of the partition in bytes.</dd> 
<dt>&quot;part_size&quot;</dt> 
<dd>Size of the partition in bytes.</dd>
</dl> <h3>part-resize</h3>
<pre> part-resize device partnum endsect
</pre>
<p>This command resizes the partition numbered &quot;partnum&quot; on &quot;device&quot; by moving the end position.</p>
<p>Note that this does not modify any filesystem present in the partition. If you wish to do this, you will need to use filesystem resizing commands like &quot;resize2fs&quot;.</p>
<p>When growing a partition you will want to grow the filesystem afterwards, but when shrinking, you need to shrink the filesystem before the partition.</p> <h3>part-set-bootable</h3>
<pre> part-set-bootable device partnum true|false
</pre>
<p>This sets the bootable flag on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1.</p>
<p>The bootable flag is used by some operating systems (notably Windows) to determine which partition to boot from. It is by no means universally recognized.</p> <h3>part-set-disk-guid</h3>
<pre> part-set-disk-guid device guid
</pre>
<p>Set the disk identifier (GUID) of a GPT-partitioned &quot;device&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</p> <h3>part-set-disk-guid-random</h3>
<pre> part-set-disk-guid-random device
</pre>
<p>Set the disk identifier (GUID) of a GPT-partitioned &quot;device&quot; to a randomly generated value. Return an error if the partition table of &quot;device&quot; isn't GPT.</p> <h3>part-set-gpt-attributes</h3>
<pre> part-set-gpt-attributes device partnum attributes
</pre>
<p>Set the attribute flags of numbered GPT partition &quot;partnum&quot; to &quot;attributes&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT.</p>
<p>See https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_entries for a useful list of partition attributes.</p> <h3>part-set-gpt-guid</h3>
<pre> part-set-gpt-guid device partnum guid
</pre>
<p>Set the GUID of numbered GPT partition &quot;partnum&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</p> <h3>part-set-gpt-type</h3>
<pre> part-set-gpt-type device partnum guid
</pre>
<p>Set the type GUID of numbered GPT partition &quot;partnum&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</p>
<p>See https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs for a useful list of type GUIDs.</p> <h3>part-set-mbr-id</h3>
<pre> part-set-mbr-id device partnum idbyte
</pre>
<p>Sets the MBR type byte (also known as the ID byte) of the numbered partition &quot;partnum&quot; to &quot;idbyte&quot;. Note that the type bytes quoted in most documentation are in fact hexadecimal numbers, but usually documented without any leading &quot;0x&quot; which might be confusing.</p>
<p>Note that only MBR (old DOS-style) partitions have type bytes. You will get undefined results for other partition table types (see &quot;part-get-parttype&quot;).</p> <h3>part-set-name</h3>
<pre> part-set-name device partnum name
</pre>
<p>This sets the partition name on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1.</p>
<p>The partition name can only be set on certain types of partition table. This works on &quot;gpt&quot; but not on &quot;mbr&quot; partitions.</p> <h3>part-to-dev</h3>
<pre> part-to-dev partition
</pre>
<p>This function takes a partition name (eg. &quot;/dev/sdb1&quot;) and removes the partition number, returning the device name (eg. &quot;/dev/sdb&quot;).</p>
<p>The named partition must exist, for example as a string returned from &quot;list-partitions&quot;.</p>
<p>See also &quot;part-to-partnum&quot;, &quot;device-index&quot;.</p> <h3>part-to-partnum</h3>
<pre> part-to-partnum partition
</pre>
<p>This function takes a partition name (eg. &quot;/dev/sdb1&quot;) and returns the partition number (eg. 1).</p>
<p>The named partition must exist, for example as a string returned from &quot;list-partitions&quot;.</p>
<p>See also &quot;part-to-dev&quot;.</p> <h3>ping-daemon</h3>
<pre> ping-daemon
</pre>
<p>This is a test probe into the guestfs daemon running inside the libguestfs appliance. Calling this function checks that the daemon responds to the ping message, without affecting the daemon or attached block device(s) in any other way.</p> <h3>pread</h3>
<pre> pread path count offset
</pre>
<p>This command lets you read part of a file. It reads &quot;count&quot; bytes of the file, starting at &quot;offset&quot;, from file &quot;path&quot;.</p>
<p>This may read fewer bytes than requested. For further details see the <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) system call.</p>
<p>See also &quot;pwrite&quot;, &quot;pread-device&quot;.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>pread-device</h3>
<pre> pread-device device count offset
</pre>
<p>This command lets you read part of a block device. It reads &quot;count&quot; bytes of &quot;device&quot;, starting at &quot;offset&quot;.</p>
<p>This may read fewer bytes than requested. For further details see the <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) system call.</p>
<p>See also &quot;pread&quot;.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>pvchange-uuid</h3>
<pre> pvchange-uuid device
</pre>
<p>Generate a new random UUID for the physical volume &quot;device&quot;.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvchange-uuid-all</h3>
<pre> pvchange-uuid-all
</pre>
<p>Generate new random UUIDs for all physical volumes.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvcreate</h3>
<pre> pvcreate device
</pre>
<p>This creates an LVM physical volume on the named &quot;device&quot;, where &quot;device&quot; should usually be a partition name such as <i>/dev/sda1</i>.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvremove</h3>
<pre> pvremove device
</pre>
<p>This wipes a physical volume &quot;device&quot; so that LVM will no longer recognise it.</p>
<p>The implementation uses the <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8) command which refuses to wipe physical volumes that contain any volume groups, so you have to remove those first.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvresize</h3>
<pre> pvresize device
</pre>
<p>This resizes (expands or shrinks) an existing LVM physical volume to match the new size of the underlying device.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvresize-size</h3>
<pre> pvresize-size device size
</pre>
<p>This command is the same as &quot;pvresize&quot; except that it allows you to specify the new size (in bytes) explicitly.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvs</h3>
<pre> pvs
</pre>
<p>List all the physical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) command.</p>
<p>This returns a list of just the device names that contain PVs (eg. <i>/dev/sda2</i>).</p>
<p>See also &quot;pvs-full&quot;.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvs-full</h3>
<pre> pvs-full
</pre>
<p>List all the physical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) command. The &quot;full&quot; version includes all fields.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>pvuuid</h3>
<pre> pvuuid device
</pre>
<p>This command returns the UUID of the LVM PV &quot;device&quot;.</p> <h3>pwrite</h3>
<pre> pwrite path content offset
</pre>
<p>This command writes to part of a file. It writes the data buffer &quot;content&quot; to the file &quot;path&quot; starting at offset &quot;offset&quot;.</p>
<p>This command implements the <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call, and like that system call it may not write the full data requested. The return value is the number of bytes that were actually written to the file. This could even be 0, although short writes are unlikely for regular files in ordinary circumstances.</p>
<p>See also &quot;pread&quot;, &quot;pwrite-device&quot;.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>pwrite-device</h3>
<pre> pwrite-device device content offset
</pre>
<p>This command writes to part of a device. It writes the data buffer &quot;content&quot; to &quot;device&quot; starting at offset &quot;offset&quot;.</p>
<p>This command implements the <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call, and like that system call it may not write the full data requested (although short writes to disk devices and partitions are probably impossible with standard Linux kernels).</p>
<p>See also &quot;pwrite&quot;.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>read-file</h3>
<pre> read-file path
</pre>
<p>This call returns the contents of the file &quot;path&quot; as a buffer.</p>
<p>Unlike &quot;cat&quot;, this function can correctly handle files that contain embedded ASCII NUL characters.</p> <h3>read-lines</h3>
<pre> read-lines path
</pre>
<p>Return the contents of the file named &quot;path&quot;.</p>
<p>The file contents are returned as a list of lines. Trailing &quot;LF&quot; and &quot;CRLF&quot; character sequences are <i>not</i> returned.</p>
<p>Note that this function cannot correctly handle binary files (specifically, files containing &quot;\0&quot; character which is treated as end of string). For those you need to use the &quot;read-file&quot; function and split the buffer into lines yourself.</p> <h3>readdir</h3>
<pre> readdir dir
</pre>
<p>This returns the list of directory entries in directory &quot;dir&quot;.</p>
<p>All entries in the directory are returned, including &quot;.&quot; and &quot;..&quot;. The entries are <i>not</i> sorted, but returned in the same order as the underlying filesystem.</p>
<p>Also this call returns basic file type information about each file. The &quot;ftyp&quot; field will contain one of the following characters:</p>
<dl> 
<dt>'b'</dt> 
<dd>Block special</dd> 
<dt>'c'</dt> 
<dd>Char special</dd> 
<dt>'d'</dt> 
<dd>Directory</dd> 
<dt>'f'</dt> 
<dd>FIFO (named pipe)</dd> 
<dt>'l'</dt> 
<dd>Symbolic link</dd> 
<dt>'r'</dt> 
<dd>Regular file</dd> 
<dt>'s'</dt> 
<dd>Socket</dd> 
<dt>'u'</dt> 
<dd>Unknown file type</dd> 
<dt>'?'</dt> 
<dd>The <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) call returned a &quot;d_type&quot; field with an unexpected value</dd>
</dl>
<p>This function is primarily intended for use by programs. To get a simple list of names, use &quot;ls&quot;. To get a printable directory for human consumption, use &quot;ll&quot;.</p> <h3>readlink</h3>
<pre> readlink path
</pre>
<p>This command reads the target of a symbolic link.</p> <h3>readlinklist</h3>
<pre> readlinklist path 'names ...'
</pre>
<p>This call allows you to do a &quot;readlink&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory.</p>
<p>On return you get a list of strings, with a one-to-one correspondence to the &quot;names&quot; list. Each string is the value of the symbolic link.</p>
<p>If the <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) operation fails on any name, then the corresponding result string is the empty string &quot;&quot;. However the whole operation is completed even if there were <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) errors, and so you can call this function with names where you don't know if they are symbolic links already (albeit slightly less efficient).</p>
<p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips.</p> <h3>realpath</h3>
<pre> realpath path
</pre>
<p>Return the canonicalized absolute pathname of &quot;path&quot;. The returned path has no &quot;.&quot;, &quot;..&quot; or symbolic link path elements.</p> <h3>remount</h3>
<pre> remount mountpoint [rw:true|false]
</pre>
<p>This call allows you to change the &quot;rw&quot; (readonly/read-write) flag on an already mounted filesystem at &quot;mountpoint&quot;, converting a readonly filesystem to be read-write, or vice-versa.</p>
<p>Note that at the moment you must supply the &quot;optional&quot; &quot;rw&quot; parameter. In future we may allow other flags to be adjusted.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>remove-drive</h3>
<pre> remove-drive label
</pre>
<p>This call does nothing and returns an error.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>removexattr</h3>
<pre> removexattr xattr path
</pre>
<p>This call removes the extended attribute named &quot;xattr&quot; of the file &quot;path&quot;.</p>
<p>See also: &quot;lremovexattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>rename</h3>
<pre> rename oldpath newpath
</pre>
<p>Rename a file to a new place on the same filesystem. This is the same as the Linux <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) system call. In most cases you are better to use &quot;mv&quot; instead.</p> <h3>resize2fs</h3>
<pre> resize2fs device
</pre>
<p>This resizes an ext2, ext3 or ext4 filesystem to match the size of the underlying device.</p>
<p>See also &quot;RESIZE2FS ERRORS&quot; in <b>guestfs</b>(3).</p> <h3>resize2fs-M</h3>
<pre> resize2fs-M device
</pre>
<p>This command is the same as &quot;resize2fs&quot;, but the filesystem is resized to its minimum size. This works like the <i>-M</i> option to the <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8) command.</p>
<p>To get the resulting size of the filesystem you should call &quot;tune2fs-l&quot; and read the &quot;Block size&quot; and &quot;Block count&quot; values. These two numbers, multiplied together, give the resulting size of the minimal filesystem in bytes.</p>
<p>See also &quot;RESIZE2FS ERRORS&quot; in <b>guestfs</b>(3).</p> <h3>resize2fs-size</h3>
<pre> resize2fs-size device size
</pre>
<p>This command is the same as &quot;resize2fs&quot; except that it allows you to specify the new size (in bytes) explicitly.</p>
<p>See also &quot;RESIZE2FS ERRORS&quot; in <b>guestfs</b>(3).</p> <h3>rm</h3>
<pre> rm path
</pre>
<p>Remove the single file &quot;path&quot;.</p> <h3>rm-f</h3>
<pre> rm-f path
</pre>
<p>Remove the file &quot;path&quot;.</p>
<p>If the file doesn't exist, that error is ignored. (Other errors, eg. I/O errors or bad paths, are not ignored)</p>
<p>This call cannot remove directories. Use &quot;rmdir&quot; to remove an empty directory, or &quot;rm-rf&quot; to remove directories recursively.</p> <h3>rm-rf</h3>
<pre> rm-rf path
</pre>
<p>Remove the file or directory &quot;path&quot;, recursively removing the contents if its a directory. This is like the &quot;rm -rf&quot; shell command.</p> <h3>rmdir</h3>
<pre> rmdir path
</pre>
<p>Remove the single directory &quot;path&quot;.</p> <h3>rmmountpoint</h3>
<pre> rmmountpoint exemptpath
</pre>
<p>This call removes a mountpoint that was previously created with &quot;mkmountpoint&quot;. See &quot;mkmountpoint&quot; for full details.</p> <h3>rsync</h3>
<pre> rsync src dest [archive:true|false] [deletedest:true|false]
</pre>
<p>This call may be used to copy or synchronize two directories under the same libguestfs handle. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily.</p>
<p>&quot;src&quot; and &quot;dest&quot; are the source and destination directories. Files are copied from &quot;src&quot; to &quot;dest&quot;.</p>
<p>The optional arguments are:</p>
<dl> 
<dt>&quot;archive&quot;</dt> 
<dd>Turns on archive mode. This is the same as passing the <i>--archive</i> flag to &quot;rsync&quot;.</dd> 
<dt>&quot;deletedest&quot;</dt> 
<dd>Delete files at the destination that do not exist at the source.</dd>
</dl>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;rsync&quot;. See also &quot;feature-available&quot;.</p> <h3>rsync-in</h3>
<pre> rsync-in remote dest [archive:true|false] [deletedest:true|false]
</pre>
<p>This call may be used to copy or synchronize the filesystem on the host or on a remote computer with the filesystem within libguestfs. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily.</p>
<p>This call only works if the network is enabled. See &quot;set-network&quot; or the <i>--network</i> option to various tools like <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p>
<p>Files are copied from the remote server and directory specified by &quot;remote&quot; to the destination directory &quot;dest&quot;.</p>
<p>The format of the remote server string is defined by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Note that there is no way to supply a password or passphrase so the target must be set up not to require one.</p>
<p>The optional arguments are the same as those of &quot;rsync&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;rsync&quot;. See also &quot;feature-available&quot;.</p> <h3>rsync-out</h3>
<pre> rsync-out src remote [archive:true|false] [deletedest:true|false]
</pre>
<p>This call may be used to copy or synchronize the filesystem within libguestfs with a filesystem on the host or on a remote computer. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily.</p>
<p>This call only works if the network is enabled. See &quot;set-network&quot; or the <i>--network</i> option to various tools like <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p>
<p>Files are copied from the source directory &quot;src&quot; to the remote server and directory specified by &quot;remote&quot;.</p>
<p>The format of the remote server string is defined by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Note that there is no way to supply a password or passphrase so the target must be set up not to require one.</p>
<p>The optional arguments are the same as those of &quot;rsync&quot;.</p>
<p>Globbing does not happen on the &quot;src&quot; parameter. In programs which use the API directly you have to expand wildcards yourself (see &quot;glob-expand&quot;). In guestfish you can use the &quot;glob&quot; command (see &quot;glob&quot;), for example:</p>

<pre> &gt;&lt;fs&gt; glob rsync-out /* rsync://remote/
</pre>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;rsync&quot;. See also &quot;feature-available&quot;.</p> <h3>scrub-device</h3>
<pre> scrub-device device
</pre>
<p>This command writes patterns over &quot;device&quot; to make data retrieval more difficult.</p>
<p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p>
<p>This command depends on the feature &quot;scrub&quot;. See also &quot;feature-available&quot;.</p> <h3>scrub-file</h3>
<pre> scrub-file file
</pre>
<p>This command writes patterns over a file to make data retrieval more difficult.</p>
<p>The file is <i>removed</i> after scrubbing.</p>
<p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p>
<p>This command depends on the feature &quot;scrub&quot;. See also &quot;feature-available&quot;.</p> <h3>scrub-freespace</h3>
<pre> scrub-freespace dir
</pre>
<p>This command creates the directory &quot;dir&quot; and then fills it with files until the filesystem is full, and scrubs the files as for &quot;scrub-file&quot;, and deletes them. The intention is to scrub any free space on the partition containing &quot;dir&quot;.</p>
<p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p>
<p>This command depends on the feature &quot;scrub&quot;. See also &quot;feature-available&quot;.</p> <h3>selinux-relabel</h3>
<pre> selinux-relabel specfile path [force:true|false]
</pre>
<p>SELinux relabel parts of the filesystem.</p>
<p>The &quot;specfile&quot; parameter controls the policy spec file used. You have to parse &quot;/etc/selinux/config&quot; to find the correct SELinux policy and then pass the spec file, usually: &quot;/etc/selinux/&quot; + <i>selinuxtype</i> + &quot;/contexts/files/file_contexts&quot;.</p>
<p>The required &quot;path&quot; parameter is the top level directory where relabelling starts. Normally you should pass &quot;path&quot; as &quot;/&quot; to relabel the whole guest filesystem.</p>
<p>The optional &quot;force&quot; boolean controls whether the context is reset for customizable files, and also whether the user, role and range parts of the file context is changed.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;setfiles&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;selinuxrelabel&quot;. See also &quot;feature-available&quot;.</p> <h3>set-append</h3> <h3>append</h3>
<pre> set-append append
</pre>
<p>This function is used to add additional options to the libguestfs appliance kernel command line.</p>
<p>The default is &quot;NULL&quot; unless overridden by setting &quot;LIBGUESTFS_APPEND&quot; environment variable.</p>
<p>Setting &quot;append&quot; to &quot;NULL&quot; means <i>no</i> additional options are passed (libguestfs always adds a few of its own).</p> <h3>set-attach-method</h3> <h3>attach-method</h3>
<pre> set-attach-method backend
</pre>
<p>Set the method that libguestfs uses to connect to the backend guestfsd daemon.</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;set-backend&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>set-autosync</h3> <h3>autosync</h3>
<pre> set-autosync true|false
</pre>
<p>If &quot;autosync&quot; is true, this enables autosync. Libguestfs will make a best effort attempt to make filesystems consistent and synchronized when the handle is closed (also if the program exits without closing handles).</p>
<p>This is enabled by default (since libguestfs 1.5.24, previously it was disabled by default).</p> <h3>set-backend</h3> <h3>backend</h3>
<pre> set-backend backend
</pre>
<p>Set the method that libguestfs uses to connect to the backend guestfsd daemon.</p>
<p>This handle property was previously called the &quot;attach method&quot;.</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3).</p> <h3>set-backend-setting</h3>
<pre> set-backend-setting name val
</pre>
<p>Append &quot;name=value&quot; to the backend settings string list. However if a string already exists matching &quot;name&quot; or beginning with &quot;name=&quot;, then that setting is replaced.</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> <h3>set-backend-settings</h3>
<pre> set-backend-settings 'settings ...'
</pre>
<p>Set a list of zero or more settings which are passed through to the current backend. Each setting is a string which is interpreted in a backend-specific way, or ignored if not understood by the backend.</p>
<p>The default value is an empty list, unless the environment variable &quot;LIBGUESTFS_BACKEND_SETTINGS&quot; was set when the handle was created. This environment variable contains a colon-separated list of settings.</p>
<p>This call replaces all backend settings. If you want to replace a single backend setting, see &quot;set-backend-setting&quot;. If you want to clear a single backend setting, see &quot;clear-backend-setting&quot;.</p>
<p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> <h3>set-cachedir</h3> <h3>cachedir</h3>
<pre> set-cachedir cachedir
</pre>
<p>Set the directory used by the handle to store the appliance cache, when using a supermin appliance. The appliance is cached and shared between all handles which have the same effective user ID.</p>
<p>The environment variables &quot;LIBGUESTFS_CACHEDIR&quot; and &quot;TMPDIR&quot; control the default value: If &quot;LIBGUESTFS_CACHEDIR&quot; is set, then that is the default. Else if &quot;TMPDIR&quot; is set, then that is the default. Else <i>/var/tmp</i> is the default.</p> <h3>set-direct</h3> <h3>direct</h3>
<pre> set-direct true|false
</pre>
<p>If the direct appliance mode flag is enabled, then stdin and stdout are passed directly through to the appliance once it is launched.</p>
<p>One consequence of this is that log messages aren't caught by the library and handled by &quot;set-log-message-callback&quot;, but go straight to stdout.</p>
<p>You probably don't want to use this unless you know what you are doing.</p>
<p>The default is disabled.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;internal-get-console-socket&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>set-e2attrs</h3>
<pre> set-e2attrs file attrs [clear:true|false]
</pre>
<p>This sets or clears the file attributes &quot;attrs&quot; associated with the inode <i>file</i>.</p>
<p>&quot;attrs&quot; is a string of characters representing file attributes. See &quot;get-e2attrs&quot; for a list of possible attributes. Not all attributes can be changed.</p>
<p>If optional boolean &quot;clear&quot; is not present or false, then the &quot;attrs&quot; listed are set in the inode.</p>
<p>If &quot;clear&quot; is true, then the &quot;attrs&quot; listed are cleared in the inode.</p>
<p>In both cases, other attributes not present in the &quot;attrs&quot; string are left unchanged.</p>
<p>These attributes are only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>set-e2generation</h3>
<pre> set-e2generation file generation
</pre>
<p>This sets the ext2 file generation of a file.</p>
<p>See &quot;get-e2generation&quot;.</p> <h3>set-e2label</h3>
<pre> set-e2label device label
</pre>
<p>This sets the ext2/3/4 filesystem label of the filesystem on &quot;device&quot; to &quot;label&quot;. Filesystem labels are limited to 16 characters.</p>
<p>You can use either &quot;tune2fs-l&quot; or &quot;get-e2label&quot; to return the existing label on a filesystem.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;set-label&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>set-e2uuid</h3>
<pre> set-e2uuid device uuid
</pre>
<p>This sets the ext2/3/4 filesystem UUID of the filesystem on &quot;device&quot; to &quot;uuid&quot;. The format of the UUID and alternatives such as &quot;clear&quot;, &quot;random&quot; and &quot;time&quot; are described in the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) manpage.</p>
<p>You can use &quot;vfs-uuid&quot; to return the existing UUID of a filesystem.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;set-uuid&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>set-hv</h3> <h3>hv</h3>
<pre> set-hv hv
</pre>
<p>Set the hypervisor binary that we will use. The hypervisor depends on the backend, but is usually the location of the qemu/KVM hypervisor.</p>
<p>You can also override this by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</p>
<p>Note that you should call this function as early as possible after creating the handle. This is because some pre-launch operations depend on testing qemu features (by running &quot;qemu -help&quot;). If the qemu binary changes, we don't retest features, and so you might see inconsistent results. Using the environment variable &quot;LIBGUESTFS_HV&quot; is safest of all since that picks the qemu binary at the same time as the handle is created.</p> <h3>set-identifier</h3> <h3>identifier</h3>
<pre> set-identifier identifier
</pre>
<p>This is an informative string which the caller may optionally set in the handle. It is printed in various places, allowing the current handle to be identified in debugging output.</p>
<p>One important place is when tracing is enabled. If the identifier string is not an empty string, then trace messages change from this:</p>

<pre> libguestfs: trace: get_tmpdir
 libguestfs: trace: get_tmpdir = &quot;/tmp&quot;
</pre>
<p>to this:</p>

<pre> libguestfs: trace: ID: get_tmpdir
 libguestfs: trace: ID: get_tmpdir = &quot;/tmp&quot;
</pre>
<p>where &quot;ID&quot; is the identifier string set by this call.</p>
<p>The identifier must only contain alphanumeric ASCII characters, underscore and minus sign. The default is the empty string.</p>
<p>See also &quot;set-program&quot;, &quot;set-trace&quot;, &quot;get-identifier&quot;.</p> <h3>set-label</h3>
<pre> set-label mountable label
</pre>
<p>Set the filesystem label on &quot;mountable&quot; to &quot;label&quot;.</p>
<p>Only some filesystem types support labels, and libguestfs supports setting labels on only a subset of these.</p>
<dl> 
<dt>ext2, ext3, ext4</dt> 
<dd>Labels are limited to 16 bytes.</dd> 
<dt>NTFS</dt> 
<dd>Labels are limited to 128 unicode characters.</dd> 
<dt>XFS</dt> 
<dd>The label is limited to 12 bytes. The filesystem must not be mounted when trying to set the label.</dd> 
<dt>btrfs</dt> 
<dd>The label is limited to 255 bytes and some characters are not allowed. Setting the label on a btrfs subvolume will set the label on its parent filesystem. The filesystem must not be mounted when trying to set the label.</dd> 
<dt>fat</dt> 
<dd>The label is limited to 11 bytes.</dd> 
<dt>swap</dt> 
<dd>The label is limited to 16 bytes.</dd>
</dl>
<p>If there is no support for changing the label for the type of the specified filesystem, set_label will fail and set errno as ENOTSUP.</p>
<p>To read the label on a filesystem, call &quot;vfs-label&quot;.</p> <h3>set-libvirt-requested-credential</h3>
<pre> set-libvirt-requested-credential index cred
</pre>
<p>After requesting the &quot;index&quot;'th credential from the user, call this function to pass the answer back to libvirt.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <h3>set-libvirt-supported-credentials</h3>
<pre> set-libvirt-supported-credentials 'creds ...'
</pre>
<p>Call this function before setting an event handler for &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;, to supply the list of credential types that the program knows how to process.</p>
<p>The &quot;creds&quot; list must be a non-empty list of strings. Possible strings are:</p>
<dl> 
<dt>&quot;username&quot;</dt> 
 
<dt>&quot;authname&quot;</dt> 
 
<dt>&quot;language&quot;</dt> 
 
<dt>&quot;cnonce&quot;</dt> 
 
<dt>&quot;passphrase&quot;</dt> 
 
<dt>&quot;echoprompt&quot;</dt> 
 
<dt>&quot;noechoprompt&quot;</dt> 
 
<dt>&quot;realm&quot;</dt> 
 
<dt>&quot;external&quot;</dt> 

</dl>
<p>See libvirt documentation for the meaning of these credential types.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <h3>set-memsize</h3> <h3>memsize</h3>
<pre> set-memsize memsize
</pre>
<p>This sets the memory size in megabytes allocated to the hypervisor. This only has any effect if called before &quot;launch&quot;.</p>
<p>You can also change this by setting the environment variable &quot;LIBGUESTFS_MEMSIZE&quot; before the handle is created.</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p> <h3>set-network</h3> <h3>network</h3>
<pre> set-network true|false
</pre>
<p>If &quot;network&quot; is true, then the network is enabled in the libguestfs appliance. The default is false.</p>
<p>This affects whether commands are able to access the network (see &quot;RUNNING COMMANDS&quot; in <b>guestfs</b>(3)).</p>
<p>You must call this before calling &quot;launch&quot;, otherwise it has no effect.</p> <h3>set-path</h3> <h3>path</h3>
<pre> set-path searchpath
</pre>
<p>Set the path that libguestfs searches for kernel and initrd.img.</p>
<p>The default is &quot;$libdir/guestfs&quot; unless overridden by setting &quot;LIBGUESTFS_PATH&quot; environment variable.</p>
<p>Setting &quot;path&quot; to &quot;NULL&quot; restores the default path.</p> <h3>set-pgroup</h3> <h3>pgroup</h3>
<pre> set-pgroup true|false
</pre>
<p>If &quot;pgroup&quot; is true, child processes are placed into their own process group.</p>
<p>The practical upshot of this is that signals like &quot;SIGINT&quot; (from users pressing &quot;^C&quot;) won't be received by the child process.</p>
<p>The default for this flag is false, because usually you want &quot;^C&quot; to kill the subprocess. Guestfish sets this flag to true when used interactively, so that &quot;^C&quot; can cancel long-running commands gracefully (see &quot;user-cancel&quot;).</p> <h3>set-program</h3> <h3>program</h3>
<pre> set-program program
</pre>
<p>Set the program name. This is an informative string which the main program may optionally set in the handle.</p>
<p>When the handle is created, the program name in the handle is set to the basename from &quot;argv[0]&quot;. The program name can never be &quot;NULL&quot;.</p> <h3>set-qemu</h3> <h3>qemu</h3>
<pre> set-qemu hv
</pre>
<p>Set the hypervisor binary (usually qemu) that we will use.</p>
<p>You can also override this by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</p>
<p>Setting &quot;hv&quot; to &quot;NULL&quot; restores the default qemu binary.</p>
<p>Note that you should call this function as early as possible after creating the handle. This is because some pre-launch operations depend on testing qemu features (by running &quot;qemu -help&quot;). If the qemu binary changes, we don't retest features, and so you might see inconsistent results. Using the environment variable &quot;LIBGUESTFS_HV&quot; is safest of all since that picks the qemu binary at the same time as the handle is created.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;set-hv&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>set-recovery-proc</h3> <h3>recovery-proc</h3>
<pre> set-recovery-proc true|false
</pre>
<p>If this is called with the parameter &quot;false&quot; then &quot;launch&quot; does not create a recovery process. The purpose of the recovery process is to stop runaway hypervisor processes in the case where the main program aborts abruptly.</p>
<p>This only has any effect if called before &quot;launch&quot;, and the default is true.</p>
<p>About the only time when you would want to disable this is if the main process will fork itself into the background (&quot;daemonize&quot; itself). In this case the recovery process thinks that the main program has disappeared and so kills the hypervisor, which is not very helpful.</p> <h3>set-selinux</h3> <h3>selinux</h3>
<pre> set-selinux true|false
</pre>
<p>This sets the selinux flag that is passed to the appliance at boot time. The default is &quot;selinux=0&quot; (disabled).</p>
<p>Note that if SELinux is enabled, it is always in Permissive mode (&quot;enforcing=0&quot;).</p>
<p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;selinux-relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>set-smp</h3> <h3>smp</h3>
<pre> set-smp smp
</pre>
<p>Change the number of virtual CPUs assigned to the appliance. The default is 1. Increasing this may improve performance, though often it has no effect.</p>
<p>This function must be called before &quot;launch&quot;.</p> <h3>set-tmpdir</h3> <h3>tmpdir</h3>
<pre> set-tmpdir tmpdir
</pre>
<p>Set the directory used by the handle to store temporary files.</p>
<p>The environment variables &quot;LIBGUESTFS_TMPDIR&quot; and &quot;TMPDIR&quot; control the default value: If &quot;LIBGUESTFS_TMPDIR&quot; is set, then that is the default. Else if &quot;TMPDIR&quot; is set, then that is the default. Else <i>/tmp</i> is the default.</p> <h3>set-trace</h3> <h3>trace</h3>
<pre> set-trace true|false
</pre>
<p>If the command trace flag is set to 1, then libguestfs calls, parameters and return values are traced.</p>
<p>If you want to trace C API calls into libguestfs (and other libraries) then possibly a better way is to use the external <b><a href="/docs/linux/man/1-ltrace/">ltrace</a></b>(1) command.</p>
<p>Command traces are disabled unless the environment variable &quot;LIBGUESTFS_TRACE&quot; is defined and set to 1.</p>
<p>Trace messages are normally sent to &quot;stderr&quot;, unless you register a callback to send them somewhere else (see &quot;set-event-callback&quot;).</p> <h3>set-uuid</h3>
<pre> set-uuid device uuid
</pre>
<p>Set the filesystem UUID on &quot;device&quot; to &quot;uuid&quot;. If this fails and the errno is ENOTSUP, means that there is no support for changing the UUID for the type of the specified filesystem.</p>
<p>Only some filesystem types support setting UUIDs.</p>
<p>To read the UUID on a filesystem, call &quot;vfs-uuid&quot;.</p> <h3>set-uuid-random</h3>
<pre> set-uuid-random device
</pre>
<p>Set the filesystem UUID on &quot;device&quot; to a random UUID. If this fails and the errno is ENOTSUP, means that there is no support for changing the UUID for the type of the specified filesystem.</p>
<p>Only some filesystem types support setting UUIDs.</p>
<p>To read the UUID on a filesystem, call &quot;vfs-uuid&quot;.</p> <h3>set-verbose</h3> <h3>verbose</h3>
<pre> set-verbose true|false
</pre>
<p>If &quot;verbose&quot; is true, this turns on verbose messages.</p>
<p>Verbose messages are disabled unless the environment variable &quot;LIBGUESTFS_DEBUG&quot; is defined and set to 1.</p>
<p>Verbose messages are normally sent to &quot;stderr&quot;, unless you register a callback to send them somewhere else (see &quot;set-event-callback&quot;).</p> <h3>setcon</h3>
<pre> setcon context
</pre>
<p>This sets the SELinux security context of the daemon to the string &quot;context&quot;.</p>
<p>See the documentation about SELINUX in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;selinux-relabel&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;selinux&quot;. See also &quot;feature-available&quot;.</p> <h3>setfiles</h3>
<pre> setfiles specfile 'paths ...' [force:true|false]
</pre>
<p>This invokes the SELinux &quot;setfiles&quot; command which is a low level tool used to relabel parts of the filesystem.</p>
<p>The &quot;specfile&quot; parameter controls the policy spec file used. You have to parse &quot;/etc/selinux/config&quot; to find the correct SELinux policy and then pass the spec file, usually: &quot;/etc/selinux/&quot; + <i>selinuxtype</i> + &quot;/contexts/files/file_contexts&quot;.</p>
<p>The required &quot;paths&quot; parameter is the list of top level directories where relabelling starts. &quot;setfiles&quot; will only relabel up to filesystem boundaries so, for example, passing just &quot;/&quot; will relabel the whole root filesystem, but no other mounted filesystems. If the list is empty, setfiles is not called.</p>
<p>The optional &quot;force&quot; boolean controls whether the context is reset for customizable files, and also whether the user, role and range parts of the file context is changed.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;selinuxrelabel&quot;. See also &quot;feature-available&quot;.</p> <h3>setxattr</h3>
<pre> setxattr xattr val vallen path
</pre>
<p>This call sets the extended attribute named &quot;xattr&quot; of the file &quot;path&quot; to the value &quot;val&quot; (of length &quot;vallen&quot;). The value is arbitrary 8 bit data.</p>
<p>See also: &quot;lsetxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p>
<p>This command depends on the feature &quot;linuxxattrs&quot;. See also &quot;feature-available&quot;.</p> <h3>sfdisk</h3>
<pre> sfdisk device cyls heads sectors 'lines ...'
</pre>
<p>This is a direct interface to the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) program for creating partitions on block devices.</p>
<p>&quot;device&quot; should be a block device, for example <i>/dev/sda</i>.</p>
<p>&quot;cyls&quot;, &quot;heads&quot; and &quot;sectors&quot; are the number of cylinders, heads and sectors on the device, which are passed directly to <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) as the <i>-C</i>, <i>-H</i> and <i>-S</i> parameters. If you pass 0 for any of these, then the corresponding parameter is omitted. Usually for ‘large’ disks, you can just pass 0 for these, but for small (floppy-sized) disks, <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) (or rather, the kernel) cannot work out the right geometry and you will need to tell it.</p>
<p>&quot;lines&quot; is a list of lines that we feed to <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8). For more information refer to the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) manpage.</p>
<p>To create a single partition occupying the whole disk, you would pass &quot;lines&quot; as a single element list, when the single element being the string &quot;,&quot; (comma).</p>
<p>See also: &quot;sfdisk-l&quot;, &quot;sfdisk-N&quot;, &quot;part-init&quot;</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;part-add&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>sfdiskM</h3>
<pre> sfdiskM device 'lines ...'
</pre>
<p>This is a simplified interface to the &quot;sfdisk&quot; command, where partition sizes are specified in megabytes only (rounded to the nearest cylinder) and you don't need to specify the cyls, heads and sectors parameters which were rarely if ever used anyway.</p>
<p>See also: &quot;sfdisk&quot;, the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) manpage and &quot;part-disk&quot;</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;part-add&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>sfdisk-N</h3>
<pre> sfdisk-N device partnum cyls heads sectors line
</pre>
<p>This runs <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) option to modify just the single partition &quot;n&quot; (note: &quot;n&quot; counts from 1).</p>
<p>For other parameters, see &quot;sfdisk&quot;. You should usually pass 0 for the cyls/heads/sectors parameters.</p>
<p>See also: &quot;part-add&quot;</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;part-add&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>sfdisk-disk-geometry</h3>
<pre> sfdisk-disk-geometry device
</pre>
<p>This displays the disk geometry of &quot;device&quot; read from the partition table. Especially in the case where the underlying block device has been resized, this can be different from the kernel’s idea of the geometry (see &quot;sfdisk-kernel-geometry&quot;).</p>
<p>The result is in human-readable format, and not designed to be parsed.</p> <h3>sfdisk-kernel-geometry</h3>
<pre> sfdisk-kernel-geometry device
</pre>
<p>This displays the kernel’s idea of the geometry of &quot;device&quot;.</p>
<p>The result is in human-readable format, and not designed to be parsed.</p> <h3>sfdisk-l</h3>
<pre> sfdisk-l device
</pre>
<p>This displays the partition table on &quot;device&quot;, in the human-readable output of the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) command. It is not intended to be parsed.</p>
<p>See also: &quot;part-list&quot;</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;part-list&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>sh</h3>
<pre> sh command
</pre>
<p>This call runs a command from the guest filesystem via the guest’s <i>/bin/sh</i>.</p>
<p>This is like &quot;command&quot;, but passes the command to:</p>

<pre> /bin/sh -c &quot;command&quot;
</pre>
<p>Depending on the guest’s shell, this usually results in wildcards being expanded, shell expressions being interpolated and so on.</p>
<p>All the provisos about &quot;command&quot; apply to this call.</p> <h3>sh-lines</h3>
<pre> sh-lines command
</pre>
<p>This is the same as &quot;sh&quot;, but splits the result into a list of lines.</p>
<p>See also: &quot;command-lines&quot;</p> <h3>sh-out</h3>
<pre> sh-out command (output|-)
</pre>
<p>This is the same as &quot;sh&quot;, but streams the output back, handling the case where the output from the command is larger than the protocol limit.</p>
<p>See also: &quot;command-out&quot;</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>shutdown</h3>
<pre> shutdown
</pre>
<p>This is the opposite of &quot;launch&quot;. It performs an orderly shutdown of the backend process(es). If the autosync flag is set (which is the default) then the disk image is synchronized.</p>
<p>If the subprocess exits with an error then this function will return an error, which should <i>not</i> be ignored (it may indicate that the disk image could not be written out properly).</p>
<p>It is safe to call this multiple times. Extra calls are ignored.</p>
<p>This call does <i>not</i> close or free up the handle. You still need to call &quot;close&quot; afterwards.</p>
<p>&quot;close&quot; will call this if you don't do it explicitly, but note that any errors are ignored in that case.</p> <h3>sleep</h3>
<pre> sleep secs
</pre>
<p>Sleep for &quot;secs&quot; seconds.</p> <h3>stat</h3>
<pre> stat path
</pre>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;statns&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>statns</h3>
<pre> statns path
</pre>
<p>Returns file information for the given &quot;path&quot;.</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p> <h3>statvfs</h3>
<pre> statvfs path
</pre>
<p>Returns file system statistics for any mounted file system. &quot;path&quot; should be a file or directory in the mounted file system (typically it is the mount point itself, but it doesn't need to be).</p>
<p>This is the same as the <b><a href="/docs/linux/man/2-statvfs/">statvfs</a></b>(2) system call.</p> <h3>strings</h3>
<pre> strings path
</pre>
<p>This runs the <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1) command on a file and returns the list of printable strings found.</p>
<p>The &quot;strings&quot; command has, in the past, had problems with parsing untrusted files. These are mitigated in the current version of libguestfs, but see &quot;CVE-2014-8484&quot; in <b>guestfs</b>(3).</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>strings-e</h3>
<pre> strings-e encoding path
</pre>
<p>This is like the &quot;strings&quot; command, but allows you to specify the encoding of strings that are looked for in the source file &quot;path&quot;.</p>
<p>Allowed encodings are:</p>
<dl> 
<dt>s</dt> 
<dd>Single 7-bit-byte characters like ASCII and the ASCII-compatible parts of ISO-8859-X (this is what &quot;strings&quot; uses).</dd> 
<dt>S</dt> 
<dd>Single 8-bit-byte characters.</dd> 
<dt>b</dt> 
<dd>16-bit big endian strings such as those encoded in UTF-16BE or UCS-2BE.</dd> 
<dt>l (lower case letter L)</dt> 
<dd>16-bit little endian such as UTF-16LE and UCS-2LE. This is useful for examining binaries in Windows guests.</dd> 
<dt>B</dt> 
<dd>32-bit big endian such as UCS-4BE.</dd> 
<dt>L</dt> 
<dd>32-bit little endian such as UCS-4LE.</dd>
</dl>
<p>The returned strings are transcoded to UTF-8.</p>
<p>The &quot;strings&quot; command has, in the past, had problems with parsing untrusted files. These are mitigated in the current version of libguestfs, but see &quot;CVE-2014-8484&quot; in <b>guestfs</b>(3).</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>swapoff-device</h3>
<pre> swapoff-device device
</pre>
<p>This command disables the libguestfs appliance swap device or partition named &quot;device&quot;. See &quot;swapon-device&quot;.</p> <h3>swapoff-file</h3>
<pre> swapoff-file file
</pre>
<p>This command disables the libguestfs appliance swap on file.</p> <h3>swapoff-label</h3>
<pre> swapoff-label label
</pre>
<p>This command disables the libguestfs appliance swap on labeled swap partition.</p> <h3>swapoff-uuid</h3>
<pre> swapoff-uuid uuid
</pre>
<p>This command disables the libguestfs appliance swap partition with the given UUID.</p>
<p>This command depends on the feature &quot;linuxfsuuid&quot;. See also &quot;feature-available&quot;.</p> <h3>swapon-device</h3>
<pre> swapon-device device
</pre>
<p>This command enables the libguestfs appliance to use the swap device or partition named &quot;device&quot;. The increased memory is made available for all commands, for example those run using &quot;command&quot; or &quot;sh&quot;.</p>
<p>Note that you should not swap to existing guest swap partitions unless you know what you are doing. They may contain hibernation information, or other information that the guest doesn't want you to trash. You also risk leaking information about the host to the guest this way. Instead, attach a new host device to the guest and swap on that.</p> <h3>swapon-file</h3>
<pre> swapon-file file
</pre>
<p>This command enables swap to a file. See &quot;swapon-device&quot; for other notes.</p> <h3>swapon-label</h3>
<pre> swapon-label label
</pre>
<p>This command enables swap to a labeled swap partition. See &quot;swapon-device&quot; for other notes.</p> <h3>swapon-uuid</h3>
<pre> swapon-uuid uuid
</pre>
<p>This command enables swap to a swap partition with the given UUID. See &quot;swapon-device&quot; for other notes.</p>
<p>This command depends on the feature &quot;linuxfsuuid&quot;. See also &quot;feature-available&quot;.</p> <h3>sync</h3>
<pre> sync
</pre>
<p>This syncs the disk, so that any writes are flushed through to the underlying disk image.</p>
<p>You should always call this if you have modified a disk image, before closing the handle.</p> <h3>syslinux</h3>
<pre> syslinux device [directory:..]
</pre>
<p>Install the SYSLINUX bootloader on &quot;device&quot;.</p>
<p>The device parameter must be either a whole disk formatted as a FAT filesystem, or a partition formatted as a FAT filesystem. In the latter case, the partition should be marked as &quot;active&quot; (&quot;part-set-bootable&quot;) and a Master Boot Record must be installed (eg. using &quot;pwrite-device&quot;) on the first sector of the whole disk. The SYSLINUX package comes with some suitable Master Boot Records. See the <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1) man page for further information.</p>
<p>The optional arguments are:</p>
<dl> 
<dt><i>directory</i></dt> 
<dd>Install SYSLINUX in the named subdirectory, instead of in the root directory of the FAT filesystem.</dd>
</dl>
<p>Additional configuration can be supplied to SYSLINUX by placing a file called <i>syslinux.cfg</i> on the FAT filesystem, either in the root directory, or under <i>directory</i> if that optional argument is being used. For further information about the contents of this file, see <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1).</p>
<p>See also &quot;extlinux&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;syslinux&quot;. See also &quot;feature-available&quot;.</p> <h3>tail</h3>
<pre> tail path
</pre>
<p>This command returns up to the last 10 lines of a file as a list of strings.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>tail-n</h3>
<pre> tail-n nrlines path
</pre>
<p>If the parameter &quot;nrlines&quot; is a positive number, this returns the last &quot;nrlines&quot; lines of the file &quot;path&quot;.</p>
<p>If the parameter &quot;nrlines&quot; is a negative number, this returns lines from the file &quot;path&quot;, starting with the &quot;-nrlines&quot;'th line.</p>
<p>If the parameter &quot;nrlines&quot; is zero, this returns an empty list.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <h3>tar-in</h3> <h3>tar-in-opts</h3>
<pre> tar-in (tarfile|-) directory [compress:..] [xattrs:true|false] [selinux:true|false] [acls:true|false] [keepdirlink:true|false]
</pre>
<p>This command uploads and unpacks local file &quot;tarfile&quot; into <i>directory</i>.</p>
<p>The optional &quot;compress&quot; flag controls compression. If not given, then the input should be an uncompressed tar file. Otherwise one of the following strings may be given to select the compression type of the input file: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lzma&quot;, &quot;zstd&quot;. (Note that not all builds of libguestfs will support all of these compression types).</p>
<p>The other optional arguments are:</p>
<dl> 
<dt>&quot;xattrs&quot;</dt> 
<dd>If set to true, extended attributes are restored from the tar file.</dd> 
<dt>&quot;selinux&quot;</dt> 
<dd>If set to true, SELinux contexts are restored from the tar file.</dd> 
<dt>&quot;acls&quot;</dt> 
<dd>If set to true, POSIX ACLs are restored from the tar file.</dd> 
<dt>&quot;keepdirlink&quot;</dt> 
<dd>If set to true, existing symlinks to directories are followed when extracting from the tar file. This is important for usrmerge systems where <i>/lib</i> is a symlink to <i>/usr/lib</i>.</dd>
</dl>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>tar-out</h3> <h3>tar-out-opts</h3>
<pre> tar-out directory (tarfile|-) [compress:..] [numericowner:true|false] [excludes:..] [xattrs:true|false] [selinux:true|false] [acls:true|false]
</pre>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarfile&quot;.</p>
<p>The optional &quot;compress&quot; flag controls compression. If not given, then the output will be an uncompressed tar file. Otherwise one of the following strings may be given to select the compression type of the output file: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lzma&quot;, &quot;zstd&quot;. (Note that not all builds of libguestfs will support all of these compression types).</p>
<p>The other optional arguments are:</p>
<dl> 
<dt>&quot;excludes&quot;</dt> 
<dd>A list of wildcards. Files are excluded if they match any of the wildcards.</dd> 
<dt>&quot;numericowner&quot;</dt> 
<dd>If set to true, the output tar file will contain UID/GID numbers instead of user/group names.</dd> 
<dt>&quot;xattrs&quot;</dt> 
<dd>If set to true, extended attributes are saved in the output tar.</dd> 
<dt>&quot;selinux&quot;</dt> 
<dd>If set to true, SELinux contexts are saved in the output tar.</dd> 
<dt>&quot;acls&quot;</dt> 
<dd>If set to true, POSIX ACLs are saved in the output tar.</dd>
</dl>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>tgz-in</h3>
<pre> tgz-in (tarball|-) directory
</pre>
<p>This command uploads and unpacks local file &quot;tarball&quot; (a <i>gzip compressed</i> tar file) into <i>directory</i>.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;tar-in&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>tgz-out</h3>
<pre> tgz-out directory (tarball|-)
</pre>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarball&quot;.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;tar-out&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>touch</h3>
<pre> touch path
</pre>
<p>Touch acts like the <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) command. It can be used to update the timestamps on a file, or, if the file does not exist, to create a new zero-length file.</p>
<p>This command only works on regular files, and will fail on other file types such as directories, symbolic links, block special etc.</p> <h3>truncate</h3>
<pre> truncate path
</pre>
<p>This command truncates &quot;path&quot; to a zero-length file. The file must exist already.</p> <h3>truncate-size</h3>
<pre> truncate-size path size
</pre>
<p>This command truncates &quot;path&quot; to size &quot;size&quot; bytes. The file must exist already.</p>
<p>If the current file size is less than &quot;size&quot; then the file is extended to the required size with zero bytes. This creates a sparse file (ie. disk blocks are not allocated for the file until you write to it). To create a non-sparse file of zeroes, use &quot;fallocate64&quot; instead.</p> <h3>tune2fs</h3>
<pre> tune2fs device [force:true|false] [maxmountcount:N] [mountcount:N] [errorbehavior:..] [group:N] [intervalbetweenchecks:N] [reservedblockspercentage:N] [lastmounteddirectory:..] [reservedblockscount:N] [user:N]
</pre>
<p>This call allows you to adjust various filesystem parameters of an ext2/ext3/ext4 filesystem called &quot;device&quot;.</p>
<p>The optional parameters are:</p>
<dl> 
<dt>&quot;force&quot;</dt> 
<dd>Force tune2fs to complete the operation even in the face of errors. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-f&quot; option.</dd> 
<dt>&quot;maxmountcount&quot;</dt> 
<dd>Set the number of mounts after which the filesystem is checked by <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8). If this is 0 then the number of mounts is disregarded. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-c&quot; option.</dd> 
<dt>&quot;mountcount&quot;</dt> 
<dd>Set the number of times the filesystem has been mounted. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-C&quot; option.</dd> 
<dt>&quot;errorbehavior&quot;</dt> 
<dd>Change the behavior of the kernel code when errors are detected. Possible values currently are: &quot;continue&quot;, &quot;remount-ro&quot;, &quot;panic&quot;. In practice these options don't really make any difference, particularly for write errors. <p>This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-e&quot; option.</p> </dd> 
<dt>&quot;group&quot;</dt> 
<dd>Set the group which can use reserved filesystem blocks. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-g&quot; option except that it can only be specified as a number.</dd> 
<dt>&quot;intervalbetweenchecks&quot;</dt> 
<dd>Adjust the maximal time between two filesystem checks (in seconds). If the option is passed as 0 then time-dependent checking is disabled. <p>This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-i&quot; option.</p> </dd> 
<dt>&quot;reservedblockspercentage&quot;</dt> 
<dd>Set the percentage of the filesystem which may only be allocated by privileged processes. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-m&quot; option.</dd> 
<dt>&quot;lastmounteddirectory&quot;</dt> 
<dd>Set the last mounted directory. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-M&quot; option.</dd> 
<dt>&quot;reservedblockscount&quot; Set the number of reserved filesystem blocks. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-r&quot; option.</dt> 
 
<dt>&quot;user&quot;</dt> 
<dd>Set the user who can use the reserved filesystem blocks. This is the same as the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) &quot;-u&quot; option except that it can only be specified as a number.</dd>
</dl>
<p>To get the current values of filesystem parameters, see &quot;tune2fs-l&quot;. For precise details of how tune2fs works, see the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) man page.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>tune2fs-l</h3>
<pre> tune2fs-l device
</pre>
<p>This returns the contents of the ext2, ext3 or ext4 filesystem superblock on &quot;device&quot;.</p>
<p>It is the same as running &quot;tune2fs -l device&quot;. See <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) manpage for more details. The list of fields returned isn't clearly defined, and depends on both the version of &quot;tune2fs&quot; that libguestfs was built against, and the filesystem itself.</p> <h3>txz-in</h3>
<pre> txz-in (tarball|-) directory
</pre>
<p>This command uploads and unpacks local file &quot;tarball&quot; (an <i>xz compressed</i> tar file) into <i>directory</i>.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;tar-in&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;xz&quot;. See also &quot;feature-available&quot;.</p> <h3>txz-out</h3>
<pre> txz-out directory (tarball|-)
</pre>
<p>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarball&quot; (as an xz compressed tar archive).</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;tar-out&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;xz&quot;. See also &quot;feature-available&quot;.</p> <h3>umask</h3>
<pre> umask mask
</pre>
<p>This function sets the mask used for creating new files and device nodes to &quot;mask &amp; 0777&quot;.</p>
<p>Typical umask values would be 022 which creates new files with permissions like &quot;-rw-r--r--&quot; or &quot;-rwxr-xr-x&quot;, and 002 which creates new files with permissions like &quot;-rw-rw-r--&quot; or &quot;-rwxrwxr-x&quot;.</p>
<p>The default umask is 022. This is important because it means that directories and device nodes will be created with 0644 or 0755 mode even if you specify 0777.</p>
<p>See also &quot;get-umask&quot;, <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), &quot;mknod&quot;, &quot;mkdir&quot;.</p>
<p>This call returns the previous umask.</p> <h3>umount</h3> <h3>unmount</h3> <h3>umount-opts</h3>
<pre> umount pathordevice [force:true|false] [lazyunmount:true|false]
</pre>
<p>This unmounts the given filesystem. The filesystem may be specified either by its mountpoint (path) or the device which contains the filesystem.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>umount-all</h3> <h3>unmount-all</h3>
<pre> umount-all
</pre>
<p>This unmounts all mounted filesystems.</p>
<p>Some internal mounts are not unmounted by this call.</p> <h3>umount-local</h3>
<pre> umount-local [retry:true|false]
</pre>
<p>If libguestfs is exporting the filesystem on a local mountpoint, then this unmounts it.</p>
<p>See &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3) for full documentation.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p> <h3>upload</h3>
<pre> upload (filename|-) remotefilename
</pre>
<p>Upload local file <i>filename</i> to <i>remotefilename</i> on the filesystem.</p>
<p><i>filename</i> can also be a named pipe.</p>
<p>See also &quot;download&quot;.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>upload-offset</h3>
<pre> upload-offset (filename|-) remotefilename offset
</pre>
<p>Upload local file <i>filename</i> to <i>remotefilename</i> on the filesystem.</p>
<p><i>remotefilename</i> is overwritten starting at the byte &quot;offset&quot; specified. The intention is to overwrite parts of existing files or devices, although if a non-existent file is specified then it is created with a &quot;hole&quot; before &quot;offset&quot;. The size of the data written is implicit in the size of the source <i>filename</i>.</p>
<p>Note that there is no limit on the amount of data that can be uploaded with this call, unlike with &quot;pwrite&quot;, and this call always writes the full amount unless an error occurs.</p>
<p>See also &quot;upload&quot;, &quot;pwrite&quot;.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p> <h3>user-cancel</h3>
<pre> user-cancel
</pre>
<p>This function cancels the current upload or download operation.</p>
<p>Unlike most other libguestfs calls, this function is signal safe and thread safe. You can call it from a signal handler or from another thread, without needing to do any locking.</p>
<p>The transfer that was in progress (if there is one) will stop shortly afterwards, and will return an error. The errno (see &quot;guestfs_last_errno&quot;) is set to &quot;EINTR&quot;, so you can test for this to find out if the operation was cancelled or failed because of another error.</p>
<p>No cleanup is performed: for example, if a file was being uploaded then after cancellation there may be a partially uploaded file. It is the caller’s responsibility to clean up if necessary.</p>
<p>There are two common places that you might call &quot;user-cancel&quot;:</p>
<p>In an interactive text-based program, you might call it from a &quot;SIGINT&quot; signal handler so that pressing &quot;^C&quot; cancels the current operation. (You also need to call &quot;set-pgroup&quot; so that child processes don't receive the &quot;^C&quot; signal).</p>
<p>In a graphical program, when the main thread is displaying a progress bar with a cancel button, wire up the cancel button to call this function.</p> <h3>utimens</h3>
<pre> utimens path atsecs atnsecs mtsecs mtnsecs
</pre>
<p>This command sets the timestamps of a file with nanosecond precision.</p>
<p>&quot;atsecs&quot;, &quot;atnsecs&quot; are the last access time (atime) in secs and nanoseconds from the epoch.</p>
<p>&quot;mtsecs&quot;, &quot;mtnsecs&quot; are the last modification time (mtime) in secs and nanoseconds from the epoch.</p>
<p>If the *nsecs field contains the special value -1 then the corresponding timestamp is set to the current time. (The *secs field is ignored in this case).</p>
<p>If the *nsecs field contains the special value -2 then the corresponding timestamp is left unchanged. (The *secs field is ignored in this case).</p> <h3>utsname</h3>
<pre> utsname
</pre>
<p>This returns the kernel version of the appliance, where this is available. This information is only useful for debugging. Nothing in the returned structure is defined by the API.</p> <h3>version</h3>
<pre> version
</pre>
<p>Return the libguestfs version number that the program is linked against.</p>
<p>Note that because of dynamic linking this is not necessarily the version of libguestfs that you compiled against. You can compile the program, and then at runtime dynamically link against a completely different <i>libguestfs.so</i> library.</p>
<p>This call was added in version 1.0.58. In previous versions of libguestfs there was no way to get the version number. From C code you can use dynamic linker functions to find out if this symbol exists (if it doesn't, then it’s an earlier version).</p>
<p>The call returns a structure with four elements. The first three (&quot;major&quot;, &quot;minor&quot; and &quot;release&quot;) are numbers and correspond to the usual version triplet. The fourth element (&quot;extra&quot;) is a string and is normally empty, but may be used for distro-specific information.</p>
<p>To construct the original version string: &quot;$major.$minor.$release$extra&quot;</p>
<p>See also: &quot;LIBGUESTFS VERSION NUMBERS&quot; in <b>guestfs</b>(3).</p>
<p><i>Note:</i> Don't use this call to test for availability of features. In enterprise distributions we backport features from later versions into earlier versions, making this an unreliable way to test for features. Use &quot;available&quot; or &quot;feature-available&quot; instead.</p> <h3>vfs-label</h3>
<pre> vfs-label mountable
</pre>
<p>This returns the label of the filesystem on &quot;mountable&quot;.</p>
<p>If the filesystem is unlabeled, this returns the empty string.</p>
<p>To find a filesystem from the label, use &quot;findfs-label&quot;.</p> <h3>vfs-minimum-size</h3>
<pre> vfs-minimum-size mountable
</pre>
<p>Get the minimum size of filesystem in bytes. This is the minimum possible size for filesystem shrinking.</p>
<p>If getting minimum size of specified filesystem is not supported, this will fail and set errno as ENOTSUP.</p>
<p>See also <b><a href="/docs/linux/man/8-ntfsresize/">ntfsresize</a></b>(8), <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8), <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8).</p> <h3>vfs-type</h3>
<pre> vfs-type mountable
</pre>
<p>This command gets the filesystem type corresponding to the filesystem on &quot;mountable&quot;.</p>
<p>For most filesystems, the result is the name of the Linux VFS module which would be used to mount this filesystem if you mounted it without specifying the filesystem type. For example a string such as &quot;ext3&quot; or &quot;ntfs&quot;.</p> <h3>vfs-uuid</h3> <h3>get-uuid</h3>
<pre> vfs-uuid mountable
</pre>
<p>This returns the filesystem UUID of the filesystem on &quot;mountable&quot;.</p>
<p>If the filesystem does not have a UUID, this returns the empty string.</p>
<p>To find a filesystem from the UUID, use &quot;findfs-uuid&quot;.</p> <h3>vg-activate</h3>
<pre> vg-activate true|false 'volgroups ...'
</pre>
<p>This command activates or (if &quot;activate&quot; is false) deactivates all logical volumes in the listed volume groups &quot;volgroups&quot;.</p>
<p>This command is the same as running &quot;vgchange -a y|n volgroups...&quot;</p>
<p>Note that if &quot;volgroups&quot; is an empty list then <b>all</b> volume groups are activated or deactivated.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vg-activate-all</h3>
<pre> vg-activate-all true|false
</pre>
<p>This command activates or (if &quot;activate&quot; is false) deactivates all logical volumes in all volume groups.</p>
<p>This command is the same as running &quot;vgchange -a y|n&quot;</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgchange-uuid</h3>
<pre> vgchange-uuid vg
</pre>
<p>Generate a new random UUID for the volume group &quot;vg&quot;.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgchange-uuid-all</h3>
<pre> vgchange-uuid-all
</pre>
<p>Generate new random UUIDs for all volume groups.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgcreate</h3>
<pre> vgcreate volgroup 'physvols ...'
</pre>
<p>This creates an LVM volume group called &quot;volgroup&quot; from the non-empty list of physical volumes &quot;physvols&quot;.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vglvuuids</h3>
<pre> vglvuuids vgname
</pre>
<p>Given a VG called &quot;vgname&quot;, this returns the UUIDs of all the logical volumes created in this volume group.</p>
<p>You can use this along with &quot;lvs&quot; and &quot;lvuuid&quot; calls to associate logical volumes and volume groups.</p>
<p>See also &quot;vgpvuuids&quot;.</p> <h3>vgmeta</h3>
<pre> vgmeta vgname
</pre>
<p>&quot;vgname&quot; is an LVM volume group. This command examines the volume group and returns its metadata.</p>
<p>Note that the metadata is an internal structure used by LVM, subject to change at any time, and is provided for information only.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgpvuuids</h3>
<pre> vgpvuuids vgname
</pre>
<p>Given a VG called &quot;vgname&quot;, this returns the UUIDs of all the physical volumes that this volume group resides on.</p>
<p>You can use this along with &quot;pvs&quot; and &quot;pvuuid&quot; calls to associate physical volumes and volume groups.</p>
<p>See also &quot;vglvuuids&quot;.</p> <h3>vgremove</h3>
<pre> vgremove vgname
</pre>
<p>Remove an LVM volume group &quot;vgname&quot;, (for example &quot;VG&quot;).</p>
<p>This also forcibly removes all logical volumes in the volume group (if any).</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgrename</h3>
<pre> vgrename volgroup newvolgroup
</pre>
<p>Rename a volume group &quot;volgroup&quot; with the new name &quot;newvolgroup&quot;.</p> <h3>vgs</h3>
<pre> vgs
</pre>
<p>List all the volumes groups detected. This is the equivalent of the <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8) command.</p>
<p>This returns a list of just the volume group names that were detected (eg. &quot;VolGroup00&quot;).</p>
<p>See also &quot;vgs-full&quot;.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgs-full</h3>
<pre> vgs-full
</pre>
<p>List all the volumes groups detected. This is the equivalent of the <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8) command. The &quot;full&quot; version includes all fields.</p>
<p>This command depends on the feature &quot;lvm2&quot;. See also &quot;feature-available&quot;.</p> <h3>vgscan</h3>
<pre> vgscan
</pre>
<p>This rescans all block devices and rebuilds the list of LVM physical volumes, volume groups and logical volumes.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;lvm-scan&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>vguuid</h3>
<pre> vguuid vgname
</pre>
<p>This command returns the UUID of the LVM VG named &quot;vgname&quot;.</p> <h3>wc-c</h3>
<pre> wc-c path
</pre>
<p>This command counts the characters in a file, using the &quot;wc -c&quot; external command.</p> <h3>wc-l</h3>
<pre> wc-l path
</pre>
<p>This command counts the lines in a file, using the &quot;wc -l&quot; external command.</p> <h3>wc-w</h3>
<pre> wc-w path
</pre>
<p>This command counts the words in a file, using the &quot;wc -w&quot; external command.</p> <h3>wipefs</h3>
<pre> wipefs device
</pre>
<p>This command erases filesystem or RAID signatures from the specified &quot;device&quot; to make the filesystem invisible to libblkid.</p>
<p>This does not erase the filesystem itself nor any other data from the &quot;device&quot;.</p>
<p>Compare with &quot;zero&quot; which zeroes the first few blocks of a device.</p>
<p>This command depends on the feature &quot;wipefs&quot;. See also &quot;feature-available&quot;.</p> <h3>write</h3>
<pre> write path content
</pre>
<p>This call creates a file called &quot;path&quot;. The content of the file is the string &quot;content&quot; (which can contain any 8 bit data).</p>
<p>See also &quot;write-append&quot;.</p> <h3>write-append</h3>
<pre> write-append path content
</pre>
<p>This call appends &quot;content&quot; to the end of file &quot;path&quot;. If &quot;path&quot; does not exist, then a new file is created.</p>
<p>See also &quot;write&quot;.</p> <h3>write-file</h3>
<pre> write-file path content size
</pre>
<p>This call creates a file called &quot;path&quot;. The contents of the file is the string &quot;content&quot; (which can contain any 8 bit data), with length &quot;size&quot;.</p>
<p>As a special case, if &quot;size&quot; is 0 then the length is calculated using &quot;strlen&quot; (so in this case the content cannot contain embedded ASCII NULs).</p>
<p><i>NB.</i> Owing to a bug, writing content containing ASCII NUL characters does <i>not</i> work, even if the length is specified.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;write&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>xfs-admin</h3>
<pre> xfs-admin device [extunwritten:true|false] [imgfile:true|false] [v2log:true|false] [projid32bit:true|false] [lazycounter:true|false] [label:..] [uuid:..]
</pre>
<p>Change the parameters of the XFS filesystem on &quot;device&quot;.</p>
<p>Devices that are mounted cannot be modified. Administrators must unmount filesystems before this call can modify parameters.</p>
<p>Some of the parameters of a mounted filesystem can be examined and modified using the &quot;xfs-info&quot; and &quot;xfs-growfs&quot; calls.</p>
<p>Beginning with XFS version 5, it is no longer possible to modify the lazy-counters setting (ie. &quot;lazycounter&quot; parameter has no effect).</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;xfs&quot;. See also &quot;feature-available&quot;.</p> <h3>xfs-growfs</h3>
<pre> xfs-growfs path [datasec:true|false] [logsec:true|false] [rtsec:true|false] [datasize:N] [logsize:N] [rtsize:N] [rtextsize:N] [maxpct:N]
</pre>
<p>Grow the XFS filesystem mounted at &quot;path&quot;.</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;xfs&quot;. See also &quot;feature-available&quot;.</p> <h3>xfs-info</h3>
<pre> xfs-info pathordevice
</pre>
<p>&quot;pathordevice&quot; is a mounted XFS filesystem or a device containing an XFS filesystem. This command returns miscellaneous metadata about the XFS filesystem.</p>
<p>The returned struct contains miscellaneous metadata. Missing fields are returned as -1 (for numeric fields) or empty string.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;xfs-info2&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p>
<p>This command depends on the feature &quot;xfs&quot;. See also &quot;feature-available&quot;.</p> <h3>xfs-info2</h3>
<pre> xfs-info2 pathordevice
</pre>
<p>&quot;pathordevice&quot; is a mounted XFS filesystem or a device containing an XFS filesystem. This command returns miscellaneous metadata about the XFS filesystem.</p>
<p>The output is a hash derived from the output of <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8), and generally looks like:</p>

<pre> meta-data: /dev/sda1
 meta-data.isize: 512
 meta-data.agcount: 4
 meta-data.agsize: 65528 blks
 meta-data.sectsz: 512
 meta-data.attr: 2
 meta-data.projid32bit: 1
 meta-data.crc: 1
 [...]
 data.bsize: 4096
 data.blocks: 262112
 [...]
</pre>
<p>More information can be found by reading <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8).</p>
<p>This command depends on the feature &quot;xfs&quot;. See also &quot;feature-available&quot;.</p> <h3>xfs-repair</h3>
<pre> xfs-repair device [forcelogzero:true|false] [nomodify:true|false] [noprefetch:true|false] [forcegeometry:true|false] [maxmem:N] [ihashsize:N] [bhashsize:N] [agstride:N] [logdev:..] [rtdev:..]
</pre>
<p>Repair corrupt or damaged XFS filesystem on &quot;device&quot;.</p>
<p>The filesystem is specified using the &quot;device&quot; argument which should be the device name of the disk partition or volume containing the filesystem. If given the name of a block device, &quot;xfs_repair&quot; will attempt to find the raw device associated with the specified block device and will use the raw device instead.</p>
<p>Regardless, the filesystem to be repaired must be unmounted, otherwise, the resulting filesystem may be inconsistent or corrupt.</p>
<p>The returned status indicates whether filesystem corruption was detected (returns 1) or was not detected (returns 0).</p>
<p>This command has one or more optional arguments. See &quot;OPTIONAL ARGUMENTS&quot;.</p>
<p>This command depends on the feature &quot;xfs&quot;. See also &quot;feature-available&quot;.</p> <h3>yara-destroy</h3>
<pre> yara-destroy
</pre>
<p>Destroy previously loaded Yara rules in order to free libguestfs resources.</p>
<p>This command depends on the feature &quot;libyara&quot;. See also &quot;feature-available&quot;.</p> <h3>yara-load</h3>
<pre> yara-load (filename|-)
</pre>
<p>Upload a set of Yara rules from local file <i>filename</i>.</p>
<p>Yara rules allow to categorize files based on textual or binary patterns within their content. See &quot;yara-scan&quot; to see how to scan files with the loaded rules.</p>
<p>Rules can be in binary format, as when compiled with yarac command, or in source code format. In the latter case, the rules will be first compiled and then loaded.</p>
<p>Rules in source code format cannot include external files. In such cases, it is recommended to compile them first.</p>
<p>Previously loaded rules will be destroyed.</p>
<p>Use &quot;-&quot; instead of a filename to read/write from stdin/stdout.</p>
<p>This command depends on the feature &quot;libyara&quot;. See also &quot;feature-available&quot;.</p> <h3>yara-scan</h3>
<pre> yara-scan path
</pre>
<p>Scan a file with the previously loaded Yara rules.</p>
<p>For each matching rule, a &quot;yara_detection&quot; structure is returned.</p>
<p>The &quot;yara_detection&quot; structure contains the following fields.</p>
<dl> 
<dt>&quot;yara_name&quot;</dt> 
<dd>Path of the file matching a Yara rule.</dd> 
<dt>&quot;yara_rule&quot;</dt> 
<dd>Identifier of the Yara rule which matched against the given file.</dd>
</dl>
<p>This command depends on the feature &quot;libyara&quot;. See also &quot;feature-available&quot;.</p> <h3>zegrep</h3>
<pre> zegrep regex path
</pre>
<p>This calls the external &quot;zegrep&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>zegrepi</h3>
<pre> zegrepi regex path
</pre>
<p>This calls the external &quot;zegrep -i&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>zero</h3>
<pre> zero device
</pre>
<p>This command writes zeroes over the first few blocks of &quot;device&quot;.</p>
<p>How many blocks are zeroed isn't specified (but it’s <i>not</i> enough to securely wipe the device). It should be sufficient to remove any partition tables, filesystem superblocks and so on.</p>
<p>If blocks are already zero, then this command avoids writing zeroes. This prevents the underlying device from becoming non-sparse or growing unnecessarily.</p>
<p>See also: &quot;zero-device&quot;, &quot;scrub-device&quot;, &quot;is-zero-device&quot;</p> <h3>zero-device</h3>
<pre> zero-device device
</pre>
<p>This command writes zeroes over the entire &quot;device&quot;. Compare with &quot;zero&quot; which just zeroes the first few blocks of a device.</p>
<p>If blocks are already zero, then this command avoids writing zeroes. This prevents the underlying device from becoming non-sparse or growing unnecessarily.</p> <h3>zero-free-space</h3>
<pre> zero-free-space directory
</pre>
<p>Zero the free space in the filesystem mounted on <i>directory</i>. The filesystem must be mounted read-write.</p>
<p>The filesystem contents are not affected, but any free space in the filesystem is freed.</p>
<p>Free space is not &quot;trimmed&quot;. You may want to call &quot;fstrim&quot; either as an alternative to this, or after calling this, depending on your requirements.</p> <h3>zerofree</h3>
<pre> zerofree device
</pre>
<p>This runs the <i>zerofree</i> program on &quot;device&quot;. This program claims to zero unused inodes and disk blocks on an ext2/3 filesystem, thus making it possible to compress the filesystem more effectively.</p>
<p>You should <b>not</b> run this program if the filesystem is mounted.</p>
<p>It is possible that using this program can damage the filesystem or data on the filesystem.</p>
<p>This command depends on the feature &quot;zerofree&quot;. See also &quot;feature-available&quot;.</p> <h3>zfgrep</h3>
<pre> zfgrep pattern path
</pre>
<p>This calls the external &quot;zfgrep&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>zfgrepi</h3>
<pre> zfgrepi pattern path
</pre>
<p>This calls the external &quot;zfgrep -i&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>zfile</h3>
<pre> zfile meth path
</pre>
<p>This command runs <b><a href="/docs/linux/man/1-file/">file</a></b>(1) after first decompressing &quot;path&quot; using &quot;meth&quot;.</p>
<p>&quot;meth&quot; must be one of &quot;gzip&quot;, &quot;compress&quot; or &quot;bzip2&quot;.</p>
<p>Since 1.0.63, use &quot;file&quot; instead which can now process compressed files.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;file&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>zgrep</h3>
<pre> zgrep regex path
</pre>
<p>This calls the external <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h3>zgrepi</h3>
<pre> zgrepi regex path
</pre>
<p>This calls the external &quot;zgrep -i&quot; program and returns the matching lines.</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <h2>EXIT STATUS</h2>
<p>guestfish returns 0 if the commands completed without error, or 1 if there was an error.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>EDITOR</dt> 
<dd>The &quot;edit&quot; command uses $EDITOR as the editor. If not set, it uses &quot;vi&quot;.</dd> 
<dt>GUESTFISH_DISPLAY_IMAGE</dt> 
<dd>The &quot;display&quot; command uses $GUESTFISH_DISPLAY_IMAGE to display images. If not set, it uses <b><a href="/docs/linux/man/1-display/">display</a></b>(1).</dd> 
<dt>GUESTFISH_INIT</dt> 
<dd>Printed when guestfish starts. See &quot;PROMPT&quot;.</dd> 
<dt>GUESTFISH_OUTPUT</dt> 
<dd>Printed before guestfish output. See &quot;PROMPT&quot;.</dd> 
<dt>GUESTFISH_PID</dt> 
<dd>Used with the <i>--remote</i> option to specify the remote guestfish process to control. See section &quot;REMOTE CONTROL GUESTFISH OVER A SOCKET&quot;.</dd> 
<dt>GUESTFISH_PS1</dt> 
<dd>Set the command prompt. See &quot;PROMPT&quot;.</dd> 
<dt>GUESTFISH_RESTORE</dt> 
<dd>Printed before guestfish exits. See &quot;PROMPT&quot;.</dd> 
<dt>HEXEDITOR</dt> 
<dd>The &quot;hexedit&quot; command uses $HEXEDITOR as the external hex editor. If not specified, the external <b><a href="/docs/linux/man/1-hexedit/">hexedit</a></b>(1) program is used.</dd> 
<dt>HOME</dt> 
<dd>If compiled with GNU readline support, various files in the home directory can be used. See &quot;FILES&quot;.</dd> 
<dt>LIBGUESTFS_APPEND</dt> 
<dd>Pass additional options to the guest kernel.</dd> 
<dt>LIBGUESTFS_ATTACH_METHOD</dt> 
<dd>This is the old way to set &quot;LIBGUESTFS_BACKEND&quot;.</dd> 
<dt>LIBGUESTFS_BACKEND</dt> 
<dd>Choose the default way to create the appliance. See &quot;guestfs_set_backend&quot; in <b>guestfs</b>(3).</dd> 
<dt>LIBGUESTFS_BACKEND_SETTINGS</dt> 
<dd>A colon-separated list of backend-specific settings. See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</dd> 
<dt>LIBGUESTFS_CACHEDIR</dt> 
<dd>The location where libguestfs will cache its appliance, when using a supermin appliance. The appliance is cached and shared between all handles which have the same effective user ID. <p>If &quot;LIBGUESTFS_CACHEDIR&quot; is not set, then &quot;TMPDIR&quot; is used. If &quot;TMPDIR&quot; is not set, then <i>/var/tmp</i> is used.</p> <p>See also &quot;LIBGUESTFS_TMPDIR&quot;, &quot;set-cachedir&quot;.</p> </dd> 
<dt>LIBGUESTFS_DEBUG</dt> 
<dd>Set &quot;LIBGUESTFS_DEBUG=1&quot; to enable verbose messages. This has the same effect as using the <b>-v</b> option.</dd> 
<dt>LIBGUESTFS_HV</dt> 
<dd>Set the default hypervisor (usually qemu) binary that libguestfs uses. If not set, then the qemu which was found at compile time by the configure script is used.</dd> 
<dt>LIBGUESTFS_MEMSIZE</dt> 
<dd>Set the memory allocated to the qemu process, in megabytes. For example:  <pre> LIBGUESTFS_MEMSIZE=700
    </pre> </dd> 
<dt>LIBGUESTFS_PATH</dt> 
<dd>Set the path that guestfish uses to search for kernel and initrd.img. See the discussion of paths in <b>guestfs</b>(3).</dd> 
<dt>LIBGUESTFS_QEMU</dt> 
<dd>This is the old way to set &quot;LIBGUESTFS_HV&quot;.</dd> 
<dt>LIBGUESTFS_TMPDIR</dt> 
<dd>The location where libguestfs will store temporary files used by each handle. <p>If &quot;LIBGUESTFS_TMPDIR&quot; is not set, then &quot;TMPDIR&quot; is used. If &quot;TMPDIR&quot; is not set, then <i>/tmp</i> is used.</p> <p>See also &quot;LIBGUESTFS_CACHEDIR&quot;, &quot;set-tmpdir&quot;.</p> </dd> 
<dt>LIBGUESTFS_TRACE</dt> 
<dd>Set &quot;LIBGUESTFS_TRACE=1&quot; to enable command traces.</dd> 
<dt>PAGER</dt> 
<dd>The &quot;more&quot; command uses $PAGER as the pager. If not set, it uses &quot;more&quot;.</dd> 
<dt>PATH</dt> 
<dd>Libguestfs and guestfish may run some external programs, and rely on $PATH being set to a reasonable value. If using the libvirt backend, libvirt will not work at all unless $PATH contains the path of qemu/KVM.</dd> 
<dt>SUPERMIN_KERNEL</dt> 
 
<dt>SUPERMIN_KERNEL_VERSION</dt> 
 
<dt>SUPERMIN_MODULES</dt> 
<dd>These three environment variables allow the kernel that libguestfs uses in the appliance to be selected. If $SUPERMIN_KERNEL is not set, then the most recent host kernel is chosen. For more information about kernel selection, see <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1).</dd> 
<dt>TMPDIR</dt> 
<dd>See &quot;LIBGUESTFS_CACHEDIR&quot;, &quot;LIBGUESTFS_TMPDIR&quot;.</dd> 
<dt>XDG_RUNTIME_DIR</dt> 
<dd>This directory represents a user-specific directory for storing non-essential runtime files. <p>If it is set, then is used to store temporary sockets and PID files. Otherwise, <i>/tmp</i> is used.</p> <p>See also &quot;get-sockdir&quot;, http://www.freedesktop.org/wiki/Specifications/basedir-spec/.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/libguestfs/libguestfs-tools.conf</dt> 
 
<dt>$HOME/.libguestfs-tools.rc</dt> 
 
<dt>$XDG_CONFIG_DIRS/libguestfs/libguestfs-tools.conf</dt> 
 
<dt>/etc/libguestfs-tools.conf</dt> 
<dd>This configuration file controls the default read-only or read-write mode (<i>--ro</i> or <i>--rw</i>). <p>See <b><a href="/docs/linux/man/5-libguestfs-tools-conf/">libguestfs-tools.conf</a></b>(5).</p> </dd> 
<dt>$HOME/.guestfish</dt> 
<dd>If compiled with GNU readline support, then the command history is saved in this file.</dd> 
<dt>$HOME/.inputrc</dt> 
 
<dt>/etc/inputrc</dt> 
<dd>If compiled with GNU readline support, then these files can be used to configure readline. For further information, please see &quot;INITIALIZATION FILE&quot; in <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3). <p>To write rules which only apply to guestfish, use:</p>  <pre> $if guestfish
 ...
 $endif
    </pre> <p>Variables that you can set in inputrc that change the behaviour of guestfish in useful ways include:</p> </dd>
</dl> <dl> 
<dt>completion-ignore-case (default: on)</dt> 
<dd>By default, guestfish will ignore case when tab-completing paths on the disk. Use:  <pre> set completion-ignore-case off
    </pre> <p>to make guestfish case sensitive.</p> </dd>
</dl> 
<dl> 
<dt>test1.img</dt> 
 
<dt>test2.img (etc)</dt> 
<dd>When using the <i>-N</i> or <i>--new</i> option, the prepared disk or filesystem will be created in the file <i>test1.img</i> in the current directory. The second use of <i>-N</i> will use <i>test2.img</i> and so on. Any existing file with the same name will be overwritten. You can use a different filename by using the &quot;filename=&quot; prefix.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), http://libguestfs.org/, <b><a href="/docs/linux/man/1-virt-alignment-scan/">virt-alignment-scan</a></b>(1), <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), <b>virt-builder-repository</b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-in/">virt-copy-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1), <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1), <b><a href="/docs/linux/man/1-virt-diff/">virt-diff</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1), <b><a href="/docs/linux/man/1-virt-list-filesystems/">virt-list-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-list-partitions/">virt-list-partitions</a></b>(1), <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1), <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1), <b><a href="/docs/linux/man/1-virt-make-fs/">virt-make-fs</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1), <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1), <b>virt-tail</b>(1), <b><a href="/docs/linux/man/1-virt-tar/">virt-tar</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-in/">virt-tar-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1), <b><a href="/docs/linux/man/5-libguestfs-tools-conf/">libguestfs-tools.conf</a></b>(5), <b><a href="/docs/linux/man/1-display/">display</a></b>(1), <b><a href="/docs/linux/man/1-hexedit/">hexedit</a></b>(1), <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
