---
title: "smb2-quota(1)"
name: "smb2-quota"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smb2-quota/"
description: "smb2-quota – Userspace helper to display quota information for the Linux SMB client file system (CIFS)"
---

<p>smb2-quota - Userspace helper to display quota information for the Linux SMB client file system (CIFS)</p> <h2>SYNOPSIS</h2>
<pre><code>smb2-quota [-h] {options} {file system object}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the cifs-utils suite.</p>
<p><i>smb2-quota</i> is a userspace helper program for the Linux SMB client file system (CIFS).</p>
<p>This tool works by making an CIFS_QUERY_INFO IOCTL call to the Linux SMB client which in turn issues a SMB Query Info request and returns the result.</p> <h2>OPTIONS</h2>
<p><i>--help/-h</i>: Print help explaining the command line options.</p>
<p><i>--tabular/-t</i>: Print quota information for the volume in tabular format. Amount Used | Quota Limit | Warning Level | Percent Used | Status | SID</p>
<p><i>--csv/-c</i>: Print quota information for the volume in csv format. SID,Amount Used,Quota Limit,Warning Level</p>
<p><i>--list/-l</i>: Print quota information for the volume in raw format. - SID - Quota Used - Quota Threshold - Quota Limit</p>
<p><i>--tabular/-t</i> is the default action if none is given.</p> <h2>NOTES</h2>
<p>Kernel support for smb2-quota requires the CIFS_QUERY_INFO IOCTL which was initially introduced in the 4.20 kernel and is only implemented for mount points using SMB2 or above (see <a href="/docs/linux/man/8-mount-cifs/">mount.cifs</a>(8) <i>vers</i> option).</p> <h2>SEE ALSO</h2>
<p>smbinfo(1)</p> <h2>AUTHOR</h2>
<p>Kenneth D'souza &lt;&lt;kdsouza@redhat.com&gt;&gt;</p>
<p>The Linux CIFS Mailing list is the preferred place to ask questions regarding these programs.</p>
