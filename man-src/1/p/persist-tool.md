---
title: "persist-tool(1)"
name: "persist-tool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-persist-tool/"
description: "persist-tool – Display the content of the persist file"
---

<p>persist-tool – Display the content of the persist file</p> <h2>SYNOPSIS</h2>
<pre><code>persist-tool [command] [options]</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: The persist-tool application is distributed with the syslog-ng system logging application, and is usually part of the syslog-ng package. The latest version of the syslog-ng application is available at the <b>official syslog-ng website</b>[1].</p>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng, see the <b></b><b>The syslog-ng Administrator Guide</b>[2].</p>
<p>The <b>persist-tool</b> application is a utility that can be used to dump the content of the persist file, and manipulate its content.</p>

<p><br/>
<b>Warning</b>
</p><p>Persist-tool is a special tool for syslog-ng experts. Do use the tool unless you know exactly what you are doing. Misconfiguring it will result in irrecoverable damage to the persist file, without any warning.</p>
 
<p><br/>
<b>Note</b>
</p><p>Limitations:</p>

<p>•The persist-state functions can be used only with syslog-ng PE 5 LTS style persist file (SLP4). Older persist files are not supported.</p>

<p>•Wildcard characters are not supported in file/directory names.</p>
 <h2>THE DUMP COMMAND</h2>
<p><b>dump</b> [options] [persist_file]</p>
<p>Use the <b>dump</b> command to print the current content of the persist file in JSON format to the console.</p>
<p>The <b>dump</b> command has the following options:</p>
<p><b>--help</b> or <b>-?</b></p>
<p>Display a brief help message.</p>
<p>Example:</p>
 <pre>persist-tool dump /usr/var/syslog-ng.persist</pre> <p>The output looks like:</p>
 <pre>run_id = { &quot;value&quot;: &quot;00 00 00 00 0C 00 00 00 &quot; }
host_id = { &quot;value&quot;: &quot;00 00 00 00 5F 49 2F 01 &quot; }</pre> <h2>THE ADD COMMAND</h2>
<p><b>add</b> [options] [input_file]</p>
<p>Use the <b>add</b> command to add or modify a specified state-entry in the persist file. The state-entry should be in the same format as the <b>dump</b> command displays it. If the given state-entry already exists, it will be updated. Otherwise, a new value will be added. If the given persist state is invalid, it will be skipped.</p>
<p>To use the <b>add</b> command: use <b>persist-tool dump</b> to print the content of the current persist file, and redirect it to a file. Edit the content of this file. Use <b>persist-tool add</b> with this file to modify the persist.</p>
<p>The <b>add</b> command has the following options:</p>
<p><b>--help</b> or <b>-?</b></p>
<p>Display a brief help message.</p>
<p><b>--output-dir=&lt;directory&gt;</b> or <b>-o</b></p>
<p>Required parameter. The directory where the persist file is located at. The name of the persist file stored in this directory must be syslog-ng.persist.</p>
<p>Example:</p>
 <pre>/usr/bin/persist-tool add dump_persist -o .</pre> <p>The valid output looks like:</p>
 <pre>log_reader_curpos(Application)      OK
affile_sd_curpos(/var/aaa.txt)        OK</pre> <p>The invalid output looks like:</p>
 <pre>log_reader_curpos(Application)      OK
wrong
        FAILED (error: Invalid entry syntax)
affile_sd_curpos(/var/aaa.txt)        OK</pre> <h2>FILES</h2>
<p>/usr/bin/persist-tool</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>
<p><b><a href="/docs/linux/man/8-syslog-ng/">syslog-ng</a></b>(8)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[3]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[4].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[5].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>official syslog-ng website</dd>
</dl>
<p>https://www.balabit.com/log-management</p>
<dl> 
<dt> 2.</dt> 
<dd><b>The syslog-ng Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/support/documentation/</p>
<dl> 
<dt> 3.</dt> 
<dd><b>The 4.8 Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/documents/syslog-ng-ose-latest-guides/en/syslog-ng-ose-guide-admin/html/index.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 5.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>
