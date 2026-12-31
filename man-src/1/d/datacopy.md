---

title: "datacopy(1)"
name: "datacopy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datacopy/"
description: "datacopy – move table data between two servers"
---

<p><code>datacopy</code> – move table data between two servers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>datacopy</code></td> <td>[<code>-vdE</code>] {<code>-t</code> | <code>-a</code> | <code>-c</code> <var>owner</var>} [<code>-b</code> <var>batchsize</var>] [<code>-p</code> <var>packetsize</var>] [<code>-S</code> <var>server/username/password/database/table_or_view</var>] [<code>-D</code> <var>server/username/password/database/table</var>] [<code>-T</code> <var>textsize</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>datacopy</code> is a utility distributed with FreeTDS. <code>datacopy</code> will move table data from one server to another without the need for intermediate files. <code>datacopy</code> is much faster and more efficient than is freebcp out/in.</p>
<p><code>datacopy</code> makes use of the db-lib bcp API built into FreeTDS. This API is also available to application developers.</p>
<p><code>datacopy</code> can be used to migrate data between Sybase ASE and SQL Server or vice versa.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-t</code></dt> 
<dd>Truncate target table before loading data.</dd> 
<dt><code>-a</code></dt> 
<dd>Append data to target table.</dd> 
<dt><code>-c</code> <var>owner</var></dt> 
<dd>Create the target table with the same schema as the source table. <code>datacopy</code> will submit a ‘<code>CREATE TABLE</code>’ command on the target server using the specified owner in the command, e.g. ‘<code>CREATE TABLE owner.table (...).</code>’</dd> 
<dt><code>-b</code> <var>batchsize</var></dt> 
<dd>The number of rows per batch of data copied. Each batch of data is effectively 'committed' to the database. The default is 1000.</dd> 
<dt><code>-p</code> <var>packetsize</var></dt> 
<dd>The number of bytes, per network packet, sent to and from the servers. Increased packet size can enhance performance.</dd> 
<dt><code>-T</code> <var>textsize</var></dt> 
<dd>Specify size of TEXT/IMAGE column from network.</dd> 
<dt><code>-v</code></dt> 
<dd>Produce verbose output, including diagnostic timings.</dd> 
<dt><code>-d</code></dt> 
<dd>Produce freetds TDSDUMP output. (Serious debug only!)</dd> 
<dt><code>-S</code> <var>server/username/password/database/table_or_view</var></dt> 
<dd>The connection information for the source server and the location/name of the table (or view) to be copied. If not specified, <code>datacopy</code> prompts the user for the information.</dd> 
<dt><code>-D</code> <var>server/username/password/database/table</var></dt> 
<dd>The connection information for the destination server and the location/name of the target table. If not specified, <code>datacopy</code> prompts the user for the information.</dd> 
<dt><code>-E</code></dt> 
<dd>Keep identity values.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-freebcp/">freebcp</a>(1), <a href="/docs/linux/man/1-defncopy/">defncopy</a>(1), <a href="/docs/linux/man/1-bsqldb/">bsqldb</a>(1), <a href="/docs/linux/man/1-tsql/">tsql</a>(1), <i>FreeTDS User Guide.</i></p> <h2>HISTORY</h2>
<p><code>datacopy</code> first appeared in FreeTDS 0.64.</p> <h2>AUTHORS</h2><p> The <code>datacopy</code> utility was written by Bill Thompson ⟨thompbil@exchange.uk.ml.com⟩.</p>
