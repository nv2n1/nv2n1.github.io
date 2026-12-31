---

title: "virt-customize(1)"
name: "virt-customize"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-customize/"
description: "virt-customize – Customize a virtual machine"
---

<p>virt-customize – Customize a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-customize
    [ -a disk.img [ -a disk.img ... ] | -d domname ]
    [--attach ISOFILE] [--attach-format FORMAT]
    [ -c URI | --connect URI ] [ -n | --dry-run ]
    [ --format FORMAT] [ -m MB | --memsize MB ]
    [ --network | --no-network ]
    [ -q | --quiet ] [--smp N] [ -v | --verbose ] [-x]
    [--append-line FILE:LINE] [--chmod PERMISSIONS:FILE]
    [--chown UID:GID:PATH] [--commands-from-file FILENAME]
    [--copy SOURCE:DEST] [--copy-in LOCALPATH:REMOTEDIR]
    [--delete PATH] [--edit FILE:EXPR] [--firstboot SCRIPT]
    [--firstboot-command 'CMD+ARGS'] [--firstboot-install PKG,PKG..]
    [--hostname HOSTNAME] [--inject-blnsvr METHOD]
    [--inject-qemu-ga METHOD] [--inject-virtio-win METHOD]
    [--install PKG,PKG..] [--link TARGET:LINK[:LINK..]] [--mkdir DIR]
    [--move SOURCE:DEST] [--password USER:SELECTOR]
    [--root-password SELECTOR] [--run SCRIPT]
    [--run-command 'CMD+ARGS'] [--scrub FILE]
    [--ssh-inject USER[:SELECTOR]] [--tar-in TARFILE:REMOTEDIR]
    [--timezone TIMEZONE] [--touch FILE] [--truncate FILE]
    [--truncate-recursive PATH] [--uninstall PKG,PKG..] [--update]
    [--upload FILE:DEST] [--write FILE:CONTENT] [--no-logfile]
    [--password-crypto md5|sha256|sha512] [--no-selinux-relabel]
    [--selinux-relabel]
 virt-customize [ -V | --version ]</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-customize&quot; on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p> <h2>DESCRIPTION</h2>
<p>Virt-customize can customize a virtual machine (disk image) by installing packages, editing configuration files, and so on.</p>
<p>Virt-customize modifies the guest or disk image <i>in place</i>. The guest must be shut down. If you want to preserve the existing contents of the guest, <i>you must snapshot, copy or clone the disk first</i>.</p>
<p>You do <i>not</i> need to run virt-customize as root. In fact we'd generally recommend that you don't.</p>
<p>Related tools include: <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1) and <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. The URI format is compatible with guestfish. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--attach</b> ISOFILE</dt> 
<dd>The given disk is attached to the libguestfs appliance. This is used to provide extra software repositories or other data for customization. <p>You probably want to ensure the volume(s) or filesystems in the attached disks are labelled (or use an ISO volume name) so that you can mount them by label in your run-scripts:</p>  <pre> mkdir /tmp/mount
 mount LABEL=EXTRA /tmp/mount
    </pre> <p>You can have multiple <i>--attach</i> options, and the format can be any disk format (not just an ISO).</p> </dd> 
<dt><b>--attach-format</b> FORMAT</dt> 
<dd>Specify the disk format for the next <i>--attach</i> option. The &quot;FORMAT&quot; is usually &quot;raw&quot; or &quot;qcow2&quot;. Use &quot;raw&quot; for ISOs.</dd> 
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
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-customize normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--format</b> raw|qcow2|..</dt> 
 
<dt><b>--format</b> auto</dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format auto</i> switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-customize --format raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-customize --format raw -a disk.img --format auto -a another.img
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
<dt><b>-m</b> MB</dt> 
 
<dt><b>--memsize</b> MB</dt> 
<dd>Change the amount of memory allocated to <i>--run</i> scripts. Increase this if you find that <i>--run</i> scripts or the <i>--install</i> option are running out of memory. <p>The default can be found with this command:</p>  <pre> guestfish get-memsize
    </pre> </dd> 
<dt><b>--network</b></dt> 
 
