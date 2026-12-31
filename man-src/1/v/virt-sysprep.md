---

title: "virt-sysprep(1)"
name: "virt-sysprep"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-sysprep/"
description: "virt-sysprep – Reset, unconfigure or customize a virtual machine so clones can be made"
---

<p>virt-sysprep – Reset, unconfigure or customize a virtual machine so clones can be made</p> <h2>SYNOPSIS</h2>
<pre><code> virt-sysprep [--colors] [--colours] [-c URI] [--connect URI]
    [-n] [--dry-run] [--enable OPERATIONS] [--operations OPERATIONS]
    [--echo-keys] [--format raw|qcow2] [--key SELECTOR]
    [--keys-from-stdin] [--mount-options] [-q] [--quiet]
    [--network] [--no-network] [-v] [--verbose] [--wrap] [-x]
    -d domname | -a disk.img [-a disk.img ...]
  virt-sysprep --list-operations
  virt-sysprep --version
  virt-sysprep -V</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-sysprep&quot; on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p> <h2>DESCRIPTION</h2>
<p>Virt-sysprep can reset or unconfigure a virtual machine so that clones can be made from it, or to prepare a template from which clones can be made later on. Steps in this process include removing SSH host keys, removing persistent network MAC configuration, and removing user accounts. Virt-sysprep can also customize a virtual machine, for instance by adding SSH keys, users or logos. Each step can be enabled or disabled as required.</p>
<p>Virt-sysprep modifies the guest or disk image <i>in place</i>. The guest must be shut down. If you want to preserve the existing contents of the guest, <i>you must snapshot, copy or clone the disk first</i>.</p>
<p>You do <i>not</i> need to run virt-sysprep as root. In fact we'd generally recommend that you don't. The time you might want to run it as root is when you need root in order to access the disk image, but even in this case it would be better to change the permissions on the disk image to be writable as the non-root user running virt-sysprep.</p>
<p>&quot;Sysprep&quot; stands for &quot;system preparation&quot; tool. The name comes from the Microsoft program <i>sysprep.exe</i> which is used to unconfigure Windows machines in preparation for cloning them. (Virt-sysprep does not work on Microsoft Windows guests.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. The URI format is compatible with guestfish. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
<dd>Use ANSI colour sequences to colourize messages. This is the default when the output is a tty. If the output of the program is redirected to a file, ANSI colour sequences are disabled unless you use this option.</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>Perform a read-only &quot;dry run&quot; on the guest. This runs the sysprep operation, but throws away any changes to the disk at the end.</dd> 
<dt><b>--enable</b> operations</dt> 
<dd>Choose which sysprep operations to perform. Give a comma-separated list of operations, for example:  <pre> --enable ssh-hostkeys,udev-persistent-net
    </pre> <p>would enable ONLY &quot;ssh-hostkeys&quot; and &quot;udev-persistent-net&quot; operations.</p> <p>If the <i>--enable</i> option is not given, then we default to trying most sysprep operations (see <i>--list-operations</i> to show which are enabled).</p> <p>Regardless of the <i>--enable</i> option, sysprep operations are skipped for some guest types.</p> <p>Use <i>--list-operations</i> to list operations supported by a particular version of virt-sysprep.</p> <p>See &quot;OPERATIONS&quot; below for a list and an explanation of each operation.</p> </dd> 
<dt><b>--operation</b> operations</dt> 
 
<dt><b>--operations</b> operations</dt> 
<dd>Choose which sysprep operations to perform. Give a comma-separated list of operations, for example:  <pre> --operations ssh-hostkeys,udev-persistent-net
    </pre> <p>would enable ONLY &quot;ssh-hostkeys&quot; and &quot;udev-persistent-net&quot; operations.</p> <p><i>--operations</i> allows you to enable and disable any operation, including the default ones (which would be tried when specifying neither <i>--operations</i> nor <i>--enable</i>) and all the available ones; prepending a &quot;-&quot; in front of an operation name removes it from the list of enabled operations, while the meta-names &quot;defaults&quot; and &quot;all&quot; represent respectively the operations enabled by default and all the available ones. For example:</p>  <pre> --operations firewall-rules,defaults,-tmp-files
    </pre> <p>would enable the &quot;firewall-rules&quot; operation (regardless whether it is enabled by default), all the default ones, and disable the &quot;tmp-files&quot; operation.</p> <p><i>--operations</i> can be specified multiple times; the first time the set of enabled operations is empty, while any further <i>--operations</i> affects the operations enabled so far.</p> <p>If the <i>--operations</i> option is not given, then we default to trying most sysprep operations (see <i>--list-operations</i> to show which are enabled).</p> <p>Regardless of the <i>--operations</i> option, sysprep operations are skipped for some guest types.</p> <p>Use <i>--list-operations</i> to list operations supported by a particular version of virt-sysprep.</p> <p>See &quot;OPERATIONS&quot; below for a list and an explanation of each operation.</p> </dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-sysprep normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--format</b> raw|qcow2|..</dt> 
 
<dt><b>--format</b> auto</dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format auto</i> switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-sysprep --format raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-sysprep --format raw -a disk.img --format auto -a another.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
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
<dt><b>--list-operations</b></dt> 
<dd>List the operations supported by the virt-sysprep program. <p>These are listed one per line, with one or more single-space-separated fields, eg:</p>  <pre> $ virt-sysprep --list-operations
 bash-history * Remove the bash history in the guest
 cron-spool * Remove user at-jobs and cron-jobs
 dhcp-client-state * Remove DHCP client leases
 dhcp-server-state * Remove DHCP server leases
 [etc]
    </pre> <p>The first field is the operation name, which can be supplied to <i>--enable</i>. The second field is a &quot;*&quot; character if the operation is enabled by default or blank if not. Subsequent fields on the same line are the description of the operation.</p> <p>Before libguestfs 1.17.33 only the first (operation name) field was shown and all operations were enabled by default.</p> </dd> 
<dt><b>--mount-options</b> mp:opts[;mp:opts;...]</dt> 
<dd>Set the mount options used when libguestfs opens the disk image. Note this has no effect on the guest. It is used when opening certain guests such as ones using the UFS (BSD) filesystem. <p>Use a semicolon-separated list of &quot;mountpoint:options&quot; pairs. You may need to quote this list to protect it from the shell.</p> <p>For example:</p>  <pre> --mount-options &quot;/:noatime&quot;
    </pre> <p>will mount the root directory with &quot;notime&quot;. This example:</p>  <pre> --mount-options &quot;/:noatime;/var:rw,nodiratime&quot;
    </pre> <p>will do the same, plus mount <i>/var</i> with &quot;rw,nodiratime&quot;.</p> </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Don’t print log messages. <p>To enable detailed logging of individual file operations, use <i>-x</i>.</p> </dd> 
<dt><b>--network</b></dt> 
 
<dt><b>--no-network</b></dt> 
<dd>Enable or disable network access from the guest during the installation. <p>In virt-sysprep, the network is <i>disabled</i> by default. You must use <i>--network</i> to enable it, in order that options such as <i>--install</i> or <i>--update</i> will work.</p> <p><b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) has more information about the security advantages of disabling the network.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--wrap</b></dt> 
<dd>Wrap error, warning, and informative messages. This is the default when the output is a tty. If the output of the program is redirected to a file, wrapping is disabled unless you use this option.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd> 
<dt><b>--append-line</b> FILE:LINE (see &quot;customize&quot; below)</dt> 
<dd>Append a single line of text to the &quot;FILE&quot;. If the file does not already end with a newline, then one is added before the appended line. Also a newline is added to the end of the &quot;LINE&quot; string automatically. <p>For example (assuming ordinary shell quoting) this command:</p>  <pre> --append-line '/etc/hosts:10.0.0.1 foo'
    </pre> <p>will add either &quot;10.0.0.1 foo⏎&quot; or &quot;⏎10.0.0.1 foo⏎&quot; to the file, the latter only if the existing file does not already end with a newline.</p> <p>&quot;⏎&quot; represents a newline character, which is guessed by looking at the existing content of the file, so this command does the right thing for files using Unix or Windows line endings. It also works for empty or non-existent files.</p> <p>To insert several lines, use the same option several times:</p>  <pre> --append-line '/etc/hosts:10.0.0.1 foo'
 --append-line '/etc/hosts:10.0.0.2 bar'
    </pre> <p>To insert a blank line before the appended line, do:</p>  <pre> --append-line '/etc/hosts:'
 --append-line '/etc/hosts:10.0.0.1 foo'
    </pre> </dd> 
