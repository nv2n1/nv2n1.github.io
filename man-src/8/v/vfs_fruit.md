---
title: "vfs_fruit(8)"
name: "vfs_fruit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_fruit/"
description: "vfs_fruit – Enhanced OS X and Netatalk interoperability"
---

<p>vfs_fruit – Enhanced OS X and Netatalk interoperability</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = fruit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_fruit module provides enhanced compatibility with Apple SMB clients and interoperability with a Netatalk 3 AFP fileserver.</p>
<p>The module should be stacked with vfs_catia if enabling character conversion and must be stacked with vfs_streams_xattr, see the example section for the correct config.</p>
<p>The module enables alternate data streams (ADS) support for a share, intercepts the OS X special streams &quot;AFP_AfpInfo&quot; and &quot;AFP_Resource&quot; and handles them in a special way. All other named streams are deferred to vfs_streams_xattr which must be loaded together with vfs_fruit.</p>
<p>Be careful when mixing shares with and without vfs_fruit. OS X clients negotiate SMB2 AAPL protocol extensions on the first tcon, so mixing shares with and without fruit will globally disable AAPL if the first tcon is without fruit.</p>
<p>Having shares with ADS support enabled for OS X client is worthwhile because it resembles the behaviour of Apple's own SMB server implementation and it avoids certain severe performance degradations caused by Samba's case sensitivity semantics.</p>
<p>The OS X metadata and resource fork stream can be stored in a way compatible with Netatalk 3 by setting fruit:resource = file and fruit:metadata = netatalk.</p>
<p>OS X maps NTFS illegal characters to the Unicode private range in SMB requests. By setting fruit:encoding = native, all mapped characters are converted to native ASCII characters.</p>
<p>Finally, share access modes are optionally checked against Netatalk AFP sharing modes by setting fruit:locking = netatalk.</p>
<p>This module is not stackable other than described in this manpage.</p> <h2>GLOBAL OPTIONS</h2>
<p>The following options must be set in the global smb.conf section and won't take effect when set per share.</p>
<p>fruit:aapl = yes | no</p>
<p>A <i>global</i> option whether to enable Apple's SMB2+ extension codenamed AAPL. Default <i>yes</i>. This extension enhances several deficiencies when connecting from Macs:</p>

<p>•directory enumeration is enriched with Mac relevant filesystem metadata (UNIX mode, FinderInfo, resource fork size and effective permission), as a result the Mac client doesn't need to fetch this metadata individually per directory entry resulting in an often tremendous performance increase.</p>

<p>•The ability to query and modify the UNIX mode of directory entries.</p>

<p>There's a set of per share options that come into play when <i>fruit:aapl</i> is enabled. These options, listed below, can be used to disable the computation of specific Mac metadata in the directory enumeration context, all are enabled by default:</p>

<p>•readdir_attr:aapl_rsize = yes | no</p>

<p>•readdir_attr:aapl_finder_info = yes | no</p>

<p>•readdir_attr:aapl_max_access = yes | no</p>

<p>See below for a description of these options.</p>
<p>fruit:nfs_aces = yes | no</p>
<p>A <i>global</i> option whether support for querying and modifying the UNIX mode of directory entries via NFS ACEs is enabled, default <i>yes</i>.</p>
<p>fruit:copyfile = yes | no</p>
<p>A <i>global</i> option whether to enable OS X specific copychunk ioctl that requests a copy of a whole file along with all attached metadata.</p><p>WARNING: the copyfile request is blocking the client while the server does the copy.</p>
<p>The default is <i>no</i>.</p> <p>fruit:model = MacSamba</p>
<p>This option defines the model string inside the AAPL extension and will determine the appearance of the icon representing the Samba server in the Finder window.</p><p>The default is <i>MacSamba</i>.</p> <h2>OPTIONS</h2>
<p>The following options can be set either in the global smb.conf section or per share.</p>
<p>fruit:resource = [ file | xattr | stream ]</p>
<p>Controls where the OS X resource fork is stored.</p><p>Due to a spelling bug in all Samba versions older than 4.6.0, this option can also be given as <i>fruit:ressource</i>, ie with two s.</p>
<p>Settings:</p> 
<p>•file (default) - use a ._ AppleDouble file compatible with OS X and Netatalk</p>

