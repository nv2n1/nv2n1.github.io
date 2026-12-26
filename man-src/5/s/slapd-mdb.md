---
title: "slapd-mdb(5)"
name: "slapd-mdb"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-mdb/"
description: "slapd-mdb – Memory-Mapped DB backend to slapd"
---

<p>slapd-mdb – Memory-Mapped DB backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdb</b> backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) uses OpenLDAP's Lightning Memory-Mapped DB (LMDB) library to store data. It relies completely on the underlying operating system for memory management and does no caching of its own. It is the recommended primary database backend.</p>
<p>The <b>mdb</b> backend uses a hierarchical database layout which supports subtree renames.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the <b>mdb</b> backend. That is, they must follow a &quot;backend mdb&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines.</p>
<dl> 
<dt><b>idlexp</b><i> &lt;exp&gt;</i></dt> 
<dd>Specify a power of 2 for the maximum size of an index slot. The default is 16, yielding a maximum slot size of 2^16 or 65536. Once set, this option applies to every <b>mdb</b> database instance. The specified value must be in the range of 16-30.</dd>
</dl>
<p>These <b>slapd.conf</b> options apply to the <b>mdb</b> backend database. That is, they must follow a &quot;database mdb&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p>
<dl> 
<dt><b>checkpoint</b><i> &lt;kbyte&gt; &lt;min&gt;</i></dt> 
<dd>Specify the frequency for flushing the database disk buffers. This setting is only needed if the <b>dbnosync</b> option is used. The checkpoint will occur if either <i>&lt;kbyte&gt;</i> data has been written or <i>&lt;min&gt;</i> minutes have passed since the last checkpoint. Both arguments default to zero, in which case they are ignored. When the <i>&lt;min&gt;</i> argument is non-zero, an internal task will run every <i>&lt;min&gt;</i> minutes to perform the checkpoint. Note: currently the <i>&lt;kbyte&gt;</i> setting is unimplemented.</dd> 
<dt><b>dbnosync</b></dt> 
<dd>Specify that on-disk database contents should not be immediately synchronized with in memory changes. Enabling this option may improve performance at the expense of data security. In particular, if the operating system crashes before changes are flushed, some number of transactions may be lost. By default, a full data flush/sync is performed when each transaction is committed.</dd> 
<dt><b>directory</b><i> &lt;directory&gt;</i></dt> 
<dd>Specify the directory where the LMDB files containing this database and associated indexes live. A separate directory must be specified for each database. The default is <b>/var/lib/ldap</b>.</dd> 
<dt><b>envflags </b>{<b>nosync</b>,<b>nometasync</b>,<b>writemap</b>,<b>mapasync</b>,<b>nordahead</b>}</dt> 
<dd>Specify flags for finer-grained control of the LMDB library's operation.</dd>
</dl> <dl> 
<dt><b>nosync</b></dt> 
<dd>This is exactly the same as the <i>dbnosync</i> directive.</dd>
</dl> <dl> 
<dt><b>nometasync</b></dt> 
<dd>Flush the data on a commit, but skip the sync of the meta page. This mode is slightly faster than doing a full sync, but can potentially lose the last committed transaction if the operating system crashes. If both <i>nometasync</i> and <i>nosync</i> are set, the <i>nosync</i> flag takes precedence.</dd>
</dl> <dl> 
<dt><b>writemap</b></dt> 
<dd>Use a writable memory map instead of just read-only. This speeds up write operations but makes the database vulnerable to corruption in case any bugs in slapd cause stray writes into the mmap region.</dd>
</dl> <dl> 
<dt><b>mapasync</b></dt> 
<dd>When using a writable memory map and performing flushes on each commit, use an asynchronous flush instead of a synchronous flush (the default). This option has no effect if <i>writemap</i> has not been set. It also has no effect if <i>nosync</i> is set.</dd>
</dl> <dl> 
<dt><b>nordahead</b></dt> 
<dd>Turn off file readahead. Usually the OS performs readahead on every read request. This usually boosts read performance but can be harmful to random access read performance if the system's memory is full and the DB is larger than RAM. This option is not implemented on Windows.</dd>
</dl> 
<dl> 
<dt><b>index </b>{<i>&lt;attrlist&gt;</i>|<b>default</b>} [<b>pres</b>,<b>eq</b>,<b>approx</b>,<b>sub</b>,<i>&lt;special&gt;</i>]</dt> 
<dd>Specify the indexes to maintain for the given attribute (or list of attributes). Some attributes only support a subset of indexes. If only an <i>&lt;attr&gt;</i> is given, the indices specified for <b>default</b> are maintained. Note that setting a default does not imply that all attributes will be indexed. Also, for best performance, an <b>eq</b> index should always be configured for the <b>objectClass</b> attribute. <p>A number of special index parameters may be specified. The index type <b>sub</b> can be decomposed into <b>subinitial</b>, <b>subany</b>, and <b>subfinal</b> indices. The special type <b>nolang</b> may be specified to disallow use of this index by language subtypes. The special type <b>nosubtypes</b> may be specified to disallow use of this index by named subtypes. Note: changing <b>index</b> settings in <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) requires rebuilding indices, see <b><a href="/docs/linux/man/8-slapindex/">slapindex</a></b>(8); changing <b>index</b> settings dynamically by LDAPModifying &quot;cn=config&quot; automatically causes rebuilding of the indices online in a background task.</p> </dd> 
<dt><b>maxentrysize</b><i> &lt;bytes&gt;</i></dt> 
<dd>Specify the maximum size of an entry in bytes. Attempts to store an entry larger than this size will be rejected with the error LDAP_ADMINLIMIT_EXCEEDED. The default is 0, which is unlimited.</dd> 
<dt><b>maxreaders</b><i> &lt;integer&gt;</i></dt> 
<dd>Specify the maximum number of threads that may have concurrent read access to the database. Tools such as slapcat count as a single thread, in addition to threads in any active slapd processes. The default is 126.</dd> 
<dt><b>maxsize</b><i> &lt;bytes&gt;</i></dt> 
<dd>Specify the maximum size of the database in bytes. A memory map of this size is allocated at startup time and the database will not be allowed to grow beyond this size. The default is 10485760 bytes. This setting may be changed upward if the configured limit needs to be increased. <p>Note: It is important to set this to as large a value as possible, (relative to anticipated growth of the actual data over time) since growing the size later may not be practical when the system is under heavy load.</p> </dd> 
<dt><b>mode</b><i> &lt;integer&gt;</i></dt> 
<dd>Specify the file protection mode that newly created database files should have. The default is 0600.</dd> 
<dt><b>multival </b>{<i>&lt;attrlist&gt;</i>|<b>default</b>} <i>&lt;integer hi&gt;</i>,<i>&lt;integer lo&gt;</i></dt> 
<dd>Specify the number of values for which a multivalued attribute is stored in a separate table. Normally entries are stored as a single blob inside the database. When an entry gets very large or contains attributes with a very large number of values, modifications on that entry may get very slow. Splitting the large attributes out to a separate table can improve the performance of modification operations. The threshold is specified as a pair of integers. If the number of values exceeds the hi threshold the values will be split out. If a modification deletes enough values to bring an attribute below the lo threshold the values will be removed from the separate table and merged back into the main entry blob. The threshold can be set for a specific list of attributes, or the default can be configured for all other attributes. The default value for both hi and lo thresholds is UINT_MAX, which keeps all attributes in the main blob.</dd> 
<dt><b>rtxnsize</b><i> &lt;entries&gt;</i></dt> 
<dd>Specify the maximum number of entries to process in a single read transaction when executing a large search. Long-lived read transactions prevent old database pages from being reused in write transactions, and so can cause significant growth of the database file when there is heavy write traffic. This setting causes the read transaction in large searches to be released and reacquired after the given number of entries has been read, to give writers the opportunity to reclaim old database pages. The default is 10000.</dd> 
<dt><b>searchstack</b><i> &lt;depth&gt;</i></dt> 
<dd>Specify the depth of the stack used for search filter evaluation. Search filters are evaluated on a stack to accommodate nested AND / OR clauses. An individual stack is assigned to each server thread. The depth of the stack determines how complex a filter can be evaluated without requiring any additional memory allocation. Filters that are nested deeper than the search stack depth will cause a separate stack to be allocated for that particular search operation. These allocations can have a major negative impact on server performance, but specifying too much stack will also consume a great deal of memory. Each search stack uses 512K bytes per level. The default stack depth is 16, thus 8MB per thread is used.</dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>The <b>mdb</b> backend honors access control semantics as indicated in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5).</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/ldap/slapd.conf</b></dt> 
<dd>default <b>slapd</b> configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8), <b><a href="/docs/linux/man/8-slapcat/">slapcat</a></b>(8), <b><a href="/docs/linux/man/8-slapindex/">slapindex</a></b>(8), <b>slapmodify</b>(8), OpenLDAP LMDB documentation.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release. Written by Howard Chu.</p>
