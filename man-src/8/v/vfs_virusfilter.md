---
title: "vfs_virusfilter(8)"
name: "vfs_virusfilter"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_virusfilter/"
description: "vfs_virusfilter – On access virus scanner"
---

<p>vfs_virusfilter – On access virus scanner</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = virusfilter</code></pre><h2>DESCRIPTION</h2>
<p>This is a set of various Samba VFS modules to scan and filter virus files on Samba file services with an anti-virus scanner.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>virusfilter:scanner</p>
<p>The antivirus scan-engine.</p>

<p>•<i>sophos</i>, the Sophos AV scanner</p>

<p>•<i>fsav</i>, the F-Secure AV scanner</p>

<p>•<i>clamav</i>, the ClamAV scanner</p>

<p>•<i>dummy</i>, dummy scanner used in tests. Checks against the <i>infected files</i> parameter and flags any name that matches as infected.</p>
 <p>virusfilter:socket path = PATH</p>
<p>Path of local socket for the virus scanner.</p><p>If this option is not set, the default path depends on the configured AV scanning engine.</p>
<p>For the <i>sophos</i> backend the default is <i>/var/run/savdi/sssp.sock</i>.</p>
<p>For the <i>fsav</i> backend the default is <i>/tmp/.fsav-0</i>.</p>
<p>For the <i>clamav</i> backend the default is <i>/var/run/clamav/clamd.ctl</i>.</p> <p>virusfilter:connect timeout = 30000</p>
<p>Controls how long to wait on connecting to the virus scanning process before timing out. Value is in milliseconds.</p><p>If this option is not set, the default is 30000.</p> <p>virusfilter:io timeout = 60000</p>
<p>Controls how long to wait on communications with the virus scanning process before timing out. Value is in milliseconds.</p><p>If this option is not set, the default is 60000.</p> <p>virusfilter:scan on open = yes</p>
<p>This option controls whether files are scanned on open.</p><p>If this option is not set, the default is yes.</p> <p>virusfilter:scan on close = no</p>
<p>This option controls whether files are scanned on close.</p><p>If this option is not set, the default is no.</p> <p>virusfilter:max file size = 100000000</p>
<p>This is the largest sized file, in bytes, which will be scanned.</p><p>If this option is not set, the default is 100MB.</p> <p>virusfilter:min file size = 10</p>
<p>This is the smallest sized file, in bytes, which will be scanned.</p><p>If this option is not set, the default is 10.</p> <p>virusfilter:infected file action = nothing</p>
<p>What to do with an infected file. The options are nothing, quarantine, rename, delete.</p><p>If this option is not set, the default is nothing.</p> <p>virusfilter:infected file errno on open = EACCES</p>
<p>What errno to return on open if the file is infected.</p><p>If this option is not set, the default is EACCES.</p> <p>virusfilter:infected file errno on close = 0</p>
<p>What errno to return on close if the file is infected.</p><p>If this option is not set, the default is 0.</p> <p>virusfilter:quarantine directory = PATH</p>
<p>Where to move infected files. This path must be an absolute path.</p><p>If this option is not set, the default is &quot;.quarantine&quot; relative to the share path.</p> <p>virusfilter:quarantine prefix = virusfilter.</p>
<p>Prefix for quarantined files.</p><p>If this option is not set, the default is &quot;virusfilter.&quot;.</p> <p>virusfilter:quarantine suffix = .infected</p>
<p>Suffix for quarantined files. This option is only used if keep name is true. Otherwise it is ignored.</p><p>If this option is not set, the default is &quot;.infected&quot;.</p> <p>virusfilter:rename prefix = virusfilter.</p>
<p>Prefix for infected files.</p><p>If this option is not set, the default is &quot;virusfilter.&quot;.</p> <p>virusfilter:rename suffix = .infected</p>
<p>Suffix for infected files.</p><p>If this option is not set, the default is &quot;.infected&quot;.</p> <p>virusfilter:quarantine keep tree = yes</p>
<p>If keep tree is set, the directory structure relative to the share is maintained in the quarantine directory.</p><p>If this option is not set, the default is yes.</p> <p>virusfilter:quarantine keep name = yes</p>
<p>Should the file name be left unmodified other than adding a suffix and/or prefix and a random suffix name as defined in virusfilter:rename prefix and virusfilter:rename suffix.</p><p>If this option is not set, the default is yes.</p> <p>virusfilter:infected file command = @SAMBA_DATADIR@/bin/virusfilter-notify --mail-to virusmaster@example.com --cc &quot;%U@example.com&quot; --from samba@example.com --subject-prefix &quot;Samba: Infected File: &quot;</p>
<p>External command to run on an infected file is found.</p><p>If this option is not set, the default is none.</p> <p>virusfilter:scan archive = true</p>
<p>This defines whether or not to scan archives.</p><p>Sophos and F-Secure support this and it defaults to false.</p> <p>virusfilter:max nested scan archive = 1</p>
<p>This defines the maximum depth to search nested archives.</p><p>The Sophos and F-Secure support this and it defaults to 1.</p> <p>virusfilter:scan mime = true</p>
<p>This defines whether or not to scan mime files.</p><p>Only the <i>fsav</i>scanner supports this option and defaults to false.</p> <p>virusfilter:scan error command = @SAMBA_DATADIR@/bin/virusfilter-notify --mail-to virusmaster@example.com --from samba@example.com --subject-prefix &quot;Samba: Scan Error: &quot;</p>
<p>External command to run on scan error.</p><p>If this option is not set, the default is none.</p> <p>virusfilter:exclude files = empty</p>
<p>Files to exclude from scanning.</p><p>If this option is not set, the default is empty.</p> <p>virusfilter:infected files = empty</p>
<p>Files that virusfilter <i>dummy</i> flags as infected.</p><p>If this option is not set, the default is empty.</p> <p>virusfilter:block access on error = false</p>
<p>Controls whether or not access should be blocked on a scanning error.</p><p>If this option is not set, the default is false.</p> <p>virusfilter:scan error errno on open = EACCES</p>
<p>What errno to return on open if there is an error in scanning the file and block access on error is true.</p><p>If this option is not set, the default is EACCES.</p> <p>virusfilter:scan error errno on close = 0</p>
<p>What errno to return on close if there is an error in scanning the file and block access on error is true.</p><p>If this option is not set, the default is 0.</p> <p>virusfilter:cache entry limit = 100</p>
<p>The maximum number of entries in the scanning results cache. Due to how Samba's memcache works, this is approximate.</p><p>If this option is not set, the default is 100.</p> <p>virusfilter:cache time limit = 10</p>
<p>The maximum number of seconds that a scanning result will stay in the results cache. -1 disables the limit. 0 disables caching.</p><p>If this option is not set, the default is 10.</p> <p>virusfilter:quarantine directory mode = 0755</p>
<p>This is the octet mode for the quarantine directory and its sub-directories as they are created.</p><p>If this option is not set, the default is 0755 or S_IRUSR | S_IWUSR | S_IXUSR | S_IRGRP | S_IXGRP | S_IROTH | S_IXOTH.</p>
<p>Permissions must be such that all users can read and search. I.E. don't mess with this unless you really know what you are doing.</p> <p>virusfilter:block suspected file = false</p>
<p>With this option on, suspected malware will be blocked as well. Only the <i>fsav</i>scanner supports this option.</p><p>If this option is not set, the default is false.</p> <h2>NOTES</h2>
<p>This module can scan other than default streams, if the alternative datastreams are each backed as separate files, such as with the vfs module streams_depot.</p>
<p>For proper operation the streams support module must be before the virusfilter module in your vfs objects list (i.e. streams_depot must be called before virusfilter module).</p>
<p>This module is intended for security in depth by providing virus scanning capability on the server. It is not intended to be used in lieu of proper client based security. Other modules for security may exist and may be desirable for security in depth on the server.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