<p>•xattr - use a xattr, requires a filesystem with large xattr support and a file IO API compatible with xattrs, this boils down to Solaris and derived platforms and ZFS</p>

<p>•stream (experimental) - pass the stream on to the next module in the VFS stack. <i>Warning: </i> this option should not be used with the <i>streams_xattr</i> module due to the extended attributes size limitations of most filesystems.</p>
 <p>fruit:time machine = [ yes | no ]</p>
<p>Controls if Time Machine support via the FULLSYNC volume capability is advertised to clients.</p>

<p>•yes - Enables Time Machine support for this share. Also registers the share with mDNS in case Samba is built with mDNS support.</p>

<p>•no (default) Disables advertising Time Machine support.</p>

<p>This option enforces the following settings per share (or for all shares if enabled globally):</p>

<p>•durable handles = yes</p>

<p>•kernel oplocks = no</p>

<p>•kernel share modes = no</p>

<p>•posix locking = no</p>
 <p>fruit:time machine max size = SIZE [K|M|G|T|P]</p>
<p>Useful for Time Machine: limits the reported disksize, thus preventing Time Machine from using the whole real disk space for backup. The option takes a number plus an optional unit.</p><p><i>IMPORTANT</i>: This is an approximated calculation that only takes into account the contents of Time Machine sparsebundle images. Therefore you <i>MUST NOT</i> use this volume to store other content when using this option, because it would NOT be accounted.</p>
<p>The calculation works by reading the band size from the Info.plist XML file of the sparsebundle, reading the bands/ directory counting the number of band files, and then multiplying one with the other.</p> <p>fruit:metadata = [ stream | netatalk ]</p>
<p>Controls where the OS X metadata stream is stored:</p>

<p>•netatalk (default) - use Netatalk compatible xattr</p>

<p>•stream - pass the stream on to the next module in the VFS stack</p>
 <p>fruit:locking = [ netatalk | none ]</p>  
<p>•none (default) - no cross protocol locking</p>

<p>•netatalk - use cross protocol locking with Netatalk</p>
 <p>fruit:encoding = [ native | private ]</p>
<p>Controls how the set of illegal NTFS ASCII character, commonly used by OS X clients, are stored in the filesystem.</p><p><i>Important:</i> this is known to not fully work with <i>fruit:metadata=stream</i> or <i>fruit:resource=stream</i>.</p> 
<p>•private (default) - store characters as encoded by the OS X client: mapped to the Unicode private range</p>

<p>•native - store characters with their native ASCII value. <i>Important</i>: this option requires the use of <i>vfs_catia</i> in the VFS module stack as shown in the examples section.</p>
 <p>fruit:veto_appledouble = yes | no</p>