<dt><b>--chmod</b> PERMISSIONS:FILE (see &quot;customize&quot; below)</dt> 
<dd>Change the permissions of &quot;FILE&quot; to &quot;PERMISSIONS&quot;. <p><i>Note</i>: &quot;PERMISSIONS&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p> </dd> 
<dt><b>--chown</b> UID:GID:PATH (see &quot;customize&quot; below)</dt> 
<dd>Change the owner user and group ID of a file or directory in the guest. Note:</dd>
</dl> <ul> <li>Only numeric UIDs and GIDs will work, and these may not be the same inside the guest as on the host.</li> <li>This will not work with Windows guests.</li>
</ul> <p>For example:</p>

<pre> virt-customize --chown '0:0:/var/log/audit.log'
</pre>
<p>See also: <i>--upload</i>.</p> <dl> 
<dt><b>--commands-from-file</b> FILENAME (see &quot;customize&quot; below)</dt> 
<dd>Read the customize commands from a file, one (and its arguments) each line. <p>Each line contains a single customization command and its arguments, for example:</p>  <pre> delete /some/file
 install some-package
 password some-user:password:its-new-password
    </pre> <p>Empty lines are ignored, and lines starting with &quot;#&quot; are comments and are ignored as well. Furthermore, arguments can be spread across multiple lines, by adding a &quot;\&quot; (continuation character) at the of a line, for example</p>  <pre> edit /some/file:\
   s/^OPT=.*/OPT=ok/
    </pre> <p>The commands are handled in the same order as they are in the file, as if they were specified as <i>--delete /some/file</i> on the command line.</p> </dd> 
<dt><b>--copy</b> SOURCE:DEST (see &quot;customize&quot; below)</dt> 
<dd>Copy files or directories recursively inside the guest. <p>Wildcards cannot be used.</p> </dd> 
<dt><b>--copy-in</b> LOCALPATH:REMOTEDIR (see &quot;customize&quot; below)</dt> 
<dd>Copy local files or directories recursively into the disk image, placing them in the directory &quot;REMOTEDIR&quot; (which must exist). <p>Wildcards cannot be used.</p> </dd> 
<dt><b>--delete</b> PATH (see &quot;customize&quot; below)</dt> 
<dd>Delete a file from the guest. Or delete a directory (and all its contents, recursively). <p>You can use shell glob characters in the specified path. Be careful to escape glob characters from the host shell, if that is required. For example:</p>  <pre> virt-customize --delete '/var/log/*.log'.
    </pre> <p>See also: <i>--upload</i>, <i>--scrub</i>.</p> </dd> 
