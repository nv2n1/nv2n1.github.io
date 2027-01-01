---
title: "Sys::Guestfs(3)"
name: "sys-guestfs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-guestfs/"
description: "Sys::Guestfs – Perl bindings for libguestfs"
---

<p>Sys::Guestfs – Perl bindings for libguestfs</p> <h2>SYNOPSIS</h2>
<pre><code> use Sys::Guestfs;
 my $g = Sys::Guestfs-&gt;new ();
 $g-&gt;add_drive_opts ('guest.img', format =&gt; 'raw');
 $g-&gt;launch ();
 $g-&gt;mount ('/dev/sda1', '/');
 $g-&gt;touch ('/hello');
 $g-&gt;shutdown ();
 $g-&gt;close ();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Sys::Guestfs&quot; module provides a Perl XS binding to the libguestfs API for examining and modifying virtual machine disk images.</p>
<p>Amongst the things this is good for: making batch configuration changes to guests, getting disk used/free statistics (see also: virt-df), migrating between virtualization systems (see also: virt-p2v), performing partial backups, performing partial guest clones, cloning guests and changing registry/UUID/hostname info, and much else besides.</p>
<p>Libguestfs uses Linux kernel and qemu code, and can access any type of guest filesystem that Linux and qemu can, including but not limited to: ext2/3/4, btrfs, FAT and NTFS, LVM, many different disk partition schemes, qcow, qcow2, vmdk.</p>
<p>Libguestfs provides ways to enumerate guest storage (eg. partitions, LVs, what filesystem is in each LV, etc.). It can also run commands in the context of the guest. Also you can access filesystems over FUSE.</p> <h2>ERRORS</h2>
<p>All errors turn into calls to &quot;croak&quot; (see <b><a href="/docs/linux/man/3-carp/">Carp</a></b>(3)).</p>
<p>The error string from libguestfs is directly available from $@. Use the &quot;last_errno&quot; method if you want to get the errno.</p> <h2>METHODS</h2>
<dl> 
<dt>$g = Sys::Guestfs-&gt;new ([environment =&gt; 0,] [close_on_exit =&gt; 0]);</dt> 
<dd>Create a new guestfs handle. <p>If the optional argument &quot;environment&quot; is false, then the &quot;GUESTFS_CREATE_NO_ENVIRONMENT&quot; flag is set.</p> <p>If the optional argument &quot;close_on_exit&quot; is false, then the &quot;GUESTFS_CREATE_NO_CLOSE_ON_EXIT&quot; flag is set.</p> </dd> 
<dt>$g-&gt;close ();</dt> 
<dd>Explicitly close the guestfs handle. <p><b>Note:</b> You should not usually call this function. The handle will be closed implicitly when its reference count goes to zero (eg. when it goes out of scope or the program ends). This call is only required in some exceptional cases, such as where the program may contain cached references to the handle 'somewhere' and you really have to have the close happen right away. After calling &quot;close&quot; the program must not call any method (including &quot;close&quot;) on the handle (but the implicit call to &quot;DESTROY&quot; that happens when the final reference is cleaned up is OK).</p> </dd> 
<dt>$Sys::Guestfs::EVENT_CLOSE</dt> 
<dd>See &quot;GUESTFS_EVENT_CLOSE&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_SUBPROCESS_QUIT</dt> 
<dd>See &quot;GUESTFS_EVENT_SUBPROCESS_QUIT&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_LAUNCH_DONE</dt> 
<dd>See &quot;GUESTFS_EVENT_LAUNCH_DONE&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_PROGRESS</dt> 
<dd>See &quot;GUESTFS_EVENT_PROGRESS&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_APPLIANCE</dt> 
<dd>See &quot;GUESTFS_EVENT_APPLIANCE&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_LIBRARY</dt> 
<dd>See &quot;GUESTFS_EVENT_LIBRARY&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_TRACE</dt> 
<dd>See &quot;GUESTFS_EVENT_TRACE&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_ENTER</dt> 
<dd>See &quot;GUESTFS_EVENT_ENTER&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_LIBVIRT_AUTH</dt> 
<dd>See &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_WARNING</dt> 
<dd>See &quot;GUESTFS_EVENT_WARNING&quot; in <b>guestfs</b>(3).</dd> 
<dt>$Sys::Guestfs::EVENT_ALL</dt> 
<dd>See &quot;GUESTFS_EVENT_ALL&quot; in <b>guestfs</b>(3).</dd> 
<dt>$event_handle = $g-&gt;set_event_callback (\&amp;cb, $event_bitmask);</dt> 
<dd>Register &quot;cb&quot; as a callback function for all of the events in $event_bitmask (one or more &quot;$Sys::Guestfs::EVENT_*&quot; flags logically or'd together). <p>This function returns an event handle which can be used to delete the callback using &quot;delete_event_callback&quot;.</p> <p>The callback function receives 4 parameters:</p>  <pre> &amp;cb ($event, $event_handle, $buf, $array)
    </pre> </dd>
</dl> <dl> 
<dt>$event</dt> 
<dd>The event which happened (equal to one of &quot;$Sys::Guestfs::EVENT_*&quot;).</dd> 
<dt>$event_handle</dt> 
<dd>The event handle.</dd> 
<dt>$buf</dt> 
<dd>For some event types, this is a message buffer (ie. a string).</dd> 
<dt>$array</dt> 
<dd>For some event types (notably progress events), this is an array of integers.</dd>
</dl> <p>You should carefully read the documentation for &quot;guestfs_set_event_callback&quot; in <b>guestfs</b>(3) before using this function.</p> <dl> 
<dt>$g-&gt;delete_event_callback ($event_handle);</dt> 
<dd>This removes the callback which was previously registered using &quot;set_event_callback&quot;.</dd> 
<dt>$str = Sys::Guestfs::event_to_string ($events);</dt> 
<dd>$events is either a single event or a bitmask of events. This returns a printable string, useful for debugging. <p>Note that this is a class function, not a method.</p> </dd> 
<dt>$errnum = $g-&gt;last_errno ();</dt> 
<dd>This returns the last error number (errno) that happened on the handle $g. <p>If successful, an errno integer not equal to zero is returned.</p> <p>If no error number is available, this returns 0. See &quot;guestfs_last_errno&quot; in <b>guestfs</b>(3) for more details of why this can happen.</p> <p>You can use the standard Perl module <b><a href="/docs/linux/man/3-errno/">Errno</a></b>(3) to compare the numeric error returned from this call with symbolic errnos:</p>  <pre> $g-&gt;mkdir (&quot;/foo&quot;);
 if ($g-&gt;last_errno() == Errno::EEXIST()) {
   # mkdir failed because the directory exists already.
 }
    </pre> </dd> 
<dt>$g-&gt;acl_delete_def_file ($dir);</dt> 
<dd>This function deletes the default POSIX Access Control List (ACL) attached to directory &quot;dir&quot;. <p>This function depends on the feature &quot;acl&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$acl = $g-&gt;acl_get_file ($path, $acltype);</dt> 
<dd>This function returns the POSIX Access Control List (ACL) attached to &quot;path&quot;. The ACL is returned in &quot;long text form&quot; (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)). <p>The &quot;acltype&quot; parameter may be:</p> </dd>
</dl> <dl> 
<dt>&quot;access&quot;</dt> 
<dd>Return the ordinary (access) ACL for any file, directory or other filesystem object.</dd> 
<dt>&quot;default&quot;</dt> 
<dd>Return the default ACL. Normally this only makes sense if &quot;path&quot; is a directory.</dd>
</dl> <p>This function depends on the feature &quot;acl&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;acl_set_file ($path, $acltype, $acl);</dt> 
<dd>This function sets the POSIX Access Control List (ACL) attached to &quot;path&quot;. <p>The &quot;acltype&quot; parameter may be:</p> </dd>
</dl> <dl> 
<dt>&quot;access&quot;</dt> 
<dd>Set the ordinary (access) ACL for any file, directory or other filesystem object.</dd> 
<dt>&quot;default&quot;</dt> 
<dd>Set the default ACL. Normally this only makes sense if &quot;path&quot; is a directory.</dd>
</dl> <p>The &quot;acl&quot; parameter is the new ACL in either &quot;long text form&quot; or &quot;short text form&quot; (see <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)). The new ACL completely replaces any previous ACL on the file. The ACL must contain the full Unix permissions (eg. &quot;u::rwx,g::rx,o::rx&quot;).</p>
<p>If you are specifying individual users or groups, then the mask field is also required (eg. &quot;m::rwx&quot;), followed by the &quot;u:<i>ID</i>:...&quot; and/or &quot;g:<i>ID</i>:...&quot; field(s). A full ACL string might therefore look like this:</p>

<pre> u::rwx,g::rwx,o::rwx,m::rwx,u:500:rwx,g:500:rwx
 \ Unix permissions / \mask/ \      ACL        /
