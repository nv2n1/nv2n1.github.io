---
title: "Net::SFTP::Foreign::Constants(3)"
name: "net-sftp-foreign-constants"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sftp-foreign-constants/"
description: "Net::SFTP::Foreign::Constants – Constant definitions for Net::SFTP::Foreign"
---

<p>Net::SFTP::Foreign::Constants – Constant definitions for Net::SFTP::Foreign</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SFTP::Foreign::Constants qw(:tag SSH2_FILEXFER_VERSION);
    print "Protocol version is ", SSH2_FILEXFER_VERSION;</code></pre><h2>DESCRIPTION</h2>
<p>Net::SFTP::Foreign::Constants provides a list of exportable SFTP constants: for SFTP messages and commands, for file-open flags, for status messages, etc. Constants can be exported individually, or in sets identified by tag names.</p>
<p>Net::SFTP::Foreign::Constants provides values for all of the constants listed in the SFTP protocol version 3 draft; the only thing to note is that the constants are listed with the prefix &quot;SSH2_&quot; instead of &quot;SSH_&quot;. So, for example, to import the constant for the file-open command, you would write:</p>

<pre>    use Net::SFTP::Foreign::Constants qw( SSH2_FXP_OPEN );
</pre> <h2>TAGS</h2>
<p>As mentioned above, constants can either be imported individually or in sets grouped by tag names. The tag names are:</p>
<dl> 
<dt>:fxp</dt> 
<dd>Imports all of the &quot;SSH2_FXP_*&quot; constants: these are the constants used in the messaging protocol.</dd> 
<dt>:flags</dt> 
<dd>Imports all of the &quot;SSH2_FXF_*&quot; constants: these are constants used as flags sent to the server when opening files.</dd> 
<dt>:att</dt> 
<dd>Imports all of the &quot;SSH2_FILEXFER_ATTR_*&quot; constants: these are the constants used to construct the flag in the serialized attributes. The flag describes what types of file attributes are listed in the buffer.</dd> 
<dt>:status</dt> 
<dd>Imports all of the &quot;SSH2_FX_*&quot; constants: these are constants returned from a server &quot;SSH2_FXP_STATUS&quot; message and indicate the status of a particular operation.</dd> 
<dt>:error</dt> 
<dd>Imports all the &quot;SFTP_ERR_*&quot; constants used to represent high level errors: &quot;SFTP_ERR_LOCAL_ALREADY_EXISTS&quot;, &quot;SFTP_ERR_LOCAL_CHMOD_FAILED&quot;, &quot;SFTP_ERR_LOCAL_OPEN_FAILED&quot;, &quot;SFTP_ERR_LOCAL_READ_ERROR&quot;, &quot;SFTP_ERR_LOCAL_STAT_FAILED&quot;, &quot;SFTP_ERR_LOCAL_UTIME_FAILED&quot;, &quot;SFTP_ERR_LOCAL_WRITE_FAILED&quot;, &quot;SFTP_ERR_REMOTE_BAD_PACKET_SEQUENCE&quot;, &quot;SFTP_ERR_REMOTE_BAD_PERMISSIONS&quot;, &quot;SFTP_ERR_REMOTE_BAD_TIME&quot;, &quot;SFTP_ERR_REMOTE_BLOCK_TOO_SMALL&quot;, &quot;SFTP_ERR_REMOTE_CLOSE_FAILED&quot;, &quot;SFTP_ERR_REMOTE_FSETSTAT_FAILED&quot;, &quot;SFTP_ERR_REMOTE_FSTAT_FAILED&quot;, &quot;SFTP_ERR_REMOTE_LSTAT_FAILED&quot;, &quot;SFTP_ERR_REMOTE_MKDIR_FAILED&quot;, &quot;SFTP_ERR_REMOTE_OPENDIR_FAILED&quot;, &quot;SFTP_ERR_REMOTE_OPEN_FAILED&quot;, &quot;SFTP_ERR_REMOTE_READDIR_FAILED&quot;, &quot;SFTP_ERR_REMOTE_READ_FAILED&quot;, &quot;SFTP_ERR_REMOTE_REALPATH_FAILED&quot;, &quot;SFTP_ERR_REMOTE_REMOVE_FAILED&quot;, &quot;SFTP_ERR_REMOTE_RENAME_FAILED&quot;, &quot;SFTP_ERR_REMOTE_RMDIR_FAILED&quot;, &quot;SFTP_ERR_REMOTE_READLINK_FAILED&quot;, &quot;SFTP_ERR_REMOTE_SYMLINK_FAILED&quot;, &quot;SFTP_ERR_REMOTE_SETSTAT_FAILED&quot;, &quot;SFTP_ERR_REMOTE_STAT_FAILED&quot;, &quot;SFTP_ERR_REMOTE_WRITE_FAILED&quot; and &quot;SFTP_ERR_REMOTE_HARDLINK_FAILED&quot;. <p>Note: these constants are not defined on the SFTP draft.</p> </dd> 
<dt>:ext</dt> 
<dd>Import all the &quot;SSH2_FXE_*&quot; constants: there are the constants defined for usage with SFTP extensions. <p>Currently, these are supported: &quot;SSH2_FXE_STATVFS_ST_RDONLY&quot;, &quot;SSH_FXE_STATVFS_ST_NOSUID&quot;.</p> </dd>
</dl>
<p>There is one constant that does not fit into any of the tag sets: &quot;SSH2_FILEXFER_VERSION&quot;, which holds the value of the SFTP protocol implemented by Net::SFTP::Foreign.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>Please see the Net::SFTP::Foreign manpage for author, copyright, and license information.</p>