<dt><b>--edit</b> FILE:EXPR (see &quot;customize&quot; below)</dt> 
<dd>Edit &quot;FILE&quot; using the Perl expression &quot;EXPR&quot;. <p>Be careful to properly quote the expression to prevent it from being altered by the shell.</p> <p>Note that this option is only available when Perl 5 is installed.</p> <p>See &quot;NON-INTERACTIVE EDITING&quot; in <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1).</p> </dd> 
<dt><b>--firstboot</b> SCRIPT (see &quot;customize&quot; below)</dt> 
<dd>Install &quot;SCRIPT&quot; inside the guest, so that when the guest first boots up, the script runs (as root, late in the boot process). <p>The script is automatically chmod +x after installation in the guest.</p> <p>The alternative version <i>--firstboot-command</i> is the same, but it conveniently wraps the command up in a single line script for you.</p> <p>You can have multiple <i>--firstboot</i> options. They run in the same order that they appear on the command line.</p> <p>See also: &quot;FIRSTBOOT&quot; in <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1), <i>--run</i>.</p> </dd> 
<dt><b>--firstboot-command</b> 'CMD+ARGS' (see &quot;customize&quot; below)</dt> 
<dd>Run command (and arguments) inside the guest when the guest first boots up (as root, late in the boot process). <p>You can have multiple <i>--firstboot</i> options. They run in the same order that they appear on the command line.</p> <p>See also: &quot;FIRSTBOOT&quot; in <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1), <i>--run</i>.</p> </dd> 
<dt><b>--firstboot-install</b> PKG,PKG.. (see &quot;customize&quot; below)</dt> 
<dd>Install the named packages (a comma-separated list). These are installed when the guest first boots using the guest’s package manager (eg. apt, yum, etc.) and the guest’s network connection. <p>For an overview on the different ways to install packages, see &quot;INSTALLING PACKAGES&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> </dd> 
<dt><b>--hostname</b> HOSTNAME (see &quot;customize&quot; below)</dt> 
<dd>Set the hostname of the guest to &quot;HOSTNAME&quot;. You can use a dotted hostname.domainname (FQDN) if you want.</dd> 
<dt><b>--inject-blnsvr</b> METHOD (see &quot;customize&quot; below)</dt> 
<dd>Inject the Balloon Server (<i>blnsvr.exe</i>) into a Windows guest. This operation also injects a firstboot script so that the Balloon Server is installed when the guest boots. <p>The parameter is the same as used by the <i>--inject-virtio-win</i> operation.</p> <p>Note that to do a full conversion of a Windows guest from a foreign hypervisor like VMware (which involves many other operations) you should use the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) tool instead of this.</p> </dd> 
<dt><b>--inject-qemu-ga</b> METHOD (see &quot;customize&quot; below)</dt> 
<dd>Inject the QEMU Guest Agent into a Windows guest. The guest agent communicates with qemu through a socket in order to provide enhanced features (see <b><a href="/docs/linux/man/8-qemu-ga/">qemu-ga</a></b>(8)). This operation also injects a firstboot script so that the Guest Agent is installed when the guest boots. <p>The parameter is the same as used by the <i>--inject-virtio-win</i> operation.</p> <p>Note that to do a full conversion of a Windows guest from a foreign hypervisor like VMware (which involves many other operations) you should use the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) tool instead of this.</p> </dd> 
<dt><b>--inject-virtio-win</b> METHOD (see &quot;customize&quot; below)</dt> 
<dd>Inject virtio-win drivers into a Windows guest. These drivers add virtio accelerated drivers suitable when running on top of a hypervisor that supports virtio (such as qemu/KVM). The operation also adjusts the Windows Registry so that the drivers are installed when the guest boots. <p>The parameter can be one of:</p> </dd>
</dl> <dl> 
<dt>ISO</dt> 
<dd>The path to the ISO image containing the virtio-win drivers (eg. <i>/usr/share/virtio-win/virtio-win.iso</i>).</dd> 
<dt>DIR</dt> 
<dd>The directory containing the unpacked virtio-win drivers (eg. <i>/usr/share/virtio-win</i>).</dd>
</dl> <p>Note that to do a full conversion of a Windows guest from a foreign hypervisor like VMware (which involves many other operations) you should use the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) tool instead of this.</p> <dl> 
<dt><b>--install</b> PKG,PKG.. (see &quot;customize&quot; below)</dt> 
<dd>Install the named packages (a comma-separated list). These are installed during the image build using the guest’s package manager (eg. apt, yum, etc.) and the host’s network connection. <p>For an overview on the different ways to install packages, see &quot;INSTALLING PACKAGES&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <p>See also <i>--update</i>, <i>--uninstall</i>.</p> </dd> 
<dt><b>--keep-user-accounts</b> USERS (see &quot;user-account&quot; below)</dt> 
<dd>The user accounts to be kept in the guest. The value of this option is a list of user names separated by comma, where specifying an user means it is going to be kept. For example:  <pre> --keep-user-accounts mary
    </pre> <p>would keep the user account &quot;mary&quot;.</p> <p>This option can be specified multiple times.</p> </dd> 
