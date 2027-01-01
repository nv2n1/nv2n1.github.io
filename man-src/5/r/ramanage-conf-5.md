---
title: "ramanage.conf.5(5)"
name: "ramanage-conf-5"
section: "5"
letter: "r"
url: "/docs/linux/man/5-ramanage-conf-5/"
description: "ramanage.conf – ramanage configuration options"
---

<p><b>ramanage.conf</b> - <b>ramanage</b> configuration options</p> <h2>SYNOPSIS</h2>
<pre><code>ramanage.conf</code></pre><h2>DESCRIPTION</h2>
<p>The following options control the behavior of the compress, upload and delete commands. These are set in @sysconfdir@/ramanage.conf or in a file referenced by the -f option. On Windows systems, these can be set in the 64-bit registry. See the WINDOWS REGISTRY section below for details.</p>
 <h2>RAMANAGE_LOCK_FILE</h2>
<p>ramanage is designed to be run from <a href="/docs/linux/man/1-rastream/">rastream</a>(1). rastream will spawn one process for each file it closes, as the files are closed which will lead to multiple ramanage processes. To prevent all processes from consuming CPU and/or network resources simultaneously, a lock file can be specified which will ensure that only one ramanage process is working at any given time. The filename must be specified using posix conventions, meaning forward slashes between directories even on Windows systems. Currently, Cygwin is used for building Windows binaries and therefor the filenames must also adhere to the layout of Cygwin's &quot;filesystem&quot;. On Unix systems, /var/lib and /var/lock are common places for this sort of file.</p>
 <h2>RAMANAGE_COMPRESS_EFFORT</h2>
<p>Set the gzip compression effort. Allowed range is 1-9 inclusive. Currently not implemented.</p>
 <h2>RAMANAGE_COMPRESS_METHOD</h2>
<p>Set the compression algorithm. Only gzip is supported. Currently not implemented.</p>
 <h2>RAMANAGE_COMPRESS_MAX_KB</h2>
<p>Limit the amount of data from the archive that can be compressed in one run of ramange. If compression is enabled, ramanage will always compress the file after the -r option, regardless of size. After, if archive processing is enabled, ramange will start with the oldest uncompressed file in the archive and will compress files until it reaches this limit. If no limit is specified or is set to zero, ramanage will continue until the entire archive is compressed. Must be a positive integer value.</p>
 <h2>RAMANAGE_UPLOAD_USE_DNS</h2>
<p>Look for a service record in DNS pointing to the QoSient collection system. The service record (SRV) name has the format _argus_upload._tcp.<i>domainname</i>. ramanage uses the resulting hostname and port values to find the collector. Priority and weight are ignored. Valid values are &quot;yes&quot; and &quot;no&quot;.</p>
 <h2>RAMANAGE_UPLOAD_USE_DNS_DOMAIN</h2>
<p>Look in DNS for a service record in this domain. Use in conjunction with RAMANAGE_UPLOAD_USE_DNS. Valid values are valid domain names. Omit the trailing dot/period.</p>
 <h2>RAMANAGE_UPLOAD_SERVER</h2>
<p>If not using a DNS service record to locate the collector, provide the numeric IPv4 or IPv6 address here.</p>
 <h2>RAMANAGE_UPLOAD_DIR</h2>
<p>Upload (PUT) files into this directory on the collector. QoSient collectors default to /uploads. ramanage assumes no default directory.</p>
 <h2>RAMANAGE_UPLOAD_USER</h2>
<p>When using BasicAuth, authenticate with this username.</p>
 <h2>RAMANAGE_UPLOAD_PASS</h2>
<p>When using BasicAuth, authenticate with this password. Note that if an external curl binary is used, the password will appear on the commandline.</p>
 <h2>RAMANAGE_UPLOAD_AUTH</h2>
<p>Set the authenticate type for HTTPS uploads. Leave blank for BasicAuth or set to &quot;spnego&quot; for Kerberos V5.</p>
 <h2>RAMANAGE_UPLOAD_MAX_KB</h2>
<p>Limit the amount of data from the archive that can be uploaded in one run of ramange. If upload is enabled, ramanage will always upload the file after the -r option, regardless of size. After, if archive processing is enabled, ramange will start with the oldest file in the archive and will upload files until it reaches this limit. If no limit is specified or is set to zero, ramanage will continue until the entire archive is uploaded. Must be a positive integer value.</p>
 <h2>RAMANAGE_UPLOAD_DELAY_USEC</h2>
<p>Delay uploads by some random time limited by this value. It is assumed that many systems will be uploading data to the same QoSient collector at the same time (since most systems have some sort of time synchronization, like NTP). Stagger the uploads some by waiting for an unpredictable time. Disable by setting to zero.</p>
 <h2>RAMANAGE_PATH_ARCHIVE</h2>
