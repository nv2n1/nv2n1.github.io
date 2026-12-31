---
title: "ovdb_stat(8)"
name: "ovdb_stat"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovdb_stat/"
description: "ovdb_stat – Display information from the ovdb database"
---

<p>ovdb_stat – Display information from the ovdb database</p> <h2>SYNOPSIS</h2>
<p>ovdb_stat [-Hgci] [-r artnumrange] newsgroup [newsgroup ...]</p><p>ovdb_stat -HklmMtv [-d database]</p><h2>DESCRIPTION</h2>
<p><b>ovdb_stat</b> displays information from the ovdb database: Berkeley DB statistics, newsgroup data, and overview records. The output can optionally be in HTML format.</p>
<p>The number of overview records stored in the database can be obtained with the &quot;inndf -n&quot; command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b></dt> 
<dd>Newsgroup high water mark, low marker mark, article count, and flag for the given newsgroups (as stored in the ovdb <i>groupinfo</i> database) are displayed.</dd> 
<dt><b>-c</b></dt> 
<dd>Similar to <b>-g</b>, except the high water mark, low water mark, and article count are calculated by actually scanning the overview records and counting them. This can be a lengthy operation on groups with lots of articles.</dd> 
<dt><b>-i</b></dt> 
<dd>Internal data regarding the given newsgroups are displayed.</dd> 
<dt><b>-r</b> <i>artnumrange</i></dt> 
<dd>Overview records are retrieved. The <i>artnumrange</i> parameter may be a single article number, or a range of articles in the format &quot;low-high&quot;.</dd> 
<dt><b>-H</b></dt> 
<dd>Output is presented in HTML format.</dd> 
<dt><b>-k</b></dt> 
<dd>Displays lock region statistics, as returned by the Berkeley DB &quot;lock_stat()&quot; call.</dd> 
<dt><b>-l</b></dt> 
<dd>Displays log region statistics, as returned by the Berkeley DB &quot;log_stat()&quot; call.</dd> 
<dt><b>-m</b></dt> 
<dd>Displays global memory pool statistics, as returned by the Berkeley DB &quot;memp_stat()&quot; call.</dd> 
<dt><b>-M</b></dt> 
<dd>Same as <b>-m</b>, and also displays memory pool statistics for each database file.</dd> 
<dt><b>-t</b></dt> 
<dd>Displays log region statistics, as returned by the Berkeley DB &quot;txn_stat()&quot; call.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays ovdb version, and Berkeley DB version.</dd> 
<dt><b>-d</b> <i>database</i></dt> 
<dd>Displays information about the given database, as returned by the Berkeley DB &quot;db-&gt;stat()&quot; call. This operation may take a long time on busy systems (several minutes or more).</dd>
</dl> <h2>WARNINGS</h2>
<p><b>ovdb_stat</b> may be safely killed with the INT, TERM, or HUP signals. It catches those signals and exits cleanly. Do not kill <b>ovdb_stat</b> with other signals, unless absolutely necessary, because it may leave stale locks in the database environment.</p> <h2>HISTORY</h2>
<p>Written by Heath Kehoe &lt;hakehoe@avalon.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-inndf/">inndf</a>(8), <a href="/docs/linux/man/5-ovdb/">ovdb</a>(5).</p>