<dt><b>--link</b> TARGET:LINK[:LINK..] (see &quot;customize&quot; below)</dt> 
<dd>Create symbolic link(s) in the guest, starting at &quot;LINK&quot; and pointing at &quot;TARGET&quot;.</dd> 
<dt><b>--mkdir</b> DIR (see &quot;customize&quot; below)</dt> 
<dd>Create a directory in the guest. <p>This uses &quot;mkdir -p&quot; so any intermediate directories are created, and it also works if the directory already exists.</p> </dd> 
<dt><b>--move</b> SOURCE:DEST (see &quot;customize&quot; below)</dt> 
<dd>Move files or directories inside the guest. <p>Wildcards cannot be used.</p> </dd> 
<dt><b>--no-logfile</b> (see &quot;customize&quot; below)</dt> 
<dd>Scrub &quot;builder.log&quot; (log file from build commands) from the image after building is complete. If you don't want to reveal precisely how the image was built, use this option. <p>See also: &quot;LOG FILE&quot;.</p> </dd> 
<dt><b>--no-selinux-relabel</b> (see &quot;customize&quot; below)</dt> 
<dd>Do not attempt to correct the SELinux labels of files in the guest. <p>In such guests that support SELinux, customization automatically relabels files so that they have the correct SELinux label. (The relabeling is performed immediately, but if the operation fails, customization will instead touch <i>/.autorelabel</i> on the image to schedule a relabel operation for the next time the image boots.) This option disables the automatic relabeling.</p> <p>The option is a no-op for guests that do not support SELinux.</p> </dd> 
<dt><b>--password</b> USER:SELECTOR (see &quot;customize&quot; below)</dt> 
<dd>Set the password for &quot;USER&quot;. (Note this option does <i>not</i> create the user account). <p>See &quot;USERS AND PASSWORDS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) for the format of the &quot;SELECTOR&quot; field, and also how to set up user accounts.</p> </dd> 
<dt><b>--password-crypto</b> md5|sha256|sha512 (see &quot;customize&quot; below)</dt> 
<dd>When the virt tools change or set a password in the guest, this option sets the password encryption of that password to &quot;md5&quot;, &quot;sha256&quot; or &quot;sha512&quot;. <p>&quot;sha256&quot; and &quot;sha512&quot; require glibc ≥ 2.7 (check <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) inside the guest).</p> <p>&quot;md5&quot; will work with relatively old Linux guests (eg. RHEL 3), but is not secure against modern attacks.</p> <p>The default is &quot;sha512&quot; unless libguestfs detects an old guest that didn't have support for SHA-512, in which case it will use &quot;md5&quot;. You can override libguestfs by specifying this option.</p> <p>Note this does not change the default password encryption used by the guest when you create new user accounts inside the guest. If you want to do that, then you should use the <i>--edit</i> option to modify &quot;/etc/sysconfig/authconfig&quot; (Fedora, RHEL) or &quot;/etc/pam.d/common-password&quot; (Debian, Ubuntu).</p> </dd> 
<dt><b>--remove-user-accounts</b> USERS (see &quot;user-account&quot; below)</dt> 
<dd>The user accounts to be removed from the guest. The value of this option is a list of user names separated by comma, where specifying an user means it is going to be removed. For example:  <pre> --remove-user-accounts bob,eve
    </pre> <p>would only remove the user accounts &quot;bob&quot; and &quot;eve&quot;.</p> <p>This option can be specified multiple times.</p> </dd> 
<dt><b>--root-password</b> SELECTOR (see &quot;customize&quot; below)</dt> 
<dd>Set the root password. <p>See &quot;USERS AND PASSWORDS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) for the format of the &quot;SELECTOR&quot; field, and also how to set up user accounts.</p> <p>Note: In virt-builder, if you <i>don't</i> set <i>--root-password</i> then the guest is given a <i>random</i> root password.</p> </dd> 
<dt><b>--run</b> SCRIPT (see &quot;customize&quot; below)</dt> 
<dd>Run the shell script (or any program) called &quot;SCRIPT&quot; on the disk image. The script runs virtualized inside a small appliance, chrooted into the guest filesystem. <p>The script is automatically chmod +x.</p> <p>If libguestfs supports it then a limited network connection is available but it only allows outgoing network connections. You can also attach data disks (eg. ISO files) as another way to provide data (eg. software packages) to the script without needing a network connection (<i>--attach</i>). You can also upload data files (<i>--upload</i>).</p> <p>You can have multiple <i>--run</i> options. They run in the same order that they appear on the command line.</p> <p>See also: <i>--firstboot</i>, <i>--attach</i>, <i>--upload</i>.</p> </dd> 
<dt><b>--run-command</b> 'CMD+ARGS' (see &quot;customize&quot; below)</dt> 
<dd>Run the command and arguments on the disk image. The command runs virtualized inside a small appliance, chrooted into the guest filesystem. <p>If libguestfs supports it then a limited network connection is available but it only allows outgoing network connections. You can also attach data disks (eg. ISO files) as another way to provide data (eg. software packages) to the script without needing a network connection (<i>--attach</i>). You can also upload data files (<i>--upload</i>).</p> <p>You can have multiple <i>--run-command</i> options. They run in the same order that they appear on the command line.</p> <p>See also: <i>--firstboot</i>, <i>--attach</i>, <i>--upload</i>.</p> </dd> 
<dt><b>--script</b> SCRIPT (see &quot;script&quot; below)</dt> 
<dd>Run the named &quot;SCRIPT&quot; (a shell script or program) against the guest. The script can be any program on the host. The script’s current directory will be the guest’s root directory. <p><b>Note:</b> If the script is not on the $PATH, then you must give the full absolute path to the script.</p> </dd> 
<dt><b>--scriptdir</b> SCRIPTDIR (see &quot;script&quot; below)</dt> 
<dd>The mount point (an empty directory on the host) used when the &quot;script&quot; operation is enabled and one or more scripts are specified using <i>--script</i> parameter(s). <p><b>Note:</b> &quot;SCRIPTDIR&quot; <b>must</b> be an absolute path.</p> <p>If <i>--scriptdir</i> is not specified then a temporary mountpoint will be created.</p> </dd> 
<dt><b>--scrub</b> FILE (see &quot;customize&quot; below)</dt> 
<dd>Scrub a file from the guest. This is like <i>--delete</i> except that:</dd>
</dl> <ul> <li>It scrubs the data so a guest could not recover it.</li> <li>It cannot delete directories, only regular files.</li>
</ul> 
<dl> 
<dt><b>--selinux-relabel</b> (see &quot;customize&quot; below)</dt> 
<dd>This is a compatibility option that does nothing.</dd> 
<dt><b>--ssh-inject</b> USER[:SELECTOR] (see &quot;customize&quot; below)</dt> 
<dd>Inject an ssh key so the given &quot;USER&quot; will be able to log in over ssh without supplying a password. The &quot;USER&quot; must exist already in the guest. <p>See &quot;SSH KEYS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) for the format of the &quot;SELECTOR&quot; field.</p> <p>You can have multiple <i>--ssh-inject</i> options, for different users and also for more keys for each user.</p> </dd> 
<dt><b>--tar-in</b> TARFILE:REMOTEDIR (see &quot;customize&quot; below)</dt> 
<dd>Copy local files or directories from a local tar file called &quot;TARFILE&quot; into the disk image, placing them in the directory &quot;REMOTEDIR&quot; (which must exist). Note that the tar file must be uncompressed (<i>.tar.gz</i> files will not work here)</dd> 
<dt><b>--timezone</b> TIMEZONE (see &quot;customize&quot; below)</dt> 
<dd>Set the default timezone of the guest to &quot;TIMEZONE&quot;. Use a location string like &quot;Europe/London&quot;</dd> 
<dt><b>--touch</b> FILE (see &quot;customize&quot; below)</dt> 
<dd>This command performs a <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1)-like operation on &quot;FILE&quot;.</dd> 
<dt><b>--truncate</b> FILE (see &quot;customize&quot; below)</dt> 
<dd>This command truncates &quot;FILE&quot; to a zero-length file. The file must exist already.</dd> 
<dt><b>--truncate-recursive</b> PATH (see &quot;customize&quot; below)</dt> 
<dd>This command recursively truncates all files under &quot;PATH&quot; to zero-length.</dd> 
<dt><b>--uninstall</b> PKG,PKG.. (see &quot;customize&quot; below)</dt> 
<dd>Uninstall the named packages (a comma-separated list). These are removed during the image build using the guest’s package manager (eg. apt, yum, etc.). Dependent packages may also need to be uninstalled to satisfy the request. <p>See also <i>--install</i>, <i>--update</i>.</p> </dd> 
<dt><b>--update</b> (see &quot;customize&quot; below)</dt> 
<dd>Do the equivalent of &quot;yum update&quot;, &quot;apt-get upgrade&quot;, or whatever command is required to update the packages already installed in the template to their latest versions. <p>See also <i>--install</i>, <i>--uninstall</i>.</p> </dd> 
<dt><b>--upload</b> FILE:DEST (see &quot;customize&quot; below)</dt> 
<dd>Upload local file &quot;FILE&quot; to destination &quot;DEST&quot; in the disk image. File owner and permissions from the original are preserved, so you should set them to what you want them to be in the disk image. <p>&quot;DEST&quot; could be the final filename. This can be used to rename the file on upload.</p> <p>If &quot;DEST&quot; is a directory name (which must already exist in the guest) then the file is uploaded into that directory, and it keeps the same name as on the local filesystem.</p> <p>See also: <i>--mkdir</i>, <i>--delete</i>, <i>--scrub</i>.</p> </dd> 
<dt><b>--write</b> FILE:CONTENT (see &quot;customize&quot; below)</dt> 
<dd>Write &quot;CONTENT&quot; to &quot;FILE&quot;.</dd>
</dl> <h2>OPERATIONS</h2>
<p>If the <i>--enable</i>/<i>--operations</i> option is <i>not</i> given, then most sysprep operations are enabled.</p>
<p>Use &quot;virt-sysprep --list-operations&quot; to list all operations for your virt-sysprep binary. The ones which are enabled by default are marked with a &quot;*&quot; character. Regardless of the <i>--enable</i>/<i>--operations</i> options, sysprep operations are skipped for some guest types.</p>
<p>Operations can be individually enabled using the <i>--enable</i>/<i>--operations</i> options. Use a comma-separated list, for example:</p>

