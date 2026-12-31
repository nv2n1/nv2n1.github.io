---

title: "rasql(1)"
name: "rasql"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasql/"
description: "rasql – read argus(8) data from mysql database."
---

<p><b>rasql</b> - read <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from mysql database.</p> <h2>SYNOPSIS</h2>
<pre><code>rasql [-M sql='where clause'] -r mysql://user@host/db/table [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rasql</b> reads <b>argus</b> data from an argus-client generated mysql database.</p>
<p>The principal function of rasql is to extract the 'record' binary blob that is inserted by <i>rasqlinsert.1</i> when adding argus data to a mysql table.</p>
 <h2>RASQL SPECIFIC OPTIONS</h2>
<p>Rasql, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. <b><a href="/docs/linux/man/1-rasql/">rasql</a>(1)</b> specific options are:</p>
<dl> 
<dt><b>-M</b><i> sql='where clause'</i></dt> 
<dd>This appends the 'where clause' to the SELECT mysql database command. providing a means to use SQL select and join strategies when performing queries.   </dd>
</dl> <h2>INVOCATION</h2>
<p>This invocation reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from the <i>table</i> table that is contained in the <i>db</i> database, using the <i>user</i> database account, and instructs MySQL to select records where the database attribute 'saddr' equals to the string '2.3.4.5'.</p>

<pre> 
   <b>rasql</b> -r mysql://user@localhost/db/table -M sql=&quot;saddr='2.3.4.5'&quot;
 </pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/1-rasqlinsert/">rasqlinsert</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
