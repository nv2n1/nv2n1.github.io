---
title: "smbinfo(1)"
name: "smbinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbinfo/"
description: "smbinfo – Userspace helper to display SMB-specific file information for the Linux SMB client file system (CIFS)"
---

<p>smbinfo - Userspace helper to display SMB-specific file information for the Linux SMB client file system (CIFS)</p> <h2>SYNOPSIS</h2>
<pre><code>smbinfo [-v] [-h] [-V] {command} {file system object}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the cifs-utils suite.</p>
<p><i>smbinfo</i> is a userspace helper program for the Linux SMB client file system (CIFS). It is intended to display SMB-specific file information such as Security Descriptors and Quota.</p>
<p>This tool works by making an CIFS_QUERY_INFO IOCTL call to the Linux SMB client which in turn issues a SMB Query Info request and returns the result. This differs from <i>getcifsacl</i> which uses extended file attributes.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-v</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help explaining the command line options.</dd>
</dl><h2>COMMAND</h2>
<p><i>fileaccessinfo</i>: Prints the FileAccessInformation class</p>
<p><i>filealigninfo</i>: Prints the FileAlignmentInformation class</p>
<p><i>fileallinfo</i>: Prints the FileAllInformation class</p>
<p><i>filebasicinfo</i>: Prints the FileBasicInformation class</p>
<p><i>fileeainfo</i>: Prints the FileEaInformation class</p>
<p><i>filefsfullsizeinfo</i>: Prints the FileFsFullSizeInformation class</p>
<p><i>fileinternalinfo</i>: Prints the FileInternalInformation class</p>
<p><i>filemodeinfo</i>: Prints the FileModeInformation class</p>
<p><i>filepositioninfo</i>: Prints the FilePositionInformation class</p>
<p><i>filestandardinfo</i>: Prints the FileStandardInformation class</p>
<p><i>filestreaminfo</i>: Prints the FileStreamInformation class</p>
<p><i>fsctl-getobjid</i>: Prints the ObjectID</p>
<p><i>getcompression</i>: Prints the compression setting for the file.</p>
<p><i>setcompression -c &lt;no|default|lznt1&gt;</i>: Sets the compression setting for the file.</p>
<p><i>list-snapshots</i>: Lists the previous versions of the volume that backs this file</p>
<p><i>quota</i>: Print the quota for the volume in the form - SID Length - Change Time - Quota Used - Quota Threshold - Quota Limit - SID</p>
<p><i>secdesc</i>: Print the security descriptor in the form - Revision - Control - Owner SID - Group SID - ACL - File types - File flags</p>
<p><i>keys</i>: Dump session id, encryption keys and decryption keys so that the SMB3 traffic of this mount can be decryped e.g. via wireshark (requires root).</p>
<p><i>gettconinfo</i>: Prints both the TCON Id and Session Id for a cifs file.</p> <h2>NOTES</h2>
<p>Kernel support for smbinfo utilities requires the CIFS_QUERY_INFO IOCTL which was initially introduced in the 4.20 kernel and is only implemented for mount points using SMB2 or above (see <a href="/docs/linux/man/8-mount-cifs/">mount.cifs</a>(8) <i>vers</i> option).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mount-cifs/">mount.cifs</a>(8), <a href="/docs/linux/man/1-getcifsacl/">getcifsacl</a>(1)</p> <h2>AUTHOR</h2>
<p>Ronnie Sahlberg wrote the smbinfo program.</p>
<p>The Linux CIFS Mailing list is the preferred place to ask questions regarding these programs.</p>
