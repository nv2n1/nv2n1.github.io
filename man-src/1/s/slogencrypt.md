---
title: "slogencrypt(1)"
name: "slogencrypt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slogencrypt/"
description: "slogencrypt – Encrypt existing plain text log files using the syslog-ng secure logging environment"
---

<p>slogencrypt – Encrypt existing plain text log files using the <b>syslog-ng</b> secure logging environment</p> <h2>SYNOPSIS</h2>
<pre><code>slogencrypt [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>slogencrypt</b> is used to encrypt plain text log file using an existing secure logging environment. Using this utility, log files obtained from a previous installation of <b>syslog-ng</b> or another logging system can be transferred to a secure logging environment. The order of the log entries is preserved. Encrypting plain text log files using an existing secure logging environment, requires the current encryption key to be supplied in order to preserve consistency.</p>
<p>General call sequence: <b>slogencrypt -k &lt;key file&gt; -m &lt;MAC file&gt; &lt;new key file&gt; &lt;new MAC file&gt; &lt;plain text log&gt; &lt;output file&gt; [counter]</b></p> <h2>ARGUMENTS</h2>
<p><b>new key file</b></p>
<p>The file that will contain the new current encryption key after successful encryption.</p>
<p><b>new MAC file</b></p>
<p>The file receiving the new current message authentication code (MAC) of the secure encrypted destination after encryption. In case an existing file is supplied, new entries will be appended.</p>
<p><b>input log file</b></p>
<p>The plain text log file that will be encrypted using the secure logging environment.</p>
<p><b>output log file</b></p>
<p>The file that will contain the encrypted log entries from the supplied plain text log file after encryption.</p>
<p><b>counter</b></p>
<p>The current log entry counter of the secure encrypted destination after encryption. This is required if the log entries to be encrypted will be appended to an existing secure encrypted destination.</p> <h2>OPTIONS</h2>
<p><b>--key-file</b> or <b>-k</b></p>
<p>The current host key from the system where the encryption will be performed.</p>
<p><b>--mac-file</b> or <b>-m</b></p>
<p>The current MAC file from the system where the encryption will be performed.</p>
<p><b>--help</b> or <b>-h</b></p>
<p>Display a help message.</p> <h2>FILES</h2>
<p>/usr/bin/slogencrypt</p>
<p>/etc/syslog-ng.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>
<p><b>secure-logging</b>(7)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The syslog-ng Administrator Guide</b>[1]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[2].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[3].</p>
<p>For specific information requests related to secure logging send a mail to the Airbus Secure Logging Team &lt;secure-logging@airbus.com&gt;.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Airbus Secure Logging Team &lt;secure-logging@airbus.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>The syslog-ng Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/documents/syslog-ng-ose-latest-guides/en/syslog-ng-ose-guide-admin/html/index.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 3.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>