</pre>
<p>You should use numeric UIDs and GIDs. To map usernames and groupnames to the correct numeric ID in the context of the guest, use the Augeas functions (see &quot;$g-&gt;aug_init&quot;).</p>
<p>This function depends on the feature &quot;acl&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;add_cdrom ($filename);</dt> 
<dd>This function adds a virtual CD-ROM disk image to the guest. <p>The image is added as read-only drive, so this function is equivalent of &quot;$g-&gt;add_drive_ro&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;add_drive_ro&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$nrdisks = $g-&gt;add_domain ($dom [, libvirturi =&gt; $libvirturi] [, readonly =&gt; $readonly] [, iface =&gt; $iface] [, live =&gt; $live] [, allowuuid =&gt; $allowuuid] [, readonlydisk =&gt; $readonlydisk] [, cachemode =&gt; $cachemode] [, discard =&gt; $discard] [, copyonread =&gt; $copyonread]);</dt> 
<dd>This function adds the disk(s) attached to the named libvirt domain &quot;dom&quot;. It works by connecting to libvirt, requesting the domain and domain XML from libvirt, parsing it for disks, and calling &quot;$g-&gt;add_drive_opts&quot; on each one. <p>The number of disks added is returned. This operation is atomic: if an error is returned, then no disks are added.</p> <p>This function does some minimal checks to make sure the libvirt domain is not running (unless &quot;readonly&quot; is true). In a future version we will try to acquire the libvirt lock on each disk.</p> <p>Disks must be accessible locally. This often means that adding disks from a remote libvirt connection (see &lt;https://libvirt.org/remote.html&gt;) will fail unless those disks are accessible via the same device path locally too.</p> <p>The optional &quot;libvirturi&quot; parameter sets the libvirt URI (see &lt;https://libvirt.org/uri.html&gt;). If this is not set then we connect to the default libvirt URI (or one set through an environment variable, see the libvirt documentation for full details).</p> <p>The optional &quot;live&quot; flag is ignored in libguestfs ≥ 1.48.</p> <p>If the &quot;allowuuid&quot; flag is true (default is false) then a UUID <i>may</i> be passed instead of the domain name. The &quot;dom&quot; string is treated as a UUID first and looked up, and if that lookup fails then we treat &quot;dom&quot; as a name as usual.</p> <p>The optional &quot;readonlydisk&quot; parameter controls what we do for disks which are marked &lt;readonly/&gt; in the libvirt XML. Possible values are:</p> </dd>
</dl> <dl> 
<dt>readonlydisk = &quot;error&quot;</dt> 
<dd>If &quot;readonly&quot; is false: <p>The whole call is aborted with an error if any disk with the &lt;readonly/&gt; flag is found.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;read&quot;</dt> 
<dd>If &quot;readonly&quot; is false: <p>Disks with the &lt;readonly/&gt; flag are added read-only. Other disks are added read/write.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;write&quot; (default)</dt> 
<dd>If &quot;readonly&quot; is false: <p>Disks with the &lt;readonly/&gt; flag are added read/write.</p> <p>If &quot;readonly&quot; is true:</p> <p>Disks with the &lt;readonly/&gt; flag are added read-only.</p> </dd> 
<dt>readonlydisk = &quot;ignore&quot;</dt> 
<dd>If &quot;readonly&quot; is true or false: <p>Disks with the &lt;readonly/&gt; flag are skipped.</p> </dd>
</dl> <p>If present, the value of &quot;logical_block_size&quot; attribute of &lt;blockio/&gt; tag in libvirt XML will be passed as &quot;blocksize&quot; parameter to &quot;$g-&gt;add_drive_opts&quot;.</p>
<p>The other optional parameters are passed directly through to &quot;$g-&gt;add_drive_opts&quot;.</p> <dl> 
<dt>$g-&gt;add_drive ($filename [, readonly =&gt; $readonly] [, format =&gt; $format] [, iface =&gt; $iface] [, name =&gt; $name] [, label =&gt; $label] [, protocol =&gt; $protocol] [, server =&gt; $server] [, username =&gt; $username] [, secret =&gt; $secret] [, cachemode =&gt; $cachemode] [, discard =&gt; $discard] [, copyonread =&gt; $copyonread] [, blocksize =&gt; $blocksize]);</dt> 
<dd>This function adds a disk image called <i>filename</i> to the handle. <i>filename</i> may be a regular host file or a host device. <p>When this function is called before &quot;$g-&gt;launch&quot; (the usual case) then the first time you call this function, the disk appears in the API as <i>/dev/sda</i>, the second time as <i>/dev/sdb</i>, and so on.</p> <p>You don't necessarily need to be root when using libguestfs. However you obviously do need sufficient permissions to access the filename for whatever operations you want to perform (ie. read access if you just want to read the image or write access if you want to modify the image).</p> <p>This call checks that <i>filename</i> exists.</p> <p><i>filename</i> may be the special string &quot;/dev/null&quot;. See &quot;NULL DISKS&quot; in <b>guestfs</b>(3).</p> <p>The optional arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;readonly&quot;</dt> 
<dd>If true then the image is treated as read-only. Writes are still allowed, but they are stored in a temporary snapshot overlay which is discarded at the end. The disk that you add is not modified.</dd> 
<dt>&quot;format&quot;</dt> 
<dd>This forces the image format. If you omit this (or use &quot;$g-&gt;add_drive&quot; or &quot;$g-&gt;add_drive_ro&quot;) then the format is automatically detected. Possible formats include &quot;raw&quot; and &quot;qcow2&quot;. <p>Automatic detection of the format opens you up to a potential security hole when dealing with untrusted raw-format images. See CVE-2010-3851 and RHBZ#642934. Specifying the format closes this security hole.</p> </dd> 
<dt>&quot;iface&quot;</dt> 
<dd>This rarely-used option lets you emulate the behaviour of the deprecated &quot;$g-&gt;add_drive_with_if&quot; call (q.v.)</dd> 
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
<dd>Enable or disable discard (a.k.a. trim or unmap) support on this drive. If enabled, operations such as &quot;$g-&gt;fstrim&quot; will be able to discard / make thin / punch holes in the underlying host file or device. <p>Possible discard settings are:</p> </dd>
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
<dd>This parameter sets the sector size of the disk. Possible values are 512 (the default if the parameter is omitted) or 4096. Use 4096 when handling an &quot;Advanced Format&quot; disk that uses 4K sector size (&lt;https://en.wikipedia.org/wiki/Advanced_Format&gt;). <p>Only a subset of the backends support this parameter (currently only the libvirt and direct backends do).</p> </dd>
</dl> 
<dl> 
<dt>$g-&gt;add_drive_opts ($filename [, readonly =&gt; $readonly] [, format =&gt; $format] [, iface =&gt; $iface] [, name =&gt; $name] [, label =&gt; $label] [, protocol =&gt; $protocol] [, server =&gt; $server] [, username =&gt; $username] [, secret =&gt; $secret] [, cachemode =&gt; $cachemode] [, discard =&gt; $discard] [, copyonread =&gt; $copyonread] [, blocksize =&gt; $blocksize]);</dt> 
<dd>This is an alias of &quot;add_drive&quot;.</dd> 
<dt>$g-&gt;add_drive_ro ($filename);</dt> 
<dd>This function is the equivalent of calling &quot;$g-&gt;add_drive_opts&quot; with the optional parameter &quot;GUESTFS_ADD_DRIVE_OPTS_READONLY&quot; set to 1, so the disk is added read-only, with the format being detected automatically.</dd> 
<dt>$g-&gt;add_drive_ro_with_if ($filename, $iface);</dt> 
<dd>This is the same as &quot;$g-&gt;add_drive_ro&quot; but it allows you to specify the QEMU interface emulation to use at run time. Both the direct and the libvirt backends ignore &quot;iface&quot;. <p><i>This function is deprecated.</i> In new code, use the &quot;add_drive&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;add_drive_scratch ($size [, name =&gt; $name] [, label =&gt; $label] [, blocksize =&gt; $blocksize]);</dt> 
<dd>This command adds a temporary scratch drive to the handle. The &quot;size&quot; parameter is the virtual size (in bytes). The scratch drive is blank initially (all reads return zeroes until you start writing to it). The drive is deleted when the handle is closed. <p>The optional arguments &quot;name&quot;, &quot;label&quot; and &quot;blocksize&quot; are passed through to &quot;$g-&gt;add_drive_opts&quot;.</p> </dd> 
<dt>$g-&gt;add_drive_with_if ($filename, $iface);</dt> 
<dd>This is the same as &quot;$g-&gt;add_drive&quot; but it allows you to specify the QEMU interface emulation to use at run time. Both the direct and the libvirt backends ignore &quot;iface&quot;. <p><i>This function is deprecated.</i> In new code, use the &quot;add_drive&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$nrdisks = $g-&gt;add_libvirt_dom ($dom [, readonly =&gt; $readonly] [, iface =&gt; $iface] [, live =&gt; $live] [, readonlydisk =&gt; $readonlydisk] [, cachemode =&gt; $cachemode] [, discard =&gt; $discard] [, copyonread =&gt; $copyonread]);</dt> 
<dd>This function adds the disk(s) attached to the libvirt domain &quot;dom&quot;. It works by requesting the domain XML from libvirt, parsing it for disks, and calling &quot;$g-&gt;add_drive_opts&quot; on each one. <p>In the C API we declare &quot;void *dom&quot;, but really it has type &quot;virDomainPtr dom&quot;. This is so we don't need &lt;libvirt.h&gt;.</p> <p>The number of disks added is returned. This operation is atomic: if an error is returned, then no disks are added.</p> <p>This function does some minimal checks to make sure the libvirt domain is not running (unless &quot;readonly&quot; is true). In a future version we will try to acquire the libvirt lock on each disk.</p> <p>Disks must be accessible locally. This often means that adding disks from a remote libvirt connection (see &lt;https://libvirt.org/remote.html&gt;) will fail unless those disks are accessible via the same device path locally too.</p> <p>The optional &quot;live&quot; flag is ignored in libguestfs ≥ 1.48.</p> <p>The optional &quot;readonlydisk&quot; parameter controls what we do for disks which are marked &lt;readonly/&gt; in the libvirt XML. See &quot;$g-&gt;add_domain&quot; for possible values.</p> <p>If present, the value of &quot;logical_block_size&quot; attribute of &lt;blockio/&gt; tag in libvirt XML will be passed as &quot;blocksize&quot; parameter to &quot;$g-&gt;add_drive_opts&quot;.</p> <p>The other optional parameters are passed directly through to &quot;$g-&gt;add_drive_opts&quot;.</p> </dd> 
<dt>$g-&gt;aug_clear ($augpath);</dt> 
<dd>Set the value associated with &quot;path&quot; to &quot;NULL&quot;. This is the same as the <b><a href="/docs/linux/man/1-augtool/">augtool</a></b>(1) &quot;clear&quot; command.</dd> 
<dt>$g-&gt;aug_close ();</dt> 
<dd>Close the current Augeas handle and free up any resources used by it. After calling this, you have to call &quot;$g-&gt;aug_init&quot; again before you can use any other Augeas functions.</dd> 
<dt>%nrnodescreated = $g-&gt;aug_defnode ($name, $expr, $val);</dt> 
<dd>Defines a variable &quot;name&quot; whose value is the result of evaluating &quot;expr&quot;. <p>If &quot;expr&quot; evaluates to an empty nodeset, a node is created, equivalent to calling &quot;$g-&gt;aug_set&quot; &quot;expr&quot;, &quot;val&quot;. &quot;name&quot; will be the nodeset containing that single node.</p> <p>On success this returns a pair containing the number of nodes in the nodeset, and a boolean flag if a node was created.</p> </dd> 
<dt>$nrnodes = $g-&gt;aug_defvar ($name, $expr);</dt> 
<dd>Defines an Augeas variable &quot;name&quot; whose value is the result of evaluating &quot;expr&quot;. If &quot;expr&quot; is NULL, then &quot;name&quot; is undefined. <p>On success this returns the number of nodes in &quot;expr&quot;, or 0 if &quot;expr&quot; evaluates to something which is not a nodeset.</p> </dd> 
<dt>$val = $g-&gt;aug_get ($augpath);</dt> 
<dd>Look up the value associated with &quot;path&quot;. If &quot;path&quot; matches exactly one node, the &quot;value&quot; is returned.</dd> 
<dt>$g-&gt;aug_init ($root, $flags);</dt> 
<dd>Create a new Augeas handle for editing configuration files. If there was any previous Augeas handle associated with this guestfs session, then it is closed. <p>You must call this before using any other &quot;$g-&gt;aug_*&quot; commands.</p> <p>&quot;root&quot; is the filesystem root. &quot;root&quot; must not be NULL, use <i>/</i> instead.</p> <p>The flags are the same as the flags defined in &lt;augeas.h&gt;, the logical <i>or</i> of the following integers:</p> </dd>
</dl> <dl> 
<dt>&quot;AUG_SAVE_BACKUP&quot; = 1</dt> 
<dd>Keep the original file with a &quot;.augsave&quot; extension.</dd> 
<dt>&quot;AUG_SAVE_NEWFILE&quot; = 2</dt> 
<dd>Save changes into a file with extension &quot;.augnew&quot;, and do not overwrite original. Overrides &quot;AUG_SAVE_BACKUP&quot;.</dd> 
<dt>&quot;AUG_TYPE_CHECK&quot; = 4</dt> 
<dd>Typecheck lenses. <p>This option is only useful when debugging Augeas lenses. Use of this option may require additional memory for the libguestfs appliance. You may need to set the &quot;LIBGUESTFS_MEMSIZE&quot; environment variable or call &quot;$g-&gt;set_memsize&quot;.</p> </dd> 
<dt>&quot;AUG_NO_STDINC&quot; = 8</dt> 
<dd>Do not use standard load path for modules.</dd> 
<dt>&quot;AUG_SAVE_NOOP&quot; = 16</dt> 
<dd>Make save a no-op, just record what would have been changed.</dd> 
<dt>&quot;AUG_NO_LOAD&quot; = 32</dt> 
<dd>Do not load the tree in &quot;$g-&gt;aug_init&quot;.</dd>
</dl> <p>To close the handle, you can call &quot;$g-&gt;aug_close&quot;.</p>
<p>To find out more about Augeas, see &lt;http://augeas.net/&gt;.</p> <dl> 
<dt>$g-&gt;aug_insert ($augpath, $label, $before);</dt> 
<dd>Create a new sibling &quot;label&quot; for &quot;path&quot;, inserting it into the tree before or after &quot;path&quot; (depending on the boolean flag &quot;before&quot;). <p>&quot;path&quot; must match exactly one existing node in the tree, and &quot;label&quot; must be a label, ie. not contain <i>/</i>, &quot;*&quot; or end with a bracketed index &quot;[N]&quot;.</p> </dd> 
<dt>$label = $g-&gt;aug_label ($augpath);</dt> 
<dd>The label (name of the last element) of the Augeas path expression &quot;augpath&quot; is returned. &quot;augpath&quot; must match exactly one node, else this function returns an error.</dd> 
<dt>$g-&gt;aug_load ();</dt> 
<dd>Load files into the tree. <p>See &quot;aug_load&quot; in the Augeas documentation for the full gory details.</p> </dd> 
<dt>@matches = $g-&gt;aug_ls ($augpath);</dt> 
<dd>This is just a shortcut for listing &quot;$g-&gt;aug_match&quot; &quot;path/*&quot; and sorting the resulting nodes into alphabetical order.</dd> 
<dt>@matches = $g-&gt;aug_match ($augpath);</dt> 
<dd>Returns a list of paths which match the path expression &quot;path&quot;. The returned paths are sufficiently qualified so that they match exactly one node in the current tree.</dd> 
<dt>$g-&gt;aug_mv ($src, $dest);</dt> 
<dd>Move the node &quot;src&quot; to &quot;dest&quot;. &quot;src&quot; must match exactly one node. &quot;dest&quot; is overwritten if it exists.</dd> 
<dt>$nrnodes = $g-&gt;aug_rm ($augpath);</dt> 
<dd>Remove &quot;path&quot; and all of its children. <p>On success this returns the number of entries which were removed.</p> </dd> 
<dt>$g-&gt;aug_save ();</dt> 
<dd>This writes all pending changes to disk. <p>The flags which were passed to &quot;$g-&gt;aug_init&quot; affect exactly how files are saved.</p> </dd> 
<dt>$g-&gt;aug_set ($augpath, $val);</dt> 
<dd>Set the value associated with &quot;augpath&quot; to &quot;val&quot;. <p>In the Augeas API, it is possible to clear a node by setting the value to NULL. Due to an oversight in the libguestfs API you cannot do that with this call. Instead you must use the &quot;$g-&gt;aug_clear&quot; call.</p> </dd> 
<dt>$nodes = $g-&gt;aug_setm ($base, $sub, $val);</dt> 
<dd>Change multiple Augeas nodes in a single operation. &quot;base&quot; is an expression matching multiple nodes. &quot;sub&quot; is a path expression relative to &quot;base&quot;. All nodes matching &quot;base&quot; are found, and then for each node, &quot;sub&quot; is changed to &quot;val&quot;. &quot;sub&quot; may also be &quot;NULL&quot; in which case the &quot;base&quot; nodes are modified. <p>This returns the number of nodes modified.</p> </dd> 
<dt>$g-&gt;aug_transform ($lens, $file [, remove =&gt; $remove]);</dt> 
<dd>Add an Augeas transformation for the specified &quot;lens&quot; so it can handle &quot;file&quot;. <p>If &quot;remove&quot; is true (&quot;false&quot; by default), then the transformation is removed.</p> </dd> 
<dt>$g-&gt;available (\@groups);</dt> 
<dd>This command is used to check the availability of some groups of functionality in the appliance, which not all builds of the libguestfs appliance will be able to provide. <p>The libguestfs groups, and the functions that those groups correspond to, are listed in &quot;AVAILABILITY&quot; in <b>guestfs</b>(3). You can also fetch this list at runtime by calling &quot;$g-&gt;available_all_groups&quot;.</p> <p>The argument &quot;groups&quot; is a list of group names, eg: &quot;[&quot;inotify&quot;, &quot;augeas&quot;]&quot; would check for the availability of the Linux inotify functions and Augeas (configuration file editing) functions.</p> <p>The command returns no error if <i>all</i> requested groups are available.</p> <p>It fails with an error if one or more of the requested groups is unavailable in the appliance.</p> <p>If an unknown group name is included in the list of groups then an error is always returned.</p> <p><i>Notes:</i></p> </dd>
</dl> <ul> <li>&quot;$g-&gt;feature_available&quot; is the same as this call, but with a slightly simpler to use API: that call returns a boolean true/false instead of throwing an error.</li> <li>You must call &quot;$g-&gt;launch&quot; before calling this function. <p>The reason is because we don't know what groups are supported by the appliance/daemon until it is running and can be queried.</p> </li> <li>If a group of functions is available, this does not necessarily mean that they will work. You still have to check for errors when calling individual API functions even if they are available.</li> <li>It is usually the job of distro packagers to build complete functionality into the libguestfs appliance. Upstream libguestfs, if built from source with all requirements satisfied, will support everything.</li> <li>This call was added in version 1.0.80. In previous versions of libguestfs all you could do would be to speculatively execute a command to find out if the daemon implemented it. See also &quot;$g-&gt;version&quot;.</li>
</ul> <p>See also &quot;$g-&gt;filesystem_available&quot;.</p> <dl> 
<dt>@groups = $g-&gt;available_all_groups ();</dt> 
<dd>This command returns a list of all optional groups that this daemon knows about. Note this returns both supported and unsupported groups. To find out which ones the daemon can actually support you have to call &quot;$g-&gt;available&quot; / &quot;$g-&gt;feature_available&quot; on each member of the returned list. <p>See also &quot;$g-&gt;available&quot;, &quot;$g-&gt;feature_available&quot; and &quot;AVAILABILITY&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;base64_in ($base64file, $filename);</dt> 
<dd>This command uploads base64-encoded data from &quot;base64file&quot; to <i>filename</i>.</dd> 
<dt>$g-&gt;base64_out ($filename, $base64file);</dt> 
<dd>This command downloads the contents of <i>filename</i>, writing it out to local file &quot;base64file&quot; encoded as base64.</dd> 
<dt>$g-&gt;blkdiscard ($device);</dt> 
<dd>This discards all blocks on the block device &quot;device&quot;, giving the free space back to the host. <p>This operation requires support in libguestfs, the host filesystem, qemu and the host kernel. If this support isn't present it may give an error or even appear to run but do nothing. You must also set the &quot;discard&quot; attribute on the underlying drive (see &quot;$g-&gt;add_drive_opts&quot;).</p> <p>This function depends on the feature &quot;blkdiscard&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$zeroes = $g-&gt;blkdiscardzeroes ($device);</dt> 
<dd>This call returns true if blocks on &quot;device&quot; that have been discarded by a call to &quot;$g-&gt;blkdiscard&quot; are returned as blocks of zero bytes when read the next time. <p>If it returns false, then it may be that discarded blocks are read as stale or random data.</p> <p>This function depends on the feature &quot;blkdiscardzeroes&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>%info = $g-&gt;blkid ($device);</dt> 
<dd>This command returns block device attributes for &quot;device&quot;. The following fields are usually present in the returned hash. Other fields may also be present.</dd>
</dl> <dl> 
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
</dl> 
<dl> 
<dt>$g-&gt;blockdev_flushbufs ($device);</dt> 
<dd>This tells the kernel to flush internal buffers associated with &quot;device&quot;. <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$blocksize = $g-&gt;blockdev_getbsz ($device);</dt> 
<dd>This returns the block size of a device. <p>Note: this is different from both <i>size in blocks</i> and <i>filesystem block size</i>. Also this setting is not really used by anything. You should probably not use it for anything. Filesystems have their own idea about what block size to choose.</p> <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$ro = $g-&gt;blockdev_getro ($device);</dt> 
<dd>Returns a boolean indicating if the block device is read-only (true if read-only, false if not). <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$sizeinbytes = $g-&gt;blockdev_getsize64 ($device);</dt> 
<dd>This returns the size of the device in bytes. <p>See also &quot;$g-&gt;blockdev_getsz&quot;.</p> <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$sectorsize = $g-&gt;blockdev_getss ($device);</dt> 
<dd>This returns the size of sectors on a block device. Usually 512, but can be larger for modern devices. <p>(Note, this is not the size in sectors, use &quot;$g-&gt;blockdev_getsz&quot; for that).</p> <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$sizeinsectors = $g-&gt;blockdev_getsz ($device);</dt> 
<dd>This returns the size of the device in units of 512-byte sectors (even if the sectorsize isn't 512 bytes ... weird). <p>See also &quot;$g-&gt;blockdev_getss&quot; for the real sector size of the device, and &quot;$g-&gt;blockdev_getsize64&quot; for the more useful <i>size in bytes</i>.</p> <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$g-&gt;blockdev_rereadpt ($device);</dt> 
<dd>Reread the partition table on &quot;device&quot;. <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$g-&gt;blockdev_setbsz ($device, $blocksize);</dt> 
<dd>This call does nothing and has never done anything because of a bug in blockdev. <b>Do not use it.</b> <p>If you need to set the filesystem block size, use the &quot;blocksize&quot; option of &quot;$g-&gt;mkfs&quot;.</p> <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;blockdev_setra ($device, $sectors);</dt> 
<dd>Set readahead (in 512-byte sectors) for the device. <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$g-&gt;blockdev_setro ($device);</dt> 
<dd>Sets the block device named &quot;device&quot; to read-only. <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$g-&gt;blockdev_setrw ($device);</dt> 
<dd>Sets the block device named &quot;device&quot; to read-write. <p>This uses the <b><a href="/docs/linux/man/8-blockdev/">blockdev</a></b>(8) command.</p> </dd> 
<dt>$g-&gt;btrfs_balance_cancel ($path);</dt> 
<dd>Cancel a running balance on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_balance_pause ($path);</dt> 
<dd>Pause a running balance on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_balance_resume ($path);</dt> 
<dd>Resume a paused balance on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>%status = $g-&gt;btrfs_balance_status ($path);</dt> 
<dd>Show the status of a running or paused balance on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_device_add (\@devices, $fs);</dt> 
<dd>Add the list of device(s) in &quot;devices&quot; to the btrfs filesystem mounted at &quot;fs&quot;. If &quot;devices&quot; is an empty list, this does nothing. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_device_delete (\@devices, $fs);</dt> 
<dd>Remove the &quot;devices&quot; from the btrfs filesystem mounted at &quot;fs&quot;. If &quot;devices&quot; is an empty list, this does nothing. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_filesystem_balance ($fs);</dt> 
<dd>Balance the chunks in the btrfs filesystem mounted at &quot;fs&quot; across the underlying devices. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_filesystem_defragment ($path [, flush =&gt; $flush] [, compress =&gt; $compress]);</dt> 
<dd>Defragment a file or directory on a btrfs filesystem. compress is one of zlib or lzo. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_filesystem_resize ($mountpoint [, size =&gt; $size]);</dt> 
<dd>This command resizes a btrfs filesystem. <p>Note that unlike other resize calls, the filesystem has to be mounted and the parameter is the mountpoint not the device (this is a requirement of btrfs itself).</p> <p>The optional parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;size&quot;</dt> 
<dd>The new size (in bytes) of the filesystem. If omitted, the filesystem is resized to the maximum size.</dd>
</dl> <p>See also <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8).</p>
<p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>@devices = $g-&gt;btrfs_filesystem_show ($device);</dt> 
<dd>Show all the devices where the filesystems in &quot;device&quot; is spanned over. <p>If not all the devices for the filesystems are present, then this function fails and the &quot;errno&quot; is set to &quot;ENODEV&quot;.</p> <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_filesystem_sync ($fs);</dt> 
<dd>Force sync on the btrfs filesystem mounted at &quot;fs&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_fsck ($device [, superblock =&gt; $superblock] [, repair =&gt; $repair]);</dt> 
<dd>Used to check a btrfs filesystem, &quot;device&quot; is the device file where the filesystem is stored. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;btrfs_scrub_full&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;btrfs_image (\@source, $image [, compresslevel =&gt; $compresslevel]);</dt> 
<dd>This is used to create an image of a btrfs filesystem. All data will be zeroed, but metadata and the like is preserved. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_qgroup_assign ($src, $dst, $path);</dt> 
<dd>Add qgroup &quot;src&quot; to parent qgroup &quot;dst&quot;. This command can group several qgroups into a parent qgroup to share common limit. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_qgroup_create ($qgroupid, $subvolume);</dt> 
<dd>Create a quota group (qgroup) for subvolume at &quot;subvolume&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_qgroup_destroy ($qgroupid, $subvolume);</dt> 
<dd>Destroy a quota group. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_qgroup_limit ($subvolume, $size);</dt> 
<dd>Limit the size of the subvolume with path &quot;subvolume&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_qgroup_remove ($src, $dst, $path);</dt> 
<dd>Remove qgroup &quot;src&quot; from the parent qgroup &quot;dst&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@qgroups = $g-&gt;btrfs_qgroup_show ($path);</dt> 
<dd>Show all subvolume quota groups in a btrfs filesystem, including their usages. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_quota_enable ($fs, $enable);</dt> 
<dd>Enable or disable subvolume quota support for filesystem which contains &quot;path&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_quota_rescan ($fs);</dt> 
<dd>Trash all qgroup numbers and scan the metadata again with the current config. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_replace ($srcdev, $targetdev, $mntpoint);</dt> 
<dd>Replace device of a btrfs filesystem. On a live filesystem, duplicate the data to the target device which is currently stored on the source device. After completion of the operation, the source device is wiped out and removed from the filesystem. <p>The &quot;targetdev&quot; needs to be same size or larger than the &quot;srcdev&quot;. Devices which are currently mounted are never allowed to be used as the &quot;targetdev&quot;.</p> <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_rescue_chunk_recover ($device);</dt> 
<dd>Recover the chunk tree of btrfs filesystem by scanning the devices one by one. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_rescue_super_recover ($device);</dt> 
<dd>Recover bad superblocks from good copies. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_scrub_cancel ($path);</dt> 
<dd>Cancel a running scrub on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_scrub_full ($path [, readonly =&gt; $readonly]);</dt> 
<dd>Run a full scrub on a btrfs filesystem and wait for it to finish. If the filesystem has errors this will return an error. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_scrub_resume ($path);</dt> 
<dd>Resume a previously canceled or interrupted scrub on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_scrub_start ($path);</dt> 
<dd>Reads all the data and metadata on the filesystem, and uses checksums and the duplicate copies from RAID storage to identify and repair any corrupt data. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>%status = $g-&gt;btrfs_scrub_status ($path);</dt> 
<dd>Show status of running or finished scrub on a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_set_seeding ($device, $seeding);</dt> 
<dd>Enable or disable the seeding feature of a device that contains a btrfs filesystem. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_subvolume_create ($dest [, qgroupid =&gt; $qgroupid]);</dt> 
<dd>Create a btrfs subvolume. The &quot;dest&quot; argument is the destination directory and the name of the subvolume, in the form <i>/path/to/dest/name</i>. The optional parameter &quot;qgroupid&quot; represents the qgroup which the newly created subvolume will be added to. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_subvolume_create_opts ($dest [, qgroupid =&gt; $qgroupid]);</dt> 
<dd>This is an alias of &quot;btrfs_subvolume_create&quot;.</dd> 
<dt>$g-&gt;btrfs_subvolume_delete ($subvolume);</dt> 
<dd>Delete the named btrfs subvolume or snapshot. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$id = $g-&gt;btrfs_subvolume_get_default ($fs);</dt> 
<dd>Get the default subvolume or snapshot of a filesystem mounted at &quot;mountpoint&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@subvolumes = $g-&gt;btrfs_subvolume_list ($fs);</dt> 
<dd>List the btrfs snapshots and subvolumes of the btrfs filesystem which is mounted at &quot;fs&quot;. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_subvolume_set_default ($id, $fs);</dt> 
<dd>Set the subvolume of the btrfs filesystem &quot;fs&quot; which will be mounted by default. See &quot;$g-&gt;btrfs_subvolume_list&quot; to get a list of subvolumes. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>%btrfssubvolumeinfo = $g-&gt;btrfs_subvolume_show ($subvolume);</dt> 
<dd>Return detailed information of the subvolume. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_subvolume_snapshot ($source, $dest [, ro =&gt; $ro] [, qgroupid =&gt; $qgroupid]);</dt> 
<dd>Create a snapshot of the btrfs subvolume &quot;source&quot;. The &quot;dest&quot; argument is the destination directory and the name of the snapshot, in the form <i>/path/to/dest/name</i>. By default the newly created snapshot is writable, if the value of optional parameter &quot;ro&quot; is true, then a readonly snapshot is created. The optional parameter &quot;qgroupid&quot; represents the qgroup which the newly created snapshot will be added to. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfs_subvolume_snapshot_opts ($source, $dest [, ro =&gt; $ro] [, qgroupid =&gt; $qgroupid]);</dt> 
<dd>This is an alias of &quot;btrfs_subvolume_snapshot&quot;.</dd> 
<dt>$g-&gt;btrfstune_enable_extended_inode_refs ($device);</dt> 
<dd>This will Enable extended inode refs. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfstune_enable_skinny_metadata_extent_refs ($device);</dt> 
<dd>This enable skinny metadata extent refs. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;btrfstune_seeding ($device, $seeding);</dt> 
<dd>Enable seeding of a btrfs device, this will force a fs readonly so that you can use it to build other filesystems. <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$ptr = $g-&gt;c_pointer ();</dt> 
<dd>In non-C language bindings, this allows you to retrieve the underlying C pointer to the handle (ie. &quot;$g-&gt;h *&quot;). The purpose of this is to allow other libraries to interwork with libguestfs.</dd> 
<dt>$canonical = $g-&gt;canonical_device_name ($device);</dt> 
<dd>This utility function is useful when displaying device names to the user. It takes a number of irregular device names and returns them in a consistent format:</dd>
</dl> <dl> 
<dt><i>/dev/hdX</i></dt> 
 
<dt><i>/dev/vdX</i></dt> 
<dd>These are returned as <i>/dev/sdX</i>. Note this works for device names and partition names. This is approximately the reverse of the algorithm described in &quot;BLOCK DEVICE NAMING&quot; in <b>guestfs</b>(3).</dd> 
<dt><i>/dev/mapper/VG-LV</i></dt> 
 
<dt><i>/dev/dm-N</i></dt> 
<dd>Converted to <i>/dev/VG/LV</i> form using &quot;$g-&gt;lvm_canonical_lv_name&quot;.</dd>
</dl> <p>Other strings are returned unmodified.</p> <dl> 
<dt>$cap = $g-&gt;cap_get_file ($path);</dt> 
<dd>This function returns the Linux capabilities attached to &quot;path&quot;. The capabilities set is returned in text form (see <b><a href="/docs/linux/man/3-cap_to_text/">cap_to_text</a></b>(3)). <p>If no capabilities are attached to a file, an empty string is returned.</p> <p>This function depends on the feature &quot;linuxcaps&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;cap_set_file ($path, $cap);</dt> 
<dd>This function sets the Linux capabilities attached to &quot;path&quot;. The capabilities set &quot;cap&quot; should be passed in text form (see <b><a href="/docs/linux/man/3-cap_from_text/">cap_from_text</a></b>(3)). <p>This function depends on the feature &quot;linuxcaps&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$rpath = $g-&gt;case_sensitive_path ($path);</dt> 
<dd>This can be used to resolve case insensitive paths on a filesystem which is case sensitive. The use case is to resolve paths which you have read from Windows configuration files or the Windows Registry, to the true path. <p>The command handles a peculiarity of the Linux ntfs-3g filesystem driver (and probably others), which is that although the underlying filesystem is case-insensitive, the driver exports the filesystem to Linux as case-sensitive.</p> <p>One consequence of this is that special directories such as <i>C:\windows</i> may appear as <i>/WINDOWS</i> or <i>/windows</i> (or other things) depending on the precise details of how they were created. In Windows itself this would not be a problem.</p> <p>Bug or feature? You decide. See the relevant entry in the ntfs-3g FAQ: &lt;https://github.com/tuxera/ntfs-3g/wiki/NTFS-3G-FAQ&gt;</p> <p>&quot;$g-&gt;case_sensitive_path&quot; attempts to resolve the true case of each element in the path. It will return a resolved path if either the full path or its parent directory exists. If the parent directory exists but the full path does not, the case of the parent directory will be correctly resolved, and the remainder appended unmodified. For example, if the file &quot;/Windows/System32/netkvm.sys&quot; exists:</p> </dd>
</dl> <dl> 
<dt>&quot;$g-&gt;case_sensitive_path&quot; (&quot;/windows/system32/netkvm.sys&quot;)</dt> 
<dd>&quot;Windows/System32/netkvm.sys&quot;</dd> 
<dt>&quot;$g-&gt;case_sensitive_path&quot; (&quot;/windows/system32/NoSuchFile&quot;)</dt> 
<dd>&quot;Windows/System32/NoSuchFile&quot;</dd> 
<dt>&quot;$g-&gt;case_sensitive_path&quot; (&quot;/windows/system33/netkvm.sys&quot;)</dt> 
<dd><i>ERROR</i></dd>
</dl> <p><i>Note</i>: Because of the above behaviour, &quot;$g-&gt;case_sensitive_path&quot; cannot be used to check for the existence of a file.</p>
<p><i>Note</i>: This function does not handle drive names, backslashes etc.</p>
<p>See also &quot;$g-&gt;realpath&quot;.</p> <dl> 
<dt>$content = $g-&gt;cat ($path);</dt> 
<dd>Return the contents of the file named &quot;path&quot;. <p>Because, in C, this function returns a &quot;char *&quot;, there is no way to differentiate between a &quot;\0&quot; character in a file and end of string. To handle binary files, use the &quot;$g-&gt;read_file&quot; or &quot;$g-&gt;download&quot; functions.</p> </dd> 
<dt>$checksum = $g-&gt;checksum ($csumtype, $path);</dt> 
<dd>This call computes the MD5, SHAx or CRC checksum of the file named &quot;path&quot;. <p>The type of checksum to compute is given by the &quot;csumtype&quot; parameter which must have one of the following values:</p> </dd>
</dl> <dl> 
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
</dl> <p>The checksum is returned as a printable string.</p>
<p>To get the checksum for a device, use &quot;$g-&gt;checksum_device&quot;.</p>
<p>To get the checksums for many files, use &quot;$g-&gt;checksums_out&quot;.</p> <dl> 
<dt>$checksum = $g-&gt;checksum_device ($csumtype, $device);</dt> 
<dd>This call computes the MD5, SHAx or CRC checksum of the contents of the device named &quot;device&quot;. For the types of checksums supported see the &quot;$g-&gt;checksum&quot; command.</dd> 
<dt>$g-&gt;checksums_out ($csumtype, $directory, $sumsfile);</dt> 
<dd>This command computes the checksums of all regular files in <i>directory</i> and then emits a list of those checksums to the local output file &quot;sumsfile&quot;. <p>This can be used for verifying the integrity of a virtual machine. However to be properly secure you should pay attention to the output of the checksum command (it uses the ones from GNU coreutils). In particular when the filename is not printable, coreutils uses a special backslash syntax. For more information, see the GNU coreutils info file.</p> </dd> 
<dt>$g-&gt;chmod ($mode, $path);</dt> 
<dd>Change the mode (permissions) of &quot;path&quot; to &quot;mode&quot;. Only numeric modes are supported. <p><i>Note</i>: When using this command from guestfish, &quot;mode&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p> <p>The mode actually set is affected by the umask.</p> </dd> 
<dt>$g-&gt;chown ($owner, $group, $path);</dt> 
<dd>Change the file owner to &quot;owner&quot; and group to &quot;group&quot;. <p>Only numeric uid and gid are supported. If you want to use names, you will need to locate and parse the password file yourself (Augeas support makes this relatively easy).</p> </dd> 
<dt>$count = $g-&gt;clear_backend_setting ($name);</dt> 
<dd>If there is a backend setting string matching &quot;name&quot; or beginning with &quot;name=&quot;, then that string is removed from the backend settings. <p>This call returns the number of strings which were removed (which may be 0, 1 or greater than 1).</p> <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;clevis_luks_unlock ($device, $mapname);</dt> 
<dd>This command opens a block device that has been encrypted according to the Linux Unified Key Setup (LUKS) standard, using network-bound disk encryption (NBDE). <p>&quot;device&quot; is the encrypted block device.</p> <p>The appliance will connect to the Tang servers noted in the tree of Clevis pins that is bound to a keyslot of the LUKS header. The Clevis pin tree may comprise &quot;sss&quot; (redundancy) pins as internal nodes (optionally), and &quot;tang&quot; pins as leaves. &quot;tpm2&quot; pins are not supported. The appliance unlocks the encrypted block device by combining responses from the Tang servers with metadata from the LUKS header; there is no &quot;key&quot; parameter.</p> <p>This command will fail if networking has not been enabled for the appliance. Refer to &quot;$g-&gt;set_network&quot;.</p> <p>The command creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively. Close the decrypted block device with &quot;$g-&gt;cryptsetup_close&quot;.</p> <p>&quot;mapname&quot; cannot be &quot;control&quot; because that name is reserved by device-mapper.</p> <p>If this block device contains LVM volume groups, then calling &quot;$g-&gt;lvm_scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p> <p>Use &quot;$g-&gt;list_dm_devices&quot; to list all device mapper devices.</p> <p>This function depends on the feature &quot;clevisluks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$output = $g-&gt;command (\@arguments);</dt> 
<dd>This call runs a command from the guest filesystem. The filesystem must be mounted, and must contain a compatible operating system (ie. something Linux, with the same or compatible processor architecture). <p>The single parameter is an argv-style list of arguments. The first element is the name of the program to run. Subsequent elements are parameters. The list must be non-empty (ie. must contain a program name). Note that the command runs directly, and is <i>not</i> invoked via the shell (see &quot;$g-&gt;sh&quot;).</p> <p>The return value is anything printed to <i>stdout</i> by the command.</p> <p>If the command returns a non-zero exit status, then this function returns an error message. The error message string is the content of <i>stderr</i> from the command.</p> <p>The $PATH environment variable will contain at least <i>/usr/bin</i> and <i>/bin</i>. If you require a program from another location, you should provide the full path in the first parameter.</p> <p>Shared libraries and data files required by the program must be available on filesystems which are mounted in the correct places. It is the caller’s responsibility to ensure all filesystems that are needed are mounted at the right locations.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@lines = $g-&gt;command_lines (\@arguments);</dt> 
<dd>This is the same as &quot;$g-&gt;command&quot;, but splits the result into a list of lines. <p>See also: &quot;$g-&gt;sh_lines&quot;</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;command_out (\@arguments, $output);</dt> 
<dd>This is the same as &quot;$g-&gt;command&quot;, but streams the output back, handling the case where the output from the command is larger than the protocol limit. <p>See also: &quot;$g-&gt;sh_out&quot;</p> </dd> 
<dt>$g-&gt;compress_device_out ($ctype, $device, $zdevice [, level =&gt; $level]);</dt> 
<dd>This command compresses &quot;device&quot; and writes it out to the local file &quot;zdevice&quot;. <p>The &quot;ctype&quot; and optional &quot;level&quot; parameters have the same meaning as in &quot;$g-&gt;compress_out&quot;.</p> </dd> 
<dt>$g-&gt;compress_out ($ctype, $file, $zfile [, level =&gt; $level]);</dt> 
<dd>This command compresses <i>file</i> and writes it out to the local file <i>zfile</i>. <p>The compression program used is controlled by the &quot;ctype&quot; parameter. Currently this includes: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot; or &quot;lzop&quot;. Some compression types may not be supported by particular builds of libguestfs, in which case you will get an error containing the substring &quot;not supported&quot;.</p> <p>The optional &quot;level&quot; parameter controls compression level. The meaning and default for this parameter depends on the compression program being used.</p> </dd> 
<dt>$g-&gt;config ($hvparam, $hvvalue);</dt> 
<dd>This can be used to add arbitrary hypervisor parameters of the form <i>-param value</i>. Actually it’s not quite arbitrary - we prevent you from setting some parameters which would interfere with parameters that we use. <p>The first character of &quot;hvparam&quot; string must be a &quot;-&quot; (dash).</p> <p>&quot;hvvalue&quot; can be NULL.</p> </dd> 
<dt>$g-&gt;copy_attributes ($src, $dest [, all =&gt; $all] [, mode =&gt; $mode] [, xattributes =&gt; $xattributes] [, ownership =&gt; $ownership]);</dt> 
<dd>Copy the attributes of a path (which can be a file or a directory) to another path. <p>By default <b>no</b> attribute is copied, so make sure to specify any (or &quot;all&quot; to copy everything).</p> <p>The optional arguments specify which attributes can be copied:</p> </dd>
</dl> <dl> 
<dt>&quot;mode&quot;</dt> 
<dd>Copy part of the file mode from &quot;source&quot; to &quot;destination&quot;. Only the UNIX permissions and the sticky/setuid/setgid bits can be copied.</dd> 
<dt>&quot;xattributes&quot;</dt> 
<dd>Copy the Linux extended attributes (xattrs) from &quot;source&quot; to &quot;destination&quot;. This flag does nothing if the <i>linuxxattrs</i> feature is not available (see &quot;$g-&gt;feature_available&quot;).</dd> 
<dt>&quot;ownership&quot;</dt> 
<dd>Copy the owner uid and the group gid of &quot;source&quot; to &quot;destination&quot;.</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Copy <b>all</b> the attributes from &quot;source&quot; to &quot;destination&quot;. Enabling it enables all the other flags, if they are not specified already.</dd>
</dl> 
<dl> 
<dt>$g-&gt;copy_device_to_device ($src, $dest [, srcoffset =&gt; $srcoffset] [, destoffset =&gt; $destoffset] [, size =&gt; $size] [, sparse =&gt; $sparse] [, append =&gt; $append]);</dt> 
<dd>The four calls &quot;$g-&gt;copy_device_to_device&quot;, &quot;$g-&gt;copy_device_to_file&quot;, &quot;$g-&gt;copy_file_to_device&quot;, and &quot;$g-&gt;copy_file_to_file&quot; let you copy from a source (device|file) to a destination (device|file). <p>Partial copies can be made since you can specify optionally the source offset, destination offset and size to copy. These values are all specified in bytes. If not given, the offsets both default to zero, and the size defaults to copying as much as possible until we hit the end of the source.</p> <p>The source and destination may be the same object. However overlapping regions may not be copied correctly.</p> <p>If the destination is a file, it is created if required. If the destination file is not large enough, it is extended.</p> <p>If the destination is a file and the &quot;append&quot; flag is not set, then the destination file is truncated. If the &quot;append&quot; flag is set, then the copy appends to the destination file. The &quot;append&quot; flag currently cannot be set for devices.</p> <p>If the &quot;sparse&quot; flag is true then the call avoids writing blocks that contain only zeroes, which can help in some situations where the backing disk is thin-provisioned. Note that unless the target is already zeroed, using this option will result in incorrect copying.</p> </dd> 
<dt>$g-&gt;copy_device_to_file ($src, $dest [, srcoffset =&gt; $srcoffset] [, destoffset =&gt; $destoffset] [, size =&gt; $size] [, sparse =&gt; $sparse] [, append =&gt; $append]);</dt> 
<dd>See &quot;$g-&gt;copy_device_to_device&quot; for a general overview of this call.</dd> 
<dt>$g-&gt;copy_file_to_device ($src, $dest [, srcoffset =&gt; $srcoffset] [, destoffset =&gt; $destoffset] [, size =&gt; $size] [, sparse =&gt; $sparse] [, append =&gt; $append]);</dt> 
<dd>See &quot;$g-&gt;copy_device_to_device&quot; for a general overview of this call.</dd> 
<dt>$g-&gt;copy_file_to_file ($src, $dest [, srcoffset =&gt; $srcoffset] [, destoffset =&gt; $destoffset] [, size =&gt; $size] [, sparse =&gt; $sparse] [, append =&gt; $append]);</dt> 
<dd>See &quot;$g-&gt;copy_device_to_device&quot; for a general overview of this call. <p>This is <b>not</b> the function you want for copying files. This is for copying blocks within existing files. See &quot;$g-&gt;cp&quot;, &quot;$g-&gt;cp_a&quot; and &quot;$g-&gt;mv&quot; for general file copying and moving functions.</p> </dd> 
<dt>$g-&gt;copy_in ($localpath, $remotedir);</dt> 
<dd>&quot;$g-&gt;copy_in&quot; copies local files or directories recursively into the disk image, placing them in the directory called &quot;remotedir&quot; (which must exist). <p>Wildcards cannot be used.</p> </dd> 
<dt>$g-&gt;copy_out ($remotepath, $localdir);</dt> 
<dd>&quot;$g-&gt;copy_out&quot; copies remote files or directories recursively out of the disk image, placing them on the host disk in a local directory called &quot;localdir&quot; (which must exist). <p>To download to the current directory, use &quot;.&quot; as in:</p> <p>&quot;$g-&gt;copy_out&quot; /home .</p> <p>Wildcards cannot be used.</p> </dd> 
<dt>$g-&gt;copy_size ($src, $dest, $size);</dt> 
<dd>This command copies exactly &quot;size&quot; bytes from one source device or file &quot;src&quot; to another destination device or file &quot;dest&quot;. <p>Note this will fail if the source is too short or if the destination is not large enough.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;copy_device_to_device&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;cp ($src, $dest);</dt> 
<dd>This copies a file from &quot;src&quot; to &quot;dest&quot; where &quot;dest&quot; is either a destination filename or destination directory.</dd> 
<dt>$g-&gt;cp_a ($src, $dest);</dt> 
<dd>This copies a file or directory from &quot;src&quot; to &quot;dest&quot; recursively using the &quot;cp -a&quot; command.</dd> 
<dt>$g-&gt;cp_r ($src, $dest);</dt> 
<dd>This copies a file or directory from &quot;src&quot; to &quot;dest&quot; recursively using the &quot;cp -rP&quot; command. <p>Most users should use &quot;$g-&gt;cp_a&quot; instead. This command is useful when you don't want to preserve permissions, because the target filesystem does not support it (primarily when writing to DOS FAT filesystems).</p> </dd> 
<dt>$g-&gt;cpio_out ($directory, $cpiofile [, format =&gt; $format]);</dt> 
<dd>This command packs the contents of <i>directory</i> and downloads it to local file &quot;cpiofile&quot;. <p>The optional &quot;format&quot; parameter can be used to select the format. Only the following formats are currently permitted:</p> </dd>
</dl> <dl> 
<dt>&quot;newc&quot;</dt> 
<dd>New (SVR4) portable format. This format happens to be compatible with the cpio-like format used by the Linux kernel for initramfs. <p>This is the default format.</p> </dd> 
<dt>&quot;crc&quot;</dt> 
<dd>New (SVR4) portable format with a checksum.</dd>
</dl> 
<dl> 
<dt>$g-&gt;cryptsetup_close ($device);</dt> 
<dd>This closes an encrypted device that was created earlier by &quot;$g-&gt;cryptsetup_open&quot;. The &quot;device&quot; parameter must be the name of the mapping device (ie. <i>/dev/mapper/mapname</i>) and <i>not</i> the name of the underlying block device. <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;cryptsetup_open ($device, $key, $mapname [, readonly =&gt; $readonly] [, crypttype =&gt; $crypttype] [, cipher =&gt; $cipher]);</dt> 
<dd>This command opens a block device which has been encrypted according to the Linux Unified Key Setup (LUKS) standard, Windows BitLocker, or some other types. <p>&quot;device&quot; is the encrypted block device or partition.</p> <p>The caller must supply one of the keys associated with the encrypted block device, in the &quot;key&quot; parameter.</p> <p>This creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively.</p> <p>&quot;mapname&quot; cannot be &quot;control&quot; because that name is reserved by device-mapper.</p> <p>If the optional &quot;crypttype&quot; parameter is not present then libguestfs tries to guess the correct type (for example LUKS or BitLocker). However you can override this by specifying one of the following types:</p> </dd>
</dl> <dl> 
<dt>&quot;luks&quot;</dt> 
<dd>A Linux LUKS device.</dd> 
<dt>&quot;bitlk&quot;</dt> 
<dd>A Windows BitLocker device.</dd>
</dl> <p>The optional &quot;readonly&quot; flag, if set to true, creates a read-only mapping.</p>
<p>The optional &quot;cipher&quot; parameter allows specifying which cipher to use.</p>
<p>If this block device contains LVM volume groups, then calling &quot;$g-&gt;lvm_scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p>
<p>Use &quot;$g-&gt;list_dm_devices&quot; to list all device mapper devices.</p>
<p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;dd ($src, $dest);</dt> 
<dd>This command copies from one source device or file &quot;src&quot; to another destination device or file &quot;dest&quot;. Normally you would use this to copy to or from a device or partition, for example to duplicate a filesystem. <p>If the destination is a device, it must be as large or larger than the source file or device, otherwise the copy will fail. This command cannot do partial copies (see &quot;$g-&gt;copy_device_to_device&quot;).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;copy_device_to_device&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$index = $g-&gt;device_index ($device);</dt> 
<dd>This function takes a device name (eg. &quot;/dev/sdb&quot;) and returns the index of the device in the list of devices. <p>Index numbers start from 0. The named device must exist, for example as a string returned from &quot;$g-&gt;list_devices&quot;.</p> <p>See also &quot;$g-&gt;list_devices&quot;, &quot;$g-&gt;part_to_dev&quot;, &quot;$g-&gt;device_name&quot;.</p> </dd> 
<dt>$name = $g-&gt;device_name ($index);</dt> 
<dd>This function takes a device index and returns the device name. For example index 0 will return the string &quot;/dev/sda&quot;. <p>The drive index must have been added to the handle.</p> <p>See also &quot;$g-&gt;list_devices&quot;, &quot;$g-&gt;part_to_dev&quot;, &quot;$g-&gt;device_index&quot;.</p> </dd> 
<dt>$output = $g-&gt;df ();</dt> 
<dd>This command runs the <b><a href="/docs/linux/man/1-df/">df</a></b>(1) command to report disk space used. <p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string. Use &quot;$g-&gt;statvfs&quot; from programs.</p> </dd> 
<dt>$output = $g-&gt;df_h ();</dt> 
<dd>This command runs the &quot;df -h&quot; command to report disk space used in human-readable format. <p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string. Use &quot;$g-&gt;statvfs&quot; from programs.</p> </dd> 
<dt>$g-&gt;disk_create ($filename, $format, $size [, backingfile =&gt; $backingfile] [, backingformat =&gt; $backingformat] [, preallocation =&gt; $preallocation] [, compat =&gt; $compat] [, clustersize =&gt; $clustersize]);</dt> 
<dd>Create a blank disk image called <i>filename</i> (a host file) with format &quot;format&quot; (usually &quot;raw&quot; or &quot;qcow2&quot;). The size is &quot;size&quot; bytes. <p>If used with the optional &quot;backingfile&quot; parameter, then a snapshot is created on top of the backing file. In this case, &quot;size&quot; must be passed as -1. The size of the snapshot is the same as the size of the backing file, which is discovered automatically. You are encouraged to also pass &quot;backingformat&quot; to describe the format of &quot;backingfile&quot;.</p> <p>If <i>filename</i> refers to a block device, then the device is formatted. The &quot;size&quot; is ignored since block devices have an intrinsic size.</p> <p>The other optional parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;preallocation&quot;</dt> 
<dd>If format is &quot;raw&quot;, then this can be either &quot;off&quot; (or &quot;sparse&quot;) or &quot;full&quot; to create a sparse or fully allocated file respectively. The default is &quot;off&quot;. <p>If format is &quot;qcow2&quot;, then this can be &quot;off&quot; (or &quot;sparse&quot;), &quot;metadata&quot; or &quot;full&quot;. Preallocating metadata can be faster when doing lots of writes, but uses more space. The default is &quot;off&quot;.</p> </dd> 
<dt>&quot;compat&quot;</dt> 
<dd>&quot;qcow2&quot; only: Pass the string 1.1 to use the advanced qcow2 format supported by qemu ≥ 1.1.</dd> 
<dt>&quot;clustersize&quot;</dt> 
<dd>&quot;qcow2&quot; only: Change the qcow2 cluster size. The default is 65536 (bytes) and this setting may be any power of two between 512 and 2097152.</dd>
</dl> <p>Note that this call does not add the new disk to the handle. You may need to call &quot;$g-&gt;add_drive_opts&quot; separately.</p> <dl> 
<dt>$format = $g-&gt;disk_format ($filename);</dt> 
<dd>Detect and return the format of the disk image called <i>filename</i>. <i>filename</i> can also be a host device, etc. If the format of the image could not be detected, then &quot;unknown&quot; is returned. <p>Note that detecting the disk format can be insecure under some circumstances. See &quot;CVE-2010-3851&quot; in <b>guestfs</b>(3).</p> <p>See also: &quot;DISK IMAGE FORMATS&quot; in <b>guestfs</b>(3)</p> </dd> 
<dt>$backingfile = $g-&gt;disk_has_backing_file ($filename);</dt> 
<dd>Detect and return whether the disk image <i>filename</i> has a backing file. <p>Note that detecting disk features can be insecure under some circumstances. See &quot;CVE-2010-3851&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$size = $g-&gt;disk_virtual_size ($filename);</dt> 
<dd>Detect and return the virtual size in bytes of the disk image called <i>filename</i>. <p>Note that detecting disk features can be insecure under some circumstances. See &quot;CVE-2010-3851&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$kmsgs = $g-&gt;dmesg ();</dt> 
<dd>This returns the kernel messages (<b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) output) from the guest kernel. This is sometimes useful for extended debugging of problems. <p>Another way to get the same information is to enable verbose messages with &quot;$g-&gt;set_verbose&quot; or by setting the environment variable &quot;LIBGUESTFS_DEBUG=1&quot; before running the program.</p> </dd> 
<dt>$g-&gt;download ($remotefilename, $filename);</dt> 
<dd>Download file <i>remotefilename</i> and save it as <i>filename</i> on the local machine. <p><i>filename</i> can also be a named pipe.</p> <p>See also &quot;$g-&gt;upload&quot;, &quot;$g-&gt;cat&quot;.</p> </dd> 
<dt>$g-&gt;download_blocks ($device, $start, $stop, $filename [, unallocated =&gt; $unallocated]);</dt> 
<dd>Download the data units from <i>start</i> address to <i>stop</i> from the disk partition (eg. <i>/dev/sda1</i>) and save them as <i>filename</i> on the local machine. <p>The use of this API on sparse disk image formats such as QCOW, may result in large zero-filled files downloaded on the host.</p> <p>The size of a data unit varies across filesystem implementations. On NTFS filesystems data units are referred as clusters while on ExtX ones they are referred as fragments.</p> <p>If the optional &quot;unallocated&quot; flag is true (default is false), only the unallocated blocks will be extracted. This is useful to detect hidden data or to retrieve deleted files which data units have not been overwritten yet.</p> <p>This function depends on the feature &quot;sleuthkit&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;download_inode ($device, $inode, $filename);</dt> 
<dd>Download a file given its inode from the disk partition (eg. <i>/dev/sda1</i>) and save it as <i>filename</i> on the local machine. <p>It is not required to mount the disk to run this command.</p> <p>The command is capable of downloading deleted or inaccessible files.</p> <p>This function depends on the feature &quot;sleuthkit&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;download_offset ($remotefilename, $filename, $offset, $size);</dt> 
<dd>Download file <i>remotefilename</i> and save it as <i>filename</i> on the local machine. <p><i>remotefilename</i> is read for &quot;size&quot; bytes starting at &quot;offset&quot; (this region must be within the file or device).</p> <p>Note that there is no limit on the amount of data that can be downloaded with this call, unlike with &quot;$g-&gt;pread&quot;, and this call always reads the full amount unless an error occurs.</p> <p>See also &quot;$g-&gt;download&quot;, &quot;$g-&gt;pread&quot;.</p> </dd> 
<dt>$g-&gt;drop_caches ($whattodrop);</dt> 
<dd>This instructs the guest kernel to drop its page cache, and/or dentries and inode caches. The parameter &quot;whattodrop&quot; tells the kernel what precisely to drop, see &lt;https://linux-mm.org/Drop_Caches&gt; <p>Setting &quot;whattodrop&quot; to 3 should drop everything.</p> <p>This automatically calls <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) before the operation, so that the maximum guest memory is freed.</p> </dd> 
<dt>$sizekb = $g-&gt;du ($path);</dt> 
<dd>This command runs the &quot;du -s&quot; command to estimate file space usage for &quot;path&quot;. <p>&quot;path&quot; can be a file or a directory. If &quot;path&quot; is a directory then the estimate includes the contents of the directory and all subdirectories (recursively).</p> <p>The result is the estimated size in <i>kilobytes</i> (ie. units of 1024 bytes).</p> </dd> 
<dt>$g-&gt;e2fsck ($device [, correct =&gt; $correct] [, forceall =&gt; $forceall] [, forceno =&gt; $forceno]);</dt> 
<dd>This runs the ext2/ext3 filesystem checker on &quot;device&quot;. It can take the following optional arguments:</dd>
</dl> <dl> 
<dt>&quot;correct&quot;</dt> 
<dd>Automatically repair the file system. This option will cause e2fsck to automatically fix any filesystem problems that can be safely fixed without human intervention. <p>This option may not be specified at the same time as the &quot;forceall&quot; or &quot;forceno&quot; options.</p> </dd> 
<dt>&quot;forceall&quot;</dt> 
<dd>Assume an answer of ‘yes’ to all questions; allows e2fsck to be used non-interactively. <p>This option may not be specified at the same time as the &quot;correct&quot; or &quot;forceno&quot; options.</p> </dd> 
<dt>&quot;forceno&quot;</dt> 
<dd>Open the filesystem readonly and assume an answer of ‘no’ to all questions; allows e2fsck to be used non-interactively. <p>This option may not be specified at the same time as the &quot;correct&quot; or &quot;forceall&quot; options.</p> </dd>
</dl> 
<dl> 
<dt>$g-&gt;e2fsck_f ($device);</dt> 
<dd>This runs &quot;e2fsck -p -f device&quot;, ie. runs the ext2/ext3 filesystem checker on &quot;device&quot;, noninteractively (<i>-p</i>), even if the filesystem appears to be clean (<i>-f</i>). <p><i>This function is deprecated.</i> In new code, use the &quot;e2fsck&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$output = $g-&gt;echo_daemon (\@words);</dt> 
<dd>This command concatenates the list of &quot;words&quot; passed with single spaces between them and returns the resulting string. <p>You can use this command to test the connection through to the daemon.</p> <p>See also &quot;$g-&gt;ping_daemon&quot;.</p> </dd> 
<dt>@lines = $g-&gt;egrep ($regex, $path);</dt> 
<dd>This calls the external <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@lines = $g-&gt;egrepi ($regex, $path);</dt> 
<dd>This calls the external &quot;egrep -i&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$equality = $g-&gt;equal ($file1, $file2);</dt> 
<dd>This compares the two files <i>file1</i> and <i>file2</i> and returns true if their content is exactly equal, or false otherwise. <p>The external <b><a href="/docs/linux/man/1-cmp/">cmp</a></b>(1) program is used for the comparison.</p> </dd> 
<dt>$existsflag = $g-&gt;exists ($path);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a file, directory (or anything) with the given &quot;path&quot; name. <p>See also &quot;$g-&gt;is_file&quot;, &quot;$g-&gt;is_dir&quot;, &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$g-&gt;extlinux ($directory);</dt> 
<dd>Install the SYSLINUX bootloader on the device mounted at <i>directory</i>. Unlike &quot;$g-&gt;syslinux&quot; which requires a FAT filesystem, this can be used on an ext2/3/4 or btrfs filesystem. <p>The <i>directory</i> parameter can be either a mountpoint, or a directory within the mountpoint.</p> <p>You also have to mark the partition as &quot;active&quot; (&quot;$g-&gt;part_set_bootable&quot;) and a Master Boot Record must be installed (eg. using &quot;$g-&gt;pwrite_device&quot;) on the first sector of the whole disk. The SYSLINUX package comes with some suitable Master Boot Records. See the <b><a href="/docs/linux/man/1-extlinux/">extlinux</a></b>(1) man page for further information.</p> <p>Additional configuration can be supplied to SYSLINUX by placing a file called <i>extlinux.conf</i> on the filesystem under <i>directory</i>. For further information about the contents of this file, see <b><a href="/docs/linux/man/1-extlinux/">extlinux</a></b>(1).</p> <p>See also &quot;$g-&gt;syslinux&quot;.</p> <p>This function depends on the feature &quot;extlinux&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;f2fs_expand ($device);</dt> 
<dd>This expands a f2fs filesystem to match the size of the underlying device. <p>This function depends on the feature &quot;f2fs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;fallocate ($path, $len);</dt> 
<dd>This command preallocates a file (containing zero bytes) named &quot;path&quot; of size &quot;len&quot; bytes. If the file exists already, it is overwritten. <p>Do not confuse this with the guestfish-specific &quot;alloc&quot; command which allocates a file in the host and attaches it as a device.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;fallocate64&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;fallocate64 ($path, $len);</dt> 
<dd>This command preallocates a file (containing zero bytes) named &quot;path&quot; of size &quot;len&quot; bytes. If the file exists already, it is overwritten. <p>Note that this call allocates disk blocks for the file. To create a sparse file use &quot;$g-&gt;truncate_size&quot; instead.</p> <p>The deprecated call &quot;$g-&gt;fallocate&quot; does the same, but owing to an oversight it only allowed 30 bit lengths to be specified, effectively limiting the maximum size of files created through that call to 1GB.</p> <p>Do not confuse this with the guestfish-specific &quot;alloc&quot; and &quot;sparse&quot; commands which create a file in the host and attach it as a device.</p> </dd> 
<dt>$isavailable = $g-&gt;feature_available (\@groups);</dt> 
<dd>This is the same as &quot;$g-&gt;available&quot;, but unlike that call it returns a simple true/false boolean result, instead of throwing an exception if a feature is not found. For other documentation see &quot;$g-&gt;available&quot;.</dd> 
<dt>@lines = $g-&gt;fgrep ($pattern, $path);</dt> 
<dd>This calls the external <b><a href="/docs/linux/man/1-fgrep/">fgrep</a></b>(1) program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@lines = $g-&gt;fgrepi ($pattern, $path);</dt> 
<dd>This calls the external &quot;fgrep -i&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$description = $g-&gt;file ($path);</dt> 
<dd>This call uses the standard <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command to determine the type or contents of the file. <p>This call will also transparently look inside various types of compressed file.</p> <p>The filename is not prepended to the output (like the file command <i>-b</i> option).</p> <p>The output depends on the output of the underlying <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command and it can change in future in ways beyond our control. In other words, the output is not guaranteed by the ABI.</p> <p>See also: <b><a href="/docs/linux/man/1-file/">file</a></b>(1), &quot;$g-&gt;vfs_type&quot;, &quot;$g-&gt;lstat&quot;, &quot;$g-&gt;is_file&quot;, &quot;$g-&gt;is_blockdev&quot; (etc), &quot;$g-&gt;is_zero&quot;.</p> </dd> 
<dt>$arch = $g-&gt;file_architecture ($filename);</dt> 
<dd>This detects the architecture of the binary <i>filename</i>, and returns it if known. <p>Currently defined architectures are:</p> </dd>
</dl> <dl> 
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
</dl> <p>Libguestfs may return other architecture strings in future.</p>
<p>The function works on at least the following types of files:</p>
<ul> <li>many types of Un*x and Linux binary</li> <li>many types of Un*x and Linux shared library</li> <li>Windows Win32 and Win64 binaries</li> <li>Windows Win32 and Win64 DLLs <p>Win32 binaries and DLLs return &quot;i386&quot;.</p> <p>Win64 binaries and DLLs return &quot;x86_64&quot;.</p> </li> <li>Linux kernel modules</li> <li>Linux new-style initrd images</li> <li>some non-x86 Linux vmlinuz kernels</li>
</ul> <p>What it can't do currently:</p>
<ul> <li>static libraries (libfoo.a)</li> <li>Linux old-style initrd as compressed ext2 filesystem (RHEL 3)</li> <li>x86 Linux vmlinuz kernels <p>x86 vmlinuz images (bzImage format) consist of a mix of 16-, 32- and compressed code, and are horribly hard to unpack. If you want to find the architecture of a kernel, use the architecture of the associated initrd or kernel module(s) instead.</p> </li>
</ul> 
<dl> 
<dt>$size = $g-&gt;filesize ($file);</dt> 
<dd>This command returns the size of <i>file</i> in bytes. <p>To get other stats about a file, use &quot;$g-&gt;stat&quot;, &quot;$g-&gt;lstat&quot;, &quot;$g-&gt;is_dir&quot;, &quot;$g-&gt;is_file&quot; etc. To get the size of block devices, use &quot;$g-&gt;blockdev_getsize64&quot;.</p> </dd> 
<dt>$fsavail = $g-&gt;filesystem_available ($filesystem);</dt> 
<dd>Check whether libguestfs supports the named filesystem. The argument &quot;filesystem&quot; is a filesystem name, such as &quot;ext3&quot;. <p>You must call &quot;$g-&gt;launch&quot; before using this command.</p> <p>This is mainly useful as a negative test. If this returns true, it doesn't mean that a particular filesystem can be created or mounted, since filesystems can fail for other reasons such as it being a later version of the filesystem, or having incompatible features, or lacking the right mkfs.&lt;<i>fs</i>&gt; tool.</p> <p>See also &quot;$g-&gt;available&quot;, &quot;$g-&gt;feature_available&quot;, &quot;AVAILABILITY&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@dirents = $g-&gt;filesystem_walk ($device);</dt> 
<dd>Walk through the internal structures of a disk partition (eg. <i>/dev/sda1</i>) in order to return a list of all the files and directories stored within. <p>It is not necessary to mount the disk partition to run this command.</p> <p>All entries in the filesystem are returned. This function can list deleted or unaccessible files. The entries are <i>not</i> sorted.</p> <p>The &quot;tsk_dirent&quot; structure contains the following fields.</p> </dd>
</dl> <dl> 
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
</dl> <p>The &quot;tsk_type&quot; field will contain one of the following characters:</p>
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
</dl> <p>This function depends on the feature &quot;libtsk&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;fill ($c, $len, $path);</dt> 
<dd>This command creates a new file called &quot;path&quot;. The initial content of the file is &quot;len&quot; octets of &quot;c&quot;, where &quot;c&quot; must be a number in the range &quot;[0..255]&quot;. <p>To fill a file with zero bytes (sparsely), it is much more efficient to use &quot;$g-&gt;truncate_size&quot;. To create a file with a pattern of repeating bytes use &quot;$g-&gt;fill_pattern&quot;.</p> </dd> 
<dt>$g-&gt;fill_dir ($dir, $nr);</dt> 
<dd>This function, useful for testing filesystems, creates &quot;nr&quot; empty files in the directory &quot;dir&quot; with names 00000000 through &quot;nr-1&quot; (ie. each file name is 8 digits long padded with zeroes).</dd> 
<dt>$g-&gt;fill_pattern ($pattern, $len, $path);</dt> 
<dd>This function is like &quot;$g-&gt;fill&quot; except that it creates a new file of length &quot;len&quot; containing the repeating pattern of bytes in &quot;pattern&quot;. The pattern is truncated if necessary to ensure the length of the file is exactly &quot;len&quot; bytes.</dd> 
<dt>@names = $g-&gt;find ($directory);</dt> 
<dd>This command lists out all files and directories, recursively, starting at <i>directory</i>. It is essentially equivalent to running the shell command &quot;find directory -print&quot; but some post-processing happens on the output, described below. <p>This returns a list of strings <i>without any prefix</i>. Thus if the directory structure was:</p>  <pre> /tmp/a
 /tmp/b
 /tmp/c/d
    </pre> <p>then the returned list from &quot;$g-&gt;find&quot; <i>/tmp</i> would be 4 elements:</p>  <pre> a
 b
 c
 c/d
    </pre> <p>If <i>directory</i> is not a directory, then this command returns an error.</p> <p>The returned list is sorted.</p> </dd> 
<dt>$g-&gt;find0 ($directory, $files);</dt> 
<dd>This command lists out all files and directories, recursively, starting at <i>directory</i>, placing the resulting list in the external file called <i>files</i>. <p>This command works the same way as &quot;$g-&gt;find&quot; with the following exceptions:</p> </dd>
</dl> <ul> <li>The resulting list is written to an external file.</li> <li>Items (filenames) in the result are separated by &quot;\0&quot; characters. See <b><a href="/docs/linux/man/1-find/">find</a></b>(1) option <i>-print0</i>.</li> <li>The result list is not sorted.</li>
</ul> 
<dl> 
<dt>@dirents = $g-&gt;find_inode ($device, $inode);</dt> 
<dd>Searches all the entries associated with the given inode. <p>For each entry, a &quot;tsk_dirent&quot; structure is returned. See &quot;filesystem_walk&quot; for more information about &quot;tsk_dirent&quot; structures.</p> <p>This function depends on the feature &quot;libtsk&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$device = $g-&gt;findfs_label ($label);</dt> 
<dd>This command searches the filesystems and returns the one which has the given label. An error is returned if no such filesystem can be found. <p>To find the label of a filesystem, use &quot;$g-&gt;vfs_label&quot;.</p> </dd> 
<dt>$device = $g-&gt;findfs_partlabel ($label);</dt> 
<dd>This command searches the partitions and returns the one which has the given label. An error is returned if no such partition can be found. <p>To find the label of a partition, use &quot;$g-&gt;blkid&quot; (&quot;PART_ENTRY_NAME&quot;).</p> </dd> 
<dt>$device = $g-&gt;findfs_partuuid ($uuid);</dt> 
<dd>This command searches the partitions and returns the one which has the given partition UUID. An error is returned if no such partition can be found. <p>To find the UUID of a partition, use &quot;$g-&gt;blkid&quot; (&quot;PART_ENTRY_UUID&quot;).</p> </dd> 
<dt>$device = $g-&gt;findfs_uuid ($uuid);</dt> 
<dd>This command searches the filesystems and returns the one which has the given UUID. An error is returned if no such filesystem can be found. <p>To find the UUID of a filesystem, use &quot;$g-&gt;vfs_uuid&quot;.</p> </dd> 
<dt>$status = $g-&gt;fsck ($fstype, $device);</dt> 
<dd>This runs the filesystem checker (fsck) on &quot;device&quot; which should have filesystem type &quot;fstype&quot;. <p>The returned integer is the status. See <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) for the list of status codes from &quot;fsck&quot;.</p> <p>Notes:</p> </dd>
</dl> <ul> <li>Multiple status codes can be summed together.</li> <li>A non-zero return code can mean &quot;success&quot;, for example if errors have been corrected on the filesystem.</li> <li>Checking or repairing NTFS volumes is not supported (by linux-ntfs).</li>
</ul> <p>This command is entirely equivalent to running &quot;fsck -a -t fstype device&quot;.</p> <dl> 
<dt>$g-&gt;fstrim ($mountpoint [, offset =&gt; $offset] [, length =&gt; $length] [, minimumfreeextent =&gt; $minimumfreeextent]);</dt> 
<dd>Trim the free space in the filesystem mounted on &quot;mountpoint&quot;. The filesystem must be mounted read-write. <p>The filesystem contents are not affected, but any free space in the filesystem is &quot;trimmed&quot;, that is, given back to the host device, thus making disk images more sparse, allowing unused space in qcow2 files to be reused, etc.</p> <p>This operation requires support in libguestfs, the mounted filesystem, the host filesystem, qemu and the host kernel. If this support isn't present it may give an error or even appear to run but do nothing.</p> <p>In the case where the kernel vfs driver does not support trimming, this call will fail with errno set to &quot;ENOTSUP&quot;. Currently this happens when trying to trim FAT filesystems.</p> <p>See also &quot;$g-&gt;zero_free_space&quot;. That is a slightly different operation that turns free space in the filesystem into zeroes. It is valid to call &quot;$g-&gt;fstrim&quot; either instead of, or after calling &quot;$g-&gt;zero_free_space&quot;.</p> <p>This function depends on the feature &quot;fstrim&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$append = $g-&gt;get_append ();</dt> 
<dd>Return the additional kernel options which are added to the libguestfs appliance kernel command line. <p>If &quot;NULL&quot; then no options are added.</p> </dd> 
<dt>$backend = $g-&gt;get_attach_method ();</dt> 
<dd>Return the current backend. <p>See &quot;$g-&gt;set_backend&quot; and &quot;BACKEND&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;get_backend&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$autosync = $g-&gt;get_autosync ();</dt> 
<dd>Get the autosync flag.</dd> 
<dt>$backend = $g-&gt;get_backend ();</dt> 
<dd>Return the current backend. <p>This handle property was previously called the &quot;attach method&quot;.</p> <p>See &quot;$g-&gt;set_backend&quot; and &quot;BACKEND&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$val = $g-&gt;get_backend_setting ($name);</dt> 
<dd>Find a backend setting string which is either &quot;name&quot; or begins with &quot;name=&quot;. If &quot;name&quot;, this returns the string &quot;1&quot;. If &quot;name=&quot;, this returns the part after the equals sign (which may be an empty string). <p>If no such setting is found, this function throws an error. The errno (see &quot;$g-&gt;last_errno&quot;) will be &quot;ESRCH&quot; in this case.</p> <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@settings = $g-&gt;get_backend_settings ();</dt> 
<dd>Return the current backend settings. <p>This call returns all backend settings strings. If you want to find a single backend setting, see &quot;$g-&gt;get_backend_setting&quot;.</p> <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$cachedir = $g-&gt;get_cachedir ();</dt> 
<dd>Get the directory used by the handle to store the appliance cache.</dd> 
<dt>$direct = $g-&gt;get_direct ();</dt> 
<dd>Return the direct appliance mode flag. <p><i>This function is deprecated.</i> In new code, use the &quot;internal_get_console_socket&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$attrs = $g-&gt;get_e2attrs ($file);</dt> 
<dd>This returns the file attributes associated with <i>file</i>. <p>The attributes are a set of bits associated with each inode which affect the behaviour of the file. The attributes are returned as a string of letters (described below). The string may be empty, indicating that no file attributes are set for this file.</p> <p>These attributes are only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p> <p>The characters (file attributes) in the returned string are currently:</p> </dd>
</dl> <dl> 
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
</dl> <p>More file attributes may be added to this list later. Not all file attributes may be set for all kinds of files. For detailed information, consult the <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) man page.</p>
<p>See also &quot;$g-&gt;set_e2attrs&quot;.</p>
<p>Don't confuse these attributes with extended attributes (see &quot;$g-&gt;getxattr&quot;).</p> <dl> 
<dt>$generation = $g-&gt;get_e2generation ($file);</dt> 
<dd>This returns the ext2 file generation of a file. The generation (which used to be called the &quot;version&quot;) is a number associated with an inode. This is most commonly used by NFS servers. <p>The generation is only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p> <p>See &quot;$g-&gt;set_e2generation&quot;.</p> </dd> 
<dt>$label = $g-&gt;get_e2label ($device);</dt> 
<dd>This returns the ext2/3/4 filesystem label of the filesystem on &quot;device&quot;. <p><i>This function is deprecated.</i> In new code, use the &quot;vfs_label&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$uuid = $g-&gt;get_e2uuid ($device);</dt> 
<dd>This returns the ext2/3/4 filesystem UUID of the filesystem on &quot;device&quot;. <p><i>This function is deprecated.</i> In new code, use the &quot;vfs_uuid&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$hv = $g-&gt;get_hv ();</dt> 
<dd>Return the current hypervisor binary. <p>If it wasn't set already, then this will return the default qemu binary name.</p> <p>For some backends this may return an error if called before launch since it may not be possible to get the default hypervisor before the appliance is launched.</p> </dd> 
<dt>$identifier = $g-&gt;get_identifier ();</dt> 
<dd>Get the handle identifier. See &quot;$g-&gt;set_identifier&quot;.</dd> 
<dt>$challenge = $g-&gt;get_libvirt_requested_credential_challenge ($index);</dt> 
<dd>Get the challenge (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a challenge, this returns the empty string &quot;&quot;. <p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> </dd> 
<dt>$defresult = $g-&gt;get_libvirt_requested_credential_defresult ($index);</dt> 
<dd>Get the default result (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a default result, this returns the empty string &quot;&quot;. <p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> </dd> 
<dt>$prompt = $g-&gt;get_libvirt_requested_credential_prompt ($index);</dt> 
<dd>Get the prompt (provided by libvirt) for the &quot;index&quot;'th requested credential. If libvirt did not provide a prompt, this returns the empty string &quot;&quot;. <p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> </dd> 
<dt>@creds = $g-&gt;get_libvirt_requested_credentials ();</dt> 
<dd>This should only be called during the event callback for events of type &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;. <p>Return the list of credentials requested by libvirt. Possible values are a subset of the strings provided when you called &quot;$g-&gt;set_libvirt_supported_credentials&quot;.</p> <p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> </dd> 
<dt>$memsize = $g-&gt;get_memsize ();</dt> 
<dd>This gets the memory size in megabytes allocated to the hypervisor. <p>If &quot;$g-&gt;set_memsize&quot; was not called on this handle, and if &quot;LIBGUESTFS_MEMSIZE&quot; was not set, then this returns the compiled-in default value for memsize.</p> <p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p> </dd> 
<dt>$network = $g-&gt;get_network ();</dt> 
<dd>This returns the enable network flag.</dd> 
<dt>$path = $g-&gt;get_path ();</dt> 
<dd>Return the current search path. <p>This is always non-NULL. If it wasn't set already, then this will return the default path.</p> </dd> 
<dt>$pgroup = $g-&gt;get_pgroup ();</dt> 
<dd>This returns the process group flag.</dd> 
<dt>$pid = $g-&gt;get_pid ();</dt> 
<dd>Return the process ID of the hypervisor. If there is no hypervisor running, then this will return an error. <p>This is an internal call used for debugging and testing.</p> </dd> 
<dt>$program = $g-&gt;get_program ();</dt> 
<dd>Get the program name. See &quot;$g-&gt;set_program&quot;.</dd> 
<dt>$hv = $g-&gt;get_qemu ();</dt> 
<dd>Return the current hypervisor binary (usually qemu). <p>This is always non-NULL. If it wasn't set already, then this will return the default qemu binary name.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;get_hv&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$recoveryproc = $g-&gt;get_recovery_proc ();</dt> 
<dd>Return the recovery process enabled flag.</dd> 
<dt>$selinux = $g-&gt;get_selinux ();</dt> 
<dd>This returns the current setting of the selinux flag which is passed to the appliance at boot time. See &quot;$g-&gt;set_selinux&quot;. <p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;selinux_relabel&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$smp = $g-&gt;get_smp ();</dt> 
<dd>This returns the number of virtual CPUs assigned to the appliance.</dd> 
<dt>$sockdir = $g-&gt;get_sockdir ();</dt> 
<dd>Get the directory used by the handle to store temporary socket and PID files. <p>This is different from &quot;$g-&gt;get_tmpdir&quot;, as we need shorter paths for sockets (due to the limited buffers of filenames for UNIX sockets), and &quot;$g-&gt;get_tmpdir&quot; may be too long for them. Furthermore, sockets and PID files must be accessible to such background services started by libguestfs that may not have permission to access the temporary directory returned by &quot;$g-&gt;get_tmpdir&quot;.</p> <p>The environment variable &quot;XDG_RUNTIME_DIR&quot; controls the default value: If &quot;XDG_RUNTIME_DIR&quot; is set, then that is the default. Else <i>/tmp</i> is the default.</p> </dd> 
<dt>$state = $g-&gt;get_state ();</dt> 
<dd>This returns the current state as an opaque integer. This is only useful for printing debug and internal error messages. <p>For more information on states, see <b>guestfs</b>(3).</p> </dd> 
<dt>$tmpdir = $g-&gt;get_tmpdir ();</dt> 
<dd>Get the directory used by the handle to store temporary files.</dd> 
<dt>$trace = $g-&gt;get_trace ();</dt> 
<dd>Return the command trace flag.</dd> 
<dt>$mask = $g-&gt;get_umask ();</dt> 
<dd>Return the current umask. By default the umask is 022 unless it has been set by calling &quot;$g-&gt;umask&quot;.</dd> 
<dt>$verbose = $g-&gt;get_verbose ();</dt> 
<dd>This returns the verbose messages flag.</dd> 
<dt>$context = $g-&gt;getcon ();</dt> 
<dd>This gets the SELinux security context of the daemon. <p>See the documentation about SELINUX in <b>guestfs</b>(3), and &quot;$g-&gt;setcon&quot;</p> <p>This function depends on the feature &quot;selinux&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;selinux_relabel&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$xattr = $g-&gt;getxattr ($path, $name);</dt> 
<dd>Get a single extended attribute from file &quot;path&quot; named &quot;name&quot;. This call follows symlinks. If you want to lookup an extended attribute for the symlink itself, use &quot;$g-&gt;lgetxattr&quot;. <p>Normally it is better to get all extended attributes from a file in one go by calling &quot;$g-&gt;getxattrs&quot;. However some Linux filesystem implementations are buggy and do not provide a way to list out attributes. For these filesystems (notably ntfs-3g) you have to know the names of the extended attributes you want in advance and call this function.</p> <p>Extended attribute values are blobs of binary data. If there is no extended attribute named &quot;name&quot;, this returns an error.</p> <p>See also: &quot;$g-&gt;getxattrs&quot;, &quot;$g-&gt;lgetxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p> <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@xattrs = $g-&gt;getxattrs ($path);</dt> 
<dd>This call lists the extended attributes of the file or directory &quot;path&quot;. <p>At the system call level, this is a combination of the <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2) and <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) calls.</p> <p>See also: &quot;$g-&gt;lgetxattrs&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p> <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@paths = $g-&gt;glob_expand ($pattern [, directoryslash =&gt; $directoryslash]);</dt> 
<dd>This command searches for all the pathnames matching &quot;pattern&quot; according to the wildcard expansion rules used by the shell. <p>If no paths match, then this returns an empty list (note: not an error).</p> <p>It is just a wrapper around the C <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) function with flags &quot;GLOB_MARK|GLOB_BRACE&quot;. See that manual page for more details.</p> <p>&quot;directoryslash&quot; controls whether use the &quot;GLOB_MARK&quot; flag for <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3), and it defaults to true. It can be explicitly set as off to return no trailing slashes in filenames of directories.</p> <p>Notice that there is no equivalent command for expanding a device name (eg. <i>/dev/sd*</i>). Use &quot;$g-&gt;list_devices&quot;, &quot;$g-&gt;list_partitions&quot; etc functions instead.</p> </dd> 
<dt>@paths = $g-&gt;glob_expand_opts ($pattern [, directoryslash =&gt; $directoryslash]);</dt> 
<dd>This is an alias of &quot;glob_expand&quot;.</dd> 
<dt>@lines = $g-&gt;grep ($regex, $path [, extended =&gt; $extended] [, fixed =&gt; $fixed] [, insensitive =&gt; $insensitive] [, compressed =&gt; $compressed]);</dt> 
<dd>This calls the external <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) program and returns the matching lines. <p>The optional flags are:</p> </dd>
</dl> <dl> 
<dt>&quot;extended&quot;</dt> 
<dd>Use extended regular expressions. This is the same as using the <i>-E</i> flag.</dd> 
<dt>&quot;fixed&quot;</dt> 
<dd>Match fixed (don't use regular expressions). This is the same as using the <i>-F</i> flag.</dd> 
<dt>&quot;insensitive&quot;</dt> 
<dd>Match case-insensitive. This is the same as using the <i>-i</i> flag.</dd> 
<dt>&quot;compressed&quot;</dt> 
<dd>Use <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) instead of <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1). This allows the input to be compress- or gzip-compressed.</dd>
</dl> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <dl> 
<dt>@lines = $g-&gt;grep_opts ($regex, $path [, extended =&gt; $extended] [, fixed =&gt; $fixed] [, insensitive =&gt; $insensitive] [, compressed =&gt; $compressed]);</dt> 
<dd>This is an alias of &quot;grep&quot;.</dd> 
<dt>@lines = $g-&gt;grepi ($regex, $path);</dt> 
<dd>This calls the external &quot;grep -i&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;grub_install ($root, $device);</dt> 
<dd>This command installs GRUB 1 (the Grand Unified Bootloader) on &quot;device&quot;, with the root directory being &quot;root&quot;. <p>Notes:</p> </dd>
</dl> <ul> <li>There is currently no way in the API to install grub2, which is used by most modern Linux guests. It is possible to run the grub2 command from the guest, although see the caveats in &quot;RUNNING COMMANDS&quot; in <b>guestfs</b>(3).</li> <li>This uses <b><a href="/docs/linux/man/8-grub-install/">grub-install</a></b>(8) from the host. Unfortunately grub is not always compatible with itself, so this only works in rather narrow circumstances. Careful testing with each guest version is advisable.</li> <li>If grub-install reports the error &quot;No suitable drive was found in the generated device map.&quot; it may be that you need to create a <i>/boot/grub/device.map</i> file first that contains the mapping between grub device names and Linux device names. It is usually sufficient to create a file containing:  <pre> (hd0) /dev/vda
    </pre> <p>replacing <i>/dev/vda</i> with the name of the installation device.</p> </li>
</ul> <p>This function depends on the feature &quot;grub&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>@lines = $g-&gt;head ($path);</dt> 
<dd>This command returns up to the first 10 lines of a file as a list of strings. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@lines = $g-&gt;head_n ($nrlines, $path);</dt> 
<dd>If the parameter &quot;nrlines&quot; is a positive number, this returns the first &quot;nrlines&quot; lines of the file &quot;path&quot;. <p>If the parameter &quot;nrlines&quot; is a negative number, this returns lines from the file &quot;path&quot;, excluding the last &quot;nrlines&quot; lines.</p> <p>If the parameter &quot;nrlines&quot; is zero, this returns an empty list.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$dump = $g-&gt;hexdump ($path);</dt> 
<dd>This runs &quot;hexdump -C&quot; on the given &quot;path&quot;. The result is the human-readable, canonical hex dump of the file. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;hivex_close ();</dt> 
<dd>Close the current hivex handle. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;hivex_commit ($filename);</dt> 
<dd>Commit (write) changes to the hive. <p>If the optional <i>filename</i> parameter is null, then the changes are written back to the same hive that was opened. If this is not null then they are written to the alternate filename given and the original hive is left untouched.</p> <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$nodeh = $g-&gt;hivex_node_add_child ($parent, $name);</dt> 
<dd>Add a child node to &quot;parent&quot; named &quot;name&quot;. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@nodehs = $g-&gt;hivex_node_children ($nodeh);</dt> 
<dd>Return the list of nodes which are subkeys of &quot;nodeh&quot;. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;hivex_node_delete_child ($nodeh);</dt> 
<dd>Delete &quot;nodeh&quot;, recursively if necessary. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$child = $g-&gt;hivex_node_get_child ($nodeh, $name);</dt> 
<dd>Return the child of &quot;nodeh&quot; with the name &quot;name&quot;, if it exists. This can return 0 meaning the name was not found. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$valueh = $g-&gt;hivex_node_get_value ($nodeh, $key);</dt> 
<dd>Return the value attached to &quot;nodeh&quot; which has the name &quot;key&quot;, if it exists. This can return 0 meaning the key was not found. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$name = $g-&gt;hivex_node_name ($nodeh);</dt> 
<dd>Return the name of &quot;nodeh&quot;. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$parent = $g-&gt;hivex_node_parent ($nodeh);</dt> 
<dd>Return the parent node of &quot;nodeh&quot;. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;hivex_node_set_value ($nodeh, $key, $t, $val);</dt> 
<dd>Set or replace a single value under the node &quot;nodeh&quot;. The &quot;key&quot; is the name, &quot;t&quot; is the type, and &quot;val&quot; is the data. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@valuehs = $g-&gt;hivex_node_values ($nodeh);</dt> 
<dd>Return the array of (key, datatype, data) tuples attached to &quot;nodeh&quot;. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;hivex_open ($filename [, verbose =&gt; $verbose] [, debug =&gt; $debug] [, write =&gt; $write] [, unsafe =&gt; $unsafe]);</dt> 
<dd>Open the Windows Registry hive file named <i>filename</i>. If there was any previous hivex handle associated with this guestfs session, then it is closed. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$nodeh = $g-&gt;hivex_root ();</dt> 
<dd>Return the root node of the hive. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$key = $g-&gt;hivex_value_key ($valueh);</dt> 
<dd>Return the key (name) field of a (key, datatype, data) tuple. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$databuf = $g-&gt;hivex_value_string ($valueh);</dt> 
<dd>This calls &quot;$g-&gt;hivex_value_value&quot; (which returns the data field from a hivex value tuple). It then assumes that the field is a UTF-16LE string and converts the result to UTF-8 (or if this is not possible, it returns an error). <p>This is useful for reading strings out of the Windows registry. However it is not foolproof because the registry is not strongly-typed and fields can contain arbitrary or unexpected data.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$datatype = $g-&gt;hivex_value_type ($valueh);</dt> 
<dd>Return the data type field from a (key, datatype, data) tuple. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$databuf = $g-&gt;hivex_value_utf8 ($valueh);</dt> 
<dd>This calls &quot;$g-&gt;hivex_value_value&quot; (which returns the data field from a hivex value tuple). It then assumes that the field is a UTF-16LE string and converts the result to UTF-8 (or if this is not possible, it returns an error). <p>This is useful for reading strings out of the Windows registry. However it is not foolproof because the registry is not strongly-typed and fields can contain arbitrary or unexpected data.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;hivex_value_string&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$databuf = $g-&gt;hivex_value_value ($valueh);</dt> 
<dd>Return the data field of a (key, datatype, data) tuple. <p>This is a wrapper around the <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3) call of the same name.</p> <p>See also: &quot;$g-&gt;hivex_value_utf8&quot;.</p> <p>This function depends on the feature &quot;hivex&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$content = $g-&gt;initrd_cat ($initrdpath, $filename);</dt> 
<dd>This command unpacks the file <i>filename</i> from the initrd file called <i>initrdpath</i>. The filename must be given <i>without</i> the initial <i>/</i> character. <p>For example, in guestfish you could use the following command to examine the boot script (usually called <i>/init</i>) contained in a Linux initrd or initramfs image:</p>  <pre> initrd-cat /boot/initrd-&lt;version&gt;.img init
    </pre> <p>See also &quot;$g-&gt;initrd_list&quot;.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@filenames = $g-&gt;initrd_list ($path);</dt> 
<dd>This command lists out files contained in an initrd. <p>The files are listed without any initial <i>/</i> character. The files are listed in the order they appear (not necessarily alphabetical). Directory names are listed as separate items.</p> <p>Old Linux kernels (2.4 and earlier) used a compressed ext2 filesystem as initrd. We <i>only</i> support the newer initramfs format (compressed cpio files).</p> </dd> 
<dt>$wd = $g-&gt;inotify_add_watch ($path, $mask);</dt> 
<dd>Watch &quot;path&quot; for the events listed in &quot;mask&quot;. <p>Note that if &quot;path&quot; is a directory then events within that directory are watched, but this does <i>not</i> happen recursively (in subdirectories).</p> <p>Note for non-C or non-Linux callers: the inotify events are defined by the Linux kernel ABI and are listed in <i>/usr/include/sys/inotify.h</i>.</p> <p>This function depends on the feature &quot;inotify&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;inotify_close ();</dt> 
<dd>This closes the inotify handle which was previously opened by inotify_init. It removes all watches, throws away any pending events, and deallocates all resources. <p>This function depends on the feature &quot;inotify&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@paths = $g-&gt;inotify_files ();</dt> 
<dd>This function is a helpful wrapper around &quot;$g-&gt;inotify_read&quot; which just returns a list of pathnames of objects that were touched. The returned pathnames are sorted and deduplicated. <p>This function depends on the feature &quot;inotify&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;inotify_init ($maxevents);</dt> 
<dd>This command creates a new inotify handle. The inotify subsystem can be used to notify events which happen to objects in the guest filesystem. <p>&quot;maxevents&quot; is the maximum number of events which will be queued up between calls to &quot;$g-&gt;inotify_read&quot; or &quot;$g-&gt;inotify_files&quot;. If this is passed as 0, then the kernel (or previously set) default is used. For Linux 2.6.29 the default was 16384 events. Beyond this limit, the kernel throws away events, but records the fact that it threw them away by setting a flag &quot;IN_Q_OVERFLOW&quot; in the returned structure list (see &quot;$g-&gt;inotify_read&quot;).</p> <p>Before any events are generated, you have to add some watches to the internal watch list. See: &quot;$g-&gt;inotify_add_watch&quot; and &quot;$g-&gt;inotify_rm_watch&quot;.</p> <p>Queued up events should be read periodically by calling &quot;$g-&gt;inotify_read&quot; (or &quot;$g-&gt;inotify_files&quot; which is just a helpful wrapper around &quot;$g-&gt;inotify_read&quot;). If you don't read the events out often enough then you risk the internal queue overflowing.</p> <p>The handle should be closed after use by calling &quot;$g-&gt;inotify_close&quot;. This also removes any watches automatically.</p> <p>See also <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) for an overview of the inotify interface as exposed by the Linux kernel, which is roughly what we expose via libguestfs. Note that there is one global inotify handle per libguestfs instance.</p> <p>This function depends on the feature &quot;inotify&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@events = $g-&gt;inotify_read ();</dt> 
<dd>Return the complete queue of events that have happened since the previous read call. <p>If no events have happened, this returns an empty list.</p> <p><i>Note</i>: In order to make sure that all events have been read, you must call this function repeatedly until it returns an empty list. The reason is that the call will read events up to the maximum appliance-to-host message size and leave remaining events in the queue.</p> <p>This function depends on the feature &quot;inotify&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;inotify_rm_watch ($wd);</dt> 
<dd>Remove a previously defined inotify watch. See &quot;$g-&gt;inotify_add_watch&quot;. <p>This function depends on the feature &quot;inotify&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$arch = $g-&gt;inspect_get_arch ($root);</dt> 
<dd>This returns the architecture of the inspected operating system. The possible return values are listed under &quot;$g-&gt;file_architecture&quot;. <p>If the architecture could not be determined, then the string &quot;unknown&quot; is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$buildid = $g-&gt;inspect_get_build_id ($root);</dt> 
<dd>This returns the build ID of the system, or the string &quot;unknown&quot; if the system does not have a build ID. <p>For Windows, this gets the build number. Although it is returned as a string, it is (so far) always a number. See &lt;https://en.wikipedia.org/wiki/List_of_Microsoft_Windows_versions&gt; for some possible values.</p> <p>For Linux, this returns the &quot;BUILD_ID&quot; string from <i>/etc/os-release</i>, although this is not often used.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$distro = $g-&gt;inspect_get_distro ($root);</dt> 
<dd>This returns the distro (distribution) of the inspected operating system. <p>Currently defined distros are:</p> </dd>
</dl> <dl> 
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
</dl> <p>Future versions of libguestfs may return other strings here. The caller should be prepared to handle any string.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <dl> 
<dt>%drives = $g-&gt;inspect_get_drive_mappings ($root);</dt> 
<dd>This call is useful for Windows which uses a primitive system of assigning drive letters (like <i>C:\</i>) to partitions. This inspection API examines the Windows Registry to find out how disks/partitions are mapped to drive letters, and returns a hash table as in the example below:  <pre> C      =&gt;     /dev/vda2
 E      =&gt;     /dev/vdb1
 F      =&gt;     /dev/vdc1
    </pre> <p>Note that keys are drive letters. For Windows, the key is case insensitive and just contains the drive letter, without the customary colon separator character.</p> <p>In future we may support other operating systems that also used drive letters, but the keys for those might not be case insensitive and might be longer than 1 character. For example in OS-9, hard drives were named &quot;h0&quot;, &quot;h1&quot; etc.</p> <p>For Windows guests, currently only hard drive mappings are returned. Removable disks (eg. DVD-ROMs) are ignored.</p> <p>For guests that do not use drive mappings, or if the drive mappings could not be determined, this returns an empty hash table.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;$g-&gt;inspect_get_mountpoints&quot;, &quot;$g-&gt;inspect_get_filesystems&quot;.</p> </dd> 
<dt>@filesystems = $g-&gt;inspect_get_filesystems ($root);</dt> 
<dd>This returns a list of all the filesystems that we think are associated with this operating system. This includes the root filesystem, other ordinary filesystems, and non-mounted devices like swap partitions. <p>In the case of a multi-boot virtual machine, it is possible for a filesystem to be shared between operating systems.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;$g-&gt;inspect_get_mountpoints&quot;.</p> </dd> 
<dt>$format = $g-&gt;inspect_get_format ($root);</dt> 
<dd>Before libguestfs 1.38, there was some unreliable support for detecting installer CDs. This API would return:</dd>
</dl> <dl> 
<dt>&quot;installed&quot;</dt> 
<dd>This is an installed operating system.</dd> 
<dt>&quot;installer&quot;</dt> 
<dd>The disk image being inspected is not an installed operating system, but a <i>bootable</i> install disk, live CD, or similar.</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>The format of this disk image is not known.</dd>
</dl> <p>In libguestfs ≥ 1.38, this only returns &quot;installed&quot;. Use libosinfo directly to detect installer CDs.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <dl> 
<dt>$hostname = $g-&gt;inspect_get_hostname ($root);</dt> 
<dd>This function returns the hostname of the operating system as found by inspection of the guest’s configuration files. <p>If the hostname could not be determined, then the string &quot;unknown&quot; is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$icon = $g-&gt;inspect_get_icon ($root [, favicon =&gt; $favicon] [, highquality =&gt; $highquality]);</dt> 
<dd>This function returns an icon corresponding to the inspected operating system. The icon is returned as a buffer containing a PNG image (re-encoded to PNG if necessary). <p>If it was not possible to get an icon this function returns a zero-length (non-NULL) buffer. <i>Callers must check for this case</i>.</p> <p>Libguestfs will start by looking for a file called <i>/etc/favicon.png</i> or <i>C:\etc\favicon.png</i> and if it has the correct format, the contents of this file will be returned. You can disable favicons by passing the optional &quot;favicon&quot; boolean as false (default is true).</p> <p>If finding the favicon fails, then we look in other places in the guest for a suitable icon.</p> <p>If the optional &quot;highquality&quot; boolean is true then only high quality icons are returned, which means only icons of high resolution with an alpha channel. The default (false) is to return any icon we can, even if it is of substandard quality.</p> <p>Notes:</p> </dd>
</dl> <ul> <li>Unlike most other inspection API calls, the guest’s disks must be mounted up before you call this, since it needs to read information from the guest filesystem during the call.</li> <li><b>Security:</b> The icon data comes from the untrusted guest, and should be treated with caution. PNG files have been known to contain exploits. Ensure that libpng (or other relevant libraries) are fully up to date before trying to process or display the icon.</li> <li>The PNG image returned can be any size. It might not be square. Libguestfs tries to return the largest, highest quality icon available. The application must scale the icon to the required size.</li> <li>Extracting icons from Windows guests requires the external <b><a href="/docs/linux/man/1-wrestool/">wrestool</a></b>(1) program from the &quot;icoutils&quot; package, and several programs (<b><a href="/docs/linux/man/1-bmptopnm/">bmptopnm</a></b>(1), <b><a href="/docs/linux/man/1-pnmtopng/">pnmtopng</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1)) from the &quot;netpbm&quot; package. These must be installed separately.</li> <li>Operating system icons are usually trademarks. Seek legal advice before using trademarks in applications.</li>
</ul> 
<dl> 
<dt>$major = $g-&gt;inspect_get_major_version ($root);</dt> 
<dd>This returns the major version number of the inspected operating system. <p>Windows uses a consistent versioning scheme which is <i>not</i> reflected in the popular public names used by the operating system. Notably the operating system known as &quot;Windows 7&quot; is really version 6.1 (ie. major = 6, minor = 1). You can find out the real versions corresponding to releases of Windows by consulting Wikipedia or MSDN.</p> <p>If the version could not be determined, then 0 is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$minor = $g-&gt;inspect_get_minor_version ($root);</dt> 
<dd>This returns the minor version number of the inspected operating system. <p>If the version could not be determined, then 0 is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;$g-&gt;inspect_get_major_version&quot;.</p> </dd> 
<dt>%mountpoints = $g-&gt;inspect_get_mountpoints ($root);</dt> 
<dd>This returns a hash of where we think the filesystems associated with this operating system should be mounted. Callers should note that this is at best an educated guess made by reading configuration files such as <i>/etc/fstab</i>. <i>In particular note</i> that this may return filesystems which are non-existent or not mountable and callers should be prepared to handle or ignore failures if they try to mount them. <p>Each element in the returned hashtable has a key which is the path of the mountpoint (eg. <i>/boot</i>) and a value which is the filesystem that would be mounted there (eg. <i>/dev/sda1</i>).</p> <p>Non-mounted devices such as swap devices are <i>not</i> returned in this list.</p> <p>For operating systems like Windows which still use drive letters, this call will only return an entry for the first drive &quot;mounted on&quot; <i>/</i>. For information about the mapping of drive letters to partitions, see &quot;$g-&gt;inspect_get_drive_mappings&quot;.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;$g-&gt;inspect_get_filesystems&quot;.</p> </dd> 
<dt>$id = $g-&gt;inspect_get_osinfo ($root);</dt> 
<dd>This function returns a possible short ID for libosinfo corresponding to the guest. <p><i>Note:</i> The returned ID is only a guess by libguestfs, and nothing ensures that it actually exists in osinfo-db.</p> <p>If no ID could not be determined, then the string &quot;unknown&quot; is returned.</p> </dd> 
<dt>$packageformat = $g-&gt;inspect_get_package_format ($root);</dt> 
<dd>This function and &quot;$g-&gt;inspect_get_package_management&quot; return the package format and package management tool used by the inspected operating system. For example for Fedora these functions would return &quot;rpm&quot; (package format), and &quot;yum&quot; or &quot;dnf&quot; (package management). <p>This returns the string &quot;unknown&quot; if we could not determine the package format <i>or</i> if the operating system does not have a real packaging system (eg. Windows).</p> <p>Possible strings include: &quot;rpm&quot;, &quot;deb&quot;, &quot;ebuild&quot;, &quot;pisi&quot;, &quot;pacman&quot;, &quot;pkgsrc&quot;, &quot;apk&quot;, &quot;xbps&quot;. Future versions of libguestfs may return other strings.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$packagemanagement = $g-&gt;inspect_get_package_management ($root);</dt> 
<dd>&quot;$g-&gt;inspect_get_package_format&quot; and this function return the package format and package management tool used by the inspected operating system. For example for Fedora these functions would return &quot;rpm&quot; (package format), and &quot;yum&quot; or &quot;dnf&quot; (package management). <p>This returns the string &quot;unknown&quot; if we could not determine the package management tool <i>or</i> if the operating system does not have a real packaging system (eg. Windows).</p> <p>Possible strings include: &quot;yum&quot;, &quot;dnf&quot;, &quot;up2date&quot;, &quot;apt&quot; (for all Debian derivatives), &quot;portage&quot;, &quot;pisi&quot;, &quot;pacman&quot;, &quot;urpmi&quot;, &quot;zypper&quot;, &quot;apk&quot;, &quot;xbps&quot;. Future versions of libguestfs may return other strings.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$product = $g-&gt;inspect_get_product_name ($root);</dt> 
<dd>This returns the product name of the inspected operating system. The product name is generally some freeform string which can be displayed to the user, but should not be parsed by programs. <p>If the product name could not be determined, then the string &quot;unknown&quot; is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$variant = $g-&gt;inspect_get_product_variant ($root);</dt> 
<dd>This returns the product variant of the inspected operating system. <p>For Windows guests, this returns the contents of the Registry key &quot;HKLM\Software\Microsoft\Windows NT\CurrentVersion&quot; &quot;InstallationType&quot; which is usually a string such as &quot;Client&quot; or &quot;Server&quot; (other values are possible). This can be used to distinguish consumer and enterprise versions of Windows that have the same version number (for example, Windows 7 and Windows 2008 Server are both version 6.1, but the former is &quot;Client&quot; and the latter is &quot;Server&quot;).</p> <p>For enterprise Linux guests, in future we intend this to return the product variant such as &quot;Desktop&quot;, &quot;Server&quot; and so on. But this is not implemented at present.</p> <p>If the product variant could not be determined, then the string &quot;unknown&quot; is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details. See also &quot;$g-&gt;inspect_get_product_name&quot;, &quot;$g-&gt;inspect_get_major_version&quot;.</p> </dd> 
<dt>@roots = $g-&gt;inspect_get_roots ();</dt> 
<dd>This function is a convenient way to get the list of root devices, as returned from a previous call to &quot;$g-&gt;inspect_os&quot;, but without redoing the whole inspection process. <p>This returns an empty list if either no root devices were found or the caller has not called &quot;$g-&gt;inspect_os&quot;.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$name = $g-&gt;inspect_get_type ($root);</dt> 
<dd>This returns the type of the inspected operating system. Currently defined types are:</dd>
</dl> <dl> 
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
</dl> <p>Future versions of libguestfs may return other strings here. The caller should be prepared to handle any string.</p>
<p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <dl> 
<dt>$controlset = $g-&gt;inspect_get_windows_current_control_set ($root);</dt> 
<dd>This returns the Windows CurrentControlSet of the inspected guest. The CurrentControlSet is a registry key name such as &quot;ControlSet001&quot;. <p>This call assumes that the guest is Windows and that the Registry could be examined by inspection. If this is not the case then an error is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$hasgrouppolicy = $g-&gt;inspect_get_windows_group_policy ($root);</dt> 
<dd>This returns true if the Windows guest has group policy. Group policy can interfere with device driver installation, preventing libguestfs features like driver injection from working. <p>Note that the presence of group policy is only an indication that there may be a problem with driver installation. As group policy is extremely complex and covers many different aspects of Windows configuration, and we make no attempt to parse it, presence of group policy should only raise a warning.</p> <p>This call assumes that the guest is Windows and that the Registry could be examined by inspection. If this is not the case then an error is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$path = $g-&gt;inspect_get_windows_software_hive ($root);</dt> 
<dd>This returns the path to the hive (binary Windows Registry file) corresponding to HKLM\SOFTWARE. <p>This call assumes that the guest is Windows and that the guest has a software hive file with the right name. If this is not the case then an error is returned. This call does not check that the hive is a valid Windows Registry hive.</p> <p>You can use &quot;$g-&gt;hivex_open&quot; to read or write to the hive.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$path = $g-&gt;inspect_get_windows_system_hive ($root);</dt> 
<dd>This returns the path to the hive (binary Windows Registry file) corresponding to HKLM\SYSTEM. <p>This call assumes that the guest is Windows and that the guest has a system hive file with the right name. If this is not the case then an error is returned. This call does not check that the hive is a valid Windows Registry hive.</p> <p>You can use &quot;$g-&gt;hivex_open&quot; to read or write to the hive.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$systemroot = $g-&gt;inspect_get_windows_systemroot ($root);</dt> 
<dd>This returns the Windows systemroot of the inspected guest. The systemroot is a directory path such as <i>/WINDOWS</i>. <p>This call assumes that the guest is Windows and that the systemroot could be determined by inspection. If this is not the case then an error is returned.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> </dd> 
<dt>$live = $g-&gt;inspect_is_live ($root);</dt> 
<dd>This is deprecated and always returns &quot;false&quot;. <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$multipart = $g-&gt;inspect_is_multipart ($root);</dt> 
<dd>This is deprecated and always returns &quot;false&quot;. <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$netinst = $g-&gt;inspect_is_netinst ($root);</dt> 
<dd>This is deprecated and always returns &quot;false&quot;. <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@applications = $g-&gt;inspect_list_applications ($root);</dt> 
<dd>Return the list of applications installed in the operating system. <p><i>Note:</i> This call works differently from other parts of the inspection API. You have to call &quot;$g-&gt;inspect_os&quot;, then &quot;$g-&gt;inspect_get_mountpoints&quot;, then mount up the disks, before calling this. Listing applications is a significantly more difficult operation which requires access to the full filesystem. Also note that unlike the other &quot;$g-&gt;inspect_get_*&quot; calls which are just returning data cached in the libguestfs handle, this call actually reads parts of the mounted filesystems during the call.</p> <p>This returns an empty list if the inspection code was not able to determine the list of applications.</p> <p>The application structure contains the following fields:</p> </dd>
</dl> <dl> 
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
</dl> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p>
<p><i>This function is deprecated.</i> In new code, use the &quot;inspect_list_applications2&quot; call instead.</p>
<p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> <dl> 
<dt>@applications2 = $g-&gt;inspect_list_applications2 ($root);</dt> 
<dd>Return the list of applications installed in the operating system. <p><i>Note:</i> This call works differently from other parts of the inspection API. You have to call &quot;$g-&gt;inspect_os&quot;, then &quot;$g-&gt;inspect_get_mountpoints&quot;, then mount up the disks, before calling this. Listing applications is a significantly more difficult operation which requires access to the full filesystem. Also note that unlike the other &quot;$g-&gt;inspect_get_*&quot; calls which are just returning data cached in the libguestfs handle, this call actually reads parts of the mounted filesystems during the call.</p> <p>This returns an empty list if the inspection code was not able to determine the list of applications.</p> <p>The application structure contains the following fields:</p> </dd>
</dl> <dl> 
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
</dl> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <dl> 
<dt>@roots = $g-&gt;inspect_os ();</dt> 
<dd>This function uses other libguestfs functions and certain heuristics to inspect the disk(s) (usually disks belonging to a virtual machine), looking for operating systems. <p>The list returned is empty if no operating systems were found.</p> <p>If one operating system was found, then this returns a list with a single element, which is the name of the root filesystem of this operating system. It is also possible for this function to return a list containing more than one element, indicating a dual-boot or multi-boot virtual machine, with each element being the root filesystem of one of the operating systems.</p> <p>You can pass the root string(s) returned to other &quot;$g-&gt;inspect_get_*&quot; functions in order to query further information about each operating system, such as the name and version.</p> <p>This function uses other libguestfs features such as &quot;$g-&gt;mount_ro&quot; and &quot;$g-&gt;umount_all&quot; in order to mount and unmount filesystems and look at the contents. This should be called with no disks currently mounted. The function may also use Augeas, so any existing Augeas handle will be closed.</p> <p>This function cannot decrypt encrypted disks. The caller must do that first (supplying the necessary keys) if the disk is encrypted.</p> <p>Please read &quot;INSPECTION&quot; in <b>guestfs</b>(3) for more details.</p> <p>See also &quot;$g-&gt;list_filesystems&quot;.</p> </dd> 
<dt>$flag = $g-&gt;is_blockdev ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a block device with the given &quot;path&quot; name. <p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a block device also causes the function to return true.</p> <p>This call only looks at files within the guest filesystem. Libguestfs partitions and block devices (eg. <i>/dev/sda</i>) cannot be used as the &quot;path&quot; parameter of this call.</p> <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$flag = $g-&gt;is_blockdev_opts ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This is an alias of &quot;is_blockdev&quot;.</dd> 
<dt>$busy = $g-&gt;is_busy ();</dt> 
<dd>This always returns false. This function is deprecated with no replacement. Do not use this function. <p>For more information on states, see <b>guestfs</b>(3).</p> </dd> 
<dt>$flag = $g-&gt;is_chardev ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a character device with the given &quot;path&quot; name. <p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a chardev also causes the function to return true.</p> <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$flag = $g-&gt;is_chardev_opts ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This is an alias of &quot;is_chardev&quot;.</dd> 
<dt>$config = $g-&gt;is_config ();</dt> 
<dd>This returns true iff this handle is being configured (in the &quot;CONFIG&quot; state). <p>For more information on states, see <b>guestfs</b>(3).</p> </dd> 
<dt>$dirflag = $g-&gt;is_dir ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a directory with the given &quot;path&quot; name. Note that it returns false for other objects like files. <p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a directory also causes the function to return true.</p> <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$dirflag = $g-&gt;is_dir_opts ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This is an alias of &quot;is_dir&quot;.</dd> 
<dt>$flag = $g-&gt;is_fifo ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a FIFO (named pipe) with the given &quot;path&quot; name. <p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a FIFO also causes the function to return true.</p> <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$flag = $g-&gt;is_fifo_opts ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This is an alias of &quot;is_fifo&quot;.</dd> 
<dt>$fileflag = $g-&gt;is_file ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a regular file with the given &quot;path&quot; name. Note that it returns false for other objects like directories. <p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a file also causes the function to return true.</p> <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$fileflag = $g-&gt;is_file_opts ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This is an alias of &quot;is_file&quot;.</dd> 
<dt>$launching = $g-&gt;is_launching ();</dt> 
<dd>This returns true iff this handle is launching the subprocess (in the &quot;LAUNCHING&quot; state). <p>For more information on states, see <b>guestfs</b>(3).</p> </dd> 
<dt>$lvflag = $g-&gt;is_lv ($mountable);</dt> 
<dd>This command tests whether &quot;mountable&quot; is a logical volume, and returns true iff this is the case.</dd> 
<dt>$ready = $g-&gt;is_ready ();</dt> 
<dd>This returns true iff this handle is ready to accept commands (in the &quot;READY&quot; state). <p>For more information on states, see <b>guestfs</b>(3).</p> </dd> 
<dt>$flag = $g-&gt;is_socket ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a Unix domain socket with the given &quot;path&quot; name. <p>If the optional flag &quot;followsymlinks&quot; is true, then a symlink (or chain of symlinks) that ends with a socket also causes the function to return true.</p> <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$flag = $g-&gt;is_socket_opts ($path [, followsymlinks =&gt; $followsymlinks]);</dt> 
<dd>This is an alias of &quot;is_socket&quot;.</dd> 
<dt>$flag = $g-&gt;is_symlink ($path);</dt> 
<dd>This returns &quot;true&quot; if and only if there is a symbolic link with the given &quot;path&quot; name. <p>See also &quot;$g-&gt;stat&quot;.</p> </dd> 
<dt>$flag = $g-&gt;is_whole_device ($device);</dt> 
<dd>This returns &quot;true&quot; if and only if &quot;device&quot; refers to a whole block device. That is, not a partition or a logical device.</dd> 
<dt>$zeroflag = $g-&gt;is_zero ($path);</dt> 
<dd>This returns true iff the file exists and the file is empty or it contains all zero bytes.</dd> 
<dt>$zeroflag = $g-&gt;is_zero_device ($device);</dt> 
<dd>This returns true iff the device exists and contains all zero bytes. <p>Note that for large devices this can take a long time to run.</p> </dd> 
<dt>%isodata = $g-&gt;isoinfo ($isofile);</dt> 
<dd>This is the same as &quot;$g-&gt;isoinfo_device&quot; except that it works for an ISO file located inside some other mounted filesystem. Note that in the common case where you have added an ISO file as a libguestfs device, you would <i>not</i> call this. Instead you would call &quot;$g-&gt;isoinfo_device&quot;.</dd> 
<dt>%isodata = $g-&gt;isoinfo_device ($device);</dt> 
<dd>&quot;device&quot; is an ISO device. This returns a struct of information read from the primary volume descriptor (the ISO equivalent of the superblock) of the device. <p>Usually it is more efficient to use the <b><a href="/docs/linux/man/1-isoinfo/">isoinfo</a></b>(1) command with the <i>-d</i> option on the host to analyze ISO files, instead of going through libguestfs.</p> <p>For information on the primary volume descriptor fields, see &lt;https://wiki.osdev.org/ISO_9660#The_Primary_Volume_Descriptor&gt;</p> </dd> 
<dt>$g-&gt;journal_close ();</dt> 
<dd>Close the journal handle. <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@fields = $g-&gt;journal_get ();</dt> 
<dd>Read the current journal entry. This returns all the fields in the journal as a set of &quot;(attrname, attrval)&quot; pairs. The &quot;attrname&quot; is the field name (a string). <p>The &quot;attrval&quot; is the field value (a binary blob, often but not always a string). Please note that &quot;attrval&quot; is a byte array, <i>not</i> a \0-terminated C string.</p> <p>The length of data may be truncated to the data threshold (see: &quot;$g-&gt;journal_set_data_threshold&quot;, &quot;$g-&gt;journal_get_data_threshold&quot;).</p> <p>If you set the data threshold to unlimited (0) then this call can read a journal entry of any size, ie. it is not limited by the libguestfs protocol.</p> <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$threshold = $g-&gt;journal_get_data_threshold ();</dt> 
<dd>Get the current data threshold for reading journal entries. This is a hint to the journal that it may truncate data fields to this size when reading them (note also that it may not truncate them). If this returns 0, then the threshold is unlimited. <p>See also &quot;$g-&gt;journal_set_data_threshold&quot;.</p> <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$usec = $g-&gt;journal_get_realtime_usec ();</dt> 
<dd>Get the realtime (wallclock) timestamp of the current journal entry. <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$more = $g-&gt;journal_next ();</dt> 
<dd>Move to the next journal entry. You have to call this at least once after opening the handle before you are able to read data. <p>The returned boolean tells you if there are any more journal records to read. &quot;true&quot; means you can read the next record (eg. using &quot;$g-&gt;journal_get&quot;), and &quot;false&quot; means you have reached the end of the journal.</p> <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;journal_open ($directory);</dt> 
<dd>Open the systemd journal located in <i>directory</i>. Any previously opened journal handle is closed. <p>The contents of the journal can be read using &quot;$g-&gt;journal_next&quot; and &quot;$g-&gt;journal_get&quot;.</p> <p>After you have finished using the journal, you should close the handle by calling &quot;$g-&gt;journal_close&quot;.</p> <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;journal_set_data_threshold ($threshold);</dt> 
<dd>Set the data threshold for reading journal entries. This is a hint to the journal that it may truncate data fields to this size when reading them (note also that it may not truncate them). If you set this to 0, then the threshold is unlimited. <p>See also &quot;$g-&gt;journal_get_data_threshold&quot;.</p> <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$rskip = $g-&gt;journal_skip ($skip);</dt> 
<dd>Skip forwards (&quot;skip ≥ 0&quot;) or backwards (&quot;skip &lt; 0&quot;) in the journal. <p>The number of entries actually skipped is returned (note &quot;rskip ≥ 0&quot;). If this is not the same as the absolute value of the skip parameter (&quot;|skip|&quot;) you passed in then it means you have reached the end or the start of the journal.</p> <p>This function depends on the feature &quot;journal&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;kill_subprocess ();</dt> 
<dd>This kills the hypervisor. <p>Do not call this. See: &quot;$g-&gt;shutdown&quot; instead.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;shutdown&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;launch ();</dt> 
<dd>You should call this after configuring the handle (eg. adding drives) but before performing any actions. <p>Do not call &quot;$g-&gt;launch&quot; twice on the same handle. Although it will not give an error (for historical reasons), the precise behaviour when you do this is not well defined. Handles are very cheap to create, so create a new one for each launch.</p> </dd> 
<dt>$g-&gt;lchown ($owner, $group, $path);</dt> 
<dd>Change the file owner to &quot;owner&quot; and group to &quot;group&quot;. This is like &quot;$g-&gt;chown&quot; but if &quot;path&quot; is a symlink then the link itself is changed, not the target. <p>Only numeric uid and gid are supported. If you want to use names, you will need to locate and parse the password file yourself (Augeas support makes this relatively easy).</p> </dd> 
<dt>$g-&gt;ldmtool_create_all ();</dt> 
<dd>This function scans all block devices looking for Windows dynamic disk volumes and partitions, and creates devices for any that were found. <p>Call &quot;$g-&gt;list_ldm_volumes&quot; and &quot;$g-&gt;list_ldm_partitions&quot; to return all devices.</p> <p>Note that you <b>don't</b> normally need to call this explicitly, since it is done automatically at &quot;$g-&gt;launch&quot; time.</p> <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@disks = $g-&gt;ldmtool_diskgroup_disks ($diskgroup);</dt> 
<dd>Return the disks in a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;$g-&gt;ldmtool_scan&quot;. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$name = $g-&gt;ldmtool_diskgroup_name ($diskgroup);</dt> 
<dd>Return the name of a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;$g-&gt;ldmtool_scan&quot;. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@volumes = $g-&gt;ldmtool_diskgroup_volumes ($diskgroup);</dt> 
<dd>Return the volumes in a Windows dynamic disk group. The &quot;diskgroup&quot; parameter should be the GUID of a disk group, one element from the list returned by &quot;$g-&gt;ldmtool_scan&quot;. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;ldmtool_remove_all ();</dt> 
<dd>This is essentially the opposite of &quot;$g-&gt;ldmtool_create_all&quot;. It removes the device mapper mappings for all Windows dynamic disk volumes <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@guids = $g-&gt;ldmtool_scan ();</dt> 
<dd>This function scans for Windows dynamic disks. It returns a list of identifiers (GUIDs) for all disk groups that were found. These identifiers can be passed to other &quot;$g-&gt;ldmtool_*&quot; functions. <p>This function scans all block devices. To scan a subset of block devices, call &quot;$g-&gt;ldmtool_scan_devices&quot; instead.</p> <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@guids = $g-&gt;ldmtool_scan_devices (\@devices);</dt> 
<dd>This function scans for Windows dynamic disks. It returns a list of identifiers (GUIDs) for all disk groups that were found. These identifiers can be passed to other &quot;$g-&gt;ldmtool_*&quot; functions. <p>The parameter &quot;devices&quot; is a list of block devices which are scanned. If this list is empty, all block devices are scanned.</p> <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$hint = $g-&gt;ldmtool_volume_hint ($diskgroup, $volume);</dt> 
<dd>Return the hint field of the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;. This may not be defined, in which case the empty string is returned. The hint field is often, though not always, the name of a Windows drive, eg. &quot;E:&quot;. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@partitions = $g-&gt;ldmtool_volume_partitions ($diskgroup, $volume);</dt> 
<dd>Return the list of partitions in the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$voltype = $g-&gt;ldmtool_volume_type ($diskgroup, $volume);</dt> 
<dd>Return the type of the volume named &quot;volume&quot; in the disk group with GUID &quot;diskgroup&quot;. <p>Possible volume types that can be returned here include: &quot;simple&quot;, &quot;spanned&quot;, &quot;striped&quot;, &quot;mirrored&quot;, &quot;raid5&quot;. Other types may also be returned.</p> <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$xattr = $g-&gt;lgetxattr ($path, $name);</dt> 
<dd>Get a single extended attribute from file &quot;path&quot; named &quot;name&quot;. If &quot;path&quot; is a symlink, then this call returns an extended attribute from the symlink. <p>Normally it is better to get all extended attributes from a file in one go by calling &quot;$g-&gt;getxattrs&quot;. However some Linux filesystem implementations are buggy and do not provide a way to list out attributes. For these filesystems (notably ntfs-3g) you have to know the names of the extended attributes you want in advance and call this function.</p> <p>Extended attribute values are blobs of binary data. If there is no extended attribute named &quot;name&quot;, this returns an error.</p> <p>See also: &quot;$g-&gt;lgetxattrs&quot;, &quot;$g-&gt;getxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p> <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@xattrs = $g-&gt;lgetxattrs ($path);</dt> 
<dd>This is the same as &quot;$g-&gt;getxattrs&quot;, but if &quot;path&quot; is a symbolic link, then it returns the extended attributes of the link itself. <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@mounttags = $g-&gt;list_9p ();</dt> 
<dd>This call does nothing and returns an error. <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@devices = $g-&gt;list_devices ();</dt> 
<dd>List all the block devices. <p>The full block device names are returned, eg. <i>/dev/sda</i>.</p> <p>See also &quot;$g-&gt;list_filesystems&quot;.</p> </dd> 
<dt>%labels = $g-&gt;list_disk_labels ();</dt> 
<dd>If you add drives using the optional &quot;label&quot; parameter of &quot;$g-&gt;add_drive_opts&quot;, you can use this call to map between disk labels, and raw block device and partition names (like <i>/dev/sda</i> and <i>/dev/sda1</i>). <p>This returns a hashtable, where keys are the disk labels (<i>without</i> the <i>/dev/disk/guestfs</i> prefix), and the values are the full raw block device and partition names (eg. <i>/dev/sda</i> and <i>/dev/sda1</i>).</p> </dd> 
<dt>@devices = $g-&gt;list_dm_devices ();</dt> 
<dd>List all device mapper devices. <p>The returned list contains <i>/dev/mapper/*</i> devices, eg. ones created by a previous call to &quot;$g-&gt;luks_open&quot;.</p> <p>Device mapper devices which correspond to logical volumes are <i>not</i> returned in this list. Call &quot;$g-&gt;lvs&quot; if you want to list logical volumes.</p> </dd> 
<dt>%fses = $g-&gt;list_filesystems ();</dt> 
<dd>This inspection command looks for filesystems on partitions, block devices and logical volumes, returning a list of &quot;mountables&quot; containing filesystems and their type. <p>The return value is a hash, where the keys are the devices containing filesystems, and the values are the filesystem types. For example:</p>  <pre> &quot;/dev/sda1&quot; =&gt; &quot;ntfs&quot;
 &quot;/dev/sda2&quot; =&gt; &quot;ext2&quot;
 &quot;/dev/vg_guest/lv_root&quot; =&gt; &quot;ext4&quot;
 &quot;/dev/vg_guest/lv_swap&quot; =&gt; &quot;swap&quot;
    </pre> <p>The key is not necessarily a block device. It may also be an opaque ‘mountable’ string which can be passed to &quot;$g-&gt;mount&quot;.</p> <p>The value can have the special value &quot;unknown&quot;, meaning the content of the device is undetermined or empty. &quot;swap&quot; means a Linux swap partition.</p> <p>In libguestfs ≤ 1.36 this command ran other libguestfs commands, which might have included &quot;$g-&gt;mount&quot; and &quot;$g-&gt;umount&quot;, and therefore you had to use this soon after launch and only when nothing else was mounted. This restriction is removed in libguestfs ≥ 1.38.</p> <p>Not all of the filesystems returned will be mountable. In particular, swap partitions are returned in the list. Also this command does not check that each filesystem found is valid and mountable, and some filesystems might be mountable but require special options. Filesystems may not all belong to a single logical operating system (use &quot;$g-&gt;inspect_os&quot; to look for OSes).</p> </dd> 
<dt>@devices = $g-&gt;list_ldm_partitions ();</dt> 
<dd>This function returns all Windows dynamic disk partitions that were found at launch time. It returns a list of device names. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@devices = $g-&gt;list_ldm_volumes ();</dt> 
<dd>This function returns all Windows dynamic disk volumes that were found at launch time. It returns a list of device names. <p>This function depends on the feature &quot;ldm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@devices = $g-&gt;list_md_devices ();</dt> 
<dd>List all Linux md devices.</dd> 
<dt>@partitions = $g-&gt;list_partitions ();</dt> 
<dd>List all the partitions detected on all block devices. <p>The full partition device names are returned, eg. <i>/dev/sda1</i></p> <p>This does not return logical volumes. For that you will need to call &quot;$g-&gt;lvs&quot;.</p> <p>See also &quot;$g-&gt;list_filesystems&quot;.</p> </dd> 
<dt>$listing = $g-&gt;ll ($directory);</dt> 
<dd>List the files in <i>directory</i> (relative to the root directory, there is no cwd) in the format of &quot;ls -la&quot;. <p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string.</p> </dd> 
<dt>$listing = $g-&gt;llz ($directory);</dt> 
<dd>List the files in <i>directory</i> in the format of &quot;ls -laZ&quot;. <p>This command is mostly useful for interactive sessions. It is <i>not</i> intended that you try to parse the output string.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;lgetxattrs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;ln ($target, $linkname);</dt> 
<dd>This command creates a hard link.</dd> 
<dt>$g-&gt;ln_f ($target, $linkname);</dt> 
<dd>This command creates a hard link, removing the link &quot;linkname&quot; if it exists already.</dd> 
<dt>$g-&gt;ln_s ($target, $linkname);</dt> 
<dd>This command creates a symbolic link using the &quot;ln -s&quot; command.</dd> 
<dt>$g-&gt;ln_sf ($target, $linkname);</dt> 
<dd>This command creates a symbolic link using the &quot;ln -sf&quot; command, The <i>-f</i> option removes the link (&quot;linkname&quot;) if it exists already.</dd> 
<dt>$g-&gt;lremovexattr ($xattr, $path);</dt> 
<dd>This is the same as &quot;$g-&gt;removexattr&quot;, but if &quot;path&quot; is a symbolic link, then it removes an extended attribute of the link itself. <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@listing = $g-&gt;ls ($directory);</dt> 
<dd>List the files in <i>directory</i> (relative to the root directory, there is no cwd). The &quot;.&quot; and &quot;..&quot; entries are not returned, but hidden files are shown.</dd> 
<dt>$g-&gt;ls0 ($dir, $filenames);</dt> 
<dd>This specialized command is used to get a listing of the filenames in the directory &quot;dir&quot;. The list of filenames is written to the local file <i>filenames</i> (on the host). <p>In the output file, the filenames are separated by &quot;\0&quot; characters.</p> <p>&quot;.&quot; and &quot;..&quot; are not returned. The filenames are not sorted.</p> </dd> 
<dt>$g-&gt;lsetxattr ($xattr, $val, $vallen, $path);</dt> 
<dd>This is the same as &quot;$g-&gt;setxattr&quot;, but if &quot;path&quot; is a symbolic link, then it sets an extended attribute of the link itself. <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>%statbuf = $g-&gt;lstat ($path);</dt> 
<dd>Returns file information for the given &quot;path&quot;. <p>This is the same as &quot;$g-&gt;stat&quot; except that if &quot;path&quot; is a symbolic link, then the link is stat-ed, not the file it refers to.</p> <p>This is the same as the <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) system call.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;lstatns&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@statbufs = $g-&gt;lstatlist ($path, \@names);</dt> 
<dd>This call allows you to perform the &quot;$g-&gt;lstat&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory. <p>On return you get a list of stat structs, with a one-to-one correspondence to the &quot;names&quot; list. If any name did not exist or could not be lstat'd, then the &quot;st_ino&quot; field of that structure is set to -1.</p> <p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;$g-&gt;lxattrlist&quot; for a similarly efficient call for getting extended attributes.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;lstatnslist&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>%statbuf = $g-&gt;lstatns ($path);</dt> 
<dd>Returns file information for the given &quot;path&quot;. <p>This is the same as &quot;$g-&gt;statns&quot; except that if &quot;path&quot; is a symbolic link, then the link is stat-ed, not the file it refers to.</p> <p>This is the same as the <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) system call.</p> </dd> 
<dt>@statbufs = $g-&gt;lstatnslist ($path, \@names);</dt> 
<dd>This call allows you to perform the &quot;$g-&gt;lstatns&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory. <p>On return you get a list of stat structs, with a one-to-one correspondence to the &quot;names&quot; list. If any name did not exist or could not be lstat'd, then the &quot;st_ino&quot; field of that structure is set to -1.</p> <p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;$g-&gt;lxattrlist&quot; for a similarly efficient call for getting extended attributes.</p> </dd> 
<dt>$g-&gt;luks_add_key ($device, $key, $newkey, $keyslot);</dt> 
<dd>This command adds a new key on LUKS device &quot;device&quot;. &quot;key&quot; is any existing key, and is used to access the device. &quot;newkey&quot; is the new key to add. &quot;keyslot&quot; is the key slot that will be replaced. <p>Note that if &quot;keyslot&quot; already contains a key, then this command will fail. You have to use &quot;$g-&gt;luks_kill_slot&quot; first to remove that key.</p> <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;luks_close ($device);</dt> 
<dd>This closes a LUKS device that was created earlier by &quot;$g-&gt;luks_open&quot; or &quot;$g-&gt;luks_open_ro&quot;. The &quot;device&quot; parameter must be the name of the LUKS mapping device (ie. <i>/dev/mapper/mapname</i>) and <i>not</i> the name of the underlying block device. <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;cryptsetup_close&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;luks_format ($device, $key, $keyslot);</dt> 
<dd>This command erases existing data on &quot;device&quot; and formats the device as a LUKS encrypted device. &quot;key&quot; is the initial key, which is added to key slot &quot;keyslot&quot;. (LUKS supports 8 key slots, numbered 0-7). <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;luks_format_cipher ($device, $key, $keyslot, $cipher);</dt> 
<dd>This command is the same as &quot;$g-&gt;luks_format&quot; but it also allows you to set the &quot;cipher&quot; used. <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;luks_kill_slot ($device, $key, $keyslot);</dt> 
<dd>This command deletes the key in key slot &quot;keyslot&quot; from the encrypted LUKS device &quot;device&quot;. &quot;key&quot; must be one of the <i>other</i> keys. <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;luks_open ($device, $key, $mapname);</dt> 
<dd>This command opens a block device which has been encrypted according to the Linux Unified Key Setup (LUKS) standard. <p>&quot;device&quot; is the encrypted block device or partition.</p> <p>The caller must supply one of the keys associated with the LUKS block device, in the &quot;key&quot; parameter.</p> <p>This creates a new block device called <i>/dev/mapper/mapname</i>. Reads and writes to this block device are decrypted from and encrypted to the underlying &quot;device&quot; respectively.</p> <p>If this block device contains LVM volume groups, then calling &quot;$g-&gt;lvm_scan&quot; with the &quot;activate&quot; parameter &quot;true&quot; will make them visible.</p> <p>Use &quot;$g-&gt;list_dm_devices&quot; to list all device mapper devices.</p> <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;cryptsetup_open&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;luks_open_ro ($device, $key, $mapname);</dt> 
<dd>This is the same as &quot;$g-&gt;luks_open&quot; except that a read-only mapping is created. <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;cryptsetup_open&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$uuid = $g-&gt;luks_uuid ($device);</dt> 
<dd>This returns the UUID of the LUKS device &quot;device&quot;. <p>This function depends on the feature &quot;luks&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;lvcreate ($logvol, $volgroup, $mbytes);</dt> 
<dd>This creates an LVM logical volume called &quot;logvol&quot; on the volume group &quot;volgroup&quot;, with &quot;size&quot; megabytes. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;lvcreate_free ($logvol, $volgroup, $percent);</dt> 
<dd>Create an LVM logical volume called <i>/dev/volgroup/logvol</i>, using approximately &quot;percent&quot; % of the free space remaining in the volume group. Most usefully, when &quot;percent&quot; is 100 this will create the largest possible LV. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$lv = $g-&gt;lvm_canonical_lv_name ($lvname);</dt> 
<dd>This converts alternative naming schemes for LVs that you might find to the canonical name. For example, <i>/dev/mapper/VG-LV</i> is converted to <i>/dev/VG/LV</i>. <p>This command returns an error if the &quot;lvname&quot; parameter does not refer to a logical volume. In this case errno will be set to &quot;EINVAL&quot;.</p> <p>See also &quot;$g-&gt;is_lv&quot;, &quot;$g-&gt;canonical_device_name&quot;.</p> </dd> 
<dt>$g-&gt;lvm_clear_filter ();</dt> 
<dd>This undoes the effect of &quot;$g-&gt;lvm_set_filter&quot;. LVM will be able to see every block device. <p>This command also clears the LVM cache and performs a volume group scan.</p> </dd> 
<dt>$g-&gt;lvm_remove_all ();</dt> 
<dd>This command removes all LVM logical volumes, volume groups and physical volumes. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;lvm_scan ($activate);</dt> 
<dd>This scans all block devices and rebuilds the list of LVM physical volumes, volume groups and logical volumes. <p>If the &quot;activate&quot; parameter is &quot;true&quot; then newly found volume groups and logical volumes are activated, meaning the LV <i>/dev/VG/LV</i> devices become visible.</p> <p>When a libguestfs handle is launched it scans for existing devices, so you do not normally need to use this API. However it is useful when you have added a new device or deleted an existing device (such as when the &quot;$g-&gt;luks_open&quot; API is used).</p> </dd> 
<dt>$g-&gt;lvm_set_filter (\@devices);</dt> 
<dd>This sets the LVM device filter so that LVM will only be able to &quot;see&quot; the block devices in the list &quot;devices&quot;, and will ignore all other attached block devices. <p>Where disk image(s) contain duplicate PVs or VGs, this command is useful to get LVM to ignore the duplicates, otherwise LVM can get confused. Note also there are two types of duplication possible: either cloned PVs/VGs which have identical UUIDs; or VGs that are not cloned but just happen to have the same name. In normal operation you cannot create this situation, but you can do it outside LVM, eg. by cloning disk images or by bit twiddling inside the LVM metadata.</p> <p>This command also clears the LVM cache and performs a volume group scan.</p> <p>You can filter whole block devices or individual partitions.</p> <p>You cannot use this if any VG is currently in use (eg. contains a mounted filesystem), even if you are not filtering out that VG.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;lvremove ($device);</dt> 
<dd>Remove an LVM logical volume &quot;device&quot;, where &quot;device&quot; is the path to the LV, such as <i>/dev/VG/LV</i>. <p>You can also remove all LVs in a volume group by specifying the VG name, <i>/dev/VG</i>.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;lvrename ($logvol, $newlogvol);</dt> 
<dd>Rename a logical volume &quot;logvol&quot; with the new name &quot;newlogvol&quot;.</dd> 
<dt>$g-&gt;lvresize ($device, $mbytes);</dt> 
<dd>This resizes (expands or shrinks) an existing LVM logical volume to &quot;mbytes&quot;. When reducing, data in the reduced part is lost. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;lvresize_free ($lv, $percent);</dt> 
<dd>This expands an existing logical volume &quot;lv&quot; so that it fills &quot;pc&quot; % of the remaining free space in the volume group. Commonly you would call this with pc = 100 which expands the logical volume as much as possible, using all remaining free space in the volume group. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@logvols = $g-&gt;lvs ();</dt> 
<dd>List all the logical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) command. <p>This returns a list of the logical volume device names (eg. <i>/dev/VolGroup00/LogVol00</i>).</p> <p>See also &quot;$g-&gt;lvs_full&quot;, &quot;$g-&gt;list_filesystems&quot;.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@logvols = $g-&gt;lvs_full ();</dt> 
<dd>List all the logical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) command. The &quot;full&quot; version includes all fields. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$uuid = $g-&gt;lvuuid ($device);</dt> 
<dd>This command returns the UUID of the LVM LV &quot;device&quot;.</dd> 
<dt>@xattrs = $g-&gt;lxattrlist ($path, \@names);</dt> 
<dd>This call allows you to get the extended attributes of multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory. <p>On return you get a flat list of xattr structs which must be interpreted sequentially. The first xattr struct always has a zero-length &quot;attrname&quot;. &quot;attrval&quot; in this struct is zero-length to indicate there was an error doing &quot;$g-&gt;lgetxattr&quot; for this file, <i>or</i> is a C string which is a decimal number (the number of following attributes for this file, which could be &quot;0&quot;). Then after the first xattr struct are the zero or more attributes for the first named file. This repeats for the second and subsequent files.</p> <p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips. See also &quot;$g-&gt;lstatlist&quot; for a similarly efficient call for getting standard stats.</p> <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$disks = $g-&gt;max_disks ();</dt> 
<dd>Return the maximum number of disks that may be added to a handle (eg. by &quot;$g-&gt;add_drive_opts&quot; and similar calls). <p>This function was added in libguestfs 1.19.7. In previous versions of libguestfs the limit was 25.</p> <p>See &quot;MAXIMUM NUMBER OF DISKS&quot; in <b>guestfs</b>(3) for additional information on this topic.</p> </dd> 
<dt>$g-&gt;md_create ($name, \@devices [, missingbitmap =&gt; $missingbitmap] [, nrdevices =&gt; $nrdevices] [, spare =&gt; $spare] [, chunk =&gt; $chunk] [, level =&gt; $level]);</dt> 
<dd>Create a Linux md (RAID) device named &quot;name&quot; on the devices in the list &quot;devices&quot;. <p>The optional parameters are:</p> </dd>
</dl> <dl> 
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
</dl> <p>This function depends on the feature &quot;mdadm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>%info = $g-&gt;md_detail ($md);</dt> 
<dd>This command exposes the output of &quot;mdadm -DY &lt;md&gt;&quot;. The following fields are usually present in the returned hash. Other fields may also be present.</dd>
</dl> <dl> 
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
</dl> <p>This function depends on the feature &quot;mdadm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>@devices = $g-&gt;md_stat ($md);</dt> 
<dd>This call returns a list of the underlying devices which make up the single software RAID array device &quot;md&quot;. <p>To get a list of software RAID devices, call &quot;$g-&gt;list_md_devices&quot;.</p> <p>Each structure returned corresponds to one device along with additional status information:</p> </dd>
</dl> <dl> 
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
</dl>  <p>This function depends on the feature &quot;mdadm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;md_stop ($md);</dt> 
<dd>This command deactivates the MD array named &quot;md&quot;. The device is stopped, but it is not destroyed or zeroed. <p>This function depends on the feature &quot;mdadm&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mkdir ($path);</dt> 
<dd>Create a directory named &quot;path&quot;.</dd> 
<dt>$g-&gt;mkdir_mode ($path, $mode);</dt> 
<dd>This command creates a directory, setting the initial permissions of the directory to &quot;mode&quot;. <p>For common Linux filesystems, the actual mode which is set will be &quot;mode &amp; ~umask &amp; 01777&quot;. Non-native-Linux filesystems may interpret the mode in other ways.</p> <p>See also &quot;$g-&gt;mkdir&quot;, &quot;$g-&gt;umask&quot;</p> </dd> 
<dt>$g-&gt;mkdir_p ($path);</dt> 
<dd>Create a directory named &quot;path&quot;, creating any parent directories as necessary. This is like the &quot;mkdir -p&quot; shell command.</dd> 
<dt>$dir = $g-&gt;mkdtemp ($tmpl);</dt> 
<dd>This command creates a temporary directory. The &quot;tmpl&quot; parameter should be a full pathname for the temporary directory name with the final six characters being &quot;XXXXXX&quot;. <p>For example: &quot;/tmp/myprogXXXXXX&quot; or &quot;/Temp/myprogXXXXXX&quot;, the second one being suitable for Windows filesystems.</p> <p>The name of the temporary directory that was created is returned.</p> <p>The temporary directory is created with mode 0700 and is owned by root.</p> <p>The caller is responsible for deleting the temporary directory and its contents after use.</p> <p>See also: <b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3)</p> </dd> 
<dt>$g-&gt;mke2fs ($device [, blockscount =&gt; $blockscount] [, blocksize =&gt; $blocksize] [, fragsize =&gt; $fragsize] [, blockspergroup =&gt; $blockspergroup] [, numberofgroups =&gt; $numberofgroups] [, bytesperinode =&gt; $bytesperinode] [, inodesize =&gt; $inodesize] [, journalsize =&gt; $journalsize] [, numberofinodes =&gt; $numberofinodes] [, stridesize =&gt; $stridesize] [, stripewidth =&gt; $stripewidth] [, maxonlineresize =&gt; $maxonlineresize] [, reservedblockspercentage =&gt; $reservedblockspercentage] [, mmpupdateinterval =&gt; $mmpupdateinterval] [, journaldevice =&gt; $journaldevice] [, label =&gt; $label] [, lastmounteddir =&gt; $lastmounteddir] [, creatoros =&gt; $creatoros] [, fstype =&gt; $fstype] [, usagetype =&gt; $usagetype] [, uuid =&gt; $uuid] [, forcecreate =&gt; $forcecreate] [, writesbandgrouponly =&gt; $writesbandgrouponly] [, lazyitableinit =&gt; $lazyitableinit] [, lazyjournalinit =&gt; $lazyjournalinit] [, testfs =&gt; $testfs] [, discard =&gt; $discard] [, quotatype =&gt; $quotatype] [, extent =&gt; $extent] [, filetype =&gt; $filetype] [, flexbg =&gt; $flexbg] [, hasjournal =&gt; $hasjournal] [, journaldev =&gt; $journaldev] [, largefile =&gt; $largefile] [, quota =&gt; $quota] [, resizeinode =&gt; $resizeinode] [, sparsesuper =&gt; $sparsesuper] [, uninitbg =&gt; $uninitbg]);</dt> 
<dd>&quot;mke2fs&quot; is used to create an ext2, ext3, or ext4 filesystem on &quot;device&quot;. <p>The optional &quot;blockscount&quot; is the size of the filesystem in blocks. If omitted it defaults to the size of &quot;device&quot;. Note if the filesystem is too small to contain a journal, &quot;mke2fs&quot; will silently create an ext2 filesystem instead.</p> </dd> 
<dt>$g-&gt;mke2fs_J ($fstype, $blocksize, $device, $journal);</dt> 
<dd>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on &quot;journal&quot;. It is equivalent to the command:  <pre> mke2fs -t fstype -b blocksize -J device=&lt;journal&gt; &lt;device&gt;
    </pre> <p>See also &quot;$g-&gt;mke2journal&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mke2fs_JL ($fstype, $blocksize, $device, $label);</dt> 
<dd>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on the journal labeled &quot;label&quot;. <p>See also &quot;$g-&gt;mke2journal_L&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mke2fs_JU ($fstype, $blocksize, $device, $uuid);</dt> 
<dd>This creates an ext2/3/4 filesystem on &quot;device&quot; with an external journal on the journal with UUID &quot;uuid&quot;. <p>See also &quot;$g-&gt;mke2journal_U&quot;.</p> <p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mke2journal ($blocksize, $device);</dt> 
<dd>This creates an ext2 external journal on &quot;device&quot;. It is equivalent to the command:  <pre> mke2fs -O journal_dev -b blocksize device
    </pre> <p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mke2journal_L ($blocksize, $label, $device);</dt> 
<dd>This creates an ext2 external journal on &quot;device&quot; with label &quot;label&quot;. <p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mke2journal_U ($blocksize, $uuid, $device);</dt> 
<dd>This creates an ext2 external journal on &quot;device&quot; with UUID &quot;uuid&quot;. <p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mke2fs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mkfifo ($mode, $path);</dt> 
<dd>This call creates a FIFO (named pipe) called &quot;path&quot; with mode &quot;mode&quot;. It is just a convenient wrapper around &quot;$g-&gt;mknod&quot;. <p>Unlike with &quot;$g-&gt;mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p> <p>The mode actually set is affected by the umask.</p> <p>This function depends on the feature &quot;mknod&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mkfs ($fstype, $device [, blocksize =&gt; $blocksize] [, features =&gt; $features] [, inode =&gt; $inode] [, sectorsize =&gt; $sectorsize] [, label =&gt; $label]);</dt> 
<dd>This function creates a filesystem on &quot;device&quot;. The filesystem type is &quot;fstype&quot;, for example &quot;ext3&quot;. <p>The optional arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;blocksize&quot;</dt> 
<dd>The filesystem block size. Supported block sizes depend on the filesystem type, but typically they are 1024, 2048 or 4096 for Linux ext2/3 filesystems. <p>For VFAT and NTFS the &quot;blocksize&quot; parameter is treated as the requested cluster size.</p> <p>For UFS block sizes, please see <b>mkfs.ufs</b>(8).</p> </dd> 
<dt>&quot;features&quot;</dt> 
<dd>This passes the <i>-O</i> parameter to the external mkfs program. <p>For certain filesystem types, this allows extra filesystem features to be selected. See <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) and <b>mkfs.ufs</b>(8) for more details.</p> <p>You cannot use this optional parameter with the &quot;gfs&quot; or &quot;gfs2&quot; filesystem type.</p> </dd> 
<dt>&quot;inode&quot;</dt> 
<dd>This passes the <i>-I</i> parameter to the external <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) program which sets the inode size (only for ext2/3/4 filesystems at present).</dd> 
<dt>&quot;sectorsize&quot;</dt> 
<dd>This passes the <i>-S</i> parameter to external <b>mkfs.ufs</b>(8) program, which sets sector size for ufs filesystem.</dd>
</dl> 
<dl> 
<dt>$g-&gt;mkfs_opts ($fstype, $device [, blocksize =&gt; $blocksize] [, features =&gt; $features] [, inode =&gt; $inode] [, sectorsize =&gt; $sectorsize] [, label =&gt; $label]);</dt> 
<dd>This is an alias of &quot;mkfs&quot;.</dd> 
<dt>$g-&gt;mkfs_b ($fstype, $blocksize, $device);</dt> 
<dd>This call is similar to &quot;$g-&gt;mkfs&quot;, but it allows you to control the block size of the resulting filesystem. Supported block sizes depend on the filesystem type, but typically they are 1024, 2048 or 4096 only. <p>For VFAT and NTFS the &quot;blocksize&quot; parameter is treated as the requested cluster size.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mkfs&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mkfs_btrfs (\@devices [, allocstart =&gt; $allocstart] [, bytecount =&gt; $bytecount] [, datatype =&gt; $datatype] [, leafsize =&gt; $leafsize] [, label =&gt; $label] [, metadata =&gt; $metadata] [, nodesize =&gt; $nodesize] [, sectorsize =&gt; $sectorsize]);</dt> 
<dd>Create a btrfs filesystem, allowing all configurables to be set. For more information on the optional arguments, see <b><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a></b>(8). <p>Since btrfs filesystems can span multiple devices, this takes a non-empty list of devices.</p> <p>To create general filesystems, use &quot;$g-&gt;mkfs&quot;.</p> <p>This function depends on the feature &quot;btrfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mklost_and_found ($mountpoint);</dt> 
<dd>Make the &quot;lost+found&quot; directory, normally in the root directory of an ext2/3/4 filesystem. &quot;mountpoint&quot; is the directory under which we try to create the &quot;lost+found&quot; directory.</dd> 
<dt>$g-&gt;mkmountpoint ($exemptpath);</dt> 
<dd>&quot;$g-&gt;mkmountpoint&quot; and &quot;$g-&gt;rmmountpoint&quot; are specialized calls that can be used to create extra mountpoints before mounting the first filesystem. <p>These calls are <i>only</i> necessary in some very limited circumstances, mainly the case where you want to mount a mix of unrelated and/or read-only filesystems together.</p> <p>For example, live CDs often contain a &quot;Russian doll&quot; nest of filesystems, an ISO outer layer, with a squashfs image inside, with an ext2/3 image inside that. You can unpack this as follows in guestfish:</p>  <pre> add-ro Fedora-11-i686-Live.iso
 run
 mkmountpoint /cd
 mkmountpoint /sqsh
 mkmountpoint /ext3fs
 mount /dev/sda /cd
 mount-loop /cd/LiveOS/squashfs.img /sqsh
 mount-loop /sqsh/LiveOS/ext3fs.img /ext3fs
    </pre> <p>The inner filesystem is now unpacked under the /ext3fs mountpoint.</p> <p>&quot;$g-&gt;mkmountpoint&quot; is not compatible with &quot;$g-&gt;umount_all&quot;. You may get unexpected errors if you try to mix these calls. It is safest to manually unmount filesystems and remove mountpoints after use.</p> <p>&quot;$g-&gt;umount_all&quot; unmounts filesystems by sorting the paths longest first, so for this to work for manual mountpoints, you must ensure that the innermost mountpoints have the longest pathnames, as in the example code above.</p> <p>For more details see &lt;https://bugzilla.redhat.com/show_bug.cgi?id=599503&gt;</p> <p>Autosync [see &quot;$g-&gt;set_autosync&quot;, this is set by default on handles] can cause &quot;$g-&gt;umount_all&quot; to be called when the handle is closed which can also trigger these issues.</p> </dd> 
<dt>$g-&gt;mknod ($mode, $devmajor, $devminor, $path);</dt> 
<dd>This call creates block or character special devices, or named pipes (FIFOs). <p>The &quot;mode&quot; parameter should be the mode, using the standard constants. &quot;devmajor&quot; and &quot;devminor&quot; are the device major and minor numbers, only used when creating block and character special devices.</p> <p>Note that, just like <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), the mode must be bitwise OR'd with S_IFBLK, S_IFCHR, S_IFIFO or S_IFSOCK (otherwise this call just creates a regular file). These constants are available in the standard Linux header files, or you can use &quot;$g-&gt;mknod_b&quot;, &quot;$g-&gt;mknod_c&quot; or &quot;$g-&gt;mkfifo&quot; which are wrappers around this command which bitwise OR in the appropriate constant for you.</p> <p>The mode actually set is affected by the umask.</p> <p>This function depends on the feature &quot;mknod&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mknod_b ($mode, $devmajor, $devminor, $path);</dt> 
<dd>This call creates a block device node called &quot;path&quot; with mode &quot;mode&quot; and device major/minor &quot;devmajor&quot; and &quot;devminor&quot;. It is just a convenient wrapper around &quot;$g-&gt;mknod&quot;. <p>Unlike with &quot;$g-&gt;mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p> <p>The mode actually set is affected by the umask.</p> <p>This function depends on the feature &quot;mknod&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mknod_c ($mode, $devmajor, $devminor, $path);</dt> 
<dd>This call creates a char device node called &quot;path&quot; with mode &quot;mode&quot; and device major/minor &quot;devmajor&quot; and &quot;devminor&quot;. It is just a convenient wrapper around &quot;$g-&gt;mknod&quot;. <p>Unlike with &quot;$g-&gt;mknod&quot;, &quot;mode&quot; <b>must</b> contain only permissions bits.</p> <p>The mode actually set is affected by the umask.</p> <p>This function depends on the feature &quot;mknod&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mksquashfs ($path, $filename [, compress =&gt; $compress] [, excludes =&gt; $excludes]);</dt> 
<dd>Create a squashfs filesystem for the specified &quot;path&quot;. <p>The optional &quot;compress&quot; flag controls compression. If not given, then the output compressed using &quot;gzip&quot;. Otherwise one of the following strings may be given to select the compression type of the squashfs: &quot;gzip&quot;, &quot;lzma&quot;, &quot;lzo&quot;, &quot;lz4&quot;, &quot;xz&quot;.</p> <p>The other optional arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;excludes&quot;</dt> 
<dd>A list of wildcards. Files are excluded if they match any of the wildcards.</dd>
</dl> <p>Please note that this API may fail when used to compress directories with large files, such as the resulting squashfs will be over 3GB big.</p>
<p>This function depends on the feature &quot;squashfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;mkswap ($device [, label =&gt; $label] [, uuid =&gt; $uuid]);</dt> 
<dd>Create a Linux swap partition on &quot;device&quot;. <p>The option arguments &quot;label&quot; and &quot;uuid&quot; allow you to set the label and/or UUID of the new swap partition.</p> </dd> 
<dt>$g-&gt;mkswap_opts ($device [, label =&gt; $label] [, uuid =&gt; $uuid]);</dt> 
<dd>This is an alias of &quot;mkswap&quot;.</dd> 
<dt>$g-&gt;mkswap_L ($label, $device);</dt> 
<dd>Create a swap partition on &quot;device&quot; with label &quot;label&quot;. <p>Note that you cannot attach a swap label to a block device (eg. <i>/dev/sda</i>), just to a partition. This appears to be a limitation of the kernel or swap tools.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mkswap&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mkswap_U ($uuid, $device);</dt> 
<dd>Create a swap partition on &quot;device&quot; with UUID &quot;uuid&quot;. <p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;mkswap&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mkswap_file ($path);</dt> 
<dd>Create a swap file. <p>This command just writes a swap file signature to an existing file. To create the file itself, use something like &quot;$g-&gt;fallocate&quot;.</p> </dd> 
<dt>$path = $g-&gt;mktemp ($tmpl [, suffix =&gt; $suffix]);</dt> 
<dd>This command creates a temporary file. The &quot;tmpl&quot; parameter should be a full pathname for the temporary directory name with the final six characters being &quot;XXXXXX&quot;. <p>For example: &quot;/tmp/myprogXXXXXX&quot; or &quot;/Temp/myprogXXXXXX&quot;, the second one being suitable for Windows filesystems.</p> <p>The name of the temporary file that was created is returned.</p> <p>The temporary file is created with mode 0600 and is owned by root.</p> <p>The caller is responsible for deleting the temporary file after use.</p> <p>If the optional &quot;suffix&quot; parameter is given, then the suffix (eg. &quot;.txt&quot;) is appended to the temporary name.</p> <p>See also: &quot;$g-&gt;mkdtemp&quot;.</p> </dd> 
<dt>$g-&gt;modprobe ($modulename);</dt> 
<dd>This loads a kernel module in the appliance. <p>This function depends on the feature &quot;linuxmodules&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;mount ($mountable, $mountpoint);</dt> 
<dd>Mount a guest disk at a position in the filesystem. Block devices are named <i>/dev/sda</i>, <i>/dev/sdb</i> and so on, as they were added to the guest. If those block devices contain partitions, they will have the usual names (eg. <i>/dev/sda1</i>). Also LVM <i>/dev/VG/LV</i>-style names can be used, or ‘mountable’ strings returned by &quot;$g-&gt;list_filesystems&quot; or &quot;$g-&gt;inspect_get_mountpoints&quot;. <p>The rules are the same as for <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2): A filesystem must first be mounted on <i>/</i> before others can be mounted. Other filesystems can only be mounted on directories which already exist.</p> <p>The mounted filesystem is writable, if we have sufficient permissions on the underlying device.</p> <p>Before libguestfs 1.13.16, this call implicitly added the options &quot;sync&quot; and &quot;noatime&quot;. The &quot;sync&quot; option greatly slowed writes and caused many problems for users. If your program might need to work with older versions of libguestfs, use &quot;$g-&gt;mount_options&quot; instead (using an empty string for the first parameter if you don't want any options).</p> </dd> 
<dt>$g-&gt;mount_9p ($mounttag, $mountpoint [, options =&gt; $options]);</dt> 
<dd>This call does nothing and returns an error. <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;mount_local ($localmountpoint [, readonly =&gt; $readonly] [, options =&gt; $options] [, cachetimeout =&gt; $cachetimeout] [, debugcalls =&gt; $debugcalls]);</dt> 
<dd>This call exports the libguestfs-accessible filesystem to a local mountpoint (directory) called &quot;localmountpoint&quot;. Ordinary reads and writes to files and directories under &quot;localmountpoint&quot; are redirected through libguestfs. <p>If the optional &quot;readonly&quot; flag is set to true, then writes to the filesystem return error &quot;EROFS&quot;.</p> <p>&quot;options&quot; is a comma-separated list of mount options. See <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) for some useful options.</p> <p>&quot;cachetimeout&quot; sets the timeout (in seconds) for cached directory entries. The default is 60 seconds. See <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) for further information.</p> <p>If &quot;debugcalls&quot; is set to true, then additional debugging information is generated for every FUSE call.</p> <p>When &quot;$g-&gt;mount_local&quot; returns, the filesystem is ready, but is not processing requests (access to it will block). You have to call &quot;$g-&gt;mount_local_run&quot; to run the main loop.</p> <p>See &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3) for full documentation.</p> </dd> 
<dt>$g-&gt;mount_local_run ();</dt> 
<dd>Run the main loop which translates kernel calls to libguestfs calls. <p>This should only be called after &quot;$g-&gt;mount_local&quot; returns successfully. The call will not return until the filesystem is unmounted.</p> <p><b>Note</b> you must <i>not</i> make concurrent libguestfs calls on the same handle from another thread.</p> <p>You may call this from a different thread than the one which called &quot;$g-&gt;mount_local&quot;, subject to the usual rules for threads and libguestfs (see &quot;MULTIPLE HANDLES AND MULTIPLE THREADS&quot; in <b>guestfs</b>(3)).</p> <p>See &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3) for full documentation.</p> </dd> 
<dt>$g-&gt;mount_loop ($file, $mountpoint);</dt> 
<dd>This command lets you mount <i>file</i> (a filesystem image in a file) on a mount point. It is entirely equivalent to the command &quot;mount -o loop file mountpoint&quot;.</dd> 
<dt>$g-&gt;mount_options ($options, $mountable, $mountpoint);</dt> 
<dd>This is the same as the &quot;$g-&gt;mount&quot; command, but it allows you to set the mount options as for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <i>-o</i> flag. <p>If the &quot;options&quot; parameter is an empty string, then no options are passed (all options default to whatever the filesystem uses).</p> </dd> 
<dt>$g-&gt;mount_ro ($mountable, $mountpoint);</dt> 
<dd>This is the same as the &quot;$g-&gt;mount&quot; command, but it mounts the filesystem with the read-only (<i>-o ro</i>) flag.</dd> 
<dt>$g-&gt;mount_vfs ($options, $vfstype, $mountable, $mountpoint);</dt> 
<dd>This is the same as the &quot;$g-&gt;mount&quot; command, but it allows you to set both the mount options and the vfstype as for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) <i>-o</i> and <i>-t</i> flags.</dd> 
<dt>$device = $g-&gt;mountable_device ($mountable);</dt> 
<dd>Returns the device name of a mountable. In quite a lot of cases, the mountable is the device name. <p>However this doesn't apply for btrfs subvolumes, where the mountable is a combination of both the device name and the subvolume path (see also &quot;$g-&gt;mountable_subvolume&quot; to extract the subvolume path of the mountable if any).</p> </dd> 
<dt>$subvolume = $g-&gt;mountable_subvolume ($mountable);</dt> 
<dd>Returns the subvolume path of a mountable. Btrfs subvolumes mountables are a combination of both the device name and the subvolume path (see also &quot;$g-&gt;mountable_device&quot; to extract the device of the mountable). <p>If the mountable does not represent a btrfs subvolume, then this function fails and the &quot;errno&quot; is set to &quot;EINVAL&quot;.</p> </dd> 
<dt>%mps = $g-&gt;mountpoints ();</dt> 
<dd>This call is similar to &quot;$g-&gt;mounts&quot;. That call returns a list of devices. This one returns a hash table (map) of device name to directory where the device is mounted.</dd> 
<dt>@devices = $g-&gt;mounts ();</dt> 
<dd>This returns the list of currently mounted filesystems. It returns the list of devices (eg. <i>/dev/sda1</i>, <i>/dev/VG/LV</i>). <p>Some internal mounts are not shown.</p> <p>See also: &quot;$g-&gt;mountpoints&quot;</p> </dd> 
<dt>$g-&gt;mv ($src, $dest);</dt> 
<dd>This moves a file from &quot;src&quot; to &quot;dest&quot; where &quot;dest&quot; is either a destination filename or destination directory. <p>See also: &quot;$g-&gt;rename&quot;.</p> </dd> 
<dt>$nrdisks = $g-&gt;nr_devices ();</dt> 
<dd>This returns the number of whole block devices that were added. This is the same as the number of devices that would be returned if you called &quot;$g-&gt;list_devices&quot;. <p>To find out the maximum number of devices that could be added, call &quot;$g-&gt;max_disks&quot;.</p> </dd> 
<dt>$status = $g-&gt;ntfs_3g_probe ($rw, $device);</dt> 
<dd>This command runs the <b><a href="/docs/linux/man/8-ntfs-3g-probe/">ntfs-3g.probe</a></b>(8) command which probes an NTFS &quot;device&quot; for mountability. (Not all NTFS volumes can be mounted read-write, and some cannot be mounted at all). <p>&quot;rw&quot; is a boolean flag. Set it to true if you want to test if the volume can be mounted read-write. Set it to false if you want to test if the volume can be mounted read-only.</p> <p>The return value is an integer which 0 if the operation would succeed, or some non-zero value documented in the <b><a href="/docs/linux/man/8-ntfs-3g-probe/">ntfs-3g.probe</a></b>(8) manual page.</p> <p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;ntfs_chmod ($device, $mode, $path [, recursive =&gt; $recursive]);</dt> 
<dd>Change file permissions on an NTFS filesystem with a chmod-style permission mask, using <b><a href="/docs/linux/man/8-ntfssecaudit/">ntfssecaudit</a></b>(8). Only numeric modes are supported. <p><i>Note</i>: When using this command from guestfish, &quot;mode&quot; by default would be decimal, unless you prefix it with 0 to get octal, ie. use 0700 not 700.</p> <p>The &quot;device&quot; parameter is the NTFS partition device (eg. &quot;/dev/sda5&quot;). This must be unmounted. The &quot;mode&quot; parameter is the permission mode (eg. 0744). The &quot;path&quot; parameter is the file or directory path within the filesystem. If the optional &quot;recursive&quot; flag is set, directory permissions are set recursively.</p> <p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;ntfscat_i ($device, $inode, $filename);</dt> 
<dd>Download a file given its inode from a NTFS filesystem and save it as <i>filename</i> on the local machine. <p>This allows to download some otherwise inaccessible files such as the ones within the $Extend folder.</p> <p>The filesystem from which to extract the file must be unmounted, otherwise the call will fail.</p> </dd> 
<dt>$g-&gt;ntfsclone_in ($backupfile, $device);</dt> 
<dd>Restore the &quot;backupfile&quot; (from a previous call to &quot;$g-&gt;ntfsclone_out&quot;) to &quot;device&quot;, overwriting any existing contents of this device. <p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;ntfsclone_out ($device, $backupfile [, metadataonly =&gt; $metadataonly] [, rescue =&gt; $rescue] [, ignorefscheck =&gt; $ignorefscheck] [, preservetimestamps =&gt; $preservetimestamps] [, force =&gt; $force]);</dt> 
<dd>Stream the NTFS filesystem &quot;device&quot; to the local file &quot;backupfile&quot;. The format used for the backup file is a special format used by the <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) tool. <p>If the optional &quot;metadataonly&quot; flag is true, then <i>only</i> the metadata is saved, losing all the user data (this is useful for diagnosing some filesystem problems).</p> <p>The optional &quot;rescue&quot;, &quot;ignorefscheck&quot;, &quot;preservetimestamps&quot; and &quot;force&quot; flags have precise meanings detailed in the <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) man page.</p> <p>Use &quot;$g-&gt;ntfsclone_in&quot; to restore the file back to a libguestfs device.</p> <p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;ntfsfix ($device [, clearbadsectors =&gt; $clearbadsectors]);</dt> 
<dd>This command repairs some fundamental NTFS inconsistencies, resets the NTFS journal file, and schedules an NTFS consistency check for the first boot into Windows. <p>This is <i>not</i> an equivalent of Windows &quot;chkdsk&quot;. It does <i>not</i> scan the filesystem for inconsistencies.</p> <p>The optional &quot;clearbadsectors&quot; flag clears the list of bad sectors. This is useful after cloning a disk with bad sectors to a new disk.</p> <p>This function depends on the feature &quot;ntfs3g&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;ntfsresize ($device [, size =&gt; $size] [, force =&gt; $force]);</dt> 
<dd>This command resizes an NTFS filesystem, expanding or shrinking it to the size of the underlying device. <p>The optional parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;size&quot;</dt> 
<dd>The new size (in bytes) of the filesystem. If omitted, the filesystem is resized to fit the container (eg. partition).</dd> 
<dt>&quot;force&quot;</dt> 
<dd>If this option is true, then force the resize of the filesystem even if the filesystem is marked as requiring a consistency check. <p>After the resize operation, the filesystem is always marked as requiring a consistency check (for safety). You have to boot into Windows to perform this check and clear this condition. If you <i>don't</i> set the &quot;force&quot; option then it is not possible to call &quot;$g-&gt;ntfsresize&quot; multiple times on a single filesystem without booting into Windows between each resize.</p> </dd>
</dl> <p>See also <b><a href="/docs/linux/man/8-ntfsresize/">ntfsresize</a></b>(8).</p>
<p>This function depends on the feature &quot;ntfsprogs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;ntfsresize_opts ($device [, size =&gt; $size] [, force =&gt; $force]);</dt> 
<dd>This is an alias of &quot;ntfsresize&quot;.</dd> 
<dt>$g-&gt;ntfsresize_size ($device, $size);</dt> 
<dd>This command is the same as &quot;$g-&gt;ntfsresize&quot; except that it allows you to specify the new size (in bytes) explicitly. <p>This function depends on the feature &quot;ntfsprogs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;ntfsresize&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;parse_environment ();</dt> 
<dd>Parse the program’s environment and set flags in the handle accordingly. For example if &quot;LIBGUESTFS_DEBUG=1&quot; then the ‘verbose’ flag is set in the handle. <p><i>Most programs do not need to call this</i>. It is done implicitly when you call &quot;$g-&gt;create&quot;.</p> <p>See &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3) for a list of environment variables that can affect libguestfs handles. See also &quot;guestfs_create_flags&quot; in <b>guestfs</b>(3), and &quot;$g-&gt;parse_environment_list&quot;.</p> </dd> 
<dt>$g-&gt;parse_environment_list (\@environment);</dt> 
<dd>Parse the list of strings in the argument &quot;environment&quot; and set flags in the handle accordingly. For example if &quot;LIBGUESTFS_DEBUG=1&quot; is a string in the list, then the ‘verbose’ flag is set in the handle. <p>This is the same as &quot;$g-&gt;parse_environment&quot; except that it parses an explicit list of strings instead of the program's environment.</p> </dd> 
<dt>$g-&gt;part_add ($device, $prlogex, $startsect, $endsect);</dt> 
<dd>This command adds a partition to &quot;device&quot;. If there is no partition table on the device, call &quot;$g-&gt;part_init&quot; first. <p>The &quot;prlogex&quot; parameter is the type of partition. Normally you should pass &quot;p&quot; or &quot;primary&quot; here, but MBR partition tables also support &quot;l&quot; (or &quot;logical&quot;) and &quot;e&quot; (or &quot;extended&quot;) partition types.</p> <p>&quot;startsect&quot; and &quot;endsect&quot; are the start and end of the partition in <i>sectors</i>. &quot;endsect&quot; may be negative, which means it counts backwards from the end of the disk (-1 is the last sector).</p> <p>Creating a partition which covers the whole disk is not so easy. Use &quot;$g-&gt;part_disk&quot; to do that.</p> </dd> 
<dt>$g-&gt;part_del ($device, $partnum);</dt> 
<dd>This command deletes the partition numbered &quot;partnum&quot; on &quot;device&quot;. <p>Note that in the case of MBR partitioning, deleting an extended partition also deletes any logical partitions it contains.</p> </dd> 
<dt>$g-&gt;part_disk ($device, $parttype);</dt> 
<dd>This command is simply a combination of &quot;$g-&gt;part_init&quot; followed by &quot;$g-&gt;part_add&quot; to create a single primary partition covering the whole disk. <p>&quot;parttype&quot; is the partition table type, usually &quot;mbr&quot; or &quot;gpt&quot;, but other possible values are described in &quot;$g-&gt;part_init&quot;.</p> </dd> 
<dt>$g-&gt;part_expand_gpt ($device);</dt> 
<dd>Move backup GPT data structures to the end of the disk. This is useful in case of in-place image expand since disk space after backup GPT header is not usable. This is equivalent to &quot;sgdisk -e&quot;. <p>See also <b><a href="/docs/linux/man/8-sgdisk/">sgdisk</a></b>(8).</p> <p>This function depends on the feature &quot;gdisk&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$bootable = $g-&gt;part_get_bootable ($device, $partnum);</dt> 
<dd>This command returns true if the partition &quot;partnum&quot; on &quot;device&quot; has the bootable flag set. <p>See also &quot;$g-&gt;part_set_bootable&quot;.</p> </dd> 
<dt>$guid = $g-&gt;part_get_disk_guid ($device);</dt> 
<dd>Return the disk identifier (GUID) of a GPT-partitioned &quot;device&quot;. Behaviour is undefined for other partition types.</dd> 
<dt>$attributes = $g-&gt;part_get_gpt_attributes ($device, $partnum);</dt> 
<dd>Return the attribute flags of numbered GPT partition &quot;partnum&quot;. An error is returned for MBR partitions.</dd> 
<dt>$guid = $g-&gt;part_get_gpt_guid ($device, $partnum);</dt> 
<dd>Return the GUID of numbered GPT partition &quot;partnum&quot;.</dd> 
<dt>$guid = $g-&gt;part_get_gpt_type ($device, $partnum);</dt> 
<dd>Return the type GUID of numbered GPT partition &quot;partnum&quot;.</dd> 
<dt>$idbyte = $g-&gt;part_get_mbr_id ($device, $partnum);</dt> 
<dd>Returns the MBR type byte (also known as the ID byte) from the numbered partition &quot;partnum&quot;. <p>Note that only MBR (old DOS-style) partitions have type bytes. You will get undefined results for other partition table types (see &quot;$g-&gt;part_get_parttype&quot;).</p> </dd> 
<dt>$partitiontype = $g-&gt;part_get_mbr_part_type ($device, $partnum);</dt> 
<dd>This returns the partition type of an MBR partition numbered &quot;partnum&quot; on device &quot;device&quot;. <p>It returns &quot;primary&quot;, &quot;logical&quot;, or &quot;extended&quot;.</p> </dd> 
<dt>$name = $g-&gt;part_get_name ($device, $partnum);</dt> 
<dd>This gets the partition name on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1. <p>The partition name can only be read on certain types of partition table. This works on &quot;gpt&quot; but not on &quot;mbr&quot; partitions.</p> </dd> 
<dt>$parttype = $g-&gt;part_get_parttype ($device);</dt> 
<dd>This command examines the partition table on &quot;device&quot; and returns the partition table type (format) being used. <p>Common return values include: &quot;msdos&quot; (a DOS/Windows style MBR partition table), &quot;gpt&quot; (a GPT/EFI-style partition table). Other values are possible, although unusual. See &quot;$g-&gt;part_init&quot; for a full list.</p> </dd> 
<dt>$g-&gt;part_init ($device, $parttype);</dt> 
<dd>This creates an empty partition table on &quot;device&quot; of one of the partition types listed below. Usually &quot;parttype&quot; should be either &quot;msdos&quot; or &quot;gpt&quot; (for large disks). <p>Initially there are no partitions. Following this, you should call &quot;$g-&gt;part_add&quot; for each partition required.</p> <p>Possible values for &quot;parttype&quot; are:</p> </dd>
</dl> <dl> 
<dt>&quot;efi&quot;</dt> 
 
<dt>&quot;gpt&quot;</dt> 
<dd>Intel EFI / GPT partition table. <p>This is recommended for &gt;= 2 TB partitions that will be accessed from Linux and Intel-based Mac OS X. It also has limited backwards compatibility with the &quot;mbr&quot; format.</p> </dd> 
<dt>&quot;mbr&quot;</dt> 
 
<dt>&quot;msdos&quot;</dt> 
<dd>The standard PC &quot;Master Boot Record&quot; (MBR) format used by MS-DOS and Windows. This partition type will <b>only</b> work for device sizes up to 2 TB. For large disks we recommend using &quot;gpt&quot;.</dd>
</dl> <p>Other partition table types that may work but are not supported include:</p>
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
</dl> 
<dl> 
<dt>@partitions = $g-&gt;part_list ($device);</dt> 
<dd>This command parses the partition table on &quot;device&quot; and returns the list of partitions found. <p>The fields in the returned structure are:</p> </dd>
</dl> <dl> 
<dt>&quot;part_num&quot;</dt> 
<dd>Partition number, counting from 1.</dd> 
<dt>&quot;part_start&quot;</dt> 
<dd>Start of the partition <i>in bytes</i>. To get sectors you have to divide by the device’s sector size, see &quot;$g-&gt;blockdev_getss&quot;.</dd> 
<dt>&quot;part_end&quot;</dt> 
<dd>End of the partition in bytes.</dd> 
<dt>&quot;part_size&quot;</dt> 
<dd>Size of the partition in bytes.</dd>
</dl> 
<dl> 
<dt>$g-&gt;part_resize ($device, $partnum, $endsect);</dt> 
<dd>This command resizes the partition numbered &quot;partnum&quot; on &quot;device&quot; by moving the end position. <p>Note that this does not modify any filesystem present in the partition. If you wish to do this, you will need to use filesystem resizing commands like &quot;$g-&gt;resize2fs&quot;.</p> <p>When growing a partition you will want to grow the filesystem afterwards, but when shrinking, you need to shrink the filesystem before the partition.</p> </dd> 
<dt>$g-&gt;part_set_bootable ($device, $partnum, $bootable);</dt> 
<dd>This sets the bootable flag on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1. <p>The bootable flag is used by some operating systems (notably Windows) to determine which partition to boot from. It is by no means universally recognized.</p> </dd> 
<dt>$g-&gt;part_set_disk_guid ($device, $guid);</dt> 
<dd>Set the disk identifier (GUID) of a GPT-partitioned &quot;device&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</dd> 
<dt>$g-&gt;part_set_disk_guid_random ($device);</dt> 
<dd>Set the disk identifier (GUID) of a GPT-partitioned &quot;device&quot; to a randomly generated value. Return an error if the partition table of &quot;device&quot; isn't GPT.</dd> 
<dt>$g-&gt;part_set_gpt_attributes ($device, $partnum, $attributes);</dt> 
<dd>Set the attribute flags of numbered GPT partition &quot;partnum&quot; to &quot;attributes&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT. <p>See &lt;https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_entries&gt; for a useful list of partition attributes.</p> </dd> 
<dt>$g-&gt;part_set_gpt_guid ($device, $partnum, $guid);</dt> 
<dd>Set the GUID of numbered GPT partition &quot;partnum&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID.</dd> 
<dt>$g-&gt;part_set_gpt_type ($device, $partnum, $guid);</dt> 
<dd>Set the type GUID of numbered GPT partition &quot;partnum&quot; to &quot;guid&quot;. Return an error if the partition table of &quot;device&quot; isn't GPT, or if &quot;guid&quot; is not a valid GUID. <p>See &lt;https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs&gt; for a useful list of type GUIDs.</p> </dd> 
<dt>$g-&gt;part_set_mbr_id ($device, $partnum, $idbyte);</dt> 
<dd>Sets the MBR type byte (also known as the ID byte) of the numbered partition &quot;partnum&quot; to &quot;idbyte&quot;. Note that the type bytes quoted in most documentation are in fact hexadecimal numbers, but usually documented without any leading &quot;0x&quot; which might be confusing. <p>Note that only MBR (old DOS-style) partitions have type bytes. You will get undefined results for other partition table types (see &quot;$g-&gt;part_get_parttype&quot;).</p> </dd> 
<dt>$g-&gt;part_set_name ($device, $partnum, $name);</dt> 
<dd>This sets the partition name on partition numbered &quot;partnum&quot; on device &quot;device&quot;. Note that partitions are numbered from 1. <p>The partition name can only be set on certain types of partition table. This works on &quot;gpt&quot; but not on &quot;mbr&quot; partitions.</p> </dd> 
<dt>$device = $g-&gt;part_to_dev ($partition);</dt> 
<dd>This function takes a partition name (eg. &quot;/dev/sdb1&quot;) and removes the partition number, returning the device name (eg. &quot;/dev/sdb&quot;). <p>The named partition must exist, for example as a string returned from &quot;$g-&gt;list_partitions&quot;.</p> <p>See also &quot;$g-&gt;part_to_partnum&quot;, &quot;$g-&gt;device_index&quot;.</p> </dd> 
<dt>$partnum = $g-&gt;part_to_partnum ($partition);</dt> 
<dd>This function takes a partition name (eg. &quot;/dev/sdb1&quot;) and returns the partition number (eg. 1). <p>The named partition must exist, for example as a string returned from &quot;$g-&gt;list_partitions&quot;.</p> <p>See also &quot;$g-&gt;part_to_dev&quot;.</p> </dd> 
<dt>$g-&gt;ping_daemon ();</dt> 
<dd>This is a test probe into the guestfs daemon running inside the libguestfs appliance. Calling this function checks that the daemon responds to the ping message, without affecting the daemon or attached block device(s) in any other way.</dd> 
<dt>$content = $g-&gt;pread ($path, $count, $offset);</dt> 
<dd>This command lets you read part of a file. It reads &quot;count&quot; bytes of the file, starting at &quot;offset&quot;, from file &quot;path&quot;. <p>This may read fewer bytes than requested. For further details see the <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) system call.</p> <p>See also &quot;$g-&gt;pwrite&quot;, &quot;$g-&gt;pread_device&quot;.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$content = $g-&gt;pread_device ($device, $count, $offset);</dt> 
<dd>This command lets you read part of a block device. It reads &quot;count&quot; bytes of &quot;device&quot;, starting at &quot;offset&quot;. <p>This may read fewer bytes than requested. For further details see the <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) system call.</p> <p>See also &quot;$g-&gt;pread&quot;.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;pvchange_uuid ($device);</dt> 
<dd>Generate a new random UUID for the physical volume &quot;device&quot;. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;pvchange_uuid_all ();</dt> 
<dd>Generate new random UUIDs for all physical volumes. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;pvcreate ($device);</dt> 
<dd>This creates an LVM physical volume on the named &quot;device&quot;, where &quot;device&quot; should usually be a partition name such as <i>/dev/sda1</i>. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;pvremove ($device);</dt> 
<dd>This wipes a physical volume &quot;device&quot; so that LVM will no longer recognise it. <p>The implementation uses the <b><a href="/docs/linux/man/8-pvremove/">pvremove</a></b>(8) command which refuses to wipe physical volumes that contain any volume groups, so you have to remove those first.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;pvresize ($device);</dt> 
<dd>This resizes (expands or shrinks) an existing LVM physical volume to match the new size of the underlying device. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;pvresize_size ($device, $size);</dt> 
<dd>This command is the same as &quot;$g-&gt;pvresize&quot; except that it allows you to specify the new size (in bytes) explicitly. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@physvols = $g-&gt;pvs ();</dt> 
<dd>List all the physical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) command. <p>This returns a list of just the device names that contain PVs (eg. <i>/dev/sda2</i>).</p> <p>See also &quot;$g-&gt;pvs_full&quot;.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@physvols = $g-&gt;pvs_full ();</dt> 
<dd>List all the physical volumes detected. This is the equivalent of the <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8) command. The &quot;full&quot; version includes all fields. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$uuid = $g-&gt;pvuuid ($device);</dt> 
<dd>This command returns the UUID of the LVM PV &quot;device&quot;.</dd> 
<dt>$nbytes = $g-&gt;pwrite ($path, $content, $offset);</dt> 
<dd>This command writes to part of a file. It writes the data buffer &quot;content&quot; to the file &quot;path&quot; starting at offset &quot;offset&quot;. <p>This command implements the <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call, and like that system call it may not write the full data requested. The return value is the number of bytes that were actually written to the file. This could even be 0, although short writes are unlikely for regular files in ordinary circumstances.</p> <p>See also &quot;$g-&gt;pread&quot;, &quot;$g-&gt;pwrite_device&quot;.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$nbytes = $g-&gt;pwrite_device ($device, $content, $offset);</dt> 
<dd>This command writes to part of a device. It writes the data buffer &quot;content&quot; to &quot;device&quot; starting at offset &quot;offset&quot;. <p>This command implements the <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call, and like that system call it may not write the full data requested (although short writes to disk devices and partitions are probably impossible with standard Linux kernels).</p> <p>See also &quot;$g-&gt;pwrite&quot;.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$content = $g-&gt;read_file ($path);</dt> 
<dd>This call returns the contents of the file &quot;path&quot; as a buffer. <p>Unlike &quot;$g-&gt;cat&quot;, this function can correctly handle files that contain embedded ASCII NUL characters.</p> </dd> 
<dt>@lines = $g-&gt;read_lines ($path);</dt> 
<dd>Return the contents of the file named &quot;path&quot;. <p>The file contents are returned as a list of lines. Trailing &quot;LF&quot; and &quot;CRLF&quot; character sequences are <i>not</i> returned.</p> <p>Note that this function cannot correctly handle binary files (specifically, files containing &quot;\0&quot; character which is treated as end of string). For those you need to use the &quot;$g-&gt;read_file&quot; function and split the buffer into lines yourself.</p> </dd> 
<dt>@entries = $g-&gt;readdir ($dir);</dt> 
<dd>This returns the list of directory entries in directory &quot;dir&quot;. <p>All entries in the directory are returned, including &quot;.&quot; and &quot;..&quot;. The entries are <i>not</i> sorted, but returned in the same order as the underlying filesystem.</p> <p>Also this call returns basic file type information about each file. The &quot;ftyp&quot; field will contain one of the following characters:</p> </dd>
</dl> <dl> 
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
</dl> <p>This function is primarily intended for use by programs. To get a simple list of names, use &quot;$g-&gt;ls&quot;. To get a printable directory for human consumption, use &quot;$g-&gt;ll&quot;.</p> <dl> 
<dt>$link = $g-&gt;readlink ($path);</dt> 
<dd>This command reads the target of a symbolic link.</dd> 
<dt>@links = $g-&gt;readlinklist ($path, \@names);</dt> 
<dd>This call allows you to do a &quot;readlink&quot; operation on multiple files, where all files are in the directory &quot;path&quot;. &quot;names&quot; is the list of files from this directory. <p>On return you get a list of strings, with a one-to-one correspondence to the &quot;names&quot; list. Each string is the value of the symbolic link.</p> <p>If the <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) operation fails on any name, then the corresponding result string is the empty string &quot;&quot;. However the whole operation is completed even if there were <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2) errors, and so you can call this function with names where you don't know if they are symbolic links already (albeit slightly less efficient).</p> <p>This call is intended for programs that want to efficiently list a directory contents without making many round-trips.</p> </dd> 
<dt>$rpath = $g-&gt;realpath ($path);</dt> 
<dd>Return the canonicalized absolute pathname of &quot;path&quot;. The returned path has no &quot;.&quot;, &quot;..&quot; or symbolic link path elements.</dd> 
<dt>$g-&gt;remount ($mountpoint [, rw =&gt; $rw]);</dt> 
<dd>This call allows you to change the &quot;rw&quot; (readonly/read-write) flag on an already mounted filesystem at &quot;mountpoint&quot;, converting a readonly filesystem to be read-write, or vice-versa. <p>Note that at the moment you must supply the &quot;optional&quot; &quot;rw&quot; parameter. In future we may allow other flags to be adjusted.</p> </dd> 
<dt>$g-&gt;remove_drive ($label);</dt> 
<dd>This call does nothing and returns an error. <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;removexattr ($xattr, $path);</dt> 
<dd>This call removes the extended attribute named &quot;xattr&quot; of the file &quot;path&quot;. <p>See also: &quot;$g-&gt;lremovexattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p> <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;rename ($oldpath, $newpath);</dt> 
<dd>Rename a file to a new place on the same filesystem. This is the same as the Linux <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) system call. In most cases you are better to use &quot;$g-&gt;mv&quot; instead.</dd> 
<dt>$g-&gt;resize2fs ($device);</dt> 
<dd>This resizes an ext2, ext3 or ext4 filesystem to match the size of the underlying device. <p>See also &quot;RESIZE2FS ERRORS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;resize2fs_M ($device);</dt> 
<dd>This command is the same as &quot;$g-&gt;resize2fs&quot;, but the filesystem is resized to its minimum size. This works like the <i>-M</i> option to the <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8) command. <p>To get the resulting size of the filesystem you should call &quot;$g-&gt;tune2fs_l&quot; and read the &quot;Block size&quot; and &quot;Block count&quot; values. These two numbers, multiplied together, give the resulting size of the minimal filesystem in bytes.</p> <p>See also &quot;RESIZE2FS ERRORS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;resize2fs_size ($device, $size);</dt> 
<dd>This command is the same as &quot;$g-&gt;resize2fs&quot; except that it allows you to specify the new size (in bytes) explicitly. <p>See also &quot;RESIZE2FS ERRORS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;rm ($path);</dt> 
<dd>Remove the single file &quot;path&quot;.</dd> 
<dt>$g-&gt;rm_f ($path);</dt> 
<dd>Remove the file &quot;path&quot;. <p>If the file doesn't exist, that error is ignored. (Other errors, eg. I/O errors or bad paths, are not ignored)</p> <p>This call cannot remove directories. Use &quot;$g-&gt;rmdir&quot; to remove an empty directory, or &quot;$g-&gt;rm_rf&quot; to remove directories recursively.</p> </dd> 
<dt>$g-&gt;rm_rf ($path);</dt> 
<dd>Remove the file or directory &quot;path&quot;, recursively removing the contents if its a directory. This is like the &quot;rm -rf&quot; shell command.</dd> 
<dt>$g-&gt;rmdir ($path);</dt> 
<dd>Remove the single directory &quot;path&quot;.</dd> 
<dt>$g-&gt;rmmountpoint ($exemptpath);</dt> 
<dd>This call removes a mountpoint that was previously created with &quot;$g-&gt;mkmountpoint&quot;. See &quot;$g-&gt;mkmountpoint&quot; for full details.</dd> 
<dt>$g-&gt;rsync ($src, $dest [, archive =&gt; $archive] [, deletedest =&gt; $deletedest]);</dt> 
<dd>This call may be used to copy or synchronize two directories under the same libguestfs handle. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily. <p>&quot;src&quot; and &quot;dest&quot; are the source and destination directories. Files are copied from &quot;src&quot; to &quot;dest&quot;.</p> <p>The optional arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;archive&quot;</dt> 
<dd>Turns on archive mode. This is the same as passing the <i>--archive</i> flag to &quot;rsync&quot;.</dd> 
<dt>&quot;deletedest&quot;</dt> 
<dd>Delete files at the destination that do not exist at the source.</dd>
</dl> <p>This function depends on the feature &quot;rsync&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>$g-&gt;rsync_in ($remote, $dest [, archive =&gt; $archive] [, deletedest =&gt; $deletedest]);</dt> 
<dd>This call may be used to copy or synchronize the filesystem on the host or on a remote computer with the filesystem within libguestfs. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily. <p>This call only works if the network is enabled. See &quot;$g-&gt;set_network&quot; or the <i>--network</i> option to various tools like <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> <p>Files are copied from the remote server and directory specified by &quot;remote&quot; to the destination directory &quot;dest&quot;.</p> <p>The format of the remote server string is defined by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Note that there is no way to supply a password or passphrase so the target must be set up not to require one.</p> <p>The optional arguments are the same as those of &quot;$g-&gt;rsync&quot;.</p> <p>This function depends on the feature &quot;rsync&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;rsync_out ($src, $remote [, archive =&gt; $archive] [, deletedest =&gt; $deletedest]);</dt> 
<dd>This call may be used to copy or synchronize the filesystem within libguestfs with a filesystem on the host or on a remote computer. This uses the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) program which uses a fast algorithm that avoids copying files unnecessarily. <p>This call only works if the network is enabled. See &quot;$g-&gt;set_network&quot; or the <i>--network</i> option to various tools like <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> <p>Files are copied from the source directory &quot;src&quot; to the remote server and directory specified by &quot;remote&quot;.</p> <p>The format of the remote server string is defined by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Note that there is no way to supply a password or passphrase so the target must be set up not to require one.</p> <p>The optional arguments are the same as those of &quot;$g-&gt;rsync&quot;.</p> <p>Globbing does not happen on the &quot;src&quot; parameter. In programs which use the API directly you have to expand wildcards yourself (see &quot;$g-&gt;glob_expand&quot;). In guestfish you can use the &quot;glob&quot; command (see &quot;glob&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1)), for example:</p>  <pre> &gt;&lt;fs&gt; glob rsync-out /* rsync://remote/
    </pre> <p>This function depends on the feature &quot;rsync&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;scrub_device ($device);</dt> 
<dd>This command writes patterns over &quot;device&quot; to make data retrieval more difficult. <p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p> <p>This function depends on the feature &quot;scrub&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;scrub_file ($file);</dt> 
<dd>This command writes patterns over a file to make data retrieval more difficult. <p>The file is <i>removed</i> after scrubbing.</p> <p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p> <p>This function depends on the feature &quot;scrub&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;scrub_freespace ($dir);</dt> 
<dd>This command creates the directory &quot;dir&quot; and then fills it with files until the filesystem is full, and scrubs the files as for &quot;$g-&gt;scrub_file&quot;, and deletes them. The intention is to scrub any free space on the partition containing &quot;dir&quot;. <p>It is an interface to the <b><a href="/docs/linux/man/1-scrub/">scrub</a></b>(1) program. See that manual page for more details.</p> <p>This function depends on the feature &quot;scrub&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;selinux_relabel ($specfile, $path [, force =&gt; $force]);</dt> 
<dd>SELinux relabel parts of the filesystem. <p>The &quot;specfile&quot; parameter controls the policy spec file used. You have to parse &quot;/etc/selinux/config&quot; to find the correct SELinux policy and then pass the spec file, usually: &quot;/etc/selinux/&quot; + <i>selinuxtype</i> + &quot;/contexts/files/file_contexts&quot;.</p> <p>The required &quot;path&quot; parameter is the top level directory where relabelling starts. Normally you should pass &quot;path&quot; as &quot;/&quot; to relabel the whole guest filesystem.</p> <p>The optional &quot;force&quot; boolean controls whether the context is reset for customizable files, and also whether the user, role and range parts of the file context is changed.</p> <p>This function depends on the feature &quot;selinuxrelabel&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;setfiles&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_append ($append);</dt> 
<dd>This function is used to add additional options to the libguestfs appliance kernel command line. <p>The default is &quot;NULL&quot; unless overridden by setting &quot;LIBGUESTFS_APPEND&quot; environment variable.</p> <p>Setting &quot;append&quot; to &quot;NULL&quot; means <i>no</i> additional options are passed (libguestfs always adds a few of its own).</p> </dd> 
<dt>$g-&gt;set_attach_method ($backend);</dt> 
<dd>Set the method that libguestfs uses to connect to the backend guestfsd daemon. <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;set_backend&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_autosync ($autosync);</dt> 
<dd>If &quot;autosync&quot; is true, this enables autosync. Libguestfs will make a best effort attempt to make filesystems consistent and synchronized when the handle is closed (also if the program exits without closing handles). <p>This is enabled by default (since libguestfs 1.5.24, previously it was disabled by default).</p> </dd> 
<dt>$g-&gt;set_backend ($backend);</dt> 
<dd>Set the method that libguestfs uses to connect to the backend guestfsd daemon. <p>This handle property was previously called the &quot;attach method&quot;.</p> <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;set_backend_setting ($name, $val);</dt> 
<dd>Append &quot;name=value&quot; to the backend settings string list. However if a string already exists matching &quot;name&quot; or beginning with &quot;name=&quot;, then that setting is replaced. <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;set_backend_settings (\@settings);</dt> 
<dd>Set a list of zero or more settings which are passed through to the current backend. Each setting is a string which is interpreted in a backend-specific way, or ignored if not understood by the backend. <p>The default value is an empty list, unless the environment variable &quot;LIBGUESTFS_BACKEND_SETTINGS&quot; was set when the handle was created. This environment variable contains a colon-separated list of settings.</p> <p>This call replaces all backend settings. If you want to replace a single backend setting, see &quot;$g-&gt;set_backend_setting&quot;. If you want to clear a single backend setting, see &quot;$g-&gt;clear_backend_setting&quot;.</p> <p>See &quot;BACKEND&quot; in <b>guestfs</b>(3), &quot;BACKEND SETTINGS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;set_cachedir ($cachedir);</dt> 
<dd>Set the directory used by the handle to store the appliance cache, when using a supermin appliance. The appliance is cached and shared between all handles which have the same effective user ID. <p>The environment variables &quot;LIBGUESTFS_CACHEDIR&quot; and &quot;TMPDIR&quot; control the default value: If &quot;LIBGUESTFS_CACHEDIR&quot; is set, then that is the default. Else if &quot;TMPDIR&quot; is set, then that is the default. Else <i>/var/tmp</i> is the default.</p> </dd> 
<dt>$g-&gt;set_direct ($direct);</dt> 
<dd>If the direct appliance mode flag is enabled, then stdin and stdout are passed directly through to the appliance once it is launched. <p>One consequence of this is that log messages aren't caught by the library and handled by &quot;$g-&gt;set_log_message_callback&quot;, but go straight to stdout.</p> <p>You probably don't want to use this unless you know what you are doing.</p> <p>The default is disabled.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;internal_get_console_socket&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_e2attrs ($file, $attrs [, clear =&gt; $clear]);</dt> 
<dd>This sets or clears the file attributes &quot;attrs&quot; associated with the inode <i>file</i>. <p>&quot;attrs&quot; is a string of characters representing file attributes. See &quot;$g-&gt;get_e2attrs&quot; for a list of possible attributes. Not all attributes can be changed.</p> <p>If optional boolean &quot;clear&quot; is not present or false, then the &quot;attrs&quot; listed are set in the inode.</p> <p>If &quot;clear&quot; is true, then the &quot;attrs&quot; listed are cleared in the inode.</p> <p>In both cases, other attributes not present in the &quot;attrs&quot; string are left unchanged.</p> <p>These attributes are only present when the file is located on an ext2/3/4 filesystem. Using this call on other filesystem types will result in an error.</p> </dd> 
<dt>$g-&gt;set_e2generation ($file, $generation);</dt> 
<dd>This sets the ext2 file generation of a file. <p>See &quot;$g-&gt;get_e2generation&quot;.</p> </dd> 
<dt>$g-&gt;set_e2label ($device, $label);</dt> 
<dd>This sets the ext2/3/4 filesystem label of the filesystem on &quot;device&quot; to &quot;label&quot;. Filesystem labels are limited to 16 characters. <p>You can use either &quot;$g-&gt;tune2fs_l&quot; or &quot;$g-&gt;get_e2label&quot; to return the existing label on a filesystem.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;set_label&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_e2uuid ($device, $uuid);</dt> 
<dd>This sets the ext2/3/4 filesystem UUID of the filesystem on &quot;device&quot; to &quot;uuid&quot;. The format of the UUID and alternatives such as &quot;clear&quot;, &quot;random&quot; and &quot;time&quot; are described in the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) manpage. <p>You can use &quot;$g-&gt;vfs_uuid&quot; to return the existing UUID of a filesystem.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;set_uuid&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_hv ($hv);</dt> 
<dd>Set the hypervisor binary that we will use. The hypervisor depends on the backend, but is usually the location of the qemu/KVM hypervisor. <p>You can also override this by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</p> <p>Note that you should call this function as early as possible after creating the handle. This is because some pre-launch operations depend on testing qemu features (by running &quot;qemu -help&quot;). If the qemu binary changes, we don't retest features, and so you might see inconsistent results. Using the environment variable &quot;LIBGUESTFS_HV&quot; is safest of all since that picks the qemu binary at the same time as the handle is created.</p> </dd> 
<dt>$g-&gt;set_identifier ($identifier);</dt> 
<dd>This is an informative string which the caller may optionally set in the handle. It is printed in various places, allowing the current handle to be identified in debugging output. <p>One important place is when tracing is enabled. If the identifier string is not an empty string, then trace messages change from this:</p>  <pre> libguestfs: trace: get_tmpdir
 libguestfs: trace: get_tmpdir = &quot;/tmp&quot;
    </pre> <p>to this:</p>  <pre> libguestfs: trace: ID: get_tmpdir
 libguestfs: trace: ID: get_tmpdir = &quot;/tmp&quot;
    </pre> <p>where &quot;ID&quot; is the identifier string set by this call.</p> <p>The identifier must only contain alphanumeric ASCII characters, underscore and minus sign. The default is the empty string.</p> <p>See also &quot;$g-&gt;set_program&quot;, &quot;$g-&gt;set_trace&quot;, &quot;$g-&gt;get_identifier&quot;.</p> </dd> 
<dt>$g-&gt;set_label ($mountable, $label);</dt> 
<dd>Set the filesystem label on &quot;mountable&quot; to &quot;label&quot;. <p>Only some filesystem types support labels, and libguestfs supports setting labels on only a subset of these.</p> </dd>
</dl> <dl> 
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
</dl> <p>If there is no support for changing the label for the type of the specified filesystem, set_label will fail and set errno as ENOTSUP.</p>
<p>To read the label on a filesystem, call &quot;$g-&gt;vfs_label&quot;.</p> <dl> 
<dt>$g-&gt;set_libvirt_requested_credential ($index, $cred);</dt> 
<dd>After requesting the &quot;index&quot;'th credential from the user, call this function to pass the answer back to libvirt. <p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> </dd> 
<dt>$g-&gt;set_libvirt_supported_credentials (\@creds);</dt> 
<dd>Call this function before setting an event handler for &quot;GUESTFS_EVENT_LIBVIRT_AUTH&quot;, to supply the list of credential types that the program knows how to process. <p>The &quot;creds&quot; list must be a non-empty list of strings. Possible strings are:</p> </dd>
</dl> <dl> 
<dt>&quot;username&quot;</dt> 
 
<dt>&quot;authname&quot;</dt> 
 
<dt>&quot;language&quot;</dt> 
 
<dt>&quot;cnonce&quot;</dt> 
 
<dt>&quot;passphrase&quot;</dt> 
 
<dt>&quot;echoprompt&quot;</dt> 
 
<dt>&quot;noechoprompt&quot;</dt> 
 
<dt>&quot;realm&quot;</dt> 
 
<dt>&quot;external&quot;</dt> 

</dl> <p>See libvirt documentation for the meaning of these credential types.</p>
<p>See &quot;LIBVIRT AUTHENTICATION&quot; in <b>guestfs</b>(3) for documentation and example code.</p> <dl> 
<dt>$g-&gt;set_memsize ($memsize);</dt> 
<dd>This sets the memory size in megabytes allocated to the hypervisor. This only has any effect if called before &quot;$g-&gt;launch&quot;. <p>You can also change this by setting the environment variable &quot;LIBGUESTFS_MEMSIZE&quot; before the handle is created.</p> <p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;set_network ($network);</dt> 
<dd>If &quot;network&quot; is true, then the network is enabled in the libguestfs appliance. The default is false. <p>This affects whether commands are able to access the network (see &quot;RUNNING COMMANDS&quot; in <b>guestfs</b>(3)).</p> <p>You must call this before calling &quot;$g-&gt;launch&quot;, otherwise it has no effect.</p> </dd> 
<dt>$g-&gt;set_path ($searchpath);</dt> 
<dd>Set the path that libguestfs searches for kernel and initrd.img. <p>The default is &quot;$libdir/guestfs&quot; unless overridden by setting &quot;LIBGUESTFS_PATH&quot; environment variable.</p> <p>Setting &quot;path&quot; to &quot;NULL&quot; restores the default path.</p> </dd> 
<dt>$g-&gt;set_pgroup ($pgroup);</dt> 
<dd>If &quot;pgroup&quot; is true, child processes are placed into their own process group. <p>The practical upshot of this is that signals like &quot;SIGINT&quot; (from users pressing &quot;^C&quot;) won't be received by the child process.</p> <p>The default for this flag is false, because usually you want &quot;^C&quot; to kill the subprocess. Guestfish sets this flag to true when used interactively, so that &quot;^C&quot; can cancel long-running commands gracefully (see &quot;$g-&gt;user_cancel&quot;).</p> </dd> 
<dt>$g-&gt;set_program ($program);</dt> 
<dd>Set the program name. This is an informative string which the main program may optionally set in the handle. <p>When the handle is created, the program name in the handle is set to the basename from &quot;argv[0]&quot;. The program name can never be &quot;NULL&quot;.</p> </dd> 
<dt>$g-&gt;set_qemu ($hv);</dt> 
<dd>Set the hypervisor binary (usually qemu) that we will use. <p>You can also override this by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</p> <p>Setting &quot;hv&quot; to &quot;NULL&quot; restores the default qemu binary.</p> <p>Note that you should call this function as early as possible after creating the handle. This is because some pre-launch operations depend on testing qemu features (by running &quot;qemu -help&quot;). If the qemu binary changes, we don't retest features, and so you might see inconsistent results. Using the environment variable &quot;LIBGUESTFS_HV&quot; is safest of all since that picks the qemu binary at the same time as the handle is created.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;set_hv&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_recovery_proc ($recoveryproc);</dt> 
<dd>If this is called with the parameter &quot;false&quot; then &quot;$g-&gt;launch&quot; does not create a recovery process. The purpose of the recovery process is to stop runaway hypervisor processes in the case where the main program aborts abruptly. <p>This only has any effect if called before &quot;$g-&gt;launch&quot;, and the default is true.</p> <p>About the only time when you would want to disable this is if the main process will fork itself into the background (&quot;daemonize&quot; itself). In this case the recovery process thinks that the main program has disappeared and so kills the hypervisor, which is not very helpful.</p> </dd> 
<dt>$g-&gt;set_selinux ($selinux);</dt> 
<dd>This sets the selinux flag that is passed to the appliance at boot time. The default is &quot;selinux=0&quot; (disabled). <p>Note that if SELinux is enabled, it is always in Permissive mode (&quot;enforcing=0&quot;).</p> <p>For more information on the architecture of libguestfs, see <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;selinux_relabel&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;set_smp ($smp);</dt> 
<dd>Change the number of virtual CPUs assigned to the appliance. The default is 1. Increasing this may improve performance, though often it has no effect. <p>This function must be called before &quot;$g-&gt;launch&quot;.</p> </dd> 
<dt>$g-&gt;set_tmpdir ($tmpdir);</dt> 
<dd>Set the directory used by the handle to store temporary files. <p>The environment variables &quot;LIBGUESTFS_TMPDIR&quot; and &quot;TMPDIR&quot; control the default value: If &quot;LIBGUESTFS_TMPDIR&quot; is set, then that is the default. Else if &quot;TMPDIR&quot; is set, then that is the default. Else <i>/tmp</i> is the default.</p> </dd> 
<dt>$g-&gt;set_trace ($trace);</dt> 
<dd>If the command trace flag is set to 1, then libguestfs calls, parameters and return values are traced. <p>If you want to trace C API calls into libguestfs (and other libraries) then possibly a better way is to use the external <b><a href="/docs/linux/man/1-ltrace/">ltrace</a></b>(1) command.</p> <p>Command traces are disabled unless the environment variable &quot;LIBGUESTFS_TRACE&quot; is defined and set to 1.</p> <p>Trace messages are normally sent to &quot;stderr&quot;, unless you register a callback to send them somewhere else (see &quot;$g-&gt;set_event_callback&quot;).</p> </dd> 
<dt>$g-&gt;set_uuid ($device, $uuid);</dt> 
<dd>Set the filesystem UUID on &quot;device&quot; to &quot;uuid&quot;. If this fails and the errno is ENOTSUP, means that there is no support for changing the UUID for the type of the specified filesystem. <p>Only some filesystem types support setting UUIDs.</p> <p>To read the UUID on a filesystem, call &quot;$g-&gt;vfs_uuid&quot;.</p> </dd> 
<dt>$g-&gt;set_uuid_random ($device);</dt> 
<dd>Set the filesystem UUID on &quot;device&quot; to a random UUID. If this fails and the errno is ENOTSUP, means that there is no support for changing the UUID for the type of the specified filesystem. <p>Only some filesystem types support setting UUIDs.</p> <p>To read the UUID on a filesystem, call &quot;$g-&gt;vfs_uuid&quot;.</p> </dd> 
<dt>$g-&gt;set_verbose ($verbose);</dt> 
<dd>If &quot;verbose&quot; is true, this turns on verbose messages. <p>Verbose messages are disabled unless the environment variable &quot;LIBGUESTFS_DEBUG&quot; is defined and set to 1.</p> <p>Verbose messages are normally sent to &quot;stderr&quot;, unless you register a callback to send them somewhere else (see &quot;$g-&gt;set_event_callback&quot;).</p> </dd> 
<dt>$g-&gt;setcon ($context);</dt> 
<dd>This sets the SELinux security context of the daemon to the string &quot;context&quot;. <p>See the documentation about SELINUX in <b>guestfs</b>(3).</p> <p>This function depends on the feature &quot;selinux&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;selinux_relabel&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;setfiles ($specfile, \@paths [, force =&gt; $force]);</dt> 
<dd>This invokes the SELinux &quot;setfiles&quot; command which is a low level tool used to relabel parts of the filesystem. <p>The &quot;specfile&quot; parameter controls the policy spec file used. You have to parse &quot;/etc/selinux/config&quot; to find the correct SELinux policy and then pass the spec file, usually: &quot;/etc/selinux/&quot; + <i>selinuxtype</i> + &quot;/contexts/files/file_contexts&quot;.</p> <p>The required &quot;paths&quot; parameter is the list of top level directories where relabelling starts. &quot;setfiles&quot; will only relabel up to filesystem boundaries so, for example, passing just &quot;/&quot; will relabel the whole root filesystem, but no other mounted filesystems. If the list is empty, setfiles is not called.</p> <p>The optional &quot;force&quot; boolean controls whether the context is reset for customizable files, and also whether the user, role and range parts of the file context is changed.</p> <p>This function depends on the feature &quot;selinuxrelabel&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;setxattr ($xattr, $val, $vallen, $path);</dt> 
<dd>This call sets the extended attribute named &quot;xattr&quot; of the file &quot;path&quot; to the value &quot;val&quot; (of length &quot;vallen&quot;). The value is arbitrary 8 bit data. <p>See also: &quot;$g-&gt;lsetxattr&quot;, <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5).</p> <p>This function depends on the feature &quot;linuxxattrs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;sfdisk ($device, $cyls, $heads, $sectors, \@lines);</dt> 
<dd>This is a direct interface to the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) program for creating partitions on block devices. <p>&quot;device&quot; should be a block device, for example <i>/dev/sda</i>.</p> <p>&quot;cyls&quot;, &quot;heads&quot; and &quot;sectors&quot; are the number of cylinders, heads and sectors on the device, which are passed directly to <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) as the <i>-C</i>, <i>-H</i> and <i>-S</i> parameters. If you pass 0 for any of these, then the corresponding parameter is omitted. Usually for ‘large’ disks, you can just pass 0 for these, but for small (floppy-sized) disks, <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) (or rather, the kernel) cannot work out the right geometry and you will need to tell it.</p> <p>&quot;lines&quot; is a list of lines that we feed to <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8). For more information refer to the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) manpage.</p> <p>To create a single partition occupying the whole disk, you would pass &quot;lines&quot; as a single element list, when the single element being the string &quot;,&quot; (comma).</p> <p>See also: &quot;$g-&gt;sfdisk_l&quot;, &quot;$g-&gt;sfdisk_N&quot;, &quot;$g-&gt;part_init&quot;</p> <p><i>This function is deprecated.</i> In new code, use the &quot;part_add&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;sfdiskM ($device, \@lines);</dt> 
<dd>This is a simplified interface to the &quot;$g-&gt;sfdisk&quot; command, where partition sizes are specified in megabytes only (rounded to the nearest cylinder) and you don't need to specify the cyls, heads and sectors parameters which were rarely if ever used anyway. <p>See also: &quot;$g-&gt;sfdisk&quot;, the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) manpage and &quot;$g-&gt;part_disk&quot;</p> <p><i>This function is deprecated.</i> In new code, use the &quot;part_add&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;sfdisk_N ($device, $partnum, $cyls, $heads, $sectors, $line);</dt> 
<dd>This runs <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) option to modify just the single partition &quot;n&quot; (note: &quot;n&quot; counts from 1). <p>For other parameters, see &quot;$g-&gt;sfdisk&quot;. You should usually pass 0 for the cyls/heads/sectors parameters.</p> <p>See also: &quot;$g-&gt;part_add&quot;</p> <p><i>This function is deprecated.</i> In new code, use the &quot;part_add&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$partitions = $g-&gt;sfdisk_disk_geometry ($device);</dt> 
<dd>This displays the disk geometry of &quot;device&quot; read from the partition table. Especially in the case where the underlying block device has been resized, this can be different from the kernel’s idea of the geometry (see &quot;$g-&gt;sfdisk_kernel_geometry&quot;). <p>The result is in human-readable format, and not designed to be parsed.</p> </dd> 
<dt>$partitions = $g-&gt;sfdisk_kernel_geometry ($device);</dt> 
<dd>This displays the kernel’s idea of the geometry of &quot;device&quot;. <p>The result is in human-readable format, and not designed to be parsed.</p> </dd> 
<dt>$partitions = $g-&gt;sfdisk_l ($device);</dt> 
<dd>This displays the partition table on &quot;device&quot;, in the human-readable output of the <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) command. It is not intended to be parsed. <p>See also: &quot;$g-&gt;part_list&quot;</p> <p><i>This function is deprecated.</i> In new code, use the &quot;part_list&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$output = $g-&gt;sh ($command);</dt> 
<dd>This call runs a command from the guest filesystem via the guest’s <i>/bin/sh</i>. <p>This is like &quot;$g-&gt;command&quot;, but passes the command to:</p>  <pre> /bin/sh -c &quot;command&quot;
    </pre> <p>Depending on the guest’s shell, this usually results in wildcards being expanded, shell expressions being interpolated and so on.</p> <p>All the provisos about &quot;$g-&gt;command&quot; apply to this call.</p> </dd> 
<dt>@lines = $g-&gt;sh_lines ($command);</dt> 
<dd>This is the same as &quot;$g-&gt;sh&quot;, but splits the result into a list of lines. <p>See also: &quot;$g-&gt;command_lines&quot;</p> </dd> 
<dt>$g-&gt;sh_out ($command, $output);</dt> 
<dd>This is the same as &quot;$g-&gt;sh&quot;, but streams the output back, handling the case where the output from the command is larger than the protocol limit. <p>See also: &quot;$g-&gt;command_out&quot;</p> </dd> 
<dt>$g-&gt;shutdown ();</dt> 
<dd>This is the opposite of &quot;$g-&gt;launch&quot;. It performs an orderly shutdown of the backend process(es). If the autosync flag is set (which is the default) then the disk image is synchronized. <p>If the subprocess exits with an error then this function will return an error, which should <i>not</i> be ignored (it may indicate that the disk image could not be written out properly).</p> <p>It is safe to call this multiple times. Extra calls are ignored.</p> <p>This call does <i>not</i> close or free up the handle. You still need to call &quot;$g-&gt;close&quot; afterwards.</p> <p>&quot;$g-&gt;close&quot; will call this if you don't do it explicitly, but note that any errors are ignored in that case.</p> </dd> 
<dt>$g-&gt;sleep ($secs);</dt> 
<dd>Sleep for &quot;secs&quot; seconds.</dd> 
<dt>%statbuf = $g-&gt;stat ($path);</dt> 
<dd>Returns file information for the given &quot;path&quot;. <p>This is the same as the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;statns&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>%statbuf = $g-&gt;statns ($path);</dt> 
<dd>Returns file information for the given &quot;path&quot;. <p>This is the same as the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p> </dd> 
<dt>%statbuf = $g-&gt;statvfs ($path);</dt> 
<dd>Returns file system statistics for any mounted file system. &quot;path&quot; should be a file or directory in the mounted file system (typically it is the mount point itself, but it doesn't need to be). <p>This is the same as the <b><a href="/docs/linux/man/2-statvfs/">statvfs</a></b>(2) system call.</p> </dd> 
<dt>@stringsout = $g-&gt;strings ($path);</dt> 
<dd>This runs the <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1) command on a file and returns the list of printable strings found. <p>The &quot;strings&quot; command has, in the past, had problems with parsing untrusted files. These are mitigated in the current version of libguestfs, but see &quot;CVE-2014-8484&quot; in <b>guestfs</b>(3).</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@stringsout = $g-&gt;strings_e ($encoding, $path);</dt> 
<dd>This is like the &quot;$g-&gt;strings&quot; command, but allows you to specify the encoding of strings that are looked for in the source file &quot;path&quot;. <p>Allowed encodings are:</p> </dd>
</dl> <dl> 
<dt>s</dt> 
<dd>Single 7-bit-byte characters like ASCII and the ASCII-compatible parts of ISO-8859-X (this is what &quot;$g-&gt;strings&quot; uses).</dd> 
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
</dl> <p>The returned strings are transcoded to UTF-8.</p>
<p>The &quot;strings&quot; command has, in the past, had problems with parsing untrusted files. These are mitigated in the current version of libguestfs, but see &quot;CVE-2014-8484&quot; in <b>guestfs</b>(3).</p>
<p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <dl> 
<dt>$g-&gt;swapoff_device ($device);</dt> 
<dd>This command disables the libguestfs appliance swap device or partition named &quot;device&quot;. See &quot;$g-&gt;swapon_device&quot;.</dd> 
<dt>$g-&gt;swapoff_file ($file);</dt> 
<dd>This command disables the libguestfs appliance swap on file.</dd> 
<dt>$g-&gt;swapoff_label ($label);</dt> 
<dd>This command disables the libguestfs appliance swap on labeled swap partition.</dd> 
<dt>$g-&gt;swapoff_uuid ($uuid);</dt> 
<dd>This command disables the libguestfs appliance swap partition with the given UUID. <p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;swapon_device ($device);</dt> 
<dd>This command enables the libguestfs appliance to use the swap device or partition named &quot;device&quot;. The increased memory is made available for all commands, for example those run using &quot;$g-&gt;command&quot; or &quot;$g-&gt;sh&quot;. <p>Note that you should not swap to existing guest swap partitions unless you know what you are doing. They may contain hibernation information, or other information that the guest doesn't want you to trash. You also risk leaking information about the host to the guest this way. Instead, attach a new host device to the guest and swap on that.</p> </dd> 
<dt>$g-&gt;swapon_file ($file);</dt> 
<dd>This command enables swap to a file. See &quot;$g-&gt;swapon_device&quot; for other notes.</dd> 
<dt>$g-&gt;swapon_label ($label);</dt> 
<dd>This command enables swap to a labeled swap partition. See &quot;$g-&gt;swapon_device&quot; for other notes.</dd> 
<dt>$g-&gt;swapon_uuid ($uuid);</dt> 
<dd>This command enables swap to a swap partition with the given UUID. See &quot;$g-&gt;swapon_device&quot; for other notes. <p>This function depends on the feature &quot;linuxfsuuid&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;sync ();</dt> 
<dd>This syncs the disk, so that any writes are flushed through to the underlying disk image. <p>You should always call this if you have modified a disk image, before closing the handle.</p> </dd> 
<dt>$g-&gt;syslinux ($device [, directory =&gt; $directory]);</dt> 
<dd>Install the SYSLINUX bootloader on &quot;device&quot;. <p>The device parameter must be either a whole disk formatted as a FAT filesystem, or a partition formatted as a FAT filesystem. In the latter case, the partition should be marked as &quot;active&quot; (&quot;$g-&gt;part_set_bootable&quot;) and a Master Boot Record must be installed (eg. using &quot;$g-&gt;pwrite_device&quot;) on the first sector of the whole disk. The SYSLINUX package comes with some suitable Master Boot Records. See the <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1) man page for further information.</p> <p>The optional arguments are:</p> </dd>
</dl> <dl> 
<dt><i>directory</i></dt> 
<dd>Install SYSLINUX in the named subdirectory, instead of in the root directory of the FAT filesystem.</dd>
</dl> <p>Additional configuration can be supplied to SYSLINUX by placing a file called <i>syslinux.cfg</i> on the FAT filesystem, either in the root directory, or under <i>directory</i> if that optional argument is being used. For further information about the contents of this file, see <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1).</p>
<p>See also &quot;$g-&gt;extlinux&quot;.</p>
<p>This function depends on the feature &quot;syslinux&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>@lines = $g-&gt;tail ($path);</dt> 
<dd>This command returns up to the last 10 lines of a file as a list of strings. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>@lines = $g-&gt;tail_n ($nrlines, $path);</dt> 
<dd>If the parameter &quot;nrlines&quot; is a positive number, this returns the last &quot;nrlines&quot; lines of the file &quot;path&quot;. <p>If the parameter &quot;nrlines&quot; is a negative number, this returns lines from the file &quot;path&quot;, starting with the &quot;-nrlines&quot;'th line.</p> <p>If the parameter &quot;nrlines&quot; is zero, this returns an empty list.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>$g-&gt;tar_in ($tarfile, $directory [, compress =&gt; $compress] [, xattrs =&gt; $xattrs] [, selinux =&gt; $selinux] [, acls =&gt; $acls] [, keepdirlink =&gt; $keepdirlink]);</dt> 
<dd>This command uploads and unpacks local file &quot;tarfile&quot; into <i>directory</i>. <p>The optional &quot;compress&quot; flag controls compression. If not given, then the input should be an uncompressed tar file. Otherwise one of the following strings may be given to select the compression type of the input file: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lzma&quot;, &quot;zstd&quot;. (Note that not all builds of libguestfs will support all of these compression types).</p> <p>The other optional arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;xattrs&quot;</dt> 
<dd>If set to true, extended attributes are restored from the tar file.</dd> 
<dt>&quot;selinux&quot;</dt> 
<dd>If set to true, SELinux contexts are restored from the tar file.</dd> 
<dt>&quot;acls&quot;</dt> 
<dd>If set to true, POSIX ACLs are restored from the tar file.</dd> 
<dt>&quot;keepdirlink&quot;</dt> 
<dd>If set to true, existing symlinks to directories are followed when extracting from the tar file. This is important for usrmerge systems where <i>/lib</i> is a symlink to <i>/usr/lib</i>.</dd>
</dl> 
<dl> 
<dt>$g-&gt;tar_in_opts ($tarfile, $directory [, compress =&gt; $compress] [, xattrs =&gt; $xattrs] [, selinux =&gt; $selinux] [, acls =&gt; $acls] [, keepdirlink =&gt; $keepdirlink]);</dt> 
<dd>This is an alias of &quot;tar_in&quot;.</dd> 
<dt>$g-&gt;tar_out ($directory, $tarfile [, compress =&gt; $compress] [, numericowner =&gt; $numericowner] [, excludes =&gt; $excludes] [, xattrs =&gt; $xattrs] [, selinux =&gt; $selinux] [, acls =&gt; $acls]);</dt> 
<dd>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarfile&quot;. <p>The optional &quot;compress&quot; flag controls compression. If not given, then the output will be an uncompressed tar file. Otherwise one of the following strings may be given to select the compression type of the output file: &quot;compress&quot;, &quot;gzip&quot;, &quot;bzip2&quot;, &quot;xz&quot;, &quot;lzop&quot;, &quot;lzma&quot;, &quot;zstd&quot;. (Note that not all builds of libguestfs will support all of these compression types).</p> <p>The other optional arguments are:</p> </dd>
</dl> <dl> 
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
<dl> 
<dt>$g-&gt;tar_out_opts ($directory, $tarfile [, compress =&gt; $compress] [, numericowner =&gt; $numericowner] [, excludes =&gt; $excludes] [, xattrs =&gt; $xattrs] [, selinux =&gt; $selinux] [, acls =&gt; $acls]);</dt> 
<dd>This is an alias of &quot;tar_out&quot;.</dd> 
<dt>$g-&gt;tgz_in ($tarball, $directory);</dt> 
<dd>This command uploads and unpacks local file &quot;tarball&quot; (a <i>gzip compressed</i> tar file) into <i>directory</i>. <p><i>This function is deprecated.</i> In new code, use the &quot;tar_in&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;tgz_out ($directory, $tarball);</dt> 
<dd>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarball&quot;. <p><i>This function is deprecated.</i> In new code, use the &quot;tar_out&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;touch ($path);</dt> 
<dd>Touch acts like the <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) command. It can be used to update the timestamps on a file, or, if the file does not exist, to create a new zero-length file. <p>This command only works on regular files, and will fail on other file types such as directories, symbolic links, block special etc.</p> </dd> 
<dt>$g-&gt;truncate ($path);</dt> 
<dd>This command truncates &quot;path&quot; to a zero-length file. The file must exist already.</dd> 
<dt>$g-&gt;truncate_size ($path, $size);</dt> 
<dd>This command truncates &quot;path&quot; to size &quot;size&quot; bytes. The file must exist already. <p>If the current file size is less than &quot;size&quot; then the file is extended to the required size with zero bytes. This creates a sparse file (ie. disk blocks are not allocated for the file until you write to it). To create a non-sparse file of zeroes, use &quot;$g-&gt;fallocate64&quot; instead.</p> </dd> 
<dt>$g-&gt;tune2fs ($device [, force =&gt; $force] [, maxmountcount =&gt; $maxmountcount] [, mountcount =&gt; $mountcount] [, errorbehavior =&gt; $errorbehavior] [, group =&gt; $group] [, intervalbetweenchecks =&gt; $intervalbetweenchecks] [, reservedblockspercentage =&gt; $reservedblockspercentage] [, lastmounteddirectory =&gt; $lastmounteddirectory] [, reservedblockscount =&gt; $reservedblockscount] [, user =&gt; $user]);</dt> 
<dd>This call allows you to adjust various filesystem parameters of an ext2/ext3/ext4 filesystem called &quot;device&quot;. <p>The optional parameters are:</p> </dd>
</dl> <dl> 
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
</dl> <p>To get the current values of filesystem parameters, see &quot;$g-&gt;tune2fs_l&quot;. For precise details of how tune2fs works, see the <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) man page.</p> <dl> 
<dt>%superblock = $g-&gt;tune2fs_l ($device);</dt> 
<dd>This returns the contents of the ext2, ext3 or ext4 filesystem superblock on &quot;device&quot;. <p>It is the same as running &quot;tune2fs -l device&quot;. See <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) manpage for more details. The list of fields returned isn't clearly defined, and depends on both the version of &quot;tune2fs&quot; that libguestfs was built against, and the filesystem itself.</p> </dd> 
<dt>$g-&gt;txz_in ($tarball, $directory);</dt> 
<dd>This command uploads and unpacks local file &quot;tarball&quot; (an <i>xz compressed</i> tar file) into <i>directory</i>. <p>This function depends on the feature &quot;xz&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;tar_in&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;txz_out ($directory, $tarball);</dt> 
<dd>This command packs the contents of <i>directory</i> and downloads it to local file &quot;tarball&quot; (as an xz compressed tar archive). <p>This function depends on the feature &quot;xz&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;tar_out&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$oldmask = $g-&gt;umask ($mask);</dt> 
<dd>This function sets the mask used for creating new files and device nodes to &quot;mask &amp; 0777&quot;. <p>Typical umask values would be 022 which creates new files with permissions like &quot;-rw-r--r--&quot; or &quot;-rwxr-xr-x&quot;, and 002 which creates new files with permissions like &quot;-rw-rw-r--&quot; or &quot;-rwxrwxr-x&quot;.</p> <p>The default umask is 022. This is important because it means that directories and device nodes will be created with 0644 or 0755 mode even if you specify 0777.</p> <p>See also &quot;$g-&gt;get_umask&quot;, <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2), &quot;$g-&gt;mknod&quot;, &quot;$g-&gt;mkdir&quot;.</p> <p>This call returns the previous umask.</p> </dd> 
<dt>$g-&gt;umount ($pathordevice [, force =&gt; $force] [, lazyunmount =&gt; $lazyunmount]);</dt> 
<dd>This unmounts the given filesystem. The filesystem may be specified either by its mountpoint (path) or the device which contains the filesystem.</dd> 
<dt>$g-&gt;umount_opts ($pathordevice [, force =&gt; $force] [, lazyunmount =&gt; $lazyunmount]);</dt> 
<dd>This is an alias of &quot;umount&quot;.</dd> 
<dt>$g-&gt;umount_all ();</dt> 
<dd>This unmounts all mounted filesystems. <p>Some internal mounts are not unmounted by this call.</p> </dd> 
<dt>$g-&gt;umount_local ([retry =&gt; $retry]);</dt> 
<dd>If libguestfs is exporting the filesystem on a local mountpoint, then this unmounts it. <p>See &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3) for full documentation.</p> </dd> 
<dt>$g-&gt;upload ($filename, $remotefilename);</dt> 
<dd>Upload local file <i>filename</i> to <i>remotefilename</i> on the filesystem. <p><i>filename</i> can also be a named pipe.</p> <p>See also &quot;$g-&gt;download&quot;.</p> </dd> 
<dt>$g-&gt;upload_offset ($filename, $remotefilename, $offset);</dt> 
<dd>Upload local file <i>filename</i> to <i>remotefilename</i> on the filesystem. <p><i>remotefilename</i> is overwritten starting at the byte &quot;offset&quot; specified. The intention is to overwrite parts of existing files or devices, although if a non-existent file is specified then it is created with a &quot;hole&quot; before &quot;offset&quot;. The size of the data written is implicit in the size of the source <i>filename</i>.</p> <p>Note that there is no limit on the amount of data that can be uploaded with this call, unlike with &quot;$g-&gt;pwrite&quot;, and this call always writes the full amount unless an error occurs.</p> <p>See also &quot;$g-&gt;upload&quot;, &quot;$g-&gt;pwrite&quot;.</p> </dd> 
<dt>$g-&gt;user_cancel ();</dt> 
<dd>This function cancels the current upload or download operation. <p>Unlike most other libguestfs calls, this function is signal safe and thread safe. You can call it from a signal handler or from another thread, without needing to do any locking.</p> <p>The transfer that was in progress (if there is one) will stop shortly afterwards, and will return an error. The errno (see &quot;guestfs_last_errno&quot;) is set to &quot;EINTR&quot;, so you can test for this to find out if the operation was cancelled or failed because of another error.</p> <p>No cleanup is performed: for example, if a file was being uploaded then after cancellation there may be a partially uploaded file. It is the caller’s responsibility to clean up if necessary.</p> <p>There are two common places that you might call &quot;$g-&gt;user_cancel&quot;:</p> <p>In an interactive text-based program, you might call it from a &quot;SIGINT&quot; signal handler so that pressing &quot;^C&quot; cancels the current operation. (You also need to call &quot;$g-&gt;set_pgroup&quot; so that child processes don't receive the &quot;^C&quot; signal).</p> <p>In a graphical program, when the main thread is displaying a progress bar with a cancel button, wire up the cancel button to call this function.</p> </dd> 
<dt>$g-&gt;utimens ($path, $atsecs, $atnsecs, $mtsecs, $mtnsecs);</dt> 
<dd>This command sets the timestamps of a file with nanosecond precision. <p>&quot;atsecs&quot;, &quot;atnsecs&quot; are the last access time (atime) in secs and nanoseconds from the epoch.</p> <p>&quot;mtsecs&quot;, &quot;mtnsecs&quot; are the last modification time (mtime) in secs and nanoseconds from the epoch.</p> <p>If the *nsecs field contains the special value -1 then the corresponding timestamp is set to the current time. (The *secs field is ignored in this case).</p> <p>If the *nsecs field contains the special value -2 then the corresponding timestamp is left unchanged. (The *secs field is ignored in this case).</p> </dd> 
<dt>%uts = $g-&gt;utsname ();</dt> 
<dd>This returns the kernel version of the appliance, where this is available. This information is only useful for debugging. Nothing in the returned structure is defined by the API.</dd> 
<dt>%version = $g-&gt;version ();</dt> 
<dd>Return the libguestfs version number that the program is linked against. <p>Note that because of dynamic linking this is not necessarily the version of libguestfs that you compiled against. You can compile the program, and then at runtime dynamically link against a completely different <i>libguestfs.so</i> library.</p> <p>This call was added in version 1.0.58. In previous versions of libguestfs there was no way to get the version number. From C code you can use dynamic linker functions to find out if this symbol exists (if it doesn't, then it’s an earlier version).</p> <p>The call returns a structure with four elements. The first three (&quot;major&quot;, &quot;minor&quot; and &quot;release&quot;) are numbers and correspond to the usual version triplet. The fourth element (&quot;extra&quot;) is a string and is normally empty, but may be used for distro-specific information.</p> <p>To construct the original version string: &quot;$major.$minor.$release$extra&quot;</p> <p>See also: &quot;LIBGUESTFS VERSION NUMBERS&quot; in <b>guestfs</b>(3).</p> <p><i>Note:</i> Don't use this call to test for availability of features. In enterprise distributions we backport features from later versions into earlier versions, making this an unreliable way to test for features. Use &quot;$g-&gt;available&quot; or &quot;$g-&gt;feature_available&quot; instead.</p> </dd> 
<dt>$label = $g-&gt;vfs_label ($mountable);</dt> 
<dd>This returns the label of the filesystem on &quot;mountable&quot;. <p>If the filesystem is unlabeled, this returns the empty string.</p> <p>To find a filesystem from the label, use &quot;$g-&gt;findfs_label&quot;.</p> </dd> 
<dt>$sizeinbytes = $g-&gt;vfs_minimum_size ($mountable);</dt> 
<dd>Get the minimum size of filesystem in bytes. This is the minimum possible size for filesystem shrinking. <p>If getting minimum size of specified filesystem is not supported, this will fail and set errno as ENOTSUP.</p> <p>See also <b><a href="/docs/linux/man/8-ntfsresize/">ntfsresize</a></b>(8), <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8), <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8).</p> </dd> 
<dt>$fstype = $g-&gt;vfs_type ($mountable);</dt> 
<dd>This command gets the filesystem type corresponding to the filesystem on &quot;mountable&quot;. <p>For most filesystems, the result is the name of the Linux VFS module which would be used to mount this filesystem if you mounted it without specifying the filesystem type. For example a string such as &quot;ext3&quot; or &quot;ntfs&quot;.</p> </dd> 
<dt>$uuid = $g-&gt;vfs_uuid ($mountable);</dt> 
<dd>This returns the filesystem UUID of the filesystem on &quot;mountable&quot;. <p>If the filesystem does not have a UUID, this returns the empty string.</p> <p>To find a filesystem from the UUID, use &quot;$g-&gt;findfs_uuid&quot;.</p> </dd> 
<dt>$g-&gt;vg_activate ($activate, \@volgroups);</dt> 
<dd>This command activates or (if &quot;activate&quot; is false) deactivates all logical volumes in the listed volume groups &quot;volgroups&quot;. <p>This command is the same as running &quot;vgchange -a y|n volgroups...&quot;</p> <p>Note that if &quot;volgroups&quot; is an empty list then <b>all</b> volume groups are activated or deactivated.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;vg_activate_all ($activate);</dt> 
<dd>This command activates or (if &quot;activate&quot; is false) deactivates all logical volumes in all volume groups. <p>This command is the same as running &quot;vgchange -a y|n&quot;</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;vgchange_uuid ($vg);</dt> 
<dd>Generate a new random UUID for the volume group &quot;vg&quot;. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;vgchange_uuid_all ();</dt> 
<dd>Generate new random UUIDs for all volume groups. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;vgcreate ($volgroup, \@physvols);</dt> 
<dd>This creates an LVM volume group called &quot;volgroup&quot; from the non-empty list of physical volumes &quot;physvols&quot;. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@uuids = $g-&gt;vglvuuids ($vgname);</dt> 
<dd>Given a VG called &quot;vgname&quot;, this returns the UUIDs of all the logical volumes created in this volume group. <p>You can use this along with &quot;$g-&gt;lvs&quot; and &quot;$g-&gt;lvuuid&quot; calls to associate logical volumes and volume groups.</p> <p>See also &quot;$g-&gt;vgpvuuids&quot;.</p> </dd> 
<dt>$metadata = $g-&gt;vgmeta ($vgname);</dt> 
<dd>&quot;vgname&quot; is an LVM volume group. This command examines the volume group and returns its metadata. <p>Note that the metadata is an internal structure used by LVM, subject to change at any time, and is provided for information only.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@uuids = $g-&gt;vgpvuuids ($vgname);</dt> 
<dd>Given a VG called &quot;vgname&quot;, this returns the UUIDs of all the physical volumes that this volume group resides on. <p>You can use this along with &quot;$g-&gt;pvs&quot; and &quot;$g-&gt;pvuuid&quot; calls to associate physical volumes and volume groups.</p> <p>See also &quot;$g-&gt;vglvuuids&quot;.</p> </dd> 
<dt>$g-&gt;vgremove ($vgname);</dt> 
<dd>Remove an LVM volume group &quot;vgname&quot;, (for example &quot;VG&quot;). <p>This also forcibly removes all logical volumes in the volume group (if any).</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;vgrename ($volgroup, $newvolgroup);</dt> 
<dd>Rename a volume group &quot;volgroup&quot; with the new name &quot;newvolgroup&quot;.</dd> 
<dt>@volgroups = $g-&gt;vgs ();</dt> 
<dd>List all the volumes groups detected. This is the equivalent of the <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8) command. <p>This returns a list of just the volume group names that were detected (eg. &quot;VolGroup00&quot;).</p> <p>See also &quot;$g-&gt;vgs_full&quot;.</p> <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@volgroups = $g-&gt;vgs_full ();</dt> 
<dd>List all the volumes groups detected. This is the equivalent of the <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8) command. The &quot;full&quot; version includes all fields. <p>This function depends on the feature &quot;lvm2&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;vgscan ();</dt> 
<dd>This rescans all block devices and rebuilds the list of LVM physical volumes, volume groups and logical volumes. <p><i>This function is deprecated.</i> In new code, use the &quot;lvm_scan&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$uuid = $g-&gt;vguuid ($vgname);</dt> 
<dd>This command returns the UUID of the LVM VG named &quot;vgname&quot;.</dd> 
<dt>$g-&gt;wait_ready ();</dt> 
<dd>This function is a no op. <p>In versions of the API &lt; 1.0.71 you had to call this function just after calling &quot;$g-&gt;launch&quot; to wait for the launch to complete. However this is no longer necessary because &quot;$g-&gt;launch&quot; now does the waiting.</p> <p>If you see any calls to this function in code then you can just remove them, unless you want to retain compatibility with older versions of the API.</p> <p><i>This function is deprecated.</i> There is no replacement. Consult the API documentation in <b>guestfs</b>(3) for further information.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$chars = $g-&gt;wc_c ($path);</dt> 
<dd>This command counts the characters in a file, using the &quot;wc -c&quot; external command.</dd> 
<dt>$lines = $g-&gt;wc_l ($path);</dt> 
<dd>This command counts the lines in a file, using the &quot;wc -l&quot; external command.</dd> 
<dt>$words = $g-&gt;wc_w ($path);</dt> 
<dd>This command counts the words in a file, using the &quot;wc -w&quot; external command.</dd> 
<dt>$g-&gt;wipefs ($device);</dt> 
<dd>This command erases filesystem or RAID signatures from the specified &quot;device&quot; to make the filesystem invisible to libblkid. <p>This does not erase the filesystem itself nor any other data from the &quot;device&quot;.</p> <p>Compare with &quot;$g-&gt;zero&quot; which zeroes the first few blocks of a device.</p> <p>This function depends on the feature &quot;wipefs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;write ($path, $content);</dt> 
<dd>This call creates a file called &quot;path&quot;. The content of the file is the string &quot;content&quot; (which can contain any 8 bit data). <p>See also &quot;$g-&gt;write_append&quot;.</p> </dd> 
<dt>$g-&gt;write_append ($path, $content);</dt> 
<dd>This call appends &quot;content&quot; to the end of file &quot;path&quot;. If &quot;path&quot; does not exist, then a new file is created. <p>See also &quot;$g-&gt;write&quot;.</p> </dd> 
<dt>$g-&gt;write_file ($path, $content, $size);</dt> 
<dd>This call creates a file called &quot;path&quot;. The contents of the file is the string &quot;content&quot; (which can contain any 8 bit data), with length &quot;size&quot;. <p>As a special case, if &quot;size&quot; is 0 then the length is calculated using &quot;strlen&quot; (so in this case the content cannot contain embedded ASCII NULs).</p> <p><i>NB.</i> Owing to a bug, writing content containing ASCII NUL characters does <i>not</i> work, even if the length is specified.</p> <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;write&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;xfs_admin ($device [, extunwritten =&gt; $extunwritten] [, imgfile =&gt; $imgfile] [, v2log =&gt; $v2log] [, projid32bit =&gt; $projid32bit] [, lazycounter =&gt; $lazycounter] [, label =&gt; $label] [, uuid =&gt; $uuid]);</dt> 
<dd>Change the parameters of the XFS filesystem on &quot;device&quot;. <p>Devices that are mounted cannot be modified. Administrators must unmount filesystems before this call can modify parameters.</p> <p>Some of the parameters of a mounted filesystem can be examined and modified using the &quot;$g-&gt;xfs_info&quot; and &quot;$g-&gt;xfs_growfs&quot; calls.</p> <p>Beginning with XFS version 5, it is no longer possible to modify the lazy-counters setting (ie. &quot;lazycounter&quot; parameter has no effect).</p> <p>This function depends on the feature &quot;xfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;xfs_growfs ($path [, datasec =&gt; $datasec] [, logsec =&gt; $logsec] [, rtsec =&gt; $rtsec] [, datasize =&gt; $datasize] [, logsize =&gt; $logsize] [, rtsize =&gt; $rtsize] [, rtextsize =&gt; $rtextsize] [, maxpct =&gt; $maxpct]);</dt> 
<dd>Grow the XFS filesystem mounted at &quot;path&quot;. <p>This function depends on the feature &quot;xfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>%info = $g-&gt;xfs_info ($pathordevice);</dt> 
<dd>&quot;pathordevice&quot; is a mounted XFS filesystem or a device containing an XFS filesystem. This command returns miscellaneous metadata about the XFS filesystem. <p>The returned struct contains miscellaneous metadata. Missing fields are returned as -1 (for numeric fields) or empty string.</p> <p>This function depends on the feature &quot;xfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;xfs_info2&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>%info = $g-&gt;xfs_info2 ($pathordevice);</dt> 
<dd>&quot;pathordevice&quot; is a mounted XFS filesystem or a device containing an XFS filesystem. This command returns miscellaneous metadata about the XFS filesystem. <p>The output is a hash derived from the output of <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8), and generally looks like:</p>  <pre> meta-data: /dev/sda1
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
    </pre> <p>More information can be found by reading <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8).</p> <p>This function depends on the feature &quot;xfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$status = $g-&gt;xfs_repair ($device [, forcelogzero =&gt; $forcelogzero] [, nomodify =&gt; $nomodify] [, noprefetch =&gt; $noprefetch] [, forcegeometry =&gt; $forcegeometry] [, maxmem =&gt; $maxmem] [, ihashsize =&gt; $ihashsize] [, bhashsize =&gt; $bhashsize] [, agstride =&gt; $agstride] [, logdev =&gt; $logdev] [, rtdev =&gt; $rtdev]);</dt> 
<dd>Repair corrupt or damaged XFS filesystem on &quot;device&quot;. <p>The filesystem is specified using the &quot;device&quot; argument which should be the device name of the disk partition or volume containing the filesystem. If given the name of a block device, &quot;xfs_repair&quot; will attempt to find the raw device associated with the specified block device and will use the raw device instead.</p> <p>Regardless, the filesystem to be repaired must be unmounted, otherwise, the resulting filesystem may be inconsistent or corrupt.</p> <p>The returned status indicates whether filesystem corruption was detected (returns 1) or was not detected (returns 0).</p> <p>This function depends on the feature &quot;xfs&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;yara_destroy ();</dt> 
<dd>Destroy previously loaded Yara rules in order to free libguestfs resources. <p>This function depends on the feature &quot;libyara&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>$g-&gt;yara_load ($filename);</dt> 
<dd>Upload a set of Yara rules from local file <i>filename</i>. <p>Yara rules allow to categorize files based on textual or binary patterns within their content. See &quot;$g-&gt;yara_scan&quot; to see how to scan files with the loaded rules.</p> <p>Rules can be in binary format, as when compiled with yarac command, or in source code format. In the latter case, the rules will be first compiled and then loaded.</p> <p>Rules in source code format cannot include external files. In such cases, it is recommended to compile them first.</p> <p>Previously loaded rules will be destroyed.</p> <p>This function depends on the feature &quot;libyara&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@detections = $g-&gt;yara_scan ($path);</dt> 
<dd>Scan a file with the previously loaded Yara rules. <p>For each matching rule, a &quot;yara_detection&quot; structure is returned.</p> <p>The &quot;yara_detection&quot; structure contains the following fields.</p> </dd>
</dl> <dl> 
<dt>&quot;yara_name&quot;</dt> 
<dd>Path of the file matching a Yara rule.</dd> 
<dt>&quot;yara_rule&quot;</dt> 
<dd>Identifier of the Yara rule which matched against the given file.</dd>
</dl> <p>This function depends on the feature &quot;libyara&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> <dl> 
<dt>@lines = $g-&gt;zegrep ($regex, $path);</dt> 
<dd>This calls the external &quot;zegrep&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@lines = $g-&gt;zegrepi ($regex, $path);</dt> 
<dd>This calls the external &quot;zegrep -i&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$g-&gt;zero ($device);</dt> 
<dd>This command writes zeroes over the first few blocks of &quot;device&quot;. <p>How many blocks are zeroed isn't specified (but it’s <i>not</i> enough to securely wipe the device). It should be sufficient to remove any partition tables, filesystem superblocks and so on.</p> <p>If blocks are already zero, then this command avoids writing zeroes. This prevents the underlying device from becoming non-sparse or growing unnecessarily.</p> <p>See also: &quot;$g-&gt;zero_device&quot;, &quot;$g-&gt;scrub_device&quot;, &quot;$g-&gt;is_zero_device&quot;</p> </dd> 
<dt>$g-&gt;zero_device ($device);</dt> 
<dd>This command writes zeroes over the entire &quot;device&quot;. Compare with &quot;$g-&gt;zero&quot; which just zeroes the first few blocks of a device. <p>If blocks are already zero, then this command avoids writing zeroes. This prevents the underlying device from becoming non-sparse or growing unnecessarily.</p> </dd> 
<dt>$g-&gt;zero_free_space ($directory);</dt> 
<dd>Zero the free space in the filesystem mounted on <i>directory</i>. The filesystem must be mounted read-write. <p>The filesystem contents are not affected, but any free space in the filesystem is freed.</p> <p>Free space is not &quot;trimmed&quot;. You may want to call &quot;$g-&gt;fstrim&quot; either as an alternative to this, or after calling this, depending on your requirements.</p> </dd> 
<dt>$g-&gt;zerofree ($device);</dt> 
<dd>This runs the <i>zerofree</i> program on &quot;device&quot;. This program claims to zero unused inodes and disk blocks on an ext2/3 filesystem, thus making it possible to compress the filesystem more effectively. <p>You should <b>not</b> run this program if the filesystem is mounted.</p> <p>It is possible that using this program can damage the filesystem or data on the filesystem.</p> <p>This function depends on the feature &quot;zerofree&quot;. See also &quot;$g-&gt;feature-available&quot;.</p> </dd> 
<dt>@lines = $g-&gt;zfgrep ($pattern, $path);</dt> 
<dd>This calls the external &quot;zfgrep&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@lines = $g-&gt;zfgrepi ($pattern, $path);</dt> 
<dd>This calls the external &quot;zfgrep -i&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>$description = $g-&gt;zfile ($meth, $path);</dt> 
<dd>This command runs <b><a href="/docs/linux/man/1-file/">file</a></b>(1) after first decompressing &quot;path&quot; using &quot;meth&quot;. <p>&quot;meth&quot; must be one of &quot;gzip&quot;, &quot;compress&quot; or &quot;bzip2&quot;.</p> <p>Since 1.0.63, use &quot;$g-&gt;file&quot; instead which can now process compressed files.</p> <p><i>This function is deprecated.</i> In new code, use the &quot;file&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@lines = $g-&gt;zgrep ($regex, $path);</dt> 
<dd>This calls the external <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd> 
<dt>@lines = $g-&gt;zgrepi ($regex, $path);</dt> 
<dd>This calls the external &quot;zgrep -i&quot; program and returns the matching lines. <p>Because of the message protocol, there is a transfer limit of somewhere between 2MB and 4MB. See &quot;PROTOCOL LIMITS&quot; in <b>guestfs</b>(3).</p> <p><i>This function is deprecated.</i> In new code, use the &quot;grep&quot; call instead.</p> <p>Deprecated functions will not be removed from the API, but the fact that they are deprecated indicates that there are problems with correct use of these functions.</p> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>From time to time we add new libguestfs APIs. Also some libguestfs APIs won't be available in all builds of libguestfs (the Fedora build is full-featured, but other builds may disable features). How do you test whether the APIs that your Perl program needs are available in the version of &quot;Sys::Guestfs&quot; that you are using?</p>
<p>To test if a particular function is available in the &quot;Sys::Guestfs&quot; class, use the ordinary Perl UNIVERSAL method can(METHOD) (see <b><a href="/docs/linux/man/1-perlobj/">perlobj</a></b>(1)). For example:</p>

<pre> use Sys::Guestfs;
 if (defined (Sys::Guestfs-&gt;can (&quot;set_verbose&quot;))) {
   print &quot;\$g-&gt;set_verbose is available\n&quot;;
 }
</pre>
<p>To test if particular features are supported by the current build, use the &quot;feature_available&quot; method like the example below. Note that the appliance must be launched first.</p>

<pre> $g-&gt;feature_available ( [&quot;augeas&quot;] );
</pre>
<p>For further discussion on this topic, refer to &quot;AVAILABILITY&quot; in <b>guestfs</b>(3).</p> <h2>STORING DATA IN THE HANDLE</h2>
<p>The handle returned from &quot;new&quot; is a hash reference. The hash normally contains some elements:</p>

<pre> {
   _g =&gt; [private data used by libguestfs],
   _flags =&gt; [flags provided when creating the handle]
 }
</pre>
<p>Callers can add other elements to this hash to store data for their own purposes. The data lasts for the lifetime of the handle.</p>
<p>Any fields whose names begin with an underscore are reserved for private use by libguestfs. We may add more in future.</p>
<p>It is recommended that callers prefix the name of their field(s) with some unique string, to avoid conflicts with other users.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>Please see the file COPYING.LIB for the full license.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), &lt;http://libguestfs.org&gt;.</p>
