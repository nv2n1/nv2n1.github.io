---
title: "slogkey(1)"
name: "slogkey"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slogkey/"
description: "slogkey – Manage cryptographic keys for use with syslog-ng secure logging"
---

<p>slogkey – Manage cryptographic keys for use with <b>syslog-ng</b> secure logging</p> <h2>SYNOPSIS</h2>
<pre><code>slogkey [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>slogkey</b> utility is used to manage cryptographic keys for use with the secure logging module of <b>syslog-ng</b>. Use this utility to create a master key, derive a host key to be used by a secure logging configuration and to display the current sequence counter of a key. The options determine the operating mode and are mutually exclusive.</p> <h2>ARGUMENTS</h2>
<p>The arguments depend on the operating mode.</p>
<p><b>Master key generation</b></p>
<p>Call sequence: slogkey --master-ḱey &lt;filename&gt;</p><p>&lt;filename&gt;: The name of the file to which the master key will be written.</p> <p><b>Host key derivation</b></p>
<p>Call sequence: slogkey --derive-key &lt;master key file&gt; &lt;host MAC address&gt; &lt;host serial number&gt; &lt;host key file&gt;</p><p>&lt;master key file&gt;: The master key from which the host key will be derived.</p>
<p>&lt;host MAC address&gt;: The MAC address of the host on which the key will be used. Instead of the MAC address, any other string that uniquely identifies a host can be supplied, e.g. the company inventory number.</p>
<p>&lt;host serial number&gt;: The serial number of the host on which the key will be used. Instead of the serial number, any other string that uniquely identifies a host can be supplied, e.g. the company inventory number.</p>
<p>&lt;host key file&gt;: The name of the file to which the host key will be written.</p>
<p>NOTE: The newly created host key has its counter set to 0 indicating that it represents the initial host key k0. This host key must be kept secret and not be disclosed to third parties. It will be required to successfully decrypt and verify log archives processed by the secure logging environment. As each log entry will be encrypted with its own key, a new host key will be created after successful processing of a log entry and will replace the previous key. Therefore, the initial host key needs to be stored in a safe place before starting the secure logging environment, as it will be deleted from the log host after processing of the first log entry.</p> <p><b>Sequence counter display</b></p>
<p>Call sequence: slogkey --counter &lt;host key file&gt;</p><p>&lt;host key file&gt;: The host key file from which the sequence will be read.</p> <h2>OPTIONS</h2>
<p><b>--master-key</b> or <b>-m</b></p>
<p>Generates a mew master key. &lt;filename&gt; is the name of the file storing the newly generated master key.</p>
<p><b>--derive-key</b> or <b>-d</b></p>
<p>Derive a host key using a previously generated master key.</p>
<p><b>--counter</b> or <b>-c</b></p>
<p>Display the current log sequence counter of a key.</p>
<p><b>--help</b> or <b>-h</b></p>
<p>Display a help message.</p> <h2>FILES</h2>
<p>/usr/bin/slogkey</p>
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