<p>Specify the location of the local Argus file archive (mandatory). The filename must be specified using posix conventions, meaning forward slashes between directories even on Windows systems. Currently, Cygwin is used for building Windows binaries and therefor the filenames must also adhere to the layout of Cygwin's &quot;filesystem&quot;.</p>
 <h2>RAMANAGE_PATH_STAGING</h2>
<p>Specify the location of the local Argus file staging directory (mandatory). This is where files will be moved after upload. File remain in this directory until they are deleted, according to the ramange configuration. The filename must be specified using posix conventions, meaning forward slashes between directories even on Windows systems. Currently, Cygwin is used for building Windows binaries and therefor the filenames must also adhere to the layout of Cygwin's &quot;filesystem&quot;.</p>
 <h2>RAMANAGE_RPOLICY_DELETE_AFTER</h2>
<p>Delete files in the staging and archive directories after the duration specified here in days. Must be a positive integer.</p>
 <h2>RAMANAGE_RPOLICY_COMPRESS_AFTER</h2>
<p>Compress files in the staging and archive directories after the duration specified here in days. Must be a positive integer. Set to zero to compress immediately.</p>
 <h2>RAMANAGE_RPOLICY_MAX_KB</h2>
<p>Delete the oldest files in the archive if more than this amount of storage is used. Currently not implemented.</p>
 <h2>RAMANAGE_RPOLICY_MIN_DAYS</h2>
<p>Keep at least this many days worth of argus data in the archive, even if this exceeds the storage requirements set in RAMANAGE_RPOLICY_MAX_KB. Currently not implemented.</p>
 <h2>RAMANAGE_RPOLICY_IGNORE_ARCHIVE</h2>
<p>Set to &quot;yes&quot; if only the file specified by -r should be processed. Defaults to &quot;no&quot;.</p>
 <h2>RAMANAGE_PROCESS_ARCHIVE_PERIOD</h2>
<p>ramanage is designed to be run from <a href="/docs/linux/man/1-rastream/">rastream</a>(1). rastream will spawn one process for each file it closes, as the files are closed which will lead to multiple ramanage processes. To prevent the archive compression and upload phases from running in close succession as a result, specify how often it is permissible to compress/upload/delete files in the archive. Value must be a non-negative integer and has units of seconds.</p>
 <h2>RAMANAGE_CMD_COMPRESS</h2>
<p>Set to &quot;yes&quot; to enable file compression. Defaults to &quot;no&quot;.</p>
 <h2>RAMANAGE_CMD_DELETE</h2>
<p>Set to &quot;yes&quot; to enable file deletion. Defaults to &quot;no&quot;.</p>
 <h2>RAMANAGE_CMD_UPLOAD</h2>
<p>Set to &quot;yes&quot; to enable file uploads. Defaults to &quot;no&quot;.</p>
 <h2>WINDOWS REGISTRY</h2>
<p>If present, configuration items in the Windows registry will be preferred over those in configuration files. These are stored in HKLM:\SOFTWARE\QoSient\ArgusClients\ramanage. Configuration items have the same names as those in configuration files and have a type of either SZ for string values, or QWORD for numeric values.</p>
<p>To view current settings from PowerShell,</p>
<pre>C:\&gt; Get-ItemProperty HKLM:\SOFTWARE\QoSient\ArgusClients\ramanage
</pre>
<p>Create the registry key if not present:</p>
<pre>C:\&gt; New-Item -Path HKLM:\SOFTWARE -Name QoSient
C:\&gt; New-Item -Path HKLM:\SOFTWARE\QoSient -Name ArgusClients
C:\&gt; New-Item -Path HKLM:\SOFTWARE\QoSient\ArgusClients -Name ramanage
</pre>
<p>Configuration values can be added to the ramanage key from PowerShell with the Set-ItemProperty cmdlet. Numeric values require the -Type parameter. To enter string values, omit the type parameter.</p>
<pre>C:\&gt; Set-ItemPropery -Path HKLM:\SOFTWARE\QoSient\ArgusClients\ramanage `
-Type QWord `
-Name RAMANAGE_RPOLICY_DELETE_AFTER `
-Value 180
C:\&gt; Set-ItemPropery -Path HKLM:\SOFTWARE\QoSient\ArgusClients\ramanage `
-Name RAMANAGE_CMD_UPLOAD `
-Value yes

</pre>
<p>The regedit program (not regedit32) can be used to create the ramanage key and its properties if a graphical interface is preferred.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ramanage/">ramanage</a></b>(1), <b><a href="/docs/linux/man/1-rastream/">rastream</a></b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
