---
title: "rasqlcheckconf(1)"
name: "rasqlcheckconf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasqlcheckconf/"
description: "rasqlcheckconf – write argus(8) data into mysql database tables."
---

<p><b>rasqlcheckconf</b> - write <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data into mysql database tables.</p> <h2>SYNOPSIS</h2>
<pre><code>rasqlcheckconf [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>rasqlcheckconf</b> writes <b>argus</b> data into a mysql database.</p>
<p>The principal function of <b>rasqlcheckconf</b> is to compare an argus.conf file with the entries in a MySQL database table. Using the same syntax and strategies for all other ra* programs, <b>rasqlcheckconf</b> creates databases and database tables, as needed based on the print specification on the either the command-line or the .rarc file.</p>
<p><b>rasqlcheckconf</b> by default, will compare <b>/etc/argus.conf</b> with the entries in the <b>argusConf</b> table in the argus database. If the database is different, <b>rasqlcheckconf</b> will return a non-zero RETURN VALUE. If the &quot;-M replace&quot; option is provided, <b>rasqlcheckconf</b> will replace the database table, with the items in the <b>argus.conf</b> file.</p>
<p>Using the standard ra* client command line options, you can specify particular argus.conf files, and modify the database and table names use for comparison.</p>
 <h2>RASQLCHECKCONF SPECIFIC OPTIONS</h2>
<p><b>rasqlcheckconf</b>, like all ra based clients, supports a number of <b>ra options</b>.</p>
<p>There are no <b>rasqlcheckconf(1)</b> specific options.</p>

 <h2>INVOCATION</h2>
<p>This invocation compares the default <b>/etc/argus.conf</b> configuration with the default database and table, or ones that are specified in the users .rarc file.</p>
<p> <br/> <b>rasqlcheckconf</b></p>

<p>This invocation compares the default <b>/etc/argus.conf</b> configuration with a specific database table.</p>
<pre> 
   <b>rasqlcheckconf</b> -r mysql://root@localhost/argus/argusConf 
</pre>
<p>This invocation compares an alternate <b>argus.conf</b> configuration with a specific database table, and replaces the database entries if there are differences.</p>
<pre>   <b>rasqlcheckconf</b> -f argus.conf -r mysql://root@localhost/argus/argusConf -M replace
 </pre>
 <h2>RETURN VALUES</h2>
<p><b>rasqlcheckconf</b> exits with one of the following values:</p>
<pre>   0  All entries matched.
   1  The contents of the database table did not match the configuration file
   2  The database table was empty or did not exist </pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rasql/">rasql</a>(1),</b> <b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