<dt><b>--no-network</b></dt> 
<dd>Enable or disable network access from the guest during the installation. <p>Enabled is the default. Use <i>--no-network</i> to disable access.</p> <p>The network only allows outgoing connections and has other minor limitations. See &quot;NETWORK&quot; in <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1).</p> <p>If you use <i>--no-network</i> then certain other options such as <i>--install</i> will not work.</p> <p>This does not affect whether the guest can access the network once it has been booted, because that is controlled by your hypervisor or cloud environment and has nothing to do with virt-customize.</p> <p>Generally speaking you should <i>not</i> use <i>--no-network</i>. But here are some reasons why you might want to:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Because the libguestfs backend that you are using doesn't support the network. (See: &quot;BACKEND&quot; in <b>guestfs</b>(3)).</dd> 
<dt>2.</dt> 
<dd>Any software you need to install comes from an attached ISO, so you don't need the network.</dd> 
<dt>3.</dt> 
<dd>You don’t want untrusted guest code trying to access your host network when running virt-customize. This is particularly an issue when you don't trust the source of the operating system templates. (See &quot;SECURITY&quot; below).</dd> 
<dt>4.</dt> 
<dd>You don’t have a host network (eg. in secure/restricted environments).</dd>
</dl> 
<dl> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Don’t print log messages. <p>To enable detailed logging of individual file operations, use <i>-x</i>.</p> </dd> 
<dt><b>--smp</b> N</dt> 
<dd>Enable N ≥ 2 virtual CPUs for <i>--run</i> scripts to use.</dd> 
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
</dl> <h3>Customization options</h3>
<dl> 
<dt><b>--append-line</b> FILE:LINE</dt> 
<dd>Append a single line of text to the &quot;FILE&quot;. If the file does not already end with a newline, then one is added before the appended line. Also a newline is added to the end of the &quot;LINE&quot; string automatically. <p>For example (assuming ordinary shell quoting) this command:</p>  <pre> --append-line '/etc/hosts:10.0.0.1 foo'
    </pre> <p>will add either &quot;10.0.0.1 foo⏎&quot; or &quot;⏎10.0.0.1 foo⏎&quot; to the file, the latter only if the existing file does not already end with a newline.</p> <p>&quot;⏎&quot; represents a newline character, which is guessed by looking at the existing content of the file, so this command does the right thing for files using Unix or Windows line endings. It also works for empty or non-existent files.</p> <p>To insert several lines, use the same option several times:</p>  <pre> --append-line '/etc/hosts:10.0.0.1 foo'
 --append-line '/etc/hosts:10.0.0.2 bar'
    </pre> <p>To insert a blank line before the appended line, do:</p>  <pre> --append-line '/etc/hosts:'
 --append-line '/etc/hosts:10.0.0.1 foo'
    </pre> </dd> 
<dt><b>--chmod</b> PERMISSIONS:FILE</dt> 
<dd>Change the permissions of &quot;FILE&quot; to &quot;PERMISSIONS&quot;. <p><i>Note</i>: &quot;PERMISSIONS&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p> </dd> 
<dt><b>--chown</b> UID:GID:PATH</dt> 
<dd>Change the owner user and group ID of a file or directory in the guest. Note:</dd>
</dl> <ul> <li>Only numeric UIDs and GIDs will work, and these may not be the same inside the guest as on the host.</li> <li>This will not work with Windows guests.</li>
</ul> <p>For example:</p>

<pre> virt-customize --chown '0:0:/var/log/audit.log'
</pre>
<p>See also: <i>--upload</i>.</p> <dl> 
<dt><b>--commands-from-file</b> FILENAME</dt> 
<dd>Read the customize commands from a file, one (and its arguments) each line. <p>Each line contains a single customization command and its arguments, for example:</p>  <pre> delete /some/file
 install some-package
 password some-user:password:its-new-password
    </pre> <p>Empty lines are ignored, and lines starting with &quot;#&quot; are comments and are ignored as well. Furthermore, arguments can be spread across multiple lines, by adding a &quot;\&quot; (continuation character) at the of a line, for example</p>  <pre> edit /some/file:\
   s/^OPT=.*/OPT=ok/
    </pre> <p>The commands are handled in the same order as they are in the file, as if they were specified as <i>--delete /some/file</i> on the command line.</p> </dd> 