<p><i>Note:</i> this option only applies when <i>fruit:resource</i> is set to <i>file</i> (the default).</p><p>When <i>fruit:resource</i> is set to <i>file</i>, vfs_fruit may create ._ AppleDouble files. This options controls whether these ._ AppleDouble files are vetoed which prevents the client from accessing them.</p>
<p>Vetoing ._ files may break some applications, e.g. extracting Mac ZIP archives from Mac clients fails, because they contain ._ files. rsync will also be unable to sync files beginning with underscores, as the temporary files it uses for these will start with ._ and so cannot be created.</p>
<p>Setting this option to false will fix this, but the abstraction leak of exposing the internally created ._ files may have other unknown side effects.</p>
<p>The default is <i>yes</i>.</p> <p>readdir_attr:aapl_rsize = yes | no</p>
<p>Return resource fork size in SMB2 FIND responses.</p><p>The default is <i>yes</i>.</p> <p>readdir_attr:aapl_finder_info = yes | no</p>
<p>Return FinderInfo in SMB2 FIND responses.</p><p>The default is <i>yes</i>.</p> <p>readdir_attr:aapl_max_access = yes | no</p>
<p>Return the user's effective maximum permissions in SMB2 FIND responses. This is an expensive computation, setting this to off pretends the use has maximum effective permissions.</p><p>The default is <i>yes</i>.</p> <p>fruit:wipe_intentionally_left_blank_rfork = yes | no</p>
<p>Whether to wipe Resource Fork data that matches the special 286 bytes sized placeholder blob that macOS client create on occasion. The blob contains a string “This resource fork intentionally left blank”, the remaining bytes being mostly zero. There being no one use of this data, it is probably safe to discard it. When this option is enabled, this module truncates the Resource Fork stream to 0 bytes.</p><p>The default is <i>no</i>.</p> <p>fruit:delete_empty_adfiles = yes | no</p>
<p>Whether to delete empty AppleDouble files. Empty means that the resource fork entry in the AppleDouble files is of size 0, or the size is exactly 286 bytes and the content matches a special boilerplate resource fork created my macOS.</p><p>The default is <i>no</i>.</p> <p>fruit:zero_file_id = yes | no</p>
<p>Whether to return zero to queries of on-disk file identifier if the client has negotiated AAPL.</p><p>Mac applications and / or the Mac SMB client code expect the on-disk file identifier to have the semantics of HFS+ Catalog Node Identifier (CNID). Samba provides File-IDs based on a file's inode number which gets recycled across file creation and deletion and can therefore not be used for Mac client. Returning a file identifier of zero causes the Mac client to stop using and trusting the file id returned from the server.</p>
<p>The default is <i>yes</i>.</p> <p>fruit:convert_adouble = yes | no</p>
<p>Whether an attempt shall be made to convert ._ AppleDouble sidecar files to native streams (xattrs when using vfs_streams_xattr). The main use case for this conversion is transparent migration from a server config without streams support where the macOS client created those AppleDouble sidecar files.</p><p>The default is <i>yes</i>.</p> <p>fruit:validate_afpinfo = yes | no</p>
<p>Apple clients use the AFP_AfpInfo stream to store structured file metadata. As part of the marshaled data stored in the stream the first eight bytes contain some header information. Apple's SMB server as well as Samba will validate this header bytes processing a client write request on this stream, and, if the validation fails, fail the write. While this validation is generally correct, in some data migration scenarios clients may try to migrate data from 3rd-party SMB servers to Samba servers where the header information is broken for whatever reason. To allow migration and header fix-up in these scenarios, the validation can be temporarily disabled by setting this option to <i>no</i>.</p><p>The default is <i>yes</i>.</p> <p>fruit:veto_localized = yes | no</p>
<p>When <i>fruit:veto_localized</i> is set to <i>yes</i>, vfs_fruit will automatically veto any attempts to access the <i>.localized</i> file or directory. These can be created in order to let Mac OS provide localized translations for folder names (typically for localized versions of <i>Desktop</i>, <i>Music</i>, etc.). When very large directories are listed a Mac client might do queries for the presence of the .localized file for each and every entry in that directory listing. In combination with clustered filesystems this might have a significant impact on the overal directory listing performance. When potential folder name translation is not desired this option allows to avoid the additional network overhead by not letting the server go down to the filesystem layer for any queries.</p><p>The default is <i>no</i>.</p> <p>fruit:posix_opens = yes | no</p>
<p>When <i>fruit:posix_opens</i> is set to <i>yes</i>, vfs_fruit will internally translate all filesystem semantics to use POSIX behaviour instead of Windows behaviour. As Macs are closer to POSIX than Windows with regard to filesystem semantics, this improves access semantics for a lot of corner cases.</p><p>The default is <i>yes</i>.</p> <p>fruit:ignore_zero_aces = yes | no</p>
<p>When <i>fruit:ignore_zero_aces</i> is enabled, attempts to modify filesystem permissions fail if the ACL sent over the wire contains no ACEs. This is completely valid client behaviour, but it means subsequently no further access is possible to the file, unless permissions get fixed by an administrator.</p><p>This problematic behaviour has been reported for latest macOS versions and this new option allows to work around it.</p>
<p>The default is <i>yes</i>.</p> <h2>EXAMPLES</h2> <pre>        <i>[share]</i>
	<b>vfs objects = catia fruit streams_xattr</b>
	<b>fruit:resource = file</b>
	<b>fruit:metadata = netatalk</b>
	<b>fruit:locking = netatalk</b>
	<b>fruit:encoding = native</b></pre> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
