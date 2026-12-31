---

title: "dbscan(1)"
name: "dbscan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbscan/"
description: "dbscan – scans a Directory Server database index file and dumps the contents"
---

<p>dbscan – scans a Directory Server database index file and dumps the contents</p> <h2>SYNOPSIS</h2>
<pre><code>dbscan -f &lt;filename&gt; [-R] [-t &lt;size&gt;] [-K &lt;entry_id&gt;] [-k &lt;key&gt;] [-l &lt;size&gt;] [-G &lt;n&gt;] [-n] [-r] [-s]</code></pre><h2>DESCRIPTION</h2>
<p>Scans a Directory Server database index file and dumps the contents.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below:</p>
<dl> 
 
<dd>common options:</dd>
</dl>
<dl> 
<dt><b><b>-A, --ascii</b></b></dt> 
<dd>dump as ascii data</dd> 
<dt><b><b>-D, --db-type</b> &lt;filename&gt;</b></dt> 
<dd>specify db type: bdb or mdb</dd> 
<dt><b><b>-f, --dbi</b> &lt;filename&gt;</b></dt> 
<dd>specify db instance</dd> 
<dt><b><b>-R, --raw</b></b></dt> 
<dd>dump as raw data</dd> 
<dt><b><b>-t, --truncate-entry</b> &lt;size&gt;</b></dt> 
<dd>entry truncate size (bytes)</dd>
<dd>entry file options:</dd></dl>
<dl> 
<dt><b><b>-K, --entry-id</b> &lt;entry_id&gt;</b></dt> 
<dd>lookup only a specific entry id</dd>
<dd>index file options:</dd></dl>
<dl> 
<dt><b><b>-G, --id-list-min-size</b> &lt;n&gt;</b></dt> 
<dd>only display index entries with more than &lt;n&gt; ids</dd> 
<dt><b><b>-I, --import</b> &lt;file&gt;</b></dt> 
<dd>Import database instance from file. Requires --do-it parameter WARNING! Only the id2entry and replication_changelog database instances may be imported by dbscan.</dd> 
<dt><b><b>-k, --key</b> &lt;key&gt;</b></dt> 
<dd>lookup only a specific key</dd> 
<dt><b><b>-l, --id-list-max-size</b> &lt;size&gt;</b></dt> 
<dd>max length of dumped id list (default 4096; 40 bytes &lt;= size &lt;= 1048576 bytes)</dd> 
<dt><b><b>-n, --show-id-list-lenghts</b></b></dt> 
<dd>display ID list lengths</dd> 
<dt><b><b>--remove</b></b></dt> 
<dd>remove a db instance. Requires --do-it parameter</dd> 
<dt><b><b>-r, --show-id-list</b></b></dt> 
<dd>display the contents of ID list</dd> 
<dt><b><b>-S, --stats</b></b></dt> 
<dd>display statistics</dd> 
<dt><b><b>-X, --export</b> &lt;file&gt;</b></dt> 
<dd>Export database instance to file</dd>
<dd>other options:</dd></dl>
<dl> 
<dt><b><b>-s, --summary</b></b></dt> 
<dd>Summary of index counts</dd> 
<dt><b><b>-L, --list</b></b></dt> 
<dd>List od database instances</dd> 
<dt><b><b>--do-it</b></b></dt> 
<dd>confirmation required for actions that change the database contents</dd> 
<dt><b><b>-h, --help-it</b></b></dt> 
<dd>display the usage</dd>
</dl> <h2>USAGE</h2>
<p>Sample usages:</p>
<dl> 
<dt>List the database instances</dt> 
<dd><b>dbscan -L /var/lib/dirsrv/slapd-supplier1/db</b></dd> 
<dt>Dump the entry file:</dt> 
<dd><b>dbscan <b>-f</b> id2entry.db4</b></dd> 
<dt>Display index keys in cn.db4:</dt> 
<dd><b>dbscan <b>-f</b> cn.db4</b></dd> 
<dt>Display index keys in cn on lmdb:</dt> 
<dd><b>dbscan <b>-f</b> /var/lib/dirsrv/slapd-supplier1/db/userroot/cn.db</b> <br/> (Note: Use <b>dbscan -L db_home_dirget the db instance path)</b></dd> 
<dt>Display index keys and the count of entries having the key in mail.db4:</dt> 
<dd><b>dbscan <b>-r</b> <b>-f</b> mail.db4</b></dd> 
<dt>Display index keys and the IDs having more than 20 IDs in sn.db4:</dt> 
<dd><b>dbscan <b>-r</b> <b>-G</b> 20 <b>-f</b> sn.db4</b></dd> 
<dt>Display summary of objectclass.db4:</dt> 
<dd><b>dbscan <b>-s -f</b> objectclass.db4</b></dd>
</dl> <h2>AUTHOR</h2>
<p>dbscan was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Sun Microsystems, Inc. Used by permission. <br/> Copyright © 2017 Red Hat, Inc. <br/> This manual page was written by Michele Baldessari &lt;michele@pupazzo.org&gt;, for the Debian project (but may be used by others). <br/> This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.</p>