<dt><b>--copy</b> SOURCE:DEST</dt> 
<dd>Copy files or directories recursively inside the guest. <p>Wildcards cannot be used.</p> </dd> 
<dt><b>--copy-in</b> LOCALPATH:REMOTEDIR</dt> 
<dd>Copy local files or directories recursively into the disk image, placing them in the directory &quot;REMOTEDIR&quot; (which must exist). <p>Wildcards cannot be used.</p> </dd> 
<dt><b>--delete</b> PATH</dt> 
<dd>Delete a file from the guest. Or delete a directory (and all its contents, recursively). <p>You can use shell glob characters in the specified path. Be careful to escape glob characters from the host shell, if that is required. For example:</p>  <pre> virt-customize --delete '/var/log/*.log'.
    </pre> <p>See also: <i>--upload</i>, <i>--scrub</i>.</p> </dd> 
<dt><b>--edit</b> FILE:EXPR</dt> 
<dd>Edit &quot;FILE&quot; using the Perl expression &quot;EXPR&quot;. <p>Be careful to properly quote the expression to prevent it from being altered by the shell.</p> <p>Note that this option is only available when Perl 5 is installed.</p> <p>See &quot;NON-INTERACTIVE EDITING&quot; in <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1).</p> </dd> 
<dt><b>--firstboot</b> SCRIPT</dt> 
<dd>Install &quot;SCRIPT&quot; inside the guest, so that when the guest first boots up, the script runs (as root, late in the boot process). <p>The script is automatically chmod +x after installation in the guest.</p> <p>The alternative version <i>--firstboot-command</i> is the same, but it conveniently wraps the command up in a single line script for you.</p> <p>You can have multiple <i>--firstboot</i> options. They run in the same order that they appear on the command line.</p> <p>See also: &quot;FIRSTBOOT&quot;, <i>--run</i>.</p> </dd> 
<dt><b>--firstboot-command</b> 'CMD+ARGS'</dt> 
<dd>Run command (and arguments) inside the guest when the guest first boots up (as root, late in the boot process). <p>You can have multiple <i>--firstboot</i> options. They run in the same order that they appear on the command line.</p> <p>See also: &quot;FIRSTBOOT&quot;, <i>--run</i>.</p> </dd> 
<dt><b>--firstboot-install</b> PKG,PKG..</dt> 
<dd>Install the named packages (a comma-separated list). These are installed when the guest first boots using the guest’s package manager (eg. apt, yum, etc.) and the guest’s network connection. <p>For an overview on the different ways to install packages, see &quot;INSTALLING PACKAGES&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> </dd> 
<dt><b>--hostname</b> HOSTNAME</dt> 
<dd>Set the hostname of the guest to &quot;HOSTNAME&quot;. You can use a dotted hostname.domainname (FQDN) if you want.</dd> 
<dt><b>--inject-blnsvr</b> METHOD</dt> 
<dd>Inject the Balloon Server (<i>blnsvr.exe</i>) into a Windows guest. This operation also injects a firstboot script so that the Balloon Server is installed when the guest boots. <p>The parameter is the same as used by the <i>--inject-virtio-win</i> operation.</p> <p>Note that to do a full conversion of a Windows guest from a foreign hypervisor like VMware (which involves many other operations) you should use the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) tool instead of this.</p> </dd> 
<dt><b>--inject-qemu-ga</b> METHOD</dt> 
<dd>Inject the QEMU Guest Agent into a Windows guest. The guest agent communicates with qemu through a socket in order to provide enhanced features (see <b><a href="/docs/linux/man/8-qemu-ga/">qemu-ga</a></b>(8)). This operation also injects a firstboot script so that the Guest Agent is installed when the guest boots. <p>The parameter is the same as used by the <i>--inject-virtio-win</i> operation.</p> <p>Note that to do a full conversion of a Windows guest from a foreign hypervisor like VMware (which involves many other operations) you should use the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) tool instead of this.</p> </dd> 
<dt><b>--inject-virtio-win</b> METHOD</dt> 
<dd>Inject virtio-win drivers into a Windows guest. These drivers add virtio accelerated drivers suitable when running on top of a hypervisor that supports virtio (such as qemu/KVM). The operation also adjusts the Windows Registry so that the drivers are installed when the guest boots. <p>The parameter can be one of:</p> </dd>
</dl> <dl> 
<dt>ISO</dt> 
<dd>The path to the ISO image containing the virtio-win drivers (eg. <i>/usr/share/virtio-win/virtio-win.iso</i>).</dd> 
<dt>DIR</dt> 
<dd>The directory containing the unpacked virtio-win drivers (eg. <i>/usr/share/virtio-win</i>).</dd>
</dl> <p>Note that to do a full conversion of a Windows guest from a foreign hypervisor like VMware (which involves many other operations) you should use the <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) tool instead of this.</p> <dl> 
<dt><b>--install</b> PKG,PKG..</dt> 
<dd>Install the named packages (a comma-separated list). These are installed during the image build using the guest’s package manager (eg. apt, yum, etc.) and the host’s network connection. <p>For an overview on the different ways to install packages, see &quot;INSTALLING PACKAGES&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <p>See also <i>--update</i>, <i>--uninstall</i>.</p> </dd> 
<dt><b>--link</b> TARGET:LINK[:LINK..]</dt> 
<dd>Create symbolic link(s) in the guest, starting at &quot;LINK&quot; and pointing at &quot;TARGET&quot;.</dd> 
<dt><b>--mkdir</b> DIR</dt> 
<dd>Create a directory in the guest. <p>This uses &quot;mkdir -p&quot; so any intermediate directories are created, and it also works if the directory already exists.</p> </dd> 
<dt><b>--move</b> SOURCE:DEST</dt> 
<dd>Move files or directories inside the guest. <p>Wildcards cannot be used.</p> </dd> 
<dt><b>--no-logfile</b></dt> 
<dd>Scrub &quot;builder.log&quot; (log file from build commands) from the image after building is complete. If you don't want to reveal precisely how the image was built, use this option. <p>See also: &quot;LOG FILE&quot;.</p> </dd> 
<dt><b>--no-selinux-relabel</b></dt> 
<dd>Do not attempt to correct the SELinux labels of files in the guest. <p>In such guests that support SELinux, customization automatically relabels files so that they have the correct SELinux label. (The relabeling is performed immediately, but if the operation fails, customization will instead touch <i>/.autorelabel</i> on the image to schedule a relabel operation for the next time the image boots.) This option disables the automatic relabeling.</p> <p>The option is a no-op for guests that do not support SELinux.</p> </dd> 
<dt><b>--password</b> USER:SELECTOR</dt> 
<dd>Set the password for &quot;USER&quot;. (Note this option does <i>not</i> create the user account). <p>See &quot;USERS AND PASSWORDS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) for the format of the &quot;SELECTOR&quot; field, and also how to set up user accounts.</p> </dd> 
<dt><b>--password-crypto</b> md5|sha256|sha512</dt> 
<dd>When the virt tools change or set a password in the guest, this option sets the password encryption of that password to &quot;md5&quot;, &quot;sha256&quot; or &quot;sha512&quot;. <p>&quot;sha256&quot; and &quot;sha512&quot; require glibc ≥ 2.7 (check <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) inside the guest).</p> <p>&quot;md5&quot; will work with relatively old Linux guests (eg. RHEL 3), but is not secure against modern attacks.</p> <p>The default is &quot;sha512&quot; unless libguestfs detects an old guest that didn't have support for SHA-512, in which case it will use &quot;md5&quot;. You can override libguestfs by specifying this option.</p> <p>Note this does not change the default password encryption used by the guest when you create new user accounts inside the guest. If you want to do that, then you should use the <i>--edit</i> option to modify &quot;/etc/sysconfig/authconfig&quot; (Fedora, RHEL) or &quot;/etc/pam.d/common-password&quot; (Debian, Ubuntu).</p> </dd> 
<dt><b>--root-password</b> SELECTOR</dt> 
<dd>Set the root password. <p>See &quot;USERS AND PASSWORDS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) for the format of the &quot;SELECTOR&quot; field, and also how to set up user accounts.</p> <p>Note: In virt-builder, if you <i>don't</i> set <i>--root-password</i> then the guest is given a <i>random</i> root password.</p> </dd> 
<dt><b>--run</b> SCRIPT</dt> 
<dd>Run the shell script (or any program) called &quot;SCRIPT&quot; on the disk image. The script runs virtualized inside a small appliance, chrooted into the guest filesystem. <p>The script is automatically chmod +x.</p> <p>If libguestfs supports it then a limited network connection is available but it only allows outgoing network connections. You can also attach data disks (eg. ISO files) as another way to provide data (eg. software packages) to the script without needing a network connection (<i>--attach</i>). You can also upload data files (<i>--upload</i>).</p> <p>You can have multiple <i>--run</i> options. They run in the same order that they appear on the command line.</p> <p>See also: <i>--firstboot</i>, <i>--attach</i>, <i>--upload</i>.</p> </dd> 
<dt><b>--run-command</b> 'CMD+ARGS'</dt> 
<dd>Run the command and arguments on the disk image. The command runs virtualized inside a small appliance, chrooted into the guest filesystem. <p>If libguestfs supports it then a limited network connection is available but it only allows outgoing network connections. You can also attach data disks (eg. ISO files) as another way to provide data (eg. software packages) to the script without needing a network connection (<i>--attach</i>). You can also upload data files (<i>--upload</i>).</p> <p>You can have multiple <i>--run-command</i> options. They run in the same order that they appear on the command line.</p> <p>See also: <i>--firstboot</i>, <i>--attach</i>, <i>--upload</i>.</p> </dd> 
<dt><b>--scrub</b> FILE</dt> 
<dd>Scrub a file from the guest. This is like <i>--delete</i> except that:</dd>
</dl> <ul> <li>It scrubs the data so a guest could not recover it.</li> <li>It cannot delete directories, only regular files.</li>
</ul> 
<dl> 
<dt><b>--selinux-relabel</b></dt> 
<dd>This is a compatibility option that does nothing.</dd> 
<dt><b>--ssh-inject</b> USER[:SELECTOR]</dt> 
<dd>Inject an ssh key so the given &quot;USER&quot; will be able to log in over ssh without supplying a password. The &quot;USER&quot; must exist already in the guest. <p>See &quot;SSH KEYS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) for the format of the &quot;SELECTOR&quot; field.</p> <p>You can have multiple <i>--ssh-inject</i> options, for different users and also for more keys for each user.</p> </dd> 
<dt><b>--tar-in</b> TARFILE:REMOTEDIR</dt> 
<dd>Copy local files or directories from a local tar file called &quot;TARFILE&quot; into the disk image, placing them in the directory &quot;REMOTEDIR&quot; (which must exist). Note that the tar file must be uncompressed (<i>.tar.gz</i> files will not work here)</dd> 
<dt><b>--timezone</b> TIMEZONE</dt> 
<dd>Set the default timezone of the guest to &quot;TIMEZONE&quot;. Use a location string like &quot;Europe/London&quot;</dd> 
<dt><b>--touch</b> FILE</dt> 
<dd>This command performs a <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1)-like operation on &quot;FILE&quot;.</dd> 
<dt><b>--truncate</b> FILE</dt> 
<dd>This command truncates &quot;FILE&quot; to a zero-length file. The file must exist already.</dd> 
<dt><b>--truncate-recursive</b> PATH</dt> 
<dd>This command recursively truncates all files under &quot;PATH&quot; to zero-length.</dd> 
<dt><b>--uninstall</b> PKG,PKG..</dt> 
<dd>Uninstall the named packages (a comma-separated list). These are removed during the image build using the guest’s package manager (eg. apt, yum, etc.). Dependent packages may also need to be uninstalled to satisfy the request. <p>See also <i>--install</i>, <i>--update</i>.</p> </dd> 
<dt><b>--update</b></dt> 
<dd>Do the equivalent of &quot;yum update&quot;, &quot;apt-get upgrade&quot;, or whatever command is required to update the packages already installed in the template to their latest versions. <p>See also <i>--install</i>, <i>--uninstall</i>.</p> </dd> 
<dt><b>--upload</b> FILE:DEST</dt> 
<dd>Upload local file &quot;FILE&quot; to destination &quot;DEST&quot; in the disk image. File owner and permissions from the original are preserved, so you should set them to what you want them to be in the disk image. <p>&quot;DEST&quot; could be the final filename. This can be used to rename the file on upload.</p> <p>If &quot;DEST&quot; is a directory name (which must already exist in the guest) then the file is uploaded into that directory, and it keeps the same name as on the local filesystem.</p> <p>See also: <i>--mkdir</i>, <i>--delete</i>, <i>--scrub</i>.</p> </dd> 
<dt><b>--write</b> FILE:CONTENT</dt> 
<dd>Write &quot;CONTENT&quot; to &quot;FILE&quot;.</dd>
</dl> <h2>FIRSTBOOT</h2>
<p>The <i>--firstboot</i> and <i>--firstboot-command</i> options allow you to execute commands at the first boot of the guest. To do so, an init script for the guest init system is installed, which takes care of running all the added scripts and commands.</p> <h3>Log file</h3>
<p>On Linux, output from the scripts is written to <i>~root/virt-sysprep-firstboot.log</i> inside the guest.</p>
<p>On Windows, output is written to <i>C:\Program Files\Guestfs\Firstboot\log.txt</i> inside the guest.</p> <h3>Windows firstboot batch file exit codes</h3>
<p>On Windows guests (only) the exit code of batch files controls the execution flow and whether Windows will reboot between each script:</p>
<ul> <li>249 <p>The batch file is treated as a failure. The batch file will be run again on next reboot. (Be careful that batch files do not continuously give this exit code, otherwise Windows will boot loop.)</p> </li> <li>250 <p>The script indicates that a system reboot is not required at this stage. The next script in the sequence will run without initiating a reboot.</p> </li> <li>Any other code <p>This script is considered successful. Windows will reboot and run the next script.</p> </li>
</ul> <h3>Windows sentinel file</h3>
<p>On Windows guests (only) a sentinel file is written into the guest once all firstboot scripts have finished running. You can use this to detect if the Windows guest is ready (eg. has finished a <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) conversion). The default location for this file is:</p>

