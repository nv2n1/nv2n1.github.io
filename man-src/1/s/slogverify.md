---
title: "slogverify(1)"
name: "slogverify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slogverify/"
description: "slogverify – Verify cryptographically secured logs"
---

<p>slogverify – Verify cryptographically secured logs</p> <h2>SYNOPSIS</h2>
<pre><code>slogverify [options] [input file] [output file] [buffers]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>slogverify</b> utility is used to verify the integrity of cryptographically secured logs and to decrypt log entries produced in a <b>syslog-ng</b> secure logging environment.</p>
<p>Normal mode: <b>slogverify -k &lt;host key file&gt; -m &lt;input MAC file&gt; &lt;input file&gt; &lt;output file&gt; [buffers]</b></p>
<p>Iterative mode: <b>slogverify -i -p &lt;previous host key&gt; -r &lt;previous MAC&gt; -m &lt;current MAC&gt; &lt;input file&gt; &lt;output file&gt; [buffers]</b></p> <h2>ARGUMENTS</h2>
<p><b>input file</b></p>
<p>An encrypted log file from the syslog-ng secure logging environment that will be verified.</p>
<p><b>output file</b></p>
<p>The file that will contain the plain text log entries after decryption and verification.</p>
<p><b>buffers</b></p>
<p>Optional number of input buffers. The number of buffers can be used for performance adjustments in case the log file to be verified is very large and cannot be processed at once. It is a positive number of log entries that can be held in memory during verification. The minimum number if 10 and the maximum number is 4294967295. If this argument is not supplied the default of 1000 is used.</p> <h2>OPTIONS</h2>
<p><b>--iterative</b> or <b>-i</b></p>
<p>Iterative mode. This is useful in case the log files are periodically copied from the system on which they where generated to central collector. As log rotation, i.e. overwriting log files in order to preserve space cannot be done in a secure logging environment, the iterative mode can be used instead. This works as follows: If a certain storage limit is reached the log file together with the host key and the MAC file is copied to new destination and the old file is deleted. The verification is then performed in iterations, i.e. separately for each file that was retrieved from the log host. For this to work, it is important to always retrieve the corresponding host key and MAC files. The process can be automated, e.g. by calling slogverify in iterative mode from a script.</p>
<p><b>--key-file</b> or <b>-k</b></p>
<p>The initial host key (k0). This option is used in normal mode only.</p>
<p><b>--mac-file</b> or <b>-m</b></p>
<p>The current MAC file used.</p>
<p><b>--prev-key-file</b> or <b>-p</b></p>
<p>The host key corresponding to the previous log file. This option can be used in iterative mode only. In theory, this can be initial host key (k0) but using this key might generate warnings, as the gap between the first log entry ever (log entry 0) and the first log entry of the current log file might be large.</p>
<p><b>--prev-mac-file</b> or <b>-r</b></p>
<p>The MAC file from the previous log file. This option can only be used in iterative mode.</p>
<p><b>--help</b> or <b>-h</b></p>
<p>Display a help message.</p> <h2>FILES</h2>
<p>/usr/bin/slogverify</p>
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