<pre> virt-sysprep --operations ssh-hostkeys,udev-persistent-net [etc..]
</pre>
<p>Future versions of virt-sysprep may add more operations. If you are using virt-sysprep and want predictable behaviour, specify only the operations that you want to have enabled.</p>
<p>&quot;*&quot; = enabled by default when no <i>--enable</i>/<i>--operations</i> option is given.</p> <h3><b>abrt-data</b> *</h3>
<p>Remove the crash data generated by ABRT.</p>
<p>Remove the automatically generated ABRT crash data in &quot;/var/spool/abrt/&quot;.</p> <h3><b>backup-files</b> *</h3>
<p>Remove editor backup files from the guest.</p>
<p>The following files are removed from anywhere in the guest filesystem:</p>
<dl> 
<dt>·</dt> 
<dd>*.bak</dd> 
<dt>·</dt> 
<dd>*~</dd>
</dl>
<p>On Linux and Unix operating systems, only the following filesystems will be examined:</p>
<dl> 
<dt>·</dt> 
<dd>/etc</dd> 
<dt>·</dt> 
<dd>/root</dd> 
<dt>·</dt> 
<dd>/srv</dd> 
<dt>·</dt> 
<dd>/tmp</dd> 
<dt>·</dt> 
<dd>/var</dd>
</dl> <h3><b>bash-history</b> *</h3>
<p>Remove the bash history in the guest.</p>
<p>Remove the bash history of user &quot;root&quot; and any other users who have a &quot;.bash_history&quot; file in their home directory.</p>
<p><i>Notes on bash-history</i></p>
<p>Currently this only looks in &quot;/root&quot; and &quot;/home/*&quot; for home directories, so users with home directories in other locations won't have the bash history removed.</p> <h3><b>blkid-tab</b> *</h3>
<p>Remove blkid tab in the guest.</p> <h3><b>ca-certificates</b></h3>
<p>Remove CA certificates in the guest.</p>
<p>In case any certificate is removed, the system CA store is updated.</p> <h3><b>crash-data</b> *</h3>
<p>Remove the crash data generated by kexec-tools.</p>
<p>Remove the automatically generated kdump kernel crash data.</p> <h3><b>cron-spool</b> *</h3>
<p>Remove user at-jobs and cron-jobs.</p> <h3><b>customize</b> *</h3>
<p>Customize the guest.</p>
<p>Customize the guest by providing <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1) options for installing packages, editing files and so on.</p> <h3><b>dhcp-client-state</b> *</h3>
<p>Remove DHCP client leases.</p> <h3><b>dhcp-server-state</b> *</h3>
<p>Remove DHCP server leases.</p> <h3><b>dovecot-data</b> *</h3>
<p>Remove Dovecot (mail server) data.</p> <h3><b>firewall-rules</b></h3>
<p>Remove the firewall rules.</p>
<p>This removes custom firewall rules by removing &quot;/etc/sysconfig/iptables&quot; or custom firewalld configuration in &quot;/etc/firewalld/*/*&quot;.</p>
<p>Note this is <i>not</i> enabled by default since it may expose guests to exploits. Use with care.</p> <h3><b>flag-reconfiguration</b></h3>
<p>Flag the system for reconfiguration.</p>
<p>For Linux guests, this touches &quot;/.unconfigured&quot;, which causes the first boot to interactively query the user for settings such as the root password and timezone.</p> <h3><b>fs-uuids</b></h3>
<p>Change filesystem UUIDs.</p>
<p>On guests and filesystem types where this is supported, new random UUIDs are generated and assigned to filesystems.</p>
<p><i>Notes on fs-uuids</i></p>
<p>The fs-uuids operation is disabled by default because it does not yet find and update all the places in the guest that use the UUIDs. For example &quot;/etc/fstab&quot; or the bootloader. Enabling this operation is more likely than not to make your guest unbootable.</p>
<p>See: https://bugzilla.redhat.com/show_bug.cgi?id=991641</p> <h3><b>ipa-client</b> *</h3>
<p>Remove the IPA files.</p>
<p>Remove all the files related to an IPA (Identity, Policy, Audit) system. This effectively unenrolls the guest from an IPA server without interacting with it.</p>
<p>This operation does not run &quot;ipa-client&quot;.</p> <h3><b>kerberos-data</b></h3>
<p>Remove Kerberos data in the guest.</p> <h3><b>kerberos-hostkeytab</b> *</h3>
<p>Remove the Kerberos host keytab file in the guest.</p> <h3><b>logfiles</b> *</h3>
<p>Remove many log files from the guest.</p>
<p>On Linux the following files are removed:</p>
<dl> 
<dt>·</dt> 
<dd>/etc/Pegasus/*.cnf</dd> 
<dt>·</dt> 
<dd>/etc/Pegasus/*.crt</dd> 
<dt>·</dt> 
<dd>/etc/Pegasus/*.csr</dd> 
<dt>·</dt> 
<dd>/etc/Pegasus/*.pem</dd> 
<dt>·</dt> 
<dd>/etc/Pegasus/*.srl</dd> 
<dt>·</dt> 
<dd>/root/anaconda-ks.cfg</dd> 
<dt>·</dt> 
<dd>/root/anaconda-post.log</dd> 
<dt>·</dt> 
<dd>/root/initial-setup-ks.cfg</dd> 
<dt>·</dt> 
<dd>/root/install.log</dd> 
<dt>·</dt> 
<dd>/root/install.log.syslog</dd> 
<dt>·</dt> 
<dd>/root/original-ks.cfg</dd> 
<dt>·</dt> 
<dd>/var/cache/fontconfig/*</dd> 
<dt>·</dt> 
<dd>/var/cache/gdm/*</dd> 
<dt>·</dt> 
<dd>/var/cache/man/*</dd> 
<dt>·</dt> 
<dd>/var/lib/AccountService/users/*</dd> 
<dt>·</dt> 
<dd>/var/lib/fprint/*</dd> 
<dt>·</dt> 
<dd>/var/lib/logrotate.status</dd> 
<dt>·</dt> 
<dd>/var/log/*.log*</dd> 
<dt>·</dt> 
<dd>/var/log/BackupPC/LOG</dd> 
<dt>·</dt> 
<dd>/var/log/ConsoleKit/*</dd> 
<dt>·</dt> 
<dd>/var/log/anaconda.syslog</dd> 
<dt>·</dt> 
<dd>/var/log/anaconda/*</dd> 
<dt>·</dt> 
<dd>/var/log/apache2/*_log</dd> 
<dt>·</dt> 
<dd>/var/log/apache2/*_log-*</dd> 
<dt>·</dt> 
<dd>/var/log/apt/*</dd> 
<dt>·</dt> 
<dd>/var/log/aptitude*</dd> 
<dt>·</dt> 
<dd>/var/log/audit/*</dd> 
<dt>·</dt> 
<dd>/var/log/btmp*</dd> 
<dt>·</dt> 
<dd>/var/log/ceph/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/chrony/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/cron*</dd> 
<dt>·</dt> 
<dd>/var/log/cups/*_log*</dd> 
<dt>·</dt> 
<dd>/var/log/debug*</dd> 
<dt>·</dt> 
<dd>/var/log/dmesg*</dd> 
<dt>·</dt> 
<dd>/var/log/exim4/*</dd> 
<dt>·</dt> 
<dd>/var/log/faillog*</dd> 
<dt>·</dt> 
<dd>/var/log/firewalld*</dd> 
<dt>·</dt> 
<dd>/var/log/gdm/*</dd> 
<dt>·</dt> 
<dd>/var/log/glusterfs/*glusterd.vol.log</dd> 
<dt>·</dt> 
<dd>/var/log/glusterfs/glusterfs.log</dd> 
<dt>·</dt> 
<dd>/var/log/grubby*</dd> 
<dt>·</dt> 
<dd>/var/log/httpd/*log</dd> 
<dt>·</dt> 
<dd>/var/log/installer/*</dd> 
<dt>·</dt> 
<dd>/var/log/jetty/jetty-console.log</dd> 
<dt>·</dt> 
<dd>/var/log/journal/*</dd> 
<dt>·</dt> 
<dd>/var/log/lastlog*</dd> 
<dt>·</dt> 
<dd>/var/log/libvirt/libvirtd.log</dd> 
<dt>·</dt> 
<dd>/var/log/libvirt/libxl/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/libvirt/lxc/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/libvirt/qemu/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/libvirt/uml/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/lightdm/*</dd> 
<dt>·</dt> 
<dd>/var/log/mail/*</dd> 
<dt>·</dt> 
<dd>/var/log/maillog*</dd> 
<dt>·</dt> 
<dd>/var/log/messages*</dd> 
<dt>·</dt> 
<dd>/var/log/ntp</dd> 
<dt>·</dt> 
<dd>/var/log/ntpstats/*</dd> 
<dt>·</dt> 
<dd>/var/log/ppp/connect-errors</dd> 
<dt>·</dt> 
<dd>/var/log/rhsm/*</dd> 
<dt>·</dt> 
<dd>/var/log/sa/*</dd> 
<dt>·</dt> 
<dd>/var/log/secure*</dd> 
<dt>·</dt> 
<dd>/var/log/setroubleshoot/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/spooler*</dd> 
<dt>·</dt> 
<dd>/var/log/squid/*.log</dd> 
<dt>·</dt> 
<dd>/var/log/syslog*</dd> 
<dt>·</dt> 
<dd>/var/log/tallylog*</dd> 
<dt>·</dt> 
<dd>/var/log/tuned/tuned.log</dd> 
<dt>·</dt> 
<dd>/var/log/wtmp*</dd> 
<dt>·</dt> 
<dd>/var/log/xferlog*</dd> 
<dt>·</dt> 
<dd>/var/named/data/named.run</dd>
</dl> <h3><b>lvm-system-devices</b> *</h3>
<p>Remove LVM2 system.devices file.</p>
<p>On Linux guests, LVM2's scanning for physical volumes (PVs) may be restricted to those block devices whose WWIDs are listed in &quot;/etc/lvm/devices/system.devices&quot;. When cloning VMs, WWIDs may change, breaking &quot;lvm pvscan&quot;. Remove &quot;/etc/lvm/devices/system.devices&quot;.</p> <h3><b>lvm-uuids</b> *</h3>
<p>Change LVM2 PV and VG UUIDs.</p>
<p>On Linux guests that have LVM2 physical volumes (PVs) or volume groups (VGs), new random UUIDs are generated and assigned to those PVs and VGs.</p> <h3><b>machine-id</b> *</h3>
<p>Remove the local machine ID.</p>
<p>The machine ID is usually generated from a random source during system installation and stays constant for all subsequent boots. Optionally, for stateless systems it is generated during runtime at boot if it is found to be empty.</p> <h3><b>mail-spool</b> *</h3>
<p>Remove email from the local mail spool directory.</p> <h3><b>net-hostname</b> *</h3>
<p>Remove HOSTNAME and DHCP_HOSTNAME in network interface configuration.</p>
<p>For Fedora and Red Hat Enterprise Linux, this is removed from &quot;ifcfg-*&quot; files.</p> <h3><b>net-hwaddr</b> *</h3>
<p>Remove HWADDR (hard-coded MAC address) configuration.</p>
<p>For Fedora and Red Hat Enterprise Linux, this is removed from &quot;ifcfg-*&quot; files.</p> <h3><b>net-nmconn</b> *</h3>
<p>Remove system-local NetworkManager connection profiles (keyfiles).</p>
<p>On Fedora and Red Hat Enterprise Linux, remove the &quot;/etc/NetworkManager/system-connections/*.nmconnection&quot; files.</p> <h3><b>pacct-log</b> *</h3>
<p>Remove the process accounting log files.</p>
<p>The system wide process accounting will store to the pacct log files if the process accounting is on.</p> <h3><b>package-manager-cache</b> *</h3>
<p>Remove package manager cache.</p> <h3><b>pam-data</b> *</h3>
<p>Remove the PAM data in the guest.</p> <h3><b>passwd-backups</b> *</h3>
<p>Remove /etc/passwd- and similar backup files.</p>
<p>On Linux the following files are removed:</p>
<dl> 
<dt>·</dt> 
<dd>/etc/group-</dd> 
<dt>·</dt> 
<dd>/etc/gshadow-</dd> 
<dt>·</dt> 
<dd>/etc/passwd-</dd> 
<dt>·</dt> 
<dd>/etc/shadow-</dd> 
<dt>·</dt> 
<dd>/etc/subgid-</dd> 
<dt>·</dt> 
<dd>/etc/subuid-</dd>
</dl> <h3><b>puppet-data-log</b> *</h3>
<p>Remove the data and log files of puppet.</p> <h3><b>rh-subscription-manager</b> *</h3>
<p>Remove the RH subscription manager files.</p> <h3><b>rhn-systemid</b> *</h3>
<p>Remove the RHN system ID.</p> <h3><b>rpm-db</b> *</h3>
<p>Remove host-specific RPM database files.</p>
<p>Remove host-specific RPM database files and locks. RPM will recreate these files automatically if needed.</p> <h3><b>samba-db-log</b> *</h3>
<p>Remove the database and log files of Samba.</p> <h3><b>script</b> *</h3>
<p>Run arbitrary scripts against the guest.</p>
<p>The &quot;script&quot; module lets you run arbitrary shell scripts or programs against the guest.</p>
<p>Note this feature requires FUSE support. You may have to enable this in your host, for example by adding the current user to the &quot;fuse&quot; group, or by loading a kernel module.</p>
<p>Use one or more <i>--script</i> parameters to specify scripts or programs that will be run against the guest.</p>
<p>The script or program is run with its current directory being the guest’s root directory, so relative paths should be used. For example: &quot;rm etc/resolv.conf&quot; in the script would remove a Linux guest’s DNS configuration file, but &quot;rm /etc/resolv.conf&quot; would (try to) remove the host’s file.</p>
<p>Normally a temporary mount point for the guest is used, but you can choose a specific one by using the <i>--scriptdir</i> parameter.</p>
<p><b>Note:</b> This is different from <i>--firstboot</i> scripts (which run in the context of the guest when it is booting first time). <i>--script</i> scripts run on the host, not in the guest.</p> <h3><b>smolt-uuid</b> *</h3>
<p>Remove the Smolt hardware UUID.</p> <h3><b>ssh-hostkeys</b> *</h3>
<p>Remove the SSH host keys in the guest.</p>
<p>The SSH host keys are regenerated (differently) next time the guest is booted.</p>
<p>If, after cloning, the guest gets the same IP address, ssh will give you a stark warning about the host key changing:</p>

<pre> @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 @    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
 @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 IT IS POSSIBLE THAT SOMEONE IS DOING SOMETHING NASTY!
</pre> <h3><b>ssh-userdir</b> *</h3>
<p>Remove &quot;.ssh&quot; directories in the guest.</p>
<p>Remove the &quot;.ssh&quot; directory of user &quot;root&quot; and any other users who have a &quot;.ssh&quot; directory in their home directory.</p>
<p><i>Notes on ssh-userdir</i></p>
<p>Currently this only looks in &quot;/root&quot; and &quot;/home/*&quot; for home directories, so users with home directories in other locations won't have the ssh files removed.</p> <h3><b>sssd-db-log</b> *</h3>
<p>Remove the database and log files of sssd.</p> <h3><b>tmp-files</b> *</h3>
<p>Remove temporary files.</p>
<p>This removes temporary files under &quot;/tmp&quot; and &quot;/var/tmp&quot;.</p> <h3><b>udev-persistent-net</b> *</h3>
<p>Remove udev persistent net rules.</p>
<p>Remove udev persistent net rules which map the guest’s existing MAC address to a fixed ethernet device (eg. eth0).</p>
<p>After a guest is cloned, the MAC address usually changes. Since the old MAC address occupies the old name (eg. eth0), this means the fresh MAC address is assigned to a new name (eg. eth1) and this is usually undesirable. Erasing the udev persistent net rules avoids this.</p> <h3><b>user-account</b></h3>
<p>Remove the user accounts in the guest.</p>
<p>By default remove all the user accounts and their home directories. The &quot;root&quot; account is not removed.</p>
<p>See the <i>--remove-user-accounts</i> parameter for a way to specify how to remove only some users, or to not remove some others.</p> <h3><b>utmp</b> *</h3>
<p>Remove the utmp file.</p>
<p>This file records who is currently logged in on a machine. In modern Linux distros it is stored in a ramdisk and hence not part of the virtual machine’s disk, but it was stored on disk in older distros.</p> <h3><b>yum-uuid</b> *</h3>
<p>Remove the yum UUID.</p>
<p>Yum creates a fresh UUID the next time it runs when it notices that the original UUID has been erased.</p> <h3><b>zsh-history</b> *</h3>
<p>Remove the zsh history in the guest.</p>
<p>Remove the zsh history of user &quot;root&quot; and any other users who have a &quot;.zsh_history&quot; file in their home directory.</p>
<p><i>Notes on zsh-history</i></p>
<p>Currently this only looks in &quot;/root&quot; and &quot;/home/*&quot; for home directories, so users with home directories in other locations won't have the zsh history removed.</p> <h2>SECURITY</h2>
<p>Virtual machines that employ full disk encryption <i>internally to the</i> <i>guest</i> should not be considered for cloning and distribution, as it provides multiple parties with the same internal volume key, enabling any one such party to decrypt all the other clones. Refer to the LUKS FAQ for details.</p>
<p>Although virt-sysprep removes some sensitive information from the guest, it does not pretend to remove all of it. You should examine the &quot;OPERATIONS&quot; above and the guest afterwards.</p>
<p>Sensitive files are simply removed. The data they contained may still exist on the disk, easily recovered with a hex editor or undelete tool. The <i>--scrub</i> option can be used to scrub files instead of just deleting them. <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1) is another way to remove this content. See also the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) command to get rid of deleted content in directory entries and inodes.</p> <h3>Random seed</h3>
<p><i>(This section applies to Linux guests only)</i></p>
<p>For supported guests, virt-sysprep writes a few bytes of randomness from the host into the guest’s random seed file.</p>
<p>If this is just done once and the guest is cloned from the same template, then each guest will start with the same entropy, and things like SSH host keys and TCP sequence numbers may be predictable.</p>
<p>Therefore you should arrange to add more randomness <i>after</i> cloning from a template too, which can be done by enabling just the customize module:</p>

<pre> cp template.img newguest.img
 virt-sysprep --enable customize -a newguest.img
</pre> <h2>NOTES</h2> <h3>SELinux</h3>
<p>For guests which make use of SELinux, special handling for them might be needed when using operations which create new files or alter existing ones.</p>
<p>For further details, see &quot;SELINUX&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <h3>Windows ≥ 8</h3>
<p>Windows 8 &quot;fast startup&quot; can prevent virt-sysprep from working. See &quot;WINDOWS HIBERNATION AND WINDOWS 8 FAST STARTUP&quot; in <b>guestfs</b>(3).</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 on success, or 1 if there was an error.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;VIRT_TOOLS_DATA_DIR&quot;</dt> 
<dd>This can point to the directory containing data files used for Windows firstboot installation. <p>Normally you do not need to set this. If not set, a compiled-in default will be used (something like <i>/usr/share/virt-tools</i>).</p> <p>This directory may contain the following files:</p> </dd>
</dl> <dl> 
<dt><i>rhsrvany.exe</i></dt> 
<dd>This is the RHSrvAny Windows binary, used to install a &quot;firstboot&quot; script in Windows guests. It is required if you intend to use the <i>--firstboot</i> or <i>--firstboot-command</i> options with Windows guests. <p>See also: &quot;https://github.com/rwmjones/rhsrvany&quot;</p> </dd> 
<dt><i>pvvxsvc.exe</i></dt> 
<dd>This is a Windows binary shipped with SUSE VMDP, used to install a &quot;firstboot&quot; script in Windows guests. It is required if you intend to use the <i>--firstboot</i> or <i>--firstboot-command</i> options with Windows guests.</dd>
</dl> 
<p>For other environment variables, see &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), <b><a href="/docs/linux/man/1-virt-clone/">virt-clone</a></b>(1), <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1), <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1), <b><a href="/docs/linux/man/1-virsh/">virsh</a></b>(1), <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1), http://libguestfs.org/, http://libvirt.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p>
<p>Wanlong Gao, Fujitsu Ltd.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 Red Hat Inc.</p>
<p>Copyright (C) 2012 Fujitsu Ltd.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