<pre> C:\Program Files\Guestfs\Firstboot\complete
</pre> <h3>Auxiliary tools</h3>
<p>On Windows guests, <i>rhsrvany.exe</i>, available from sources at https://github.com/rwmjones/rhsrvany, or <i>pvvxsvc.exe</i>, available with SUSE VMDP, is installed to run the first boot scripts. One of these is required, and the setup of first boot scripts will fail if not present.</p>
<p><i>rhsrvany.exe</i> or <i>pvvxsvc.exe</i> is copied from the location pointed to by the &quot;VIRT_TOOLS_DATA_DIR&quot; environment variable; if not set, a compiled-in default will be used (something like <i>/usr/share/virt-tools</i>).</p> <h3><i>--firstboot</i> vs <i>--script</i></h3>
<p>The two options <i>--firstboot</i> and <i>--script</i> both supply shell scripts that are run against the guest. However these two options are significantly different.</p>
<p><i>--firstboot script</i> uploads the file &quot;script&quot; into the guest and arranges that it will run, in the guest, when the guest is next booted.</p>
<p><i>--script</i> runs the shell script <i>on the host</i>, with its current directory inside the guest filesystem.</p>
<p>If you needed, for example, to &quot;yum install&quot; new packages, then you <i>must not</i> use <i>--script</i> for this, since that would (a) run the &quot;yum&quot; command on the host and (b) wouldn't have access to the same resources (repositories, keys, etc.) as the guest. Any command that needs to run on the guest <i>must</i> be run via <i>--firstboot</i>.</p>
<p>On the other hand if you need to make adjustments to the guest filesystem (eg. copying in files), then <i>--script</i> is ideal since (a) it has access to the host filesystem and (b) you will get immediate feedback on errors.</p>
<p>Either or both options can be used multiple times on the command line.</p> <h2>SELINUX</h2>
<p>For guests which make use of SELinux, special handling for them might be needed when using operations which create new files or alter existing ones.</p>
<p>For further details, see &quot;SELINUX&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <h2>DEPRECATED OPTIONS</h2>
<p>In version 1.56 the subscription-manager options were removed: <b>--sm-credentials</b>, <b>--sm-register</b>, <b>--sm-unregister</b>, <b>--sm-attach</b>, <b>--sm-remove</b></p>
<p>For further details, see &quot;DEPRECATED OPTIONS&quot; in <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <h2>EXIT STATUS</h2>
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
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), <b><a href="/docs/linux/man/1-virt-clone/">virt-clone</a></b>(1), <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1), <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1), <b><a href="/docs/linux/man/1-virsh/">virsh</a></b>(1), <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1), http://libguestfs.org/, http://libvirt.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
