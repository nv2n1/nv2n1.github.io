---
title: "dsconf(8)"
name: "dsconf"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dsconf/"
description: "dsconf"
---

<p>dsconf</p> <h2>SYNOPSIS</h2>
<pre><code>dsconf [-h] [-v] [-j] [-D BINDDN] [-w BINDPW] [-W] [-y PWDFILE] [-b BASEDN] [-Z] instance {backend,backup,chaining,config,directory_manager,logging,monitor,plugin,pwpolicy,localpwp,replication,repl,repl-agmt,repl-winsync-agmt,repl-tasks,repl-conflict,sasl,security,schema} ...</code></pre><h2>POSITIONAL ARGUMENTS</h2>
<dl> 
<dt><b>dsconf</b> <i>backend</i></dt> 
<dd>Manage database suffixes and backends</dd> 
<dt><b>dsconf</b> <i>backup</i></dt> 
<dd>Manage online backups</dd> 
<dt><b>dsconf</b> <i>chaining</i></dt> 
<dd>Manage database chaining and database links</dd> 
<dt><b>dsconf</b> <i>config</i></dt> 
<dd>Manage the server configuration</dd> 
<dt><b>dsconf</b> <i>directory_manager</i></dt> 
<dd>Manage the Directory Manager account</dd> 
<dt><b>dsconf</b> <i>logging</i></dt> 
<dd>Manage the server logs</dd> 
<dt><b>dsconf</b> <i>monitor</i></dt> 
<dd>Monitor the state of the instance</dd> 
<dt><b>dsconf</b> <i>plugin</i></dt> 
<dd>Manage plug-ins available on the server</dd> 
<dt><b>dsconf</b> <i>pwpolicy</i></dt> 
<dd>Manage the global password policy settings</dd> 
<dt><b>dsconf</b> <i>localpwp</i></dt> 
<dd>Manage the local user and subtree password policies</dd> 
<dt><b>dsconf</b> <i>replication</i></dt> 
<dd>Manage replication for a suffix</dd> 
<dt><b>dsconf</b> <i>repl-agmt</i></dt> 
<dd>Manage replication agreements</dd> 
<dt><b>dsconf</b> <i>repl-winsync-agmt</i></dt> 
<dd>Manage Winsync agreements</dd> 
<dt><b>dsconf</b> <i>repl-tasks</i></dt> 
<dd>Manage replication tasks</dd> 
<dt><b>dsconf</b> <i>repl-conflict</i></dt> 
<dd>Manage replication conflicts</dd> 
<dt><b>dsconf</b> <i>sasl</i></dt> 
<dd>Manage SASL mappings</dd> 
<dt><b>dsconf</b> <i>security</i></dt> 
<dd>Manage security settings</dd> 
<dt><b>dsconf</b> <i>schema</i></dt> 
<dd>Manage the directory schema  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend [-h] <br/> {suffix,index,vlv-index,attr-encrypt,config,monitor,import,export,create,delete,get-tree,compact-db} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf backend'</i></h2>
<dl> 
<dt><b>dsconf backend</b> <i>suffix</i></dt> 
<dd>Manage backend suffixes</dd> 
<dt><b>dsconf backend</b> <i>index</i></dt> 
<dd>Manage backend indexes</dd> 
<dt><b>dsconf backend</b> <i>vlv-index</i></dt> 
<dd>Manage VLV searches and indexes</dd> 
<dt><b>dsconf backend</b> <i>attr-encrypt</i></dt> 
<dd>Manage encrypted attribute settings</dd> 
<dt><b>dsconf backend</b> <i>config</i></dt> 
<dd>Manage the global database configuration settings</dd> 
<dt><b>dsconf backend</b> <i>monitor</i></dt> 
<dd>Displays global database or suffix monitoring information</dd> 
<dt><b>dsconf backend</b> <i>import</i></dt> 
<dd>Online import of a suffix</dd> 
<dt><b>dsconf backend</b> <i>export</i></dt> 
<dd>Online export of a suffix</dd> 
<dt><b>dsconf backend</b> <i>create</i></dt> 
<dd>Create a backend database</dd> 
<dt><b>dsconf backend</b> <i>delete</i></dt> 
<dd>Delete a backend database</dd> 
<dt><b>dsconf backend</b> <i>get-tree</i></dt> 
<dd>Display the suffix tree</dd> 
<dt><b>dsconf backend</b> <i>compact-db</i></dt> 
<dd>Compact the database and the replication changelog  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>suffix'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend suffix [-h] <br/> {list,get,get-dn,get-sub-suffixes,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf backend suffix'</i></h2>
<dl> 
<dt><b>dsconf backend suffix</b> <i>list</i></dt> 
<dd>List active backends and suffixes</dd> 
<dt><b>dsconf backend suffix</b> <i>get</i></dt> 
<dd>Display the suffix entry</dd> 
<dt><b>dsconf backend suffix</b> <i>get-dn</i></dt> 
<dd>Display the DN of a backend</dd> 
<dt><b>dsconf backend suffix</b> <i>get-sub-suffixes</i></dt> 
<dd>Display sub-suffixes</dd> 
<dt><b>dsconf backend suffix</b> <i>set</i></dt> 
<dd>Set configuration settings for a specific backend  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend suffix list [-h] [--suffix] <br/> [--skip-subsuffixes]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>list'</i></h2>
<dl> 
<dt><b>--suffix</b></dt> 
<dd>Displays the suffixes without backend name  </dd> 
<dt><b>--skip-subsuffixes</b></dt> 
<dd>Displays the list of suffixes without sub-suffixes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend suffix get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The backend database name to search for  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>get-dn'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend suffix get-dn [-h] [dn]</p>

<dl> 
<dt><b>dn</b></dt> 
<dd>The DN to the database entry in cn=ldbm database,cn=plugins,cn=config  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>get-sub-suffixes'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend suffix get-sub-suffixes <br/> [-h] [--suffix] be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>get-sub-suffixes'</i></h2>
<dl> 
<dt><b>--suffix</b></dt> 
<dd>Displays the list of suffixes without backend name  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend suffix set [-h] [--enable-readonly] <br/> [--disable-readonly] <br/> [--enable-orphan] <br/> [--disable-orphan] <br/> [--require-index] <br/> [--ignore-index] <br/> [--add-referral ADD_REFERRAL] <br/> [--del-referral DEL_REFERRAL] <br/> [--enable] [--disable] <br/> [--cache-size CACHE_SIZE] <br/> [--cache-memsize CACHE_MEMSIZE] <br/> [--cache-preserved-entries CACHE_PRESERVED_ENTRIES] <br/> [--dncache-memsize DNCACHE_MEMSIZE] <br/> [--state STATE] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>suffix</i> <i>set'</i></h2>
<dl> 
<dt><b>--enable-readonly</b></dt> 
<dd>Enables read-only mode for the backend database  </dd> 
<dt><b>--disable-readonly</b></dt> 
<dd>Disables read-only mode for the backend database  </dd> 
<dt><b>--enable-orphan</b></dt> 
<dd>Disconnect a subsuffix from its parent suffix.  </dd> 
<dt><b>--disable-orphan</b></dt> 
<dd>Let the subsuffix be connected to its parent suffix.  </dd> 
<dt><b>--require-index</b></dt> 
<dd>Allows only indexed searches  </dd> 
<dt><b>--ignore-index</b></dt> 
<dd>Allows all searches even if they are unindexed  </dd> 
<dt><b>--add-referral</b> <i>ADD_REFERRAL</i></dt> 
<dd>Adds an LDAP referral to the backend  </dd> 
<dt><b>--del-referral</b> <i>DEL_REFERRAL</i></dt> 
<dd>Removes an LDAP referral from the backend  </dd> 
<dt><b>--enable</b></dt> 
<dd>Enables the backend database  </dd> 
<dt><b>--disable</b></dt> 
<dd>Disables the backend database  </dd> 
<dt><b>--cache-size</b> <i>CACHE_SIZE</i></dt> 
<dd>Sets the maximum number of entries to keep in the entry cache  </dd> 
<dt><b>--cache-memsize</b> <i>CACHE_MEMSIZE</i></dt> 
<dd>Sets the maximum size in bytes that the entry cache can grow to  </dd> 
<dt><b>--cache-preserved-entries</b> <i>CACHE_PRESERVED_ENTRIES</i></dt> 
<dd>Sets the maximum number of entries that are not evicted from the cache when trying to make space. This is typically used to keep very large groups in the cache  </dd> 
<dt><b>--dncache-memsize</b> <i>DNCACHE_MEMSIZE</i></dt> 
<dd>Sets the maximum size in bytes that the DN cache can grow to  </dd> 
<dt><b>--state</b> <i>STATE</i></dt> 
<dd>Changes the backend state to: &quot;backend&quot;, &quot;disabled&quot;, &quot;referral&quot;, or &quot;referral on update&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index [-h] <br/> {add,set,get,list,delete,reindex} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf backend index'</i></h2>
<dl> 
<dt><b>dsconf backend index</b> <i>add</i></dt> 
<dd>Add an index</dd> 
<dt><b>dsconf backend index</b> <i>set</i></dt> 
<dd>Update an index</dd> 
<dt><b>dsconf backend index</b> <i>get</i></dt> 
<dd>Display an index entry</dd> 
<dt><b>dsconf backend index</b> <i>list</i></dt> 
<dd>Display the index</dd> 
<dt><b>dsconf backend index</b> <i>delete</i></dt> 
<dd>Delete an index</dd> 
<dt><b>dsconf backend index</b> <i>reindex</i></dt> 
<dd>Re-index the database for a single index or all indexes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index add [-h] <br/> --index-type INDEX_TYPE <br/> [--matching-rule MATCHING_RULE] <br/> [--reindex] --attr ATTR <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>index</i> <i>add'</i></h2>
<dl> 
<dt><b>--index-type</b> <i>INDEX_TYPE</i></dt> 
<dd>Sets the indexing type (eq, sub, pres, or approx)  </dd> 
<dt><b>--matching-rule</b> <i>MATCHING_RULE</i></dt> 
<dd>Sets the matching rule for the index  </dd> 
<dt><b>--reindex</b></dt> 
<dd>Re-indexes the database after adding a new index  </dd> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Sets the attribute name to index  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index set [-h] --attr ATTR <br/> [--add-type ADD_TYPE] <br/> [--del-type DEL_TYPE] <br/> [--add-mr ADD_MR] <br/> [--del-mr DEL_MR] <br/> [--reindex] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>index</i> <i>set'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Sets the indexed attribute to update  </dd> 
<dt><b>--add-type</b> <i>ADD_TYPE</i></dt> 
<dd>Adds an index type to the index (eq, sub, pres, or approx)  </dd> 
<dt><b>--del-type</b> <i>DEL_TYPE</i></dt> 
<dd>Removes an index type from the index: (eq, sub, pres, or approx)  </dd> 
<dt><b>--add-mr</b> <i>ADD_MR</i></dt> 
<dd>Adds a matching-rule to the index  </dd> 
<dt><b>--del-mr</b> <i>DEL_MR</i></dt> 
<dd>Removes a matching-rule from the index  </dd> 
<dt><b>--reindex</b></dt> 
<dd>Re-indexes the database after editing the index  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index get [-h] --attr ATTR be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>index</i> <i>get'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Sets the index name to display  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index list [-h] [--just-names] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>index</i> <i>list'</i></h2>
<dl> 
<dt><b>--just-names</b></dt> 
<dd>Displays only the names of indexed attributes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index delete [-h] [--attr ATTR] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>index</i> <i>delete'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Sets the name of the attribute to delete from the index  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>index</i> <i>reindex'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend index reindex [-h] [--attr ATTR] <br/> [--wait] [--watch] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>index</i> <i>reindex'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Sets the name of the attribute to re-index. Omit this argument to re-index all attributes  </dd> 
<dt><b>--wait</b></dt> 
<dd>Waits for the index task to complete and reports the status  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the reindexing task  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index [-h] <br/> {list,get,add-search,edit-search,del-search,add-index,del-index,reindex} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf backend vlv-index'</i></h2>
<dl> 
<dt><b>dsconf backend vlv-index</b> <i>list</i></dt> 
<dd>List VLV search and index entries</dd> 
<dt><b>dsconf backend vlv-index</b> <i>get</i></dt> 
<dd>Display a VLV search and indexes</dd> 
<dt><b>dsconf backend vlv-index</b> <i>add-search</i></dt> 
<dd>Add a VLV search entry. The search entry is the parent entry of the VLV index entries, and it specifies the search parameters that are used to match entries for those indexes.</dd> 
<dt><b>dsconf backend vlv-index</b> <i>edit-search</i></dt> 
<dd>Update a VLV search and index</dd> 
<dt><b>dsconf backend vlv-index</b> <i>del-search</i></dt> 
<dd>Delete VLV search &amp; index</dd> 
<dt><b>dsconf backend vlv-index</b> <i>add-index</i></dt> 
<dd>Create a VLV index under a VLV search entry (parent entry, formatter_class=CustomHelpFormatter). The VLV index specifies the attributes to sort</dd> 
<dt><b>dsconf backend vlv-index</b> <i>del-index</i></dt> 
<dd>Delete a VLV index under a VLV search entry (parent entry)</dd> 
<dt><b>dsconf backend vlv-index</b> <i>reindex</i></dt> 
<dd>Index/re-index the VLV database index  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index list [-h] [--just-names] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>list'</i></h2>
<dl> 
<dt><b>--just-names</b></dt> 
<dd>Displays only the names of VLV search entries  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index get [-h] [--name NAME] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>get'</i></h2>
<dl> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Displays the VLV search entry and its index entries  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>add-search'</i></h2>
<p>usage: dsconf instance [-v] [-j] backend vlv-index add-search <br/> [-h] --name NAME --search-base SEARCH_BASE --search-scope SEARCH_SCOPE <br/> --search-filter SEARCH_FILTER <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>add-search'</i></h2>
<dl> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Sets the name of the VLV search entry  </dd> 
<dt><b>--search-base</b> <i>SEARCH_BASE</i></dt> 
<dd>Sets the VLV search base  </dd> 
<dt><b>--search-scope</b> <i>SEARCH_SCOPE</i></dt> 
<dd>Sets the VLV search scope: 0 (base search), 1 (one-level search), or 2 (subtree search)  </dd> 
<dt><b>--search-filter</b> <i>SEARCH_FILTER</i></dt> 
<dd>Sets the VLV search filter  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>edit-search'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index edit-search <br/> [-h] --name NAME [--search-base SEARCH_BASE] <br/> [--search-scope SEARCH_SCOPE] [--search-filter SEARCH_FILTER] <br/> [--reindex] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index to update  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>edit-search'</i></h2>
<dl> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Sets the name of the VLV index  </dd> 
<dt><b>--search-base</b> <i>SEARCH_BASE</i></dt> 
<dd>Sets the VLV search base  </dd> 
<dt><b>--search-scope</b> <i>SEARCH_SCOPE</i></dt> 
<dd>Sets the VLV search scope: 0 (base search), 1 (one-level search), or 2 (subtree search)  </dd> 
<dt><b>--search-filter</b> <i>SEARCH_FILTER</i></dt> 
<dd>Sets the VLV search filter  </dd> 
<dt><b>--reindex</b></dt> 
<dd>Re-indexes all VLV database indexes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>del-search'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index del-search <br/> [-h] --name NAME be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>del-search'</i></h2>
<dl> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Sets the name of the VLV search index  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>add-index'</i></h2>
<p>usage: dsconf instance [-v] [-j] backend vlv-index add-index <br/> [-h] --parent-name PARENT_NAME --index-name INDEX_NAME --sort SORT <br/> [--index-it] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>add-index'</i></h2>
<dl> 
<dt><b>--parent-name</b> <i>PARENT_NAME</i></dt> 
<dd>Sets the name or &quot;cn&quot; attribute of the parent VLV search entry  </dd> 
<dt><b>--index-name</b> <i>INDEX_NAME</i></dt> 
<dd>Sets the name of the new VLV index  </dd> 
<dt><b>--sort</b> <i>SORT</i></dt> 
<dd>Sets a space-separated list of attributes to sort for this VLV index  </dd> 
<dt><b>--index-it</b></dt> 
<dd>Creates the database index for this VLV index definition  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>del-index'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index del-index <br/> [-h] --parent-name PARENT_NAME [--index-name INDEX_NAME] [--sort SORT] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>del-index'</i></h2>
<dl> 
<dt><b>--parent-name</b> <i>PARENT_NAME</i></dt> 
<dd>Sets the name or &quot;cn&quot; attribute value of the parent VLV search entry  </dd> 
<dt><b>--index-name</b> <i>INDEX_NAME</i></dt> 
<dd>Sets the name of the VLV index to delete  </dd> 
<dt><b>--sort</b> <i>SORT</i></dt> 
<dd>Delete a VLV index that has this vlvsort value  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>reindex'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend vlv-index reindex [-h] <br/> [--index-name INDEX_NAME] <br/> --parent-name PARENT_NAME <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name of the VLV index  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>vlv-index</i> <i>reindex'</i></h2>
<dl> 
<dt><b>--index-name</b> <i>INDEX_NAME</i></dt> 
<dd>Sets the name of the VLV index entry to re-index. If not set, all indexes are re-indexed  </dd> 
<dt><b>--parent-name</b> <i>PARENT_NAME</i></dt> 
<dd>Sets the name or &quot;cn&quot; attribute value of the parent VLV search entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>attr-encrypt'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend attr-encrypt [-h] [--list] <br/> [--just-names] <br/> [--add-attr ADD_ATTR] <br/> [--del-attr DEL_ATTR] <br/> be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>attr-encrypt'</i></h2>
<dl> 
<dt><b>--list</b></dt> 
<dd>Lists all encrypted attributes in the backend  </dd> 
<dt><b>--just-names</b></dt> 
<dd>List only the names of the encrypted attributes when used with --list  </dd> 
<dt><b>--add-attr</b> <i>ADD_ATTR</i></dt> 
<dd>Enables encryption for the specified attribute  </dd> 
<dt><b>--del-attr</b> <i>DEL_ATTR</i></dt> 
<dd>Disables encryption for the specified attribute  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>config'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend config [-h] {get,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf backend config'</i></h2>
<dl> 
<dt><b>dsconf backend config</b> <i>get</i></dt> 
<dd>Display the global database configuration</dd> 
<dt><b>dsconf backend config</b> <i>set</i></dt> 
<dd>Set the global database configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>config</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend config get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>config</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend config set [-h] <br/> [--lookthroughlimit LOOKTHROUGHLIMIT] <br/> [--mode MODE] <br/> [--idlistscanlimit IDLISTSCANLIMIT] <br/> [--directory DIRECTORY] <br/> [--dbcachesize DBCACHESIZE] <br/> [--logdirectory LOGDIRECTORY] <br/> [--txn-wait TXN_WAIT] <br/> [--checkpoint-interval CHECKPOINT_INTERVAL] <br/> [--compactdb-interval COMPACTDB_INTERVAL] <br/> [--compactdb-time COMPACTDB_TIME] <br/> [--txn-batch-val TXN_BATCH_VAL] <br/> [--txn-batch-min TXN_BATCH_MIN] <br/> [--txn-batch-max TXN_BATCH_MAX] <br/> [--logbufsize LOGBUFSIZE] <br/> [--locks LOCKS] <br/> [--locks-monitoring-enabled LOCKS_MONITORING_ENABLED] <br/> [--locks-monitoring-threshold LOCKS_MONITORING_THRESHOLD] <br/> [--locks-monitoring-pause LOCKS_MONITORING_PAUSE] <br/> [--import-cache-autosize IMPORT_CACHE_AUTOSIZE] <br/> [--cache-autosize CACHE_AUTOSIZE] <br/> [--cache-autosize-split CACHE_AUTOSIZE_SPLIT] <br/> [--import-cachesize IMPORT_CACHESIZE] <br/> [--exclude-from-export EXCLUDE_FROM_EXPORT] <br/> [--pagedlookthroughlimit PAGEDLOOKTHROUGHLIMIT] <br/> [--pagedidlistscanlimit PAGEDIDLISTSCANLIMIT] <br/> [--rangelookthroughlimit RANGELOOKTHROUGHLIMIT] <br/> [--backend-opt-level BACKEND_OPT_LEVEL] <br/> [--deadlock-policy DEADLOCK_POLICY] <br/> [--db-home-directory DB_HOME_DIRECTORY] <br/> [--db-lib DB_LIB] <br/> [--mdb-max-size MDB_MAX_SIZE] <br/> [--mdb-max-readers MDB_MAX_READERS] <br/> [--mdb-max-dbs MDB_MAX_DBS] <br/> [--enable-dynamic-lists] <br/> [--disable-dynamic-lists] <br/> [--dynamic-oc DYNAMIC_OC] <br/> [--dynamic-url-attr DYNAMIC_URL_ATTR] <br/> [--dynamic-list-attr DYNAMIC_LIST_ATTR]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>config</i> <i>set'</i></h2>
<dl> 
<dt><b>--lookthroughlimit</b> <i>LOOKTHROUGHLIMIT</i></dt> 
<dd>Specifies the maximum number of entries that the server will check when examining candidate entries in response to a search request  </dd> 
<dt><b>--mode</b> <i>MODE</i></dt> 
<dd>Specifies the permissions used for newly created index files  </dd> 
<dt><b>--idlistscanlimit</b> <i>IDLISTSCANLIMIT</i></dt> 
<dd>Specifies the number of entry IDs that are searched during a search operation  </dd> 
<dt><b>--directory</b> <i>DIRECTORY</i></dt> 
<dd>Specifies absolute path to database instance  </dd> 
<dt><b>--dbcachesize</b> <i>DBCACHESIZE</i></dt> 
<dd>Specifies the database index cache size in bytes  </dd> 
<dt><b>--logdirectory</b> <i>LOGDIRECTORY</i></dt> 
<dd>Specifies the path to the directory that contains the database transaction logs  </dd> 
<dt><b>--txn-wait</b> <i>TXN_WAIT</i></dt> 
<dd>Sets whether the server should should wait if there are no db locks available  </dd> 
<dt><b>--checkpoint-interval</b> <i>CHECKPOINT_INTERVAL</i></dt> 
<dd>Sets the amount of time in seconds after which the server sends a checkpoint entry to the database transaction log  </dd> 
<dt><b>--compactdb-interval</b> <i>COMPACTDB_INTERVAL</i></dt> 
<dd>Sets the interval in seconds when the database is compacted  </dd> 
<dt><b>--compactdb-time</b> <i>COMPACTDB_TIME</i></dt> 
<dd>Sets the time (HH:MM format) of day when to compact the database after the &quot;compactdb interval&quot; has been reached  </dd> 
<dt><b>--txn-batch-val</b> <i>TXN_BATCH_VAL</i></dt> 
<dd>Specifies how many transactions will be batched before being committed  </dd> 
<dt><b>--txn-batch-min</b> <i>TXN_BATCH_MIN</i></dt> 
<dd>Controls when transactions should be flushed earliest, independently of the batch count. Requires that txn-batch-val is set  </dd> 
<dt><b>--txn-batch-max</b> <i>TXN_BATCH_MAX</i></dt> 
<dd>Controls when transactions should be flushed latest, independently of the batch count. Requires that txn-batch-val is set)  </dd> 
<dt><b>--logbufsize</b> <i>LOGBUFSIZE</i></dt> 
<dd>Specifies the transaction log information buffer size  </dd> 
<dt><b>--locks</b> <i>LOCKS</i></dt> 
<dd>Sets the maximum number of database locks  </dd> 
<dt><b>--locks-monitoring-enabled</b> <i>LOCKS_MONITORING_ENABLED</i></dt> 
<dd>Enables or disables monitoring of DB locks when the value crosses the percentage set with &quot;--locks-monitoring-threshold&quot;  </dd> 
<dt><b>--locks-monitoring-threshold</b> <i>LOCKS_MONITORING_THRESHOLD</i></dt> 
<dd>Sets the DB lock exhaustion threshold in percentage (valid range is 70-90). When the threshold is reached, all searches are aborted until the number of active locks decreases below the configured threshold and/or the administrator increases the number of database locks (nsslapd-db-locks). This threshold is a safeguard against DB corruption which might be caused by locks exhaustion.  </dd> 
<dt><b>--locks-monitoring-pause</b> <i>LOCKS_MONITORING_PAUSE</i></dt> 
<dd>Sets the DB lock monitoring value in milliseconds for the amount of time that the monitoring thread spends waiting between checks.  </dd> 
<dt><b>--import-cache-autosize</b> <i>IMPORT_CACHE_AUTOSIZE</i></dt> 
<dd>Enables or disables to automatically set the size of the import cache to be used during the import process of LDIF files  </dd> 
<dt><b>--cache-autosize</b> <i>CACHE_AUTOSIZE</i></dt> 
<dd>Sets the percentage of free memory that is used in total for the database and entry cache.  </dd> 
<dt><b>--cache-autosize-split</b> <i>CACHE_AUTOSIZE_SPLIT</i></dt> 
<dd>Sets the percentage of RAM that is used for the database cache. The remaining percentage is used for the entry cache  </dd> 
<dt><b>--import-cachesize</b> <i>IMPORT_CACHESIZE</i></dt> 
<dd>Sets the size in bytes of the database cache used in the import process.  </dd> 
<dt><b>--exclude-from-export</b> <i>EXCLUDE_FROM_EXPORT</i></dt> 
<dd>List of attributes to not include during database export operations  </dd> 
<dt><b>--pagedlookthroughlimit</b> <i>PAGEDLOOKTHROUGHLIMIT</i></dt> 
<dd>Specifies the maximum number of entries that the server will check when examining candidate entries for a search which uses the simple paged results control  </dd> 
<dt><b>--pagedidlistscanlimit</b> <i>PAGEDIDLISTSCANLIMIT</i></dt> 
<dd>Specifies the number of entry IDs that are searched, specifically, for a search operation using the simple paged results control.  </dd> 
<dt><b>--rangelookthroughlimit</b> <i>RANGELOOKTHROUGHLIMIT</i></dt> 
<dd>Specifies the maximum number of entries that the server will check when examining candidate entries in response to a range search request.  </dd> 
<dt><b>--backend-opt-level</b> <i>BACKEND_OPT_LEVEL</i></dt> 
<dd>Sets the backend optimization level for write performance (0, 1, 2, or 4). WARNING: This parameter can trigger experimental code.  </dd> 
<dt><b>--deadlock-policy</b> <i>DEADLOCK_POLICY</i></dt> 
<dd>Adjusts the backend database deadlock policy (Advanced setting)  </dd> 
<dt><b>--db-home-directory</b> <i>DB_HOME_DIRECTORY</i></dt> 
<dd>Sets the directory for the database mmapped files (Advanced setting)  </dd> 
<dt><b>--db-lib</b> <i>DB_LIB</i></dt> 
<dd>Sets which db lib is used. Valid values are: bdb or mdb  </dd> 
<dt><b>--mdb-max-size</b> <i>MDB_MAX_SIZE</i></dt> 
<dd>Sets the lmdb database maximum size (accepts bytes, or with unit suffix: k, m, g, t)  </dd> 
<dt><b>--mdb-max-readers</b> <i>MDB_MAX_READERS</i></dt> 
<dd>Sets the lmdb database maximum number of readers (Advanced setting)  </dd> 
<dt><b>--mdb-max-dbs</b> <i>MDB_MAX_DBS</i></dt> 
<dd>Sets the lmdb database maximum number of sub databases (Advanced setting)  </dd> 
<dt><b>--enable-dynamic-lists</b></dt> 
<dd>Enables dynamic lists  </dd> 
<dt><b>--disable-dynamic-lists</b></dt> 
<dd>Disables dynamic lists  </dd> 
<dt><b>--dynamic-oc</b> <i>DYNAMIC_OC</i></dt> 
<dd>Sets the objectclass for dynamic lists  </dd> 
<dt><b>--dynamic-url-attr</b> <i>DYNAMIC_URL_ATTR</i></dt> 
<dd>Sets the url attribute for dynamic lists  </dd> 
<dt><b>--dynamic-list-attr</b> <i>DYNAMIC_LIST_ATTR</i></dt> 
<dd>Sets the list attribute for dynamic lists  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>monitor'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend monitor [-h] [--suffix SUFFIX]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>monitor'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Displays monitoring information only for the specified suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>import'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend import [-h] [-c CHUNKS_SIZE] [-E] <br/> [-g GEN_UNIQ_ID] [-O] <br/> [-s INCLUDE_SUFFIXES [INCLUDE_SUFFIXES ...]] <br/> [-x EXCLUDE_SUFFIXES [EXCLUDE_SUFFIXES ...]] <br/> [--timeout TIMEOUT] [-w] <br/> [be_name] [ldifs ...]</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or the root suffix  </dd> 
<dt><b>ldifs</b></dt> 
<dd>Specifies the filename of the input LDIF files. Multiple files are imported in the specified order.  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>import'</i></h2>
<dl> 
<dt><b>-c</b> <i>CHUNKS_SIZE</i>, <b>--chunks-size</b> <i>CHUNKS_SIZE</i></dt> 
<dd>The number of chunks to have during the import operation  </dd> 
<dt><b>-E</b>, <b>--encrypted</b></dt> 
<dd>Encrypt attributes configured in the database for encryption  </dd> 
<dt><b>-g</b> <i>GEN_UNIQ_ID</i>, <b>--gen-uniq-id</b> <i>GEN_UNIQ_ID</i></dt> 
<dd>Generate a unique id. Set &quot;none&quot; for no unique ID to be generated and &quot;deterministic&quot; for the generated unique ID to be name-based. By default, a time-based unique ID is generated. When using the deterministic generation to have a name-based unique ID, it is also possible to specify the namespace for the server to use. namespaceId is a string of characters in the format 00-xxxxxxxx-xxxxxxxx-xxxxxxxx-xxxxxxxx.  </dd> 
<dt><b>-O</b>, <b>--only-core</b></dt> 
<dd>Creates only the core database attribute indexes  </dd> 
<dt><b>-s</b> <i>INCLUDE_SUFFIXES [INCLUDE_SUFFIXES ...]</i>, <b>--include-suffixes</b> <i>INCLUDE_SUFFIXES [INCLUDE_SUFFIXES ...]</i></dt> 
<dd>Specifies the suffixes or the subtrees to be included  </dd> 
<dt><b>-x</b> <i>EXCLUDE_SUFFIXES [EXCLUDE_SUFFIXES ...]</i>, <b>--exclude-suffixes</b> <i>EXCLUDE_SUFFIXES [EXCLUDE_SUFFIXES ...]</i></dt> 
<dd>Specifies the suffixes to be excluded  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the export task. Default is 0 (no timeout)  </dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Watch the status of the import  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>export'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend export [-h] [-l LDIF] [-C] [-E] [-m] <br/> [-N] [-r] [-u] [-U] <br/> [-s INCLUDE_SUFFIXES [INCLUDE_SUFFIXES ...]] <br/> [-x EXCLUDE_SUFFIXES [EXCLUDE_SUFFIXES ...]] <br/> [--timeout TIMEOUT] [-w] <br/> be_names [be_names ...]</p>

<dl> 
<dt><b>be_names</b></dt> 
<dd>The backend names or the root suffixes  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>export'</i></h2>
<dl> 
<dt><b>-l</b> <i>LDIF</i>, <b>--ldif</b> <i>LDIF</i></dt> 
<dd>Sets the filename of the output LDIF file. Separate multiple file names with spaces.  </dd> 
<dt><b>-C</b>, <b>--use-id2entry</b></dt> 
<dd>Uses only the main database file  </dd> 
<dt><b>-E</b>, <b>--encrypted</b></dt> 
<dd>Decrypts encrypted data during export. This option is used only if database encryption is enabled.  </dd> 
<dt><b>-m</b>, <b>--min-base64</b></dt> 
<dd>Sets minimal base-64 encoding  </dd> 
<dt><b>-N</b>, <b>--no-seq-num</b></dt> 
<dd>Suppresses printing the sequence numbers  </dd> 
<dt><b>-r</b>, <b>--replication</b></dt> 
<dd>Exports the data with information required to initialize a replica  </dd> 
<dt><b>-u</b>, <b>--no-dump-uniq-id</b></dt> 
<dd>Omits exporting the unique ID  </dd> 
<dt><b>-U</b>, <b>--not-folded</b></dt> 
<dd>Disables folding the output  </dd> 
<dt><b>-s</b> <i>INCLUDE_SUFFIXES [INCLUDE_SUFFIXES ...]</i>, <b>--include-suffixes</b> <i>INCLUDE_SUFFIXES [INCLUDE_SUFFIXES ...]</i></dt> 
<dd>Specifies the suffixes or the subtrees to be included  </dd> 
<dt><b>-x</b> <i>EXCLUDE_SUFFIXES [EXCLUDE_SUFFIXES ...]</i>, <b>--exclude-suffixes</b> <i>EXCLUDE_SUFFIXES [EXCLUDE_SUFFIXES ...]</i></dt> 
<dd>Specifies the suffixes to be excluded  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the export task. Default is 0 (no timeout)  </dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Watch the status of the export  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>create'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend create [-h] <br/> [--parent-suffix PARENT_SUFFIX] <br/> --suffix SUFFIX <br/> --be-name BE_NAME <br/> [--create-entries] <br/> [--create-suffix]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>create'</i></h2>
<dl> 
<dt><b>--parent-suffix</b> <i>PARENT_SUFFIX</i></dt> 
<dd>Sets the parent suffix only if this backend is a sub-suffix  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the database suffix DN  </dd> 
<dt><b>--be-name</b> <i>BE_NAME</i></dt> 
<dd>Sets the database backend name&quot;  </dd> 
<dt><b>--create-entries</b></dt> 
<dd>Adds sample entries to the database  </dd> 
<dt><b>--create-suffix</b></dt> 
<dd>Creates the suffix object entry in the database. Only suffixes using the 'dc',  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend delete [-h] [--do-it] be_name</p>

<dl> 
<dt><b>be_name</b></dt> 
<dd>The backend name or suffix  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>delete'</i></h2>
<dl> 
<dt><b>--do-it</b></dt> 
<dd>Remove backend and its subsuffixes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>get-tree'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend get-tree [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>backend</i> <i>compact-db'</i></h2>
<p>usage: dsconf [-v] [-j] instance backend compact-db [-h] [--only-changelog] <br/> [--timeout TIMEOUT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>backend</i> <i>compact-db'</i></h2>
<dl> 
<dt><b>--only-changelog</b></dt> 
<dd>Compacts only the replication change log  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the compaction task. Default is 0 (no timeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backup'</i></h2>
<p>usage: dsconf [-v] [-j] instance backup [-h] {create,restore} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf backup'</i></h2>
<dl> 
<dt><b>dsconf backup</b> <i>create</i></dt> 
<dd>Creates a backup of the database</dd> 
<dt><b>dsconf backup</b> <i>restore</i></dt> 
<dd>Restores a database from a backup  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backup</i> <i>create'</i></h2>
<p>usage: dsconf [-v] [-j] instance backup create [-h] [-t DB_TYPE] <br/> [--timeout TIMEOUT] [--watch] <br/> [archive]</p>

<dl> 
<dt><b>archive</b></dt> 
<dd>Sets the directory where to store the backup files. Format: instance_name- year_month_date_hour_minutes_seconds. Default: /var/lib/dirsrv/slapd- instance/bak/  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backup</i> <i>create'</i></h2>
<dl> 
<dt><b>-t</b> <i>DB_TYPE</i>, <b>--db-type</b> <i>DB_TYPE</i></dt> 
<dd>Sets the database type. Default: ldbm database  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Sets the task timeout. Default is 120 seconds,  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the backup task  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>backup</i> <i>restore'</i></h2>
<p>usage: dsconf [-v] [-j] instance backup restore [-h] [-t DB_TYPE] <br/> [--timeout TIMEOUT] [--watch] <br/> archive</p>

<dl> 
<dt><b>archive</b></dt> 
<dd>Set the directory that contains the backup files  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>backup</i> <i>restore'</i></h2>
<dl> 
<dt><b>-t</b> <i>DB_TYPE</i>, <b>--db-type</b> <i>DB_TYPE</i></dt> 
<dd>Sets the database type. Default: ldbm database  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Sets the task timeout. Default is 120 seconds.  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the restore task  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining [-h] <br/> {config-get,config-set,config-get-def,config-set-def,link-create,link-get,link-set,link-delete,monitor,link-list} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf chaining'</i></h2>
<dl> 
<dt><b>dsconf chaining</b> <i>config-get</i></dt> 
<dd>Display the chaining controls and server component lists</dd> 
<dt><b>dsconf chaining</b> <i>config-set</i></dt> 
<dd>Set the chaining controls and server component lists</dd> 
<dt><b>dsconf chaining</b> <i>config-get-def</i></dt> 
<dd>Display the default creation parameters for new database links</dd> 
<dt><b>dsconf chaining</b> <i>config-set-def</i></dt> 
<dd>Set the default creation parameters for new database links</dd> 
<dt><b>dsconf chaining</b> <i>link-create</i></dt> 
<dd>Create a database link to a remote server</dd> 
<dt><b>dsconf chaining</b> <i>link-get</i></dt> 
<dd>Displays chaining database links</dd> 
<dt><b>dsconf chaining</b> <i>link-set</i></dt> 
<dd>Edit a database link to a remote server</dd> 
<dt><b>dsconf chaining</b> <i>link-delete</i></dt> 
<dd>Delete a database link</dd> 
<dt><b>dsconf chaining</b> <i>monitor</i></dt> 
<dd>Display monitor information for a database chaining link</dd> 
<dt><b>dsconf chaining</b> <i>link-list</i></dt> 
<dd>List database links  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>config-get'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining config-get [-h] [--avail-controls] <br/> [--avail-comps]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>chaining</i> <i>config-get'</i></h2>
<dl> 
<dt><b>--avail-controls</b></dt> 
<dd>Lists available chaining controls  </dd> 
<dt><b>--avail-comps</b></dt> 
<dd>Lists available chaining plugin components  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>config-set'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining config-set [-h] <br/> [--add-control ADD_CONTROL] <br/> [--del-control DEL_CONTROL] <br/> [--add-comp ADD_COMP] <br/> [--del-comp DEL_COMP]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>chaining</i> <i>config-set'</i></h2>
<dl> 
<dt><b>--add-control</b> <i>ADD_CONTROL</i></dt> 
<dd>Adds a transmitted control OID  </dd> 
<dt><b>--del-control</b> <i>DEL_CONTROL</i></dt> 
<dd>Deletes a transmitted control OID  </dd> 
<dt><b>--add-comp</b> <i>ADD_COMP</i></dt> 
<dd>Adds a chaining component  </dd> 
<dt><b>--del-comp</b> <i>DEL_COMP</i></dt> 
<dd>Deletes a chaining component  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>config-get-def'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining config-get-def [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>config-set-def'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining config-set-def [-h] <br/> [--conn-bind-limit CONN_BIND_LIMIT] <br/> [--conn-op-limit CONN_OP_LIMIT] <br/> [--abandon-check-interval ABANDON_CHECK_INTERVAL] <br/> [--bind-limit BIND_LIMIT] <br/> [--op-limit OP_LIMIT] <br/> [--proxied-auth PROXIED_AUTH] <br/> [--conn-lifetime CONN_LIFETIME] <br/> [--bind-timeout BIND_TIMEOUT] <br/> [--return-ref RETURN_REF] <br/> [--check-aci CHECK_ACI] <br/> [--bind-attempts BIND_ATTEMPTS] <br/> [--size-limit SIZE_LIMIT] <br/> [--time-limit TIME_LIMIT] <br/> [--hop-limit HOP_LIMIT] <br/> [--response-delay RESPONSE_DELAY] <br/> [--test-response-delay TEST_RESPONSE_DELAY] <br/> [--use-starttls USE_STARTTLS]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>chaining</i> <i>config-set-def'</i></h2>
<dl> 
<dt><b>--conn-bind-limit</b> <i>CONN_BIND_LIMIT</i></dt> 
<dd>Sets the maximum number of BIND connections the database link establishes with the remote server  </dd> 
<dt><b>--conn-op-limit</b> <i>CONN_OP_LIMIT</i></dt> 
<dd>Sets the maximum number of LDAP connections the database link establishes with the remote server  </dd> 
<dt><b>--abandon-check-interval</b> <i>ABANDON_CHECK_INTERVAL</i></dt> 
<dd>Sets the number of seconds that pass before the server checks for abandoned operations  </dd> 
<dt><b>--bind-limit</b> <i>BIND_LIMIT</i></dt> 
<dd>Sets the maximum number of concurrent bind operations per TCP connection  </dd> 
<dt><b>--op-limit</b> <i>OP_LIMIT</i></dt> 
<dd>Sets the maximum number of concurrent operations allowed  </dd> 
<dt><b>--proxied-auth</b> <i>PROXIED_AUTH</i></dt> 
<dd>Enables or disables proxied authorization. If set to &quot;off&quot;, the server executes bind for chained operations as the user set in the nsMultiplexorBindDn attribute.  </dd> 
<dt><b>--conn-lifetime</b> <i>CONN_LIFETIME</i></dt> 
<dd>Specifies connection lifetime in seconds. &quot;0&quot; keeps the connection open forever.  </dd> 
<dt><b>--bind-timeout</b> <i>BIND_TIMEOUT</i></dt> 
<dd>Sets the amount of time in seconds before a bind attempt times out  </dd> 
<dt><b>--return-ref</b> <i>RETURN_REF</i></dt> 
<dd>Enables or disables whether referrals are returned by scoped searches  </dd> 
<dt><b>--check-aci</b> <i>CHECK_ACI</i></dt> 
<dd>Enables or disables whether the server evaluates ACIs on the database link as well as the remote data server  </dd> 
<dt><b>--bind-attempts</b> <i>BIND_ATTEMPTS</i></dt> 
<dd>Sets the number of times the server tries to bind to the remote server  </dd> 
<dt><b>--size-limit</b> <i>SIZE_LIMIT</i></dt> 
<dd>Sets the maximum number of entries to return from a search operation  </dd> 
<dt><b>--time-limit</b> <i>TIME_LIMIT</i></dt> 
<dd>Sets the maximum number of seconds allowed for an operation  </dd> 
<dt><b>--hop-limit</b> <i>HOP_LIMIT</i></dt> 
<dd>Sets the maximum number of times a database is allowed to chain. That is the number of times a request can be forwarded from one database link to another.  </dd> 
<dt><b>--response-delay</b> <i>RESPONSE_DELAY</i></dt> 
<dd>Sets the maximum amount of time it can take a remote server to respond to an LDAP operation request made by a database link before an error is suspected  </dd> 
<dt><b>--test-response-delay</b> <i>TEST_RESPONSE_DELAY</i></dt> 
<dd>Sets the duration of the test issued by the database link to check whether the remote server is responding  </dd> 
<dt><b>--use-starttls</b> <i>USE_STARTTLS</i></dt> 
<dd>Configured that database links use StartTLS if set to &quot;on&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>link-create'</i></h2>
<p>usage: dsconf instance [-v] [-j] chaining link-create [-h] <br/> [--conn-bind-limit CONN_BIND_LIMIT] <br/> [--conn-op-limit CONN_OP_LIMIT] <br/> [--abandon-check-interval ABANDON_CHECK_INTERVAL] <br/> [--bind-limit BIND_LIMIT] <br/> [--op-limit OP_LIMIT] <br/> [--proxied-auth PROXIED_AUTH] <br/> [--conn-lifetime CONN_LIFETIME] <br/> [--bind-timeout BIND_TIMEOUT] <br/> [--return-ref RETURN_REF] <br/> [--check-aci CHECK_ACI] <br/> [--bind-attempts BIND_ATTEMPTS] <br/> [--size-limit SIZE_LIMIT] <br/> [--time-limit TIME_LIMIT] <br/> [--hop-limit HOP_LIMIT] <br/> [--response-delay RESPONSE_DELAY] <br/> [--test-response-delay TEST_RESPONSE_DELAY] <br/> [--use-starttls USE_STARTTLS] <br/> --suffix SUFFIX <br/> --server-url SERVER_URL <br/> --bind-mech BIND_MECH <br/> --bind-dn BIND_DN <br/> [--bind-pw BIND_PW] <br/> [--bind-pw-file BIND_PW_FILE] <br/> [--bind-pw-prompt] <br/> CHAIN_NAME</p>

<dl> 
<dt><b>CHAIN_NAME</b></dt> 
<dd>The name of the database link  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>chaining</i> <i>link-create'</i></h2>
<dl> 
<dt><b>--conn-bind-limit</b> <i>CONN_BIND_LIMIT</i></dt> 
<dd>Sets the maximum number of BIND connections the database link establishes with the remote server  </dd> 
<dt><b>--conn-op-limit</b> <i>CONN_OP_LIMIT</i></dt> 
<dd>Sets the maximum number of LDAP connections the database link establishes with the remote server  </dd> 
<dt><b>--abandon-check-interval</b> <i>ABANDON_CHECK_INTERVAL</i></dt> 
<dd>Sets the number of seconds that pass before the server checks for abandoned operations  </dd> 
<dt><b>--bind-limit</b> <i>BIND_LIMIT</i></dt> 
<dd>Sets the maximum number of concurrent bind operations per TCP connection  </dd> 
<dt><b>--op-limit</b> <i>OP_LIMIT</i></dt> 
<dd>Sets the maximum number of concurrent operations allowed  </dd> 
<dt><b>--proxied-auth</b> <i>PROXIED_AUTH</i></dt> 
<dd>Enables or disables proxied authorization. If set to &quot;off&quot;, the server executes bind for chained operations as the user set in the nsMultiplexorBindDn attribute.  </dd> 
<dt><b>--conn-lifetime</b> <i>CONN_LIFETIME</i></dt> 
<dd>Specifies connection lifetime in seconds. &quot;0&quot; keeps the connection open forever.  </dd> 
<dt><b>--bind-timeout</b> <i>BIND_TIMEOUT</i></dt> 
<dd>Sets the amount of time in seconds before a bind attempt times out  </dd> 
<dt><b>--return-ref</b> <i>RETURN_REF</i></dt> 
<dd>Enables or disables whether referrals are returned by scoped searches  </dd> 
<dt><b>--check-aci</b> <i>CHECK_ACI</i></dt> 
<dd>Enables or disables whether the server evaluates ACIs on the database link as well as the remote data server  </dd> 
<dt><b>--bind-attempts</b> <i>BIND_ATTEMPTS</i></dt> 
<dd>Sets the number of times the server tries to bind to the remote server  </dd> 
<dt><b>--size-limit</b> <i>SIZE_LIMIT</i></dt> 
<dd>Sets the maximum number of entries to return from a search operation  </dd> 
<dt><b>--time-limit</b> <i>TIME_LIMIT</i></dt> 
<dd>Sets the maximum number of seconds allowed for an operation  </dd> 
<dt><b>--hop-limit</b> <i>HOP_LIMIT</i></dt> 
<dd>Sets the maximum number of times a database is allowed to chain. That is the number of times a request can be forwarded from one database link to another.  </dd> 
<dt><b>--response-delay</b> <i>RESPONSE_DELAY</i></dt> 
<dd>Sets the maximum amount of time it can take a remote server to respond to an LDAP operation request made by a database link before an error is suspected  </dd> 
<dt><b>--test-response-delay</b> <i>TEST_RESPONSE_DELAY</i></dt> 
<dd>Sets the duration of the test issued by the database link to check whether the remote server is responding  </dd> 
<dt><b>--use-starttls</b> <i>USE_STARTTLS</i></dt> 
<dd>Configured that database links use StartTLS if set to &quot;on&quot;  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the suffix managed by the database link  </dd> 
<dt><b>--server-url</b> <i>SERVER_URL</i></dt> 
<dd>Sets the LDAP/LDAPS URL to the remote server  </dd> 
<dt><b>--bind-mech</b> <i>BIND_MECH</i></dt> 
<dd>Sets the authentication method to use to authenticate to the remote server. Valid values: &quot;SIMPLE&quot; (default), &quot;EXTERNAL&quot;, &quot;DIGEST-MD5&quot;, or &quot;GSSAPI&quot;  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the DN of the administrative entry used to communicate with the remote server  </dd> 
<dt><b>--bind-pw</b> <i>BIND_PW</i></dt> 
<dd>Sets the password of the administrative user  </dd> 
<dt><b>--bind-pw-file</b> <i>BIND_PW_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-pw-prompt</b></dt> 
<dd>Prompt for password  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>link-get'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining link-get [-h] CHAIN_NAME</p>

<dl> 
<dt><b>CHAIN_NAME</b></dt> 
<dd>The chaining link name or suffix to retrieve  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>link-set'</i></h2>
<p>usage: dsconf instance [-v] [-j] chaining link-set [-h] <br/> [--conn-bind-limit CONN_BIND_LIMIT] <br/> [--conn-op-limit CONN_OP_LIMIT] <br/> [--abandon-check-interval ABANDON_CHECK_INTERVAL] <br/> [--bind-limit BIND_LIMIT] <br/> [--op-limit OP_LIMIT] <br/> [--proxied-auth PROXIED_AUTH] <br/> [--conn-lifetime CONN_LIFETIME] <br/> [--bind-timeout BIND_TIMEOUT] <br/> [--return-ref RETURN_REF] <br/> [--check-aci CHECK_ACI] <br/> [--bind-attempts BIND_ATTEMPTS] <br/> [--size-limit SIZE_LIMIT] <br/> [--time-limit TIME_LIMIT] <br/> [--hop-limit HOP_LIMIT] <br/> [--response-delay RESPONSE_DELAY] <br/> [--test-response-delay TEST_RESPONSE_DELAY] <br/> [--use-starttls USE_STARTTLS] <br/> [--suffix SUFFIX] <br/> [--server-url SERVER_URL] <br/> [--bind-mech BIND_MECH] <br/> [--bind-dn BIND_DN] <br/> [--bind-pw BIND_PW] <br/> [--bind-pw-file BIND_PW_FILE] <br/> [--bind-pw-prompt] <br/> CHAIN_NAME</p>

<dl> 
<dt><b>CHAIN_NAME</b></dt> 
<dd>The name of the database link  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>chaining</i> <i>link-set'</i></h2>
<dl> 
<dt><b>--conn-bind-limit</b> <i>CONN_BIND_LIMIT</i></dt> 
<dd>Sets the maximum number of BIND connections the database link establishes with the remote server  </dd> 
<dt><b>--conn-op-limit</b> <i>CONN_OP_LIMIT</i></dt> 
<dd>Sets the maximum number of LDAP connections the database link establishes with the remote server  </dd> 
<dt><b>--abandon-check-interval</b> <i>ABANDON_CHECK_INTERVAL</i></dt> 
<dd>Sets the number of seconds that pass before the server checks for abandoned operations  </dd> 
<dt><b>--bind-limit</b> <i>BIND_LIMIT</i></dt> 
<dd>Sets the maximum number of concurrent bind operations per TCP connection  </dd> 
<dt><b>--op-limit</b> <i>OP_LIMIT</i></dt> 
<dd>Sets the maximum number of concurrent operations allowed  </dd> 
<dt><b>--proxied-auth</b> <i>PROXIED_AUTH</i></dt> 
<dd>Enables or disables proxied authorization. If set to &quot;off&quot;, the server executes bind for chained operations as the user set in the nsMultiplexorBindDn attribute.  </dd> 
<dt><b>--conn-lifetime</b> <i>CONN_LIFETIME</i></dt> 
<dd>Specifies connection lifetime in seconds. &quot;0&quot; keeps the connection open forever.  </dd> 
<dt><b>--bind-timeout</b> <i>BIND_TIMEOUT</i></dt> 
<dd>Sets the amount of time in seconds before a bind attempt times out  </dd> 
<dt><b>--return-ref</b> <i>RETURN_REF</i></dt> 
<dd>Enables or disables whether referrals are returned by scoped searches  </dd> 
<dt><b>--check-aci</b> <i>CHECK_ACI</i></dt> 
<dd>Enables or disables whether the server evaluates ACIs on the database link as well as the remote data server  </dd> 
<dt><b>--bind-attempts</b> <i>BIND_ATTEMPTS</i></dt> 
<dd>Sets the number of times the server tries to bind to the remote server  </dd> 
<dt><b>--size-limit</b> <i>SIZE_LIMIT</i></dt> 
<dd>Sets the maximum number of entries to return from a search operation  </dd> 
<dt><b>--time-limit</b> <i>TIME_LIMIT</i></dt> 
<dd>Sets the maximum number of seconds allowed for an operation  </dd> 
<dt><b>--hop-limit</b> <i>HOP_LIMIT</i></dt> 
<dd>Sets the maximum number of times a database is allowed to chain. That is the number of times a request can be forwarded from one database link to another.  </dd> 
<dt><b>--response-delay</b> <i>RESPONSE_DELAY</i></dt> 
<dd>Sets the maximum amount of time it can take a remote server to respond to an LDAP operation request made by a database link before an error is suspected  </dd> 
<dt><b>--test-response-delay</b> <i>TEST_RESPONSE_DELAY</i></dt> 
<dd>Sets the duration of the test issued by the database link to check whether the remote server is responding  </dd> 
<dt><b>--use-starttls</b> <i>USE_STARTTLS</i></dt> 
<dd>Configured that database links use StartTLS if set to &quot;on&quot;  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the suffix managed by the database link  </dd> 
<dt><b>--server-url</b> <i>SERVER_URL</i></dt> 
<dd>Sets the LDAP/LDAPS URL to the remote server  </dd> 
<dt><b>--bind-mech</b> <i>BIND_MECH</i></dt> 
<dd>Sets the authentication method to use to authenticate to the remote server: Valid values: &quot;SIMPLE&quot; (default), &quot;EXTERNAL&quot;, &quot;DIGEST-MD5&quot;, or &quot;GSSAPI&quot;  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the DN of the administrative entry used to communicate with the remote server  </dd> 
<dt><b>--bind-pw</b> <i>BIND_PW</i></dt> 
<dd>Sets the password of the administrative user  </dd> 
<dt><b>--bind-pw-file</b> <i>BIND_PW_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-pw-prompt</b></dt> 
<dd>Prompt for password  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>link-delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining link-delete [-h] CHAIN_NAME</p>

<dl> 
<dt><b>CHAIN_NAME</b></dt> 
<dd>The name of the database link  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>monitor'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining monitor [-h] CHAIN_NAME</p>

<dl> 
<dt><b>CHAIN_NAME</b></dt> 
<dd>The name of the database link  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>chaining</i> <i>link-list'</i></h2>
<p>usage: dsconf [-v] [-j] instance chaining link-list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>config'</i></h2>
<p>usage: dsconf [-v] [-j] instance config [-h] {get,add,replace,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf config'</i></h2>
<dl> 
<dt><b>dsconf config</b> <i>get</i></dt> 
<dd>get</dd> 
<dt><b>dsconf config</b> <i>add</i></dt> 
<dd>Add attribute value to configuration</dd> 
<dt><b>dsconf config</b> <i>replace</i></dt> 
<dd>Replace attribute value in configuration</dd> 
<dt><b>dsconf config</b> <i>delete</i></dt> 
<dd>Delete attribute value in configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>config</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance config get [-h] [attrs ...]</p>

<dl> 
<dt><b>attrs</b></dt> 
<dd>Configuration attribute(s) to get  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>config</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance config add [-h] [attr ...]</p>

<dl> 
<dt><b>attr</b></dt> 
<dd>Configuration attribute to add  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>config</i> <i>replace'</i></h2>
<p>usage: dsconf [-v] [-j] instance config replace [-h] [attr ...]</p>

<dl> 
<dt><b>attr</b></dt> 
<dd>Configuration attribute to replace  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>config</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance config delete [-h] [attr ...]</p>

<dl> 
<dt><b>attr</b></dt> 
<dd>Configuration attribute to delete  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>directory_manager'</i></h2>
<p>usage: dsconf [-v] [-j] instance directory_manager [-h] {password_change} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf directory_manager'</i></h2>
<dl> 
<dt><b>dsconf directory_manager</b> <i>password_change</i></dt> 
<dd>Changes the password of the Directory Manager account  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>directory_manager</i> <i>password_change'</i></h2>
<p>usage: dsconf [-v] [-j] instance directory_manager password_change [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging [-h] <br/> {access,audit,auditfail,error,security} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging'</i></h2>
<dl> 
<dt><b>dsconf logging</b> <i>access</i></dt> 
<dd>Manage access log settings</dd> 
<dt><b>dsconf logging</b> <i>audit</i></dt> 
<dd>Manage audit log settings</dd> 
<dt><b>dsconf logging</b> <i>auditfail</i></dt> 
<dd>Manage auditfail log settings</dd> 
<dt><b>dsconf logging</b> <i>error</i></dt> 
<dd>Manage error log settings</dd> 
<dt><b>dsconf logging</b> <i>security</i></dt> 
<dd>Manage security log settings  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access [-h] {get,set,list-levels} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging access'</i></h2>
<dl> 
<dt><b>dsconf logging access</b> <i>get</i></dt> 
<dd>Get access log configuration</dd> 
<dt><b>dsconf logging access</b> <i>set</i></dt> 
<dd>Set access log configuration</dd> 
<dt><b>dsconf logging access</b> <i>list-levels</i></dt> 
<dd>List all the log levels  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set [-h] <br/> {level,logging-enabled,logging-disabled,mode,location,compress-enabled,compress-disabled,buffering-enabled,buffering-disabled,max-logs,max-logsize,rotation-interval,rotation-interval-unit,rotation-tod-enabled,rotation-tod-disabled,rotation-tod-hour,rotation-tod-minute,deletion-interval,deletion-interval-unit,max-disk-space,free-disk-space,log-format,time-format} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging access set'</i></h2>
<dl> 
<dt><b>dsconf logging access set</b> <i>level</i></dt> 
<dd>Set the log level</dd> 
<dt><b>dsconf logging access set</b> <i>logging-enabled</i></dt> 
<dd>Enable access logging</dd> 
<dt><b>dsconf logging access set</b> <i>logging-disabled</i></dt> 
<dd>Disable access logging</dd> 
<dt><b>dsconf logging access set</b> <i>mode</i></dt> 
<dd>Set the log file permissions. Default is 600</dd> 
<dt><b>dsconf logging access set</b> <i>location</i></dt> 
<dd>Set the log name and location</dd> 
<dt><b>dsconf logging access set</b> <i>compress-enabled</i></dt> 
<dd>Enable log compression for rotated logs</dd> 
<dt><b>dsconf logging access set</b> <i>compress-disabled</i></dt> 
<dd>Disable log compression for rotated logs</dd> 
<dt><b>dsconf logging access set</b> <i>buffering-enabled</i></dt> 
<dd>Enable log buffering</dd> 
<dt><b>dsconf logging access set</b> <i>buffering-disabled</i></dt> 
<dd>Disable log buffering</dd> 
<dt><b>dsconf logging access set</b> <i>max-logs</i></dt> 
<dd>Set the maximum number of rotated logs the server will maintain</dd> 
<dt><b>dsconf logging access set</b> <i>max-logsize</i></dt> 
<dd>Set the maximum size for a log in MB</dd> 
<dt><b>dsconf logging access set</b> <i>rotation-interval</i></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit</dd> 
<dt><b>dsconf logging access set</b> <i>rotation-interval-unit</i></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;</dd> 
<dt><b>dsconf logging access set</b> <i>rotation-tod-enabled</i></dt> 
<dd>Enable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging access set</b> <i>rotation-tod-disabled</i></dt> 
<dd>Disable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging access set</b> <i>rotation-tod-hour</i></dt> 
<dd>Set the hour when an expired log should be rotated</dd> 
<dt><b>dsconf logging access set</b> <i>rotation-tod-minute</i></dt> 
<dd>Set the minute when an expired log should be rotated</dd> 
<dt><b>dsconf logging access set</b> <i>deletion-interval</i></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting</dd> 
<dt><b>dsconf logging access set</b> <i>deletion-interval-unit</i></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;</dd> 
<dt><b>dsconf logging access set</b> <i>max-disk-space</i></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.</dd> 
<dt><b>dsconf logging access set</b> <i>free-disk-space</i></dt> 
<dd>The server deletes the oldest rotated log file when the available disk space in MB is less than this amount.</dd> 
<dt><b>dsconf logging access set</b> <i>log-format</i></dt> 
<dd>Choose between &quot;default&quot;, &quot;json&quot;, or &quot;json-pretty&quot;</dd> 
<dt><b>dsconf logging access set</b> <i>time-format</i></dt> 
<dd>Time format for JSON logging (strftime)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>level'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set level [-h] <br/> levels [levels ...]</p>

<dl> 
<dt><b>levels</b></dt> 
<dd>log level  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>logging-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set logging-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>logging-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set logging-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>mode'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set mode [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>File permissions. Default is 600  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>location'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set location [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Log name and location  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>compress-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set compress-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>compress-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set compress-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>buffering-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set buffering-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>buffering-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set buffering-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>max-logs'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set max-logs [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum number of rotated logs the server will maintain  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>max-logsize'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set max-logsize [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum size for a log in MB  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>rotation-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set rotation-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>rotation-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set rotation-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>rotation-tod-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set rotation-tod-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>rotation-tod-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set rotation-tod-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>rotation-tod-hour'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set rotation-tod-hour <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the hour when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>rotation-tod-minute'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set rotation-tod-minute <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minute when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>deletion-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set deletion-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>deletion-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set deletion-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>max-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set max-disk-space [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>free-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set free-disk-space <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minimum available disk space in MB that triggers the server to delete rotated log files.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>log-format'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set log-format [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Choose between &quot;default&quot;, &quot;json&quot;, or &quot;json-pretty&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>set</i> <i>time-format'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access set time-format [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Time format for JSON logging (strftime)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>access</i> <i>list-levels'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging access list-levels [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit [-h] {get,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging audit'</i></h2>
<dl> 
<dt><b>dsconf logging audit</b> <i>get</i></dt> 
<dd>Get audit log configuration</dd> 
<dt><b>dsconf logging audit</b> <i>set</i></dt> 
<dd>Set audit log configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set [-h] <br/> {logging-enabled,logging-disabled,mode,location,compress-enabled,compress-disabled,buffering-enabled,buffering-disabled,max-logs,max-logsize,rotation-interval,rotation-interval-unit,rotation-tod-enabled,rotation-tod-disabled,rotation-tod-hour,rotation-tod-minute,deletion-interval,deletion-interval-unit,max-disk-space,free-disk-space,log-format,time-format,display-attrs} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging audit set'</i></h2>
<dl> 
<dt><b>dsconf logging audit set</b> <i>logging-enabled</i></dt> 
<dd>Enable access logging</dd> 
<dt><b>dsconf logging audit set</b> <i>logging-disabled</i></dt> 
<dd>Disable audit logging</dd> 
<dt><b>dsconf logging audit set</b> <i>mode</i></dt> 
<dd>Set the log file permissions. Default is 600</dd> 
<dt><b>dsconf logging audit set</b> <i>location</i></dt> 
<dd>Set the log name and location</dd> 
<dt><b>dsconf logging audit set</b> <i>compress-enabled</i></dt> 
<dd>Enable log compression for rotated logs</dd> 
<dt><b>dsconf logging audit set</b> <i>compress-disabled</i></dt> 
<dd>Disable log compression for rotated logs</dd> 
<dt><b>dsconf logging audit set</b> <i>buffering-enabled</i></dt> 
<dd>Enable log buffering</dd> 
<dt><b>dsconf logging audit set</b> <i>buffering-disabled</i></dt> 
<dd>Disable log buffering</dd> 
<dt><b>dsconf logging audit set</b> <i>max-logs</i></dt> 
<dd>Set the maximum number of rotated logs the server will maintain</dd> 
<dt><b>dsconf logging audit set</b> <i>max-logsize</i></dt> 
<dd>Set the maximum size for a log in MB</dd> 
<dt><b>dsconf logging audit set</b> <i>rotation-interval</i></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit</dd> 
<dt><b>dsconf logging audit set</b> <i>rotation-interval-unit</i></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;</dd> 
<dt><b>dsconf logging audit set</b> <i>rotation-tod-enabled</i></dt> 
<dd>Enable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging audit set</b> <i>rotation-tod-disabled</i></dt> 
<dd>Disable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging audit set</b> <i>rotation-tod-hour</i></dt> 
<dd>Set the hour when an expired log should be rotated</dd> 
<dt><b>dsconf logging audit set</b> <i>rotation-tod-minute</i></dt> 
<dd>Set the minute when an expired log should be rotated</dd> 
<dt><b>dsconf logging audit set</b> <i>deletion-interval</i></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting</dd> 
<dt><b>dsconf logging audit set</b> <i>deletion-interval-unit</i></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;</dd> 
<dt><b>dsconf logging audit set</b> <i>max-disk-space</i></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.</dd> 
<dt><b>dsconf logging audit set</b> <i>free-disk-space</i></dt> 
<dd>The server deletes the oldest rotated log file when the available disk space in MB is less than this amount.</dd> 
<dt><b>dsconf logging audit set</b> <i>log-format</i></dt> 
<dd>Choose between &quot;default&quot;, &quot;json&quot;, or &quot;json-pretty&quot;</dd> 
<dt><b>dsconf logging audit set</b> <i>time-format</i></dt> 
<dd>Time format for JSON logging (strftime)</dd> 
<dt><b>dsconf logging audit set</b> <i>display-attrs</i></dt> 
<dd>Sets additional identifying attrs to display  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>logging-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set logging-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>logging-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set logging-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>mode'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set mode [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>File permissions. Default is 600  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>location'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set location [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Log name and location  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>compress-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set compress-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>compress-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set compress-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>buffering-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set buffering-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>buffering-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set buffering-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>max-logs'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set max-logs [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum number of rotated logs the server will maintain  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>max-logsize'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set max-logsize [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum size for a log in MB  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>rotation-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set rotation-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>rotation-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set rotation-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>rotation-tod-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set rotation-tod-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>rotation-tod-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set rotation-tod-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>rotation-tod-hour'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set rotation-tod-hour <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the hour when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>rotation-tod-minute'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set rotation-tod-minute <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minute when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>deletion-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set deletion-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>deletion-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set deletion-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>max-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set max-disk-space [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>free-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set free-disk-space [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minimum available disk space in MB that triggers the server to delete rotated log files.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>log-format'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set log-format [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Choose between &quot;default&quot;, &quot;json&quot;, or &quot;json-pretty&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>time-format'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set time-format [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Time format for JSON logging (strftime)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>audit</i> <i>set</i> <i>display-attrs'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging audit set display-attrs <br/> [-h] values [values ...]</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Sets additional identifying attrs to display  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail [-h] {get,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging auditfail'</i></h2>
<dl> 
<dt><b>dsconf logging auditfail</b> <i>get</i></dt> 
<dd>Get auditfail log configuration</dd> 
<dt><b>dsconf logging auditfail</b> <i>set</i></dt> 
<dd>Set auditfail log configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set [-h] <br/> {logging-enabled,logging-disabled,mode,location,compress-enabled,compress-disabled,max-logs,max-logsize,rotation-interval,rotation-interval-unit,rotation-tod-enabled,rotation-tod-disabled,rotation-tod-hour,rotation-tod-minute,deletion-interval,deletion-interval-unit,max-disk-space,free-disk-space} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging auditfail set'</i></h2>
<dl> 
<dt><b>dsconf logging auditfail set</b> <i>logging-enabled</i></dt> 
<dd>Enable access logging</dd> 
<dt><b>dsconf logging auditfail set</b> <i>logging-disabled</i></dt> 
<dd>Disable auditfail logging</dd> 
<dt><b>dsconf logging auditfail set</b> <i>mode</i></dt> 
<dd>Set the log file permissions. Default is 600</dd> 
<dt><b>dsconf logging auditfail set</b> <i>location</i></dt> 
<dd>Set the log name and location</dd> 
<dt><b>dsconf logging auditfail set</b> <i>compress-enabled</i></dt> 
<dd>Enable log compression for rotated logs</dd> 
<dt><b>dsconf logging auditfail set</b> <i>compress-disabled</i></dt> 
<dd>Disable log compression for rotated logs</dd> 
<dt><b>dsconf logging auditfail set</b> <i>max-logs</i></dt> 
<dd>Set the maximum number of rotated logs the server will maintain</dd> 
<dt><b>dsconf logging auditfail set</b> <i>max-logsize</i></dt> 
<dd>Set the maximum size for a log in MB</dd> 
<dt><b>dsconf logging auditfail set</b> <i>rotation-interval</i></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit</dd> 
<dt><b>dsconf logging auditfail set</b> <i>rotation-interval-unit</i></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;</dd> 
<dt><b>dsconf logging auditfail set</b> <i>rotation-tod-enabled</i></dt> 
<dd>Enable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging auditfail set</b> <i>rotation-tod-disabled</i></dt> 
<dd>Disable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging auditfail set</b> <i>rotation-tod-hour</i></dt> 
<dd>Set the hour when an expired log should be rotated</dd> 
<dt><b>dsconf logging auditfail set</b> <i>rotation-tod-minute</i></dt> 
<dd>Set the minute when an expired log should be rotated</dd> 
<dt><b>dsconf logging auditfail set</b> <i>deletion-interval</i></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting</dd> 
<dt><b>dsconf logging auditfail set</b> <i>deletion-interval-unit</i></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;</dd> 
<dt><b>dsconf logging auditfail set</b> <i>max-disk-space</i></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.</dd> 
<dt><b>dsconf logging auditfail set</b> <i>free-disk-space</i></dt> 
<dd>The server deletes the oldest rotated log file when the available disk space in MB is less than this amount.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>logging-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set logging-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>logging-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set logging-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>mode'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set mode [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>File permissions. Default is 600  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>location'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set location [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Log name and location  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>compress-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set compress-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>compress-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set compress-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>max-logs'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set max-logs [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum number of rotated logs the server will maintain  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>max-logsize'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set max-logsize [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum size for a log in MB  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>rotation-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set rotation-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>rotation-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set rotation-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>rotation-tod-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set rotation-tod-enabled <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>rotation-tod-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set rotation-tod-disabled <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>rotation-tod-hour'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set rotation-tod-hour <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the hour when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>rotation-tod-minute'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set rotation-tod-minute <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minute when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>deletion-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set deletion-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>deletion-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set deletion-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>max-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set max-disk-space <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>auditfail</i> <i>set</i> <i>free-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging auditfail set free-disk-space <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minimum available disk space in MB that triggers the server to delete rotated log files.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error [-h] {get,set,list-levels} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging error'</i></h2>
<dl> 
<dt><b>dsconf logging error</b> <i>get</i></dt> 
<dd>Get error log configuration</dd> 
<dt><b>dsconf logging error</b> <i>set</i></dt> 
<dd>Set error log configuration</dd> 
<dt><b>dsconf logging error</b> <i>list-levels</i></dt> 
<dd>List all the log levels  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set [-h] <br/> {level,logging-enabled,logging-disabled,mode,location,compress-enabled,compress-disabled,buffering-enabled,buffering-disabled,max-logs,max-logsize,rotation-interval,rotation-interval-unit,rotation-tod-enabled,rotation-tod-disabled,rotation-tod-hour,rotation-tod-minute,deletion-interval,deletion-interval-unit,max-disk-space,free-disk-space,log-format,time-format} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging error set'</i></h2>
<dl> 
<dt><b>dsconf logging error set</b> <i>level</i></dt> 
<dd>Set the log level</dd> 
<dt><b>dsconf logging error set</b> <i>logging-enabled</i></dt> 
<dd>Enable access logging</dd> 
<dt><b>dsconf logging error set</b> <i>logging-disabled</i></dt> 
<dd>Disable error logging</dd> 
<dt><b>dsconf logging error set</b> <i>mode</i></dt> 
<dd>Set the log file permissions. Default is 600</dd> 
<dt><b>dsconf logging error set</b> <i>location</i></dt> 
<dd>Set the log name and location</dd> 
<dt><b>dsconf logging error set</b> <i>compress-enabled</i></dt> 
<dd>Enable log compression for rotated logs</dd> 
<dt><b>dsconf logging error set</b> <i>compress-disabled</i></dt> 
<dd>Disable log compression for rotated logs</dd> 
<dt><b>dsconf logging error set</b> <i>buffering-enabled</i></dt> 
<dd>Enable log buffering</dd> 
<dt><b>dsconf logging error set</b> <i>buffering-disabled</i></dt> 
<dd>Disable log buffering</dd> 
<dt><b>dsconf logging error set</b> <i>max-logs</i></dt> 
<dd>Set the maximum number of rotated logs the server will maintain</dd> 
<dt><b>dsconf logging error set</b> <i>max-logsize</i></dt> 
<dd>Set the maximum size for a log in MB</dd> 
<dt><b>dsconf logging error set</b> <i>rotation-interval</i></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit</dd> 
<dt><b>dsconf logging error set</b> <i>rotation-interval-unit</i></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;</dd> 
<dt><b>dsconf logging error set</b> <i>rotation-tod-enabled</i></dt> 
<dd>Enable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging error set</b> <i>rotation-tod-disabled</i></dt> 
<dd>Disable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging error set</b> <i>rotation-tod-hour</i></dt> 
<dd>Set the hour when an expired log should be rotated</dd> 
<dt><b>dsconf logging error set</b> <i>rotation-tod-minute</i></dt> 
<dd>Set the minute when an expired log should be rotated</dd> 
<dt><b>dsconf logging error set</b> <i>deletion-interval</i></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting</dd> 
<dt><b>dsconf logging error set</b> <i>deletion-interval-unit</i></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;</dd> 
<dt><b>dsconf logging error set</b> <i>max-disk-space</i></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.</dd> 
<dt><b>dsconf logging error set</b> <i>free-disk-space</i></dt> 
<dd>The server deletes the oldest rotated log file when the available disk space in MB is less than this amount.</dd> 
<dt><b>dsconf logging error set</b> <i>log-format</i></dt> 
<dd>Choose between &quot;default&quot;, &quot;json&quot;, or &quot;json-pretty&quot;</dd> 
<dt><b>dsconf logging error set</b> <i>time-format</i></dt> 
<dd>Time format for JSON logging (strftime)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>level'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set level [-h] <br/> levels [levels ...]</p>

<dl> 
<dt><b>levels</b></dt> 
<dd>log level  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>logging-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set logging-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>logging-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set logging-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>mode'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set mode [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>File permissions. Default is 600  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>location'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set location [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Log name and location  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>compress-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set compress-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>compress-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set compress-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>buffering-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set buffering-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>buffering-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set buffering-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>max-logs'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set max-logs [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum number of rotated logs the server will maintain  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>max-logsize'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set max-logsize [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum size for a log in MB  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>rotation-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set rotation-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>rotation-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set rotation-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>rotation-tod-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set rotation-tod-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>rotation-tod-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set rotation-tod-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>rotation-tod-hour'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set rotation-tod-hour <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the hour when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>rotation-tod-minute'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set rotation-tod-minute <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minute when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>deletion-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set deletion-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>deletion-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set deletion-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>max-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set max-disk-space [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>free-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set free-disk-space [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minimum available disk space in MB that triggers the server to delete rotated log files.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>log-format'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set log-format [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Choose between &quot;default&quot;, &quot;json&quot;, or &quot;json-pretty&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>set</i> <i>time-format'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error set time-format [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Time format for JSON logging (strftime)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>error</i> <i>list-levels'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging error list-levels [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security [-h] {get,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging security'</i></h2>
<dl> 
<dt><b>dsconf logging security</b> <i>get</i></dt> 
<dd>Get security log configuration</dd> 
<dt><b>dsconf logging security</b> <i>set</i></dt> 
<dd>Set security log configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set [-h] <br/> {logging-enabled,logging-disabled,mode,location,compress-enabled,compress-disabled,buffering-enabled,buffering-disabled,max-logs,max-logsize,rotation-interval,rotation-interval-unit,rotation-tod-enabled,rotation-tod-disabled,rotation-tod-hour,rotation-tod-minute,deletion-interval,deletion-interval-unit,max-disk-space,free-disk-space} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf logging security set'</i></h2>
<dl> 
<dt><b>dsconf logging security set</b> <i>logging-enabled</i></dt> 
<dd>Enable access logging</dd> 
<dt><b>dsconf logging security set</b> <i>logging-disabled</i></dt> 
<dd>Disable security logging</dd> 
<dt><b>dsconf logging security set</b> <i>mode</i></dt> 
<dd>Set the log file permissions. Default is 600</dd> 
<dt><b>dsconf logging security set</b> <i>location</i></dt> 
<dd>Set the log name and location</dd> 
<dt><b>dsconf logging security set</b> <i>compress-enabled</i></dt> 
<dd>Enable log compression for rotated logs</dd> 
<dt><b>dsconf logging security set</b> <i>compress-disabled</i></dt> 
<dd>Disable log compression for rotated logs</dd> 
<dt><b>dsconf logging security set</b> <i>buffering-enabled</i></dt> 
<dd>Enable log buffering</dd> 
<dt><b>dsconf logging security set</b> <i>buffering-disabled</i></dt> 
<dd>Disable log buffering</dd> 
<dt><b>dsconf logging security set</b> <i>max-logs</i></dt> 
<dd>Set the maximum number of rotated logs the server will maintain</dd> 
<dt><b>dsconf logging security set</b> <i>max-logsize</i></dt> 
<dd>Set the maximum size for a log in MB</dd> 
<dt><b>dsconf logging security set</b> <i>rotation-interval</i></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit</dd> 
<dt><b>dsconf logging security set</b> <i>rotation-interval-unit</i></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;</dd> 
<dt><b>dsconf logging security set</b> <i>rotation-tod-enabled</i></dt> 
<dd>Enable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging security set</b> <i>rotation-tod-disabled</i></dt> 
<dd>Disable &quot;time of day&quot; rotation for expired logs</dd> 
<dt><b>dsconf logging security set</b> <i>rotation-tod-hour</i></dt> 
<dd>Set the hour when an expired log should be rotated</dd> 
<dt><b>dsconf logging security set</b> <i>rotation-tod-minute</i></dt> 
<dd>Set the minute when an expired log should be rotated</dd> 
<dt><b>dsconf logging security set</b> <i>deletion-interval</i></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting</dd> 
<dt><b>dsconf logging security set</b> <i>deletion-interval-unit</i></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;</dd> 
<dt><b>dsconf logging security set</b> <i>max-disk-space</i></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.</dd> 
<dt><b>dsconf logging security set</b> <i>free-disk-space</i></dt> 
<dd>The server deletes the oldest rotated log file when the available disk space in MB is less than this amount.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>logging-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set logging-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>logging-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set logging-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>mode'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set mode [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>File permissions. Default is 600  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>location'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set location [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Log name and location  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>compress-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set compress-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>compress-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set compress-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>buffering-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set buffering-enabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>buffering-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set buffering-disabled [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>max-logs'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set max-logs [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum number of rotated logs the server will maintain  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>max-logsize'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set max-logsize [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum size for a log in MB  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>rotation-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set rotation-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval for when a log is rotated.This works with the interval unit  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>rotation-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set rotation-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the time unit for the rotation interval for whena log is rotated. Choose between: &quot;minute&quot;, &quot;hour&quot;, &quot;day&quot;, &quot;week&quot;, and &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>rotation-tod-enabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set rotation-tod-enabled <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>rotation-tod-disabled'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set rotation-tod-disabled <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>rotation-tod-hour'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set rotation-tod-hour <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the hour when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>rotation-tod-minute'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set rotation-tod-minute <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minute when an expired log should be rotated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>deletion-interval'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set deletion-interval <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval a rotated log should be deleted. This works with the deletion internal unit setting  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>deletion-interval-unit'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set deletion-interval-unit <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the interval unit a rotated log should be deleted. Choose from: &quot;day&quot;, &quot;week&quot;, or &quot;month&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>max-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set max-disk-space <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the maximum amount of disk space in MB rotated logs can consume before rotated logs are deleted.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>logging</i> <i>security</i> <i>set</i> <i>free-disk-space'</i></h2>
<p>usage: dsconf [-v] [-j] instance logging security set free-disk-space <br/> [-h] values</p>

<dl> 
<dt><b>values</b></dt> 
<dd>Set the minimum available disk space in MB that triggers the server to delete rotated log files.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>monitor'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor [-h] <br/> {server,dbmon,ldbm,backend,snmp,chaining,disk,memberof} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf monitor'</i></h2>
<dl> 
<dt><b>dsconf monitor</b> <i>server</i></dt> 
<dd>Displays the server statistics, connections, and operations</dd> 
<dt><b>dsconf monitor</b> <i>dbmon</i></dt> 
<dd>Monitor all database statistics in a single report</dd> 
<dt><b>dsconf monitor</b> <i>ldbm</i></dt> 
<dd>Monitor the LDBM statistics, such as dbcache</dd> 
<dt><b>dsconf monitor</b> <i>backend</i></dt> 
<dd>Monitor the behavior of a backend database</dd> 
<dt><b>dsconf monitor</b> <i>snmp</i></dt> 
<dd>Displays the SNMP statistics</dd> 
<dt><b>dsconf monitor</b> <i>chaining</i></dt> 
<dd>Monitor database chaining statistics</dd> 
<dt><b>dsconf monitor</b> <i>disk</i></dt> 
<dd>Displays the disk space statistics. All values are in bytes.</dd> 
<dt><b>dsconf monitor</b> <i>memberof</i></dt> 
<dd>Displays deferred memberof plugin stats.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>server'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor server [-h] [-r]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>monitor</i> <i>server'</i></h2>
<dl> 
<dt><b>-r</b>, <b>--just-resources</b></dt> 
<dd>Just display the server resources being consumed  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>dbmon'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor dbmon [-h] [-b BACKENDS] [-x]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>monitor</i> <i>dbmon'</i></h2>
<dl> 
<dt><b>-b</b> <i>BACKENDS</i>, <b>--backends</b> <i>BACKENDS</i></dt> 
<dd>Specifies a list of space-separated backends to monitor. Default is all backends.  </dd> 
<dt><b>-x</b>, <b>--indexes</b></dt> 
<dd>Shows index stats for each backend  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>ldbm'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor ldbm [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>backend'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor backend [-h] [backend]</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>The optional name of the backend to monitor  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>snmp'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor snmp [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>chaining'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor chaining [-h] [backend]</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>The optional name of the chaining backend to monitor  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>disk'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor disk [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>monitor</i> <i>memberof'</i></h2>
<p>usage: dsconf [-v] [-j] instance monitor memberof [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin [-h] <br/> {memberof,automember,referential-integrity,root-dn,usn,account-policy,attr-uniq,dna,ldap-pass-through-auth,linked-attr,managed-entries,pam-pass-through-auth,retro-changelog,posix-winsync,contentsync,entryuuid,pwstorage-scheme,list,show,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin'</i></h2>
<dl> 
<dt><b>dsconf plugin</b> <i>memberof</i></dt> 
<dd>Manage and configure MemberOf plugin</dd> 
<dt><b>dsconf plugin</b> <i>automember</i></dt> 
<dd>Manage and configure Automembership plugin</dd> 
<dt><b>dsconf plugin</b> <i>referential-integrity</i></dt> 
<dd>Manage and configure Referential Integrity Postoperation plugin</dd> 
<dt><b>dsconf plugin</b> <i>root-dn</i></dt> 
<dd>Manage and configure RootDN Access Control plugin</dd> 
<dt><b>dsconf plugin</b> <i>usn</i></dt> 
<dd>Manage and configure USN plugin</dd> 
<dt><b>dsconf plugin</b> <i>account-policy</i></dt> 
<dd>Manage and configure Account Policy plugin</dd> 
<dt><b>dsconf plugin</b> <i>attr-uniq</i></dt> 
<dd>Manage and configure Attribute Uniqueness plugin</dd> 
<dt><b>dsconf plugin</b> <i>dna</i></dt> 
<dd>Manage and configure DNA plugin</dd> 
<dt><b>dsconf plugin</b> <i>ldap-pass-through-auth</i></dt> 
<dd>Manage and configure LDAP Pass-Through Authentication Plugin</dd> 
<dt><b>dsconf plugin</b> <i>linked-attr</i></dt> 
<dd>Manage and configure Linked Attributes plugin</dd> 
<dt><b>dsconf plugin</b> <i>managed-entries</i></dt> 
<dd>Manage and configure Managed Entries Plugin</dd> 
<dt><b>dsconf plugin</b> <i>pam-pass-through-auth</i></dt> 
<dd>Manage and configure Pass-Through Authentication plugins (LDAP URLs and PAM)</dd> 
<dt><b>dsconf plugin</b> <i>retro-changelog</i></dt> 
<dd>Manage and configure Retro Changelog plugin</dd> 
<dt><b>dsconf plugin</b> <i>posix-winsync</i></dt> 
<dd>Manage and configure the Posix Winsync API plugin</dd> 
<dt><b>dsconf plugin</b> <i>contentsync</i></dt> 
<dd>Manage and configure Content Sync Plugin (aka syncrepl)</dd> 
<dt><b>dsconf plugin</b> <i>entryuuid</i></dt> 
<dd>Manage and configure EntryUUID plugin</dd> 
<dt><b>dsconf plugin</b> <i>pwstorage-scheme</i></dt> 
<dd>Manage password storage scheme plugins</dd> 
<dt><b>dsconf plugin</b> <i>list</i></dt> 
<dd>List current configured (enabled and disabled) plugins</dd> 
<dt><b>dsconf plugin</b> <i>show</i></dt> 
<dd>Show the plugin data</dd> 
<dt><b>dsconf plugin</b> <i>set</i></dt> 
<dd>Edit the plugin settings  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof [-h] <br/> {show,enable,disable,status,set,add-attr,del-attr,config-entry,fixup,fixup-status} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin memberof'</i></h2>
<dl> 
<dt><b>dsconf plugin memberof</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin memberof</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin memberof</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin memberof</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin memberof</b> <i>set</i></dt> 
<dd>Edit the plugin settings</dd> 
<dt><b>dsconf plugin memberof</b> <i>add-attr</i></dt> 
<dd>Add attributes to the plugin</dd> 
<dt><b>dsconf plugin memberof</b> <i>del-attr</i></dt> 
<dd>Delete attributes from the plugin</dd> 
<dt><b>dsconf plugin memberof</b> <i>config-entry</i></dt> 
<dd>Manage the config entry</dd> 
<dt><b>dsconf plugin memberof</b> <i>fixup</i></dt> 
<dd>Run the fix-up task for memberOf plugin</dd> 
<dt><b>dsconf plugin memberof</b> <i>fixup-status</i></dt> 
<dd>Check the status of a fix-up task  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof set [-h] [--attr ATTR] <br/> [--groupattr GROUPATTR [GROUPATTR ...]] <br/> [--allbackends {on,off}] <br/> [--skipnested {on,off}] <br/> [--scope SCOPE [SCOPE ...]] <br/> [--exclude EXCLUDE [EXCLUDE ...]] <br/> [--autoaddoc AUTOADDOC] <br/> [--deferredupdate {on,off}] <br/> [--launchfixup {on,off}] <br/> [--specific-group-oc SPECIFIC_GROUP_OC [SPECIFIC_GROUP_OC ...]] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]] <br/> [--config-entry CONFIG_ENTRY]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>set'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Specifies the attribute in the user entry for the Directory Server to manage to reflect group membership (memberOfAttr)  </dd> 
<dt><b>--groupattr</b> <i>GROUPATTR [GROUPATTR ...]</i></dt> 
<dd>Specifies the attribute in the group entry to use to identify the DNs of group members (memberOfGroupAttr)  </dd> 
<dt><b>--allbackends</b> <i>{on,off}</i></dt> 
<dd>Specifies whether to search the local suffix for user entries on all available suffixes (memberOfAllBackends)  </dd> 
<dt><b>--skipnested</b> <i>{on,off}</i></dt> 
<dd>Specifies whether to skip nested groups or not (memberOfSkipNested)  </dd> 
<dt><b>--scope</b> <i>SCOPE [SCOPE ...]</i></dt> 
<dd>Specifies backends or multiple-nested suffixes for the MemberOf plug-in to work on (memberOfEntryScope)  </dd> 
<dt><b>--exclude</b> <i>EXCLUDE [EXCLUDE ...]</i></dt> 
<dd>Specifies backends or multiple-nested suffixes for the MemberOf plug-in to exclude (memberOfEntryScopeExcludeSubtree)  </dd> 
<dt><b>--autoaddoc</b> <i>AUTOADDOC</i></dt> 
<dd>If an entry does not have an object class that allows the memberOf attribute then the memberOf plugin will automatically add the object class listed in the memberOfAutoAddOC parameter  </dd> 
<dt><b>--deferredupdate</b> <i>{on,off}</i></dt> 
<dd>Specifies that the updates of the members are done after the completion of the update of the target group. In addition each update (group/members) uses its own transaction  </dd> 
<dt><b>--launchfixup</b> <i>{on,off}</i></dt> 
<dd>Specify that if the server disorderly shutdown (crash, kill,..) then at restart the memberof fixup task is launched automatically  </dd> 
<dt><b>--specific-group-oc</b> <i>SPECIFIC_GROUP_OC [SPECIFIC_GROUP_OC ...]</i></dt> 
<dd>Set objectclasses for the specific groups to include/exclude. Otherwise all other groups will be excluded. Note, this replaces all existing values. To add a new value, use the &quot;add-attr&quot; command. (memberOfSpecificGroupOC)  </dd> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to include. Otherwise all other groups will be excluded (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to exclude. Otherwise all other groups will be included. (memberOfExcludeSpecificGroupFilter)  </dd> 
<dt><b>--config-entry</b> <i>CONFIG_ENTRY</i></dt> 
<dd>The value to set as nsslapd-pluginConfigArea  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>add-attr'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof add-attr [-h] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>add-attr'</i></h2>
<dl> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to include. This adds to the existing values. Otherwise all other groups will be excluded (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to exclude. This adds to the existing values. Otherwise all other groups will be included (memberOfExcludeSpecificGroupFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>del-attr'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof del-attr [-h] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>del-attr'</i></h2>
<dl> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Removes a filter for groups to include. This removes the value from the existing values. (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Removes a filter for groups to exclude. This removes the value from the existing values. (memberOfExcludeSpecificGroupFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry <br/> [-h] {add,set,add-attr,del-attr,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin memberof config-entry'</i></h2>
<dl> 
<dt><b>dsconf plugin memberof config-entry</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin memberof config-entry</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin memberof config-entry</b> <i>add-attr</i></dt> 
<dd>Add attributes to the config entry</dd> 
<dt><b>dsconf plugin memberof config-entry</b> <i>del-attr</i></dt> 
<dd>Delete attributes from the config entry</dd> 
<dt><b>dsconf plugin memberof config-entry</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin memberof config-entry</b> <i>delete</i></dt> 
<dd>Delete the config entry and remove the reference in the plugin  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry add <br/> [-h] [--attr ATTR] [--groupattr GROUPATTR [GROUPATTR ...]] <br/> [--allbackends {on,off}] [--skipnested {on,off}] <br/> [--scope SCOPE [SCOPE ...]] [--exclude EXCLUDE [EXCLUDE ...]] <br/> [--autoaddoc AUTOADDOC] [--deferredupdate {on,off}] <br/> [--launchfixup {on,off}] <br/> [--specific-group-oc SPECIFIC_GROUP_OC [SPECIFIC_GROUP_OC ...]] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>add'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Specifies the attribute in the user entry for the Directory Server to manage to reflect group membership (memberOfAttr)  </dd> 
<dt><b>--groupattr</b> <i>GROUPATTR [GROUPATTR ...]</i></dt> 
<dd>Specifies the attribute in the group entry to use to identify the DNs of group members (memberOfGroupAttr)  </dd> 
<dt><b>--allbackends</b> <i>{on,off}</i></dt> 
<dd>Specifies whether to search the local suffix for user entries on all available suffixes (memberOfAllBackends)  </dd> 
<dt><b>--skipnested</b> <i>{on,off}</i></dt> 
<dd>Specifies whether to skip nested groups or not (memberOfSkipNested)  </dd> 
<dt><b>--scope</b> <i>SCOPE [SCOPE ...]</i></dt> 
<dd>Specifies backends or multiple-nested suffixes for the MemberOf plug-in to work on (memberOfEntryScope)  </dd> 
<dt><b>--exclude</b> <i>EXCLUDE [EXCLUDE ...]</i></dt> 
<dd>Specifies backends or multiple-nested suffixes for the MemberOf plug-in to exclude (memberOfEntryScopeExcludeSubtree)  </dd> 
<dt><b>--autoaddoc</b> <i>AUTOADDOC</i></dt> 
<dd>If an entry does not have an object class that allows the memberOf attribute then the memberOf plugin will automatically add the object class listed in the memberOfAutoAddOC parameter  </dd> 
<dt><b>--deferredupdate</b> <i>{on,off}</i></dt> 
<dd>Specifies that the updates of the members are done after the completion of the update of the target group. In addition each update (group/members) uses its own transaction  </dd> 
<dt><b>--launchfixup</b> <i>{on,off}</i></dt> 
<dd>Specify that if the server disorderly shutdown (crash, kill,..) then at restart the memberof fixup task is launched automatically  </dd> 
<dt><b>--specific-group-oc</b> <i>SPECIFIC_GROUP_OC [SPECIFIC_GROUP_OC ...]</i></dt> 
<dd>Set objectclasses for the specific groups to include/exclude. Otherwise all other groups will be excluded. Note, this replaces all existing values. To add a new value, use the &quot;add-attr&quot; command. (memberOfSpecificGroupOC)  </dd> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to include. Otherwise all other groups will be excluded (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to exclude. Otherwise all other groups will be included. (memberOfExcludeSpecificGroupFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry set <br/> [-h] [--attr ATTR] [--groupattr GROUPATTR [GROUPATTR ...]] <br/> [--allbackends {on,off}] [--skipnested {on,off}] <br/> [--scope SCOPE [SCOPE ...]] [--exclude EXCLUDE [EXCLUDE ...]] <br/> [--autoaddoc AUTOADDOC] [--deferredupdate {on,off}] <br/> [--launchfixup {on,off}] <br/> [--specific-group-oc SPECIFIC_GROUP_OC [SPECIFIC_GROUP_OC ...]] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>set'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>Specifies the attribute in the user entry for the Directory Server to manage to reflect group membership (memberOfAttr)  </dd> 
<dt><b>--groupattr</b> <i>GROUPATTR [GROUPATTR ...]</i></dt> 
<dd>Specifies the attribute in the group entry to use to identify the DNs of group members (memberOfGroupAttr)  </dd> 
<dt><b>--allbackends</b> <i>{on,off}</i></dt> 
<dd>Specifies whether to search the local suffix for user entries on all available suffixes (memberOfAllBackends)  </dd> 
<dt><b>--skipnested</b> <i>{on,off}</i></dt> 
<dd>Specifies whether to skip nested groups or not (memberOfSkipNested)  </dd> 
<dt><b>--scope</b> <i>SCOPE [SCOPE ...]</i></dt> 
<dd>Specifies backends or multiple-nested suffixes for the MemberOf plug-in to work on (memberOfEntryScope)  </dd> 
<dt><b>--exclude</b> <i>EXCLUDE [EXCLUDE ...]</i></dt> 
<dd>Specifies backends or multiple-nested suffixes for the MemberOf plug-in to exclude (memberOfEntryScopeExcludeSubtree)  </dd> 
<dt><b>--autoaddoc</b> <i>AUTOADDOC</i></dt> 
<dd>If an entry does not have an object class that allows the memberOf attribute then the memberOf plugin will automatically add the object class listed in the memberOfAutoAddOC parameter  </dd> 
<dt><b>--deferredupdate</b> <i>{on,off}</i></dt> 
<dd>Specifies that the updates of the members are done after the completion of the update of the target group. In addition each update (group/members) uses its own transaction  </dd> 
<dt><b>--launchfixup</b> <i>{on,off}</i></dt> 
<dd>Specify that if the server disorderly shutdown (crash, kill,..) then at restart the memberof fixup task is launched automatically  </dd> 
<dt><b>--specific-group-oc</b> <i>SPECIFIC_GROUP_OC [SPECIFIC_GROUP_OC ...]</i></dt> 
<dd>Set objectclasses for the specific groups to include/exclude. Otherwise all other groups will be excluded. Note, this replaces all existing values. To add a new value, use the &quot;add-attr&quot; command. (memberOfSpecificGroupOC)  </dd> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to include. Otherwise all other groups will be excluded (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to exclude. Otherwise all other groups will be included. (memberOfExcludeSpecificGroupFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>add-attr'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry add-attr <br/> [-h] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>add-attr'</i></h2>
<dl> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to include. This adds to the existing values. Otherwise all other groups will be excluded (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Specifies a filter for groups to exclude. This adds to the existing values. Otherwise all other groups will be included (memberOfExcludeSpecificGroupFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>del-attr'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry del-attr <br/> [-h] <br/> [--specific-group-filter SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]] <br/> [--exclude-specific-group-filter EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>del-attr'</i></h2>
<dl> 
<dt><b>--specific-group-filter</b> <i>SPECIFIC_GROUP_FILTER [SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Removes a filter for groups to include. This removes the value from the existing values. (memberOfSpecificGroupFilter)  </dd> 
<dt><b>--exclude-specific-group-filter</b> <i>EXCLUDE_SPECIFIC_GROUP_FILTER [EXCLUDE_SPECIFIC_GROUP_FILTER ...]</i></dt> 
<dd>Removes a filter for groups to exclude. This removes the value from the existing values. (memberOfExcludeSpecificGroupFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry show [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>config-entry</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof config-entry delete [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>fixup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof fixup [-h] [-f FILTER] <br/> [--wait] <br/> [--timeout TIMEOUT] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Base DN that contains entries to fix up  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>fixup'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Filter for entries to fix up. If omitted, all entries with objectclass inetuser/inetadmin/nsmemberof under the specified base will have their memberOf attribute regenerated.  </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for the task to finish, this could take a long time  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Sets the task timeout. Default is 0 (no timeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>fixup-status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin memberof fixup-status <br/> [-h] [--dn DN] [--show-log] [--watch]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>memberof</i> <i>fixup-status'</i></h2>
<dl> 
<dt><b>--dn</b> <i>DN</i></dt> 
<dd>The task entry's DN  </dd> 
<dt><b>--show-log</b></dt> 
<dd>Display the task log  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the task's status and wait for it to finish  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember [-h] <br/> {show,enable,disable,status,list,definition,fixup,fixup-status,abort-fixup} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin automember'</i></h2>
<dl> 
<dt><b>dsconf plugin automember</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin automember</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin automember</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin automember</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin automember</b> <i>list</i></dt> 
<dd>List Automembership definitions or regex rules.</dd> 
<dt><b>dsconf plugin automember</b> <i>definition</i></dt> 
<dd>Manage Automembership definition.</dd> 
<dt><b>dsconf plugin automember</b> <i>fixup</i></dt> 
<dd>Run a rebuild membership task.</dd> 
<dt><b>dsconf plugin automember</b> <i>fixup-status</i></dt> 
<dd>Check the status of a fix-up task</dd> 
<dt><b>dsconf plugin automember</b> <i>abort-fixup</i></dt> 
<dd>Abort the rebuild membership task.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember list [-h] <br/> {definitions,regexes} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin automember list'</i></h2>
<dl> 
<dt><b>dsconf plugin automember list</b> <i>definitions</i></dt> 
<dd>Lists Automembership definitions.</dd> 
<dt><b>dsconf plugin automember list</b> <i>regexes</i></dt> 
<dd>List Automembership regex rules.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>list</i> <i>definitions'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember list definitions [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>list</i> <i>regexes'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember list regexes [-h] DEFNAME</p>

<dl> 
<dt><b>DEFNAME</b></dt> 
<dd>The definition entry CN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition <br/> [-h] DEFNAME {add,set,delete,show,regex} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin automember definition'</i></h2>
<dl> 
<dt><b>dsconf plugin automember definition</b> <i>add</i></dt> 
<dd>Creates Automembership definition.</dd> 
<dt><b>dsconf plugin automember definition</b> <i>set</i></dt> 
<dd>Edits Automembership definition.</dd> 
<dt><b>dsconf plugin automember definition</b> <i>delete</i></dt> 
<dd>Removes Automembership definition.</dd> 
<dt><b>dsconf plugin automember definition</b> <i>show</i></dt> 
<dd>Displays Automembership definition.</dd> 
<dt><b>dsconf plugin automember definition</b> <i>regex</i></dt> 
<dd>Manage Automembership regex rules.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME add <br/> [-h] --grouping-attr GROUPING_ATTR [--default-group DEFAULT_GROUP] <br/> --scope SCOPE --filter FILTER</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>add'</i></h2>
<dl> 
<dt><b>--grouping-attr</b> <i>GROUPING_ATTR</i></dt> 
<dd>Specifies the name of the member attribute in the group entry and the attribute in the object entry that supplies the member attribute value, in the format group_member_attr:entry_attr (autoMemberGroupingAttr)  </dd> 
<dt><b>--default-group</b> <i>DEFAULT_GROUP</i></dt> 
<dd>Sets default or fallback group to add the entry to as a member attribute in group entry (autoMemberDefaultGroup)  </dd> 
<dt><b>--scope</b> <i>SCOPE</i></dt> 
<dd>Sets the subtree DN to search for entries (autoMemberScope)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets a standard LDAP search filter to use to search for matching entries (autoMemberFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME set <br/> [-h] --grouping-attr GROUPING_ATTR [--default-group DEFAULT_GROUP] <br/> --scope SCOPE --filter FILTER</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>set'</i></h2>
<dl> 
<dt><b>--grouping-attr</b> <i>GROUPING_ATTR</i></dt> 
<dd>Specifies the name of the member attribute in the group entry and the attribute in the object entry that supplies the member attribute value, in the format group_member_attr:entry_attr (autoMemberGroupingAttr)  </dd> 
<dt><b>--default-group</b> <i>DEFAULT_GROUP</i></dt> 
<dd>Sets default or fallback group to add the entry to as a member attribute in group entry (autoMemberDefaultGroup)  </dd> 
<dt><b>--scope</b> <i>SCOPE</i></dt> 
<dd>Sets the subtree DN to search for entries (autoMemberScope)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets a standard LDAP search filter to use to search for matching entries (autoMemberFilter)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME delete <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME show <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME regex <br/> [-h] REGEXNAME {add,set,delete,show} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin automember definition regex'</i></h2>
<dl> 
<dt><b>dsconf plugin automember definition regex</b> <i>add</i></dt> 
<dd>Creates Automembership regex.</dd> 
<dt><b>dsconf plugin automember definition regex</b> <i>set</i></dt> 
<dd>Edits Automembership regex.</dd> 
<dt><b>dsconf plugin automember definition regex</b> <i>delete</i></dt> 
<dd>Removes Automembership regex.</dd> 
<dt><b>dsconf plugin automember definition regex</b> <i>show</i></dt> 
<dd>Displays Automembership regex.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME regex REGEXNAME add <br/> [-h] [--exclusive EXCLUSIVE [EXCLUSIVE ...]] <br/> [--inclusive INCLUSIVE [INCLUSIVE ...]] --target-group TARGET_GROUP</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex</i> <i>add'</i></h2>
<dl> 
<dt><b>--exclusive</b> <i>EXCLUSIVE [EXCLUSIVE ...]</i></dt> 
<dd>Sets a single regular expression to use to identify entries to exclude (autoMemberExclusiveRegex)  </dd> 
<dt><b>--inclusive</b> <i>INCLUSIVE [INCLUSIVE ...]</i></dt> 
<dd>Sets a single regular expression to use to identify entries to include (autoMemberInclusiveRegex)  </dd> 
<dt><b>--target-group</b> <i>TARGET_GROUP</i></dt> 
<dd>Sets which group to add the entry to as a member, if it meets the regular expression conditions (autoMemberTargetGroup)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME regex REGEXNAME set <br/> [-h] [--exclusive EXCLUSIVE [EXCLUSIVE ...]] <br/> [--inclusive INCLUSIVE [INCLUSIVE ...]] --target-group TARGET_GROUP</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex</i> <i>set'</i></h2>
<dl> 
<dt><b>--exclusive</b> <i>EXCLUSIVE [EXCLUSIVE ...]</i></dt> 
<dd>Sets a single regular expression to use to identify entries to exclude (autoMemberExclusiveRegex)  </dd> 
<dt><b>--inclusive</b> <i>INCLUSIVE [INCLUSIVE ...]</i></dt> 
<dd>Sets a single regular expression to use to identify entries to include (autoMemberInclusiveRegex)  </dd> 
<dt><b>--target-group</b> <i>TARGET_GROUP</i></dt> 
<dd>Sets which group to add the entry to as a member, if it meets the regular expression conditions (autoMemberTargetGroup)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME regex REGEXNAME delete <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>definition</i> <i>regex</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember definition DEFNAME regex REGEXNAME show <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>fixup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember fixup [-h] -f FILTER <br/> -s {sub,base,one} <br/> [--cleanup] [--wait] <br/> [--timeout TIMEOUT] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Base DN that contains entries to fix up  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>fixup'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets the LDAP filter for entries to fix up  </dd> 
<dt><b>-s</b> <i>{sub,base,one}</i>, <b>--scope</b> <i>{sub,base,one}</i></dt> 
<dd>Sets the LDAP search scope for entries to fix up  </dd> 
<dt><b>--cleanup</b></dt> 
<dd>Clean up previous group memberships before rebuilding  </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for the task to finish, this could take a long time  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the fixup task. Default is 0 (no timeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>fixup-status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember fixup-status <br/> [-h] [--dn DN] [--show-log] [--watch]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>fixup-status'</i></h2>
<dl> 
<dt><b>--dn</b> <i>DN</i></dt> 
<dd>The task entry's DN  </dd> 
<dt><b>--show-log</b></dt> 
<dd>Display the task log  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the task's status and wait for it to finish  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>abort-fixup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin automember abort-fixup <br/> [-h] [--timeout TIMEOUT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>automember</i> <i>abort-fixup'</i></h2>
<dl> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the abort task. Default is 0 (no timeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity'</i></h2>
<p>usage: dsconf instance [-v] [-j] plugin referential-integrity <br/> [-h] {show,enable,disable,status,set,config-entry} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin referential-integrity'</i></h2>
<dl> 
<dt><b>dsconf plugin referential-integrity</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin referential-integrity</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin referential-integrity</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin referential-integrity</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin referential-integrity</b> <i>set</i></dt> 
<dd>Edit the plugin settings</dd> 
<dt><b>dsconf plugin referential-integrity</b> <i>config-entry</i></dt> 
<dd>Manage the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity set <br/> [-h] [--update-delay UPDATE_DELAY] <br/> [--membership-attr MEMBERSHIP_ATTR [MEMBERSHIP_ATTR ...]] <br/> [--entry-scope ENTRY_SCOPE] [--exclude-entry-scope EXCLUDE_ENTRY_SCOPE] <br/> [--container-scope CONTAINER_SCOPE] [--log-file LOG_FILE] <br/> [--config-entry CONFIG_ENTRY]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>set'</i></h2>
<dl> 
<dt><b>--update-delay</b> <i>UPDATE_DELAY</i></dt> 
<dd>Sets the update interval. Special values: 0 - The check is performed immediately, -1 - No check is performed (referint-update-delay)  </dd> 
<dt><b>--membership-attr</b> <i>MEMBERSHIP_ATTR [MEMBERSHIP_ATTR ...]</i></dt> 
<dd>Specifies attributes to check for and update (referint-membership-attr)  </dd> 
<dt><b>--entry-scope</b> <i>ENTRY_SCOPE</i></dt> 
<dd>Defines the subtree in which the plug-in looks for the delete or rename operations of a user entry (nsslapd-pluginEntryScope)  </dd> 
<dt><b>--exclude-entry-scope</b> <i>EXCLUDE_ENTRY_SCOPE</i></dt> 
<dd>Defines the subtree in which the plug-in ignores any operations for deleting or renaming a user (nsslapd-pluginExcludeEntryScope)  </dd> 
<dt><b>--container-scope</b> <i>CONTAINER_SCOPE</i></dt> 
<dd>Specifies which branch the plug-in searches for the groups to which the user belongs. It only updates groups that are under the specified container branch, and leaves all other groups not updated (nsslapd-pluginContainerScope)  </dd> 
<dt><b>--log-file</b> <i>LOG_FILE</i></dt> 
<dd>Specifies a path to the Referential integrity logfile.For example: /var/log/dirsrv/slapd-YOUR_INSTANCE/referint  </dd> 
<dt><b>--config-entry</b> <i>CONFIG_ENTRY</i></dt> 
<dd>The value to set as nsslapd-pluginConfigArea  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity config-entry <br/> [-h] {add,set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin referential-integrity config-entry'</i></h2>
<dl> 
<dt><b>dsconf plugin referential-integrity config-entry</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin referential-integrity config-entry</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin referential-integrity config-entry</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin referential-integrity config-entry</b> <i>delete</i></dt> 
<dd>Delete the config entry and remove the reference in the plugin entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity config-entry add <br/> [-h] [--update-delay UPDATE_DELAY] <br/> [--membership-attr MEMBERSHIP_ATTR [MEMBERSHIP_ATTR ...]] <br/> [--entry-scope ENTRY_SCOPE] [--exclude-entry-scope EXCLUDE_ENTRY_SCOPE] <br/> [--container-scope CONTAINER_SCOPE] [--log-file LOG_FILE] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry</i> <i>add'</i></h2>
<dl> 
<dt><b>--update-delay</b> <i>UPDATE_DELAY</i></dt> 
<dd>Sets the update interval. Special values: 0 - The check is performed immediately, -1 - No check is performed (referint-update-delay)  </dd> 
<dt><b>--membership-attr</b> <i>MEMBERSHIP_ATTR [MEMBERSHIP_ATTR ...]</i></dt> 
<dd>Specifies attributes to check for and update (referint-membership-attr)  </dd> 
<dt><b>--entry-scope</b> <i>ENTRY_SCOPE</i></dt> 
<dd>Defines the subtree in which the plug-in looks for the delete or rename operations of a user entry (nsslapd-pluginEntryScope)  </dd> 
<dt><b>--exclude-entry-scope</b> <i>EXCLUDE_ENTRY_SCOPE</i></dt> 
<dd>Defines the subtree in which the plug-in ignores any operations for deleting or renaming a user (nsslapd-pluginExcludeEntryScope)  </dd> 
<dt><b>--container-scope</b> <i>CONTAINER_SCOPE</i></dt> 
<dd>Specifies which branch the plug-in searches for the groups to which the user belongs. It only updates groups that are under the specified container branch, and leaves all other groups not updated (nsslapd-pluginContainerScope)  </dd> 
<dt><b>--log-file</b> <i>LOG_FILE</i></dt> 
<dd>Specifies a path to the Referential integrity logfile.For example: /var/log/dirsrv/slapd-YOUR_INSTANCE/referint  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity config-entry set <br/> [-h] [--update-delay UPDATE_DELAY] <br/> [--membership-attr MEMBERSHIP_ATTR [MEMBERSHIP_ATTR ...]] <br/> [--entry-scope ENTRY_SCOPE] [--exclude-entry-scope EXCLUDE_ENTRY_SCOPE] <br/> [--container-scope CONTAINER_SCOPE] [--log-file LOG_FILE] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry</i> <i>set'</i></h2>
<dl> 
<dt><b>--update-delay</b> <i>UPDATE_DELAY</i></dt> 
<dd>Sets the update interval. Special values: 0 - The check is performed immediately, -1 - No check is performed (referint-update-delay)  </dd> 
<dt><b>--membership-attr</b> <i>MEMBERSHIP_ATTR [MEMBERSHIP_ATTR ...]</i></dt> 
<dd>Specifies attributes to check for and update (referint-membership-attr)  </dd> 
<dt><b>--entry-scope</b> <i>ENTRY_SCOPE</i></dt> 
<dd>Defines the subtree in which the plug-in looks for the delete or rename operations of a user entry (nsslapd-pluginEntryScope)  </dd> 
<dt><b>--exclude-entry-scope</b> <i>EXCLUDE_ENTRY_SCOPE</i></dt> 
<dd>Defines the subtree in which the plug-in ignores any operations for deleting or renaming a user (nsslapd-pluginExcludeEntryScope)  </dd> 
<dt><b>--container-scope</b> <i>CONTAINER_SCOPE</i></dt> 
<dd>Specifies which branch the plug-in searches for the groups to which the user belongs. It only updates groups that are under the specified container branch, and leaves all other groups not updated (nsslapd-pluginContainerScope)  </dd> 
<dt><b>--log-file</b> <i>LOG_FILE</i></dt> 
<dd>Specifies a path to the Referential integrity logfile.For example: /var/log/dirsrv/slapd-YOUR_INSTANCE/referint  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity config-entry show <br/> [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>referential-integrity</i> <i>config-entry</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin referential-integrity config-entry delete <br/> [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The config entry full DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>root-dn'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin root-dn [-h] <br/> {show,enable,disable,status,set} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin root-dn'</i></h2>
<dl> 
<dt><b>dsconf plugin root-dn</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin root-dn</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin root-dn</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin root-dn</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin root-dn</b> <i>set</i></dt> 
<dd>Edit the plugin settings  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>root-dn</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin root-dn show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>root-dn</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin root-dn enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>root-dn</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin root-dn disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>root-dn</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin root-dn status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>root-dn</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin root-dn set [-h] <br/> [--allow-host ALLOW_HOST [ALLOW_HOST ...]] <br/> [--deny-host DENY_HOST [DENY_HOST ...]] <br/> [--allow-ip ALLOW_IP [ALLOW_IP ...]] <br/> [--deny-ip DENY_IP [DENY_IP ...]] <br/> [--open-time OPEN_TIME] <br/> [--close-time CLOSE_TIME] <br/> [--days-allowed DAYS_ALLOWED]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>root-dn</i> <i>set'</i></h2>
<dl> 
<dt><b>--allow-host</b> <i>ALLOW_HOST [ALLOW_HOST ...]</i></dt> 
<dd>Sets what hosts, by fully-qualified domain name, the root user is allowed to use to access Directory Server. Any hosts not listed are implicitly denied (rootdn-allow-host)  </dd> 
<dt><b>--deny-host</b> <i>DENY_HOST [DENY_HOST ...]</i></dt> 
<dd>Sets what hosts, by fully-qualified domain name, the root user is not allowed to use to access Directory Server. Any hosts not listed are implicitly allowed (rootdn-deny-host). If a host address is listed in both the rootdn-allow-host and rootdn-deny-host attributes, it is denied access.  </dd> 
<dt><b>--allow-ip</b> <i>ALLOW_IP [ALLOW_IP ...]</i></dt> 
<dd>Sets what IP addresses, either IPv4 or IPv6, for machines the root user is allowed to use to access Directory Server. Any IP addresses not listed are implicitly denied (rootdn-allow-ip)  </dd> 
<dt><b>--deny-ip</b> <i>DENY_IP [DENY_IP ...]</i></dt> 
<dd>Sets what IP addresses, either IPv4 or IPv6, for machines the root user is not allowed to use to access Directory Server. Any IP addresses not listed are implicitly allowed (rootdn-deny-ip). If an IP address is listed in both the rootdn-allow-ip and rootdn-deny-ip attributes, it is denied access.  </dd> 
<dt><b>--open-time</b> <i>OPEN_TIME</i></dt> 
<dd>Sets part of a time period or range when the root user is allowed to access Directory Server. This sets when the time-based access begins (rootdn-open- time)  </dd> 
<dt><b>--close-time</b> <i>CLOSE_TIME</i></dt> 
<dd>Sets part of a time period or range when the root user is allowed to access Directory Server. This sets when the time-based access ends (rootdn-close- time)  </dd> 
<dt><b>--days-allowed</b> <i>DAYS_ALLOWED</i></dt> 
<dd>Sets a comma-separated list of what days the root user is allowed to use to access Directory Server. Any days listed are implicitly denied (rootdn-days- allowed)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn [-h] <br/> {show,enable,disable,status,global,cleanup} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin usn'</i></h2>
<dl> 
<dt><b>dsconf plugin usn</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin usn</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin usn</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin usn</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin usn</b> <i>global</i></dt> 
<dd>Get or manage global USN mode (nsslapd-entryusn-global)</dd> 
<dt><b>dsconf plugin usn</b> <i>cleanup</i></dt> 
<dd>Runs the USN tombstone cleanup task  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>global'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn global [-h] {on,off} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin usn global'</i></h2>
<dl> 
<dt><b>dsconf plugin usn global</b> <i>on</i></dt> 
<dd>Enables USN global mode</dd> 
<dt><b>dsconf plugin usn global</b> <i>off</i></dt> 
<dd>Disables USN global mode  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>global</i> <i>on'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn global on [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>global</i> <i>off'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn global off [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>cleanup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin usn cleanup [-h] (-s SUFFIX | <br/> -n BACKEND) [-m MAX_USN] <br/> [--timeout TIMEOUT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>usn</i> <i>cleanup'</i></h2>
<dl> 
<dt><b>-s</b> <i>SUFFIX</i>, <b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the suffix or subtree in Directory Server to run the cleanup operation against. If the suffix is not specified, then the back end must be specified (suffix).  </dd> 
<dt><b>-n</b> <i>BACKEND</i>, <b>--backend</b> <i>BACKEND</i></dt> 
<dd>Sets the Directory Server instance back end, or database, to run the cleanup operation against. If the back end is not specified, then the suffix must be specified. Backend instance in which USN tombstone entries (backend)  </dd> 
<dt><b>-m</b> <i>MAX_USN</i>, <b>--max-usn</b> <i>MAX_USN</i></dt> 
<dd>Sets the highest USN value to delete when removing tombstone entries (max_usn_to_delete)  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Sets the cleanup task timeout. Default is 120 seconds,  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy [-h] <br/> {show,enable,disable,status,set,config-entry} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin account-policy'</i></h2>
<dl> 
<dt><b>dsconf plugin account-policy</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin account-policy</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin account-policy</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin account-policy</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin account-policy</b> <i>set</i></dt> 
<dd>Edit the plugin settings</dd> 
<dt><b>dsconf plugin account-policy</b> <i>config-entry</i></dt> 
<dd>Manage the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy set [-h] <br/> [--config-entry CONFIG_ENTRY]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>set'</i></h2>
<dl> 
<dt><b>--config-entry</b> <i>CONFIG_ENTRY</i></dt> 
<dd>Sets the nsslapd-pluginarg0 attribute  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy config-entry <br/> [-h] {add,set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin account-policy config-entry'</i></h2>
<dl> 
<dt><b>dsconf plugin account-policy config-entry</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin account-policy config-entry</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin account-policy config-entry</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin account-policy config-entry</b> <i>delete</i></dt> 
<dd>Delete the config entry and remove the reference in the plugin entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy config-entry add <br/> [-h] [--always-record-login {yes,no}] [--alt-state-attr ALT_STATE_ATTR] <br/> [--always-record-login-attr ALWAYS_RECORD_LOGIN_ATTR] <br/> [--limit-attr LIMIT_ATTR] [--spec-attr SPEC_ATTR] <br/> [--state-attr STATE_ATTR] [--login-history-size LOGIN_HISTORY_SIZE] <br/> [--check-all-state-attrs {yes,no}] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The full DN of the config entry  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry</i> <i>add'</i></h2>
<dl> 
<dt><b>--always-record-login</b> <i>{yes,no}</i></dt> 
<dd>Sets that every entry records its last login time (alwaysRecordLogin)  </dd> 
<dt><b>--alt-state-attr</b> <i>ALT_STATE_ATTR</i></dt> 
<dd>Provides a backup attribute for the server to reference to evaluate the expiration time (altStateAttrName)  </dd> 
<dt><b>--always-record-login-attr</b> <i>ALWAYS_RECORD_LOGIN_ATTR</i></dt> 
<dd>Specifies the attribute to store the time of the last successful login in this attribute in the users directory entry (alwaysRecordLoginAttr)  </dd> 
<dt><b>--limit-attr</b> <i>LIMIT_ATTR</i></dt> 
<dd>Specifies the attribute within the policy to use for the account inactivation limit (limitAttrName)  </dd> 
<dt><b>--spec-attr</b> <i>SPEC_ATTR</i></dt> 
<dd>Specifies the attribute to identify which entries are account policy configuration entries (specAttrName)  </dd> 
<dt><b>--state-attr</b> <i>STATE_ATTR</i></dt> 
<dd>Specifies the primary time attribute used to evaluate an account policy (stateAttrName)  </dd> 
<dt><b>--login-history-size</b> <i>LOGIN_HISTORY_SIZE</i></dt> 
<dd>Specifies the number of login timestamps to store (lastLoginHistorySize)  </dd> 
<dt><b>--check-all-state-attrs</b> <i>{yes,no}</i></dt> 
<dd>Check both state and alternate state attributes for account state  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy config-entry set <br/> [-h] [--always-record-login {yes,no}] [--alt-state-attr ALT_STATE_ATTR] <br/> [--always-record-login-attr ALWAYS_RECORD_LOGIN_ATTR] <br/> [--limit-attr LIMIT_ATTR] [--spec-attr SPEC_ATTR] <br/> [--state-attr STATE_ATTR] [--login-history-size LOGIN_HISTORY_SIZE] <br/> [--check-all-state-attrs {yes,no}] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The full DN of the config entry  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry</i> <i>set'</i></h2>
<dl> 
<dt><b>--always-record-login</b> <i>{yes,no}</i></dt> 
<dd>Sets that every entry records its last login time (alwaysRecordLogin)  </dd> 
<dt><b>--alt-state-attr</b> <i>ALT_STATE_ATTR</i></dt> 
<dd>Provides a backup attribute for the server to reference to evaluate the expiration time (altStateAttrName)  </dd> 
<dt><b>--always-record-login-attr</b> <i>ALWAYS_RECORD_LOGIN_ATTR</i></dt> 
<dd>Specifies the attribute to store the time of the last successful login in this attribute in the users directory entry (alwaysRecordLoginAttr)  </dd> 
<dt><b>--limit-attr</b> <i>LIMIT_ATTR</i></dt> 
<dd>Specifies the attribute within the policy to use for the account inactivation limit (limitAttrName)  </dd> 
<dt><b>--spec-attr</b> <i>SPEC_ATTR</i></dt> 
<dd>Specifies the attribute to identify which entries are account policy configuration entries (specAttrName)  </dd> 
<dt><b>--state-attr</b> <i>STATE_ATTR</i></dt> 
<dd>Specifies the primary time attribute used to evaluate an account policy (stateAttrName)  </dd> 
<dt><b>--login-history-size</b> <i>LOGIN_HISTORY_SIZE</i></dt> 
<dd>Specifies the number of login timestamps to store (lastLoginHistorySize)  </dd> 
<dt><b>--check-all-state-attrs</b> <i>{yes,no}</i></dt> 
<dd>Check both state and alternate state attributes for account state  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy config-entry show <br/> [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The full DN of the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>account-policy</i> <i>config-entry</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin account-policy config-entry delete <br/> [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The full DN of the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq [-h] <br/> {list,add,set,show,delete,enable,disable,status} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin attr-uniq'</i></h2>
<dl> 
<dt><b>dsconf plugin attr-uniq</b> <i>list</i></dt> 
<dd>Lists available plugin configs</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>delete</i></dt> 
<dd>Delete the config entry</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>enable</i></dt> 
<dd>enable plugin</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>disable</i></dt> 
<dd>disable plugin</dd> 
<dt><b>dsconf plugin attr-uniq</b> <i>status</i></dt> 
<dd>display plugin status  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq add [-h] <br/> [--enabled {on,off}] <br/> [--attr-name ATTR_NAME [ATTR_NAME ...]] <br/> [--subtree SUBTREE [SUBTREE ...]] <br/> [--exclude-subtree EXCLUDE_SUBTREE [EXCLUDE_SUBTREE ...]] <br/> [--across-all-subtrees {on,off}] <br/> [--top-entry-oc TOP_ENTRY_OC] <br/> [--subtree-entries-oc SUBTREE_ENTRIES_OC] <br/> NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record. (cn) You can use any string, but &quot;attribute_name Attribute Uniqueness&quot; is recommended.  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>add'</i></h2>
<dl> 
<dt><b>--enabled</b> <i>{on,off}</i></dt> 
<dd>Identifies whether or not the config is enabled.  </dd> 
<dt><b>--attr-name</b> <i>ATTR_NAME [ATTR_NAME ...]</i></dt> 
<dd>Sets the name of the attribute whose values must be unique. This attribute is multi-valued. (uniqueness-attribute-name)  </dd> 
<dt><b>--subtree</b> <i>SUBTREE [SUBTREE ...]</i></dt> 
<dd>Sets the DN under which the plug-in checks for uniqueness of the attributes value. This attribute is multi-valued (uniqueness-subtrees)  </dd> 
<dt><b>--exclude-subtree</b> <i>EXCLUDE_SUBTREE [EXCLUDE_SUBTREE ...]</i></dt> 
<dd>Sets subtrees that should be excluded from attribute uniqueness checks. This attribute is multi-valued (uniqueness-exclude-subtrees)  </dd> 
<dt><b>--across-all-subtrees</b> <i>{on,off}</i></dt> 
<dd>If enabled (on), the plug-in checks that the attribute is unique across all subtrees set. If you set the attribute to off, uniqueness is only enforced within the subtree of the updated entry (uniqueness-across-all-subtrees)  </dd> 
<dt><b>--top-entry-oc</b> <i>TOP_ENTRY_OC</i></dt> 
<dd>Verifies that the value of the attribute set in uniqueness-attribute-name is unique in this subtree (uniqueness-top-entry-oc)  </dd> 
<dt><b>--subtree-entries-oc</b> <i>SUBTREE_ENTRIES_OC</i></dt> 
<dd>Verifies if an attribute is unique, if the entry contains the object class set in this parameter (uniqueness-subtree-entries-oc)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq set [-h] <br/> [--enabled {on,off}] <br/> [--attr-name ATTR_NAME [ATTR_NAME ...]] <br/> [--subtree SUBTREE [SUBTREE ...]] <br/> [--exclude-subtree EXCLUDE_SUBTREE [EXCLUDE_SUBTREE ...]] <br/> [--across-all-subtrees {on,off}] <br/> [--top-entry-oc TOP_ENTRY_OC] <br/> [--subtree-entries-oc SUBTREE_ENTRIES_OC] <br/> NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record. (cn) You can use any string, but &quot;attribute_name Attribute Uniqueness&quot; is recommended.  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>set'</i></h2>
<dl> 
<dt><b>--enabled</b> <i>{on,off}</i></dt> 
<dd>Identifies whether or not the config is enabled.  </dd> 
<dt><b>--attr-name</b> <i>ATTR_NAME [ATTR_NAME ...]</i></dt> 
<dd>Sets the name of the attribute whose values must be unique. This attribute is multi-valued. (uniqueness-attribute-name)  </dd> 
<dt><b>--subtree</b> <i>SUBTREE [SUBTREE ...]</i></dt> 
<dd>Sets the DN under which the plug-in checks for uniqueness of the attributes value. This attribute is multi-valued (uniqueness-subtrees)  </dd> 
<dt><b>--exclude-subtree</b> <i>EXCLUDE_SUBTREE [EXCLUDE_SUBTREE ...]</i></dt> 
<dd>Sets subtrees that should be excluded from attribute uniqueness checks. This attribute is multi-valued (uniqueness-exclude-subtrees)  </dd> 
<dt><b>--across-all-subtrees</b> <i>{on,off}</i></dt> 
<dd>If enabled (on), the plug-in checks that the attribute is unique across all subtrees set. If you set the attribute to off, uniqueness is only enforced within the subtree of the updated entry (uniqueness-across-all-subtrees)  </dd> 
<dt><b>--top-entry-oc</b> <i>TOP_ENTRY_OC</i></dt> 
<dd>Verifies that the value of the attribute set in uniqueness-attribute-name is unique in this subtree (uniqueness-top-entry-oc)  </dd> 
<dt><b>--subtree-entries-oc</b> <i>SUBTREE_ENTRIES_OC</i></dt> 
<dd>Verifies if an attribute is unique, if the entry contains the object class set in this parameter (uniqueness-subtree-entries-oc)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq show [-h] NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq delete [-h] NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq enable [-h] NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq disable [-h] NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>attr-uniq</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin attr-uniq status [-h] NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the plug-in configuration record  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna [-h] <br/> {show,enable,disable,status,list,config} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin dna'</i></h2>
<dl> 
<dt><b>dsconf plugin dna</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin dna</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin dna</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin dna</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin dna</b> <i>list</i></dt> 
<dd>List available plugin configs</dd> 
<dt><b>dsconf plugin dna</b> <i>config</i></dt> 
<dd>Manage plugin configs  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna list [-h] <br/> {configs,shared-configs} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin dna list'</i></h2>
<dl> 
<dt><b>dsconf plugin dna list</b> <i>configs</i></dt> 
<dd>List main DNA plugin config entries</dd> 
<dt><b>dsconf plugin dna list</b> <i>shared-configs</i></dt> 
<dd>List DNA plugin shared config entries  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>list</i> <i>configs'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna list configs [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>list</i> <i>shared-configs'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna list shared-configs [-h] BASEDN</p>

<dl> 
<dt><b>BASEDN</b></dt> 
<dd>The search DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config [-h] <br/> NAME <br/> {add,set,show,delete,shared-config-entry} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin dna config'</i></h2>
<dl> 
<dt><b>dsconf plugin dna config</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin dna config</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin dna config</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin dna config</b> <i>delete</i></dt> 
<dd>Delete the config entry</dd> 
<dt><b>dsconf plugin dna config</b> <i>shared-config-entry</i></dt> 
<dd>Manage the shared config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME add <br/> [-h] [--type TYPE [TYPE ...]] [--prefix PREFIX] <br/> [--next-value NEXT_VALUE] [--max-value MAX_VALUE] [--interval INTERVAL] <br/> [--magic-regen MAGIC_REGEN] [--filter FILTER] [--scope SCOPE] <br/> [--remote-bind-dn REMOTE_BIND_DN] [--remote-bind-cred REMOTE_BIND_CRED] <br/> [--shared-config-entry SHARED_CONFIG_ENTRY] [--threshold THRESHOLD] <br/> [--next-range NEXT_RANGE] <br/> [--range-request-timeout RANGE_REQUEST_TIMEOUT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>add'</i></h2>
<dl> 
<dt><b>--type</b> <i>TYPE [TYPE ...]</i></dt> 
<dd>Sets which attributes have unique numbers being generated for them (dnaType)  </dd> 
<dt><b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Defines a prefix that can be prepended to the generated number values for the attribute (dnaPrefix)  </dd> 
<dt><b>--next-value</b> <i>NEXT_VALUE</i></dt> 
<dd>Sets the next available number which can be assigned (dnaNextValue)  </dd> 
<dt><b>--max-value</b> <i>MAX_VALUE</i></dt> 
<dd>Sets the maximum value that can be assigned for the range (dnaMaxValue)  </dd> 
<dt><b>--interval</b> <i>INTERVAL</i></dt> 
<dd>Sets an interval to use to increment through numbers in a range (dnaInterval)  </dd> 
<dt><b>--magic-regen</b> <i>MAGIC_REGEN</i></dt> 
<dd>Sets a user-defined value that instructs the plug-in to assign a new value for the entry (dnaMagicRegen)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets an LDAP filter to use to search for and identify the entries to which to apply the distributed numeric assignment range (dnaFilter)  </dd> 
<dt><b>--scope</b> <i>SCOPE</i></dt> 
<dd>Sets the base DN to search for entries to which to apply the distributed numeric assignment (dnaScope)  </dd> 
<dt><b>--remote-bind-dn</b> <i>REMOTE_BIND_DN</i></dt> 
<dd>Specifies the Replication Manager DN (dnaRemoteBindDN)  </dd> 
<dt><b>--remote-bind-cred</b> <i>REMOTE_BIND_CRED</i></dt> 
<dd>Specifies the Replication Manager's password (dnaRemoteBindCred)  </dd> 
<dt><b>--shared-config-entry</b> <i>SHARED_CONFIG_ENTRY</i></dt> 
<dd>Defines a shared identity that the servers can use to transfer ranges to one another (dnaSharedCfgDN)  </dd> 
<dt><b>--threshold</b> <i>THRESHOLD</i></dt> 
<dd>Sets a threshold of remaining available numbers in the range. When the server hits the threshold, it sends a request for a new range (dnaThreshold)  </dd> 
<dt><b>--next-range</b> <i>NEXT_RANGE</i></dt> 
<dd>Defines the next range to use when the current range is exhausted (dnaNextRange)  </dd> 
<dt><b>--range-request-timeout</b> <i>RANGE_REQUEST_TIMEOUT</i></dt> 
<dd>Sets a timeout period, in seconds, for range requests so that the server does not stall waiting on a new range from one server and can request a range from a new server (dnaRangeRequestTimeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME set <br/> [-h] [--type TYPE [TYPE ...]] [--prefix PREFIX] <br/> [--next-value NEXT_VALUE] [--max-value MAX_VALUE] [--interval INTERVAL] <br/> [--magic-regen MAGIC_REGEN] [--filter FILTER] [--scope SCOPE] <br/> [--remote-bind-dn REMOTE_BIND_DN] [--remote-bind-cred REMOTE_BIND_CRED] <br/> [--shared-config-entry SHARED_CONFIG_ENTRY] [--threshold THRESHOLD] <br/> [--next-range NEXT_RANGE] <br/> [--range-request-timeout RANGE_REQUEST_TIMEOUT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>set'</i></h2>
<dl> 
<dt><b>--type</b> <i>TYPE [TYPE ...]</i></dt> 
<dd>Sets which attributes have unique numbers being generated for them (dnaType)  </dd> 
<dt><b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Defines a prefix that can be prepended to the generated number values for the attribute (dnaPrefix)  </dd> 
<dt><b>--next-value</b> <i>NEXT_VALUE</i></dt> 
<dd>Sets the next available number which can be assigned (dnaNextValue)  </dd> 
<dt><b>--max-value</b> <i>MAX_VALUE</i></dt> 
<dd>Sets the maximum value that can be assigned for the range (dnaMaxValue)  </dd> 
<dt><b>--interval</b> <i>INTERVAL</i></dt> 
<dd>Sets an interval to use to increment through numbers in a range (dnaInterval)  </dd> 
<dt><b>--magic-regen</b> <i>MAGIC_REGEN</i></dt> 
<dd>Sets a user-defined value that instructs the plug-in to assign a new value for the entry (dnaMagicRegen)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets an LDAP filter to use to search for and identify the entries to which to apply the distributed numeric assignment range (dnaFilter)  </dd> 
<dt><b>--scope</b> <i>SCOPE</i></dt> 
<dd>Sets the base DN to search for entries to which to apply the distributed numeric assignment (dnaScope)  </dd> 
<dt><b>--remote-bind-dn</b> <i>REMOTE_BIND_DN</i></dt> 
<dd>Specifies the Replication Manager DN (dnaRemoteBindDN)  </dd> 
<dt><b>--remote-bind-cred</b> <i>REMOTE_BIND_CRED</i></dt> 
<dd>Specifies the Replication Manager's password (dnaRemoteBindCred)  </dd> 
<dt><b>--shared-config-entry</b> <i>SHARED_CONFIG_ENTRY</i></dt> 
<dd>Defines a shared identity that the servers can use to transfer ranges to one another (dnaSharedCfgDN)  </dd> 
<dt><b>--threshold</b> <i>THRESHOLD</i></dt> 
<dd>Sets a threshold of remaining available numbers in the range. When the server hits the threshold, it sends a request for a new range (dnaThreshold)  </dd> 
<dt><b>--next-range</b> <i>NEXT_RANGE</i></dt> 
<dd>Defines the next range to use when the current range is exhausted (dnaNextRange)  </dd> 
<dt><b>--range-request-timeout</b> <i>RANGE_REQUEST_TIMEOUT</i></dt> 
<dd>Sets a timeout period, in seconds, for range requests so that the server does not stall waiting on a new range from one server and can request a range from a new server (dnaRangeRequestTimeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME delete [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>shared-config-entry'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME shared-config-entry <br/> [-h] SHARED_CFG {set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin dna config shared-config-entry'</i></h2>
<dl> 
<dt><b>dsconf plugin dna config shared-config-entry</b> <i>set</i></dt> 
<dd>Edit the shared config entry</dd> 
<dt><b>dsconf plugin dna config shared-config-entry</b> <i>show</i></dt> 
<dd>Display the shared config entry</dd> 
<dt><b>dsconf plugin dna config shared-config-entry</b> <i>delete</i></dt> 
<dd>Delete the shared config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>shared-config-entry</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME shared-config-entry SHARED_CFG set <br/> [-h] [--remote-bind-method REMOTE_BIND_METHOD] <br/> [--remote-conn-protocol REMOTE_CONN_PROTOCOL]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>shared-config-entry</i> <i>set'</i></h2>
<dl> 
<dt><b>--remote-bind-method</b> <i>REMOTE_BIND_METHOD</i></dt> 
<dd>Specifies the remote bind method &quot;SIMPLE&quot;, &quot;SSL&quot; (for SSL client auth), &quot;SASL/GSSAPI&quot;, or &quot;SASL/DIGEST-MD5&quot; (dnaRemoteBindMethod)  </dd> 
<dt><b>--remote-conn-protocol</b> <i>REMOTE_CONN_PROTOCOL</i></dt> 
<dd>Specifies the remote connection protocol &quot;LDAP&quot;, or &quot;TLS&quot; (dnaRemoteConnProtocol)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>shared-config-entry</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME shared-config-entry SHARED_CFG show <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>dna</i> <i>config</i> <i>shared-config-entry</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin dna config NAME shared-config-entry SHARED_CFG delete <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth'</i></h2>
<p>usage: dsconf instance [-v] [-j] plugin ldap-pass-through-auth <br/> [-h] {show,enable,disable,status,list,add,modify,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin ldap-pass-through-auth'</i></h2>
<dl> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>list</i></dt> 
<dd>Lists LDAP URLs</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>add</i></dt> 
<dd>Add an LDAP url to the config entry</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>modify</i></dt> 
<dd>Edit the LDAP pass through config entry</dd> 
<dt><b>dsconf plugin ldap-pass-through-auth</b> <i>delete</i></dt> 
<dd>Delete a URL from the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth add [-h] URL</p>

<dl> 
<dt><b>URL</b></dt> 
<dd>The full LDAP URL in format &quot;ldap|ldaps://authDS/subtree maxconns,maxops,timeout,ldver,connlifetime,startTLS&quot;. If one optional parameter is specified the rest should be specified too  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>modify'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth modify <br/> [-h] OLD_URL NEW_URL</p>

<dl> 
<dt><b>OLD_URL</b></dt> 
<dd>The full LDAP URL you get from the &quot;list&quot; command  </dd> 
<dt><b>NEW_URL</b></dt> 
<dd>Sets the full LDAP URL in format &quot;ldap|ldaps://authDS/subtree maxconns,maxops,timeout,ldver,connlifetime,startTLS&quot;. If one optional parameter is specified the rest should be specified too.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>ldap-pass-through-auth</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin ldap-pass-through-auth delete [-h] URL</p>

<dl> 
<dt><b>URL</b></dt> 
<dd>The full LDAP URL you get from the &quot;list&quot; command  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr [-h] <br/> {show,enable,disable,status,fixup,fixup-status,list,config} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin linked-attr'</i></h2>
<dl> 
<dt><b>dsconf plugin linked-attr</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>fixup</i></dt> 
<dd>Run the fix-up task for linked attributes plugin</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>fixup-status</i></dt> 
<dd>Check the status of a fix-up task</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>list</i></dt> 
<dd>List available plugin configs</dd> 
<dt><b>dsconf plugin linked-attr</b> <i>config</i></dt> 
<dd>Manage plugin configs  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>fixup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr fixup [-h] [-l LINKDN] <br/> [--wait]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>fixup'</i></h2>
<dl> 
<dt><b>-l</b> <i>LINKDN</i>, <b>--linkdn</b> <i>LINKDN</i></dt> 
<dd>Sets the base DN that contains entries to fix up  </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for the task to finish, this could take a long time  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>fixup-status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr fixup-status <br/> [-h] [--dn DN] [--show-log] [--watch]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>fixup-status'</i></h2>
<dl> 
<dt><b>--dn</b> <i>DN</i></dt> 
<dd>The task entry's DN  </dd> 
<dt><b>--show-log</b></dt> 
<dd>Display the task log  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the task's status and wait for it to finish  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr config [-h] <br/> NAME <br/> {add,set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin linked-attr config'</i></h2>
<dl> 
<dt><b>dsconf plugin linked-attr config</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin linked-attr config</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin linked-attr config</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin linked-attr config</b> <i>delete</i></dt> 
<dd>Delete the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr config NAME add <br/> [-h] [--link-type LINK_TYPE] [--managed-type MANAGED_TYPE] <br/> [--link-scope LINK_SCOPE]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config</i> <i>add'</i></h2>
<dl> 
<dt><b>--link-type</b> <i>LINK_TYPE</i></dt> 
<dd>Sets the attribute that is managed manually by administrators (linkType)  </dd> 
<dt><b>--managed-type</b> <i>MANAGED_TYPE</i></dt> 
<dd>Sets the attribute that is created dynamically by the plugin (managedType)  </dd> 
<dt><b>--link-scope</b> <i>LINK_SCOPE</i></dt> 
<dd>Sets the scope that restricts the plugin to a specific part of the directory tree (linkScope)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr config NAME set <br/> [-h] [--link-type LINK_TYPE] [--managed-type MANAGED_TYPE] <br/> [--link-scope LINK_SCOPE]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config</i> <i>set'</i></h2>
<dl> 
<dt><b>--link-type</b> <i>LINK_TYPE</i></dt> 
<dd>Sets the attribute that is managed manually by administrators (linkType)  </dd> 
<dt><b>--managed-type</b> <i>MANAGED_TYPE</i></dt> 
<dd>Sets the attribute that is created dynamically by the plugin (managedType)  </dd> 
<dt><b>--link-scope</b> <i>LINK_SCOPE</i></dt> 
<dd>Sets the scope that restricts the plugin to a specific part of the directory tree (linkScope)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr config NAME show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>linked-attr</i> <i>config</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin linked-attr config NAME delete [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries [-h] <br/> {show,enable,disable,status,set,list,config,template} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin managed-entries'</i></h2>
<dl> 
<dt><b>dsconf plugin managed-entries</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>set</i></dt> 
<dd>Edit the plugin settings</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>list</i></dt> 
<dd>List Managed Entries Plugin configs and templates</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>config</i></dt> 
<dd>Handle Managed Entries Plugin configs</dd> 
<dt><b>dsconf plugin managed-entries</b> <i>template</i></dt> 
<dd>Handle Managed Entries Plugin templates  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries set <br/> [-h] [--config-area CONFIG_AREA]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>set'</i></h2>
<dl> 
<dt><b>--config-area</b> <i>CONFIG_AREA</i></dt> 
<dd>Sets the value of the nsslapd-pluginConfigArea attribute  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries list <br/> [-h] {configs,templates} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin managed-entries list'</i></h2>
<dl> 
<dt><b>dsconf plugin managed-entries list</b> <i>configs</i></dt> 
<dd>List Managed Entries Plugin configs (list config-area if specified in the main plugin entry)</dd> 
<dt><b>dsconf plugin managed-entries list</b> <i>templates</i></dt> 
<dd>List Managed Entries Plugin templates in the directory  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>list</i> <i>configs'</i></h2>
<p>usage: dsconf instance [-v] [-j] plugin managed-entries list configs [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>list</i> <i>templates'</i></h2>
<p>usage: dsconf instance [-v] [-j] plugin managed-entries list templates <br/> [-h] [BASEDN]</p>

<dl> 
<dt><b>BASEDN</b></dt> 
<dd>The base DN where to search the templates  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries config <br/> [-h] NAME {add,set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin managed-entries config'</i></h2>
<dl> 
<dt><b>dsconf plugin managed-entries config</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin managed-entries config</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin managed-entries config</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin managed-entries config</b> <i>delete</i></dt> 
<dd>Delete the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries config NAME add <br/> [-h] [--scope SCOPE] [--filter FILTER] [--managed-base MANAGED_BASE] <br/> [--managed-template MANAGED_TEMPLATE]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config</i> <i>add'</i></h2>
<dl> 
<dt><b>--scope</b> <i>SCOPE</i></dt> 
<dd>Sets the scope of the search to use to see which entries the plug-in monitors (originScope)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets the search filter to use to search for and identify the entries within the subtree which require a managed entry (originFilter)  </dd> 
<dt><b>--managed-base</b> <i>MANAGED_BASE</i></dt> 
<dd>Sets the subtree under which to create the managed entries (managedBase)  </dd> 
<dt><b>--managed-template</b> <i>MANAGED_TEMPLATE</i></dt> 
<dd>Identifies the template entry to use to create the managed entry (managedTemplate)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries config NAME set <br/> [-h] [--scope SCOPE] [--filter FILTER] [--managed-base MANAGED_BASE] <br/> [--managed-template MANAGED_TEMPLATE]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config</i> <i>set'</i></h2>
<dl> 
<dt><b>--scope</b> <i>SCOPE</i></dt> 
<dd>Sets the scope of the search to use to see which entries the plug-in monitors (originScope)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets the search filter to use to search for and identify the entries within the subtree which require a managed entry (originFilter)  </dd> 
<dt><b>--managed-base</b> <i>MANAGED_BASE</i></dt> 
<dd>Sets the subtree under which to create the managed entries (managedBase)  </dd> 
<dt><b>--managed-template</b> <i>MANAGED_TEMPLATE</i></dt> 
<dd>Identifies the template entry to use to create the managed entry (managedTemplate)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries config NAME show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>config</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries config NAME delete <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries template <br/> [-h] DN {add,set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin managed-entries template'</i></h2>
<dl> 
<dt><b>dsconf plugin managed-entries template</b> <i>add</i></dt> 
<dd>Add the template entry</dd> 
<dt><b>dsconf plugin managed-entries template</b> <i>set</i></dt> 
<dd>Edit the template entry</dd> 
<dt><b>dsconf plugin managed-entries template</b> <i>show</i></dt> 
<dd>Display the template entry</dd> 
<dt><b>dsconf plugin managed-entries template</b> <i>delete</i></dt> 
<dd>Delete the template entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries template DN add <br/> [-h] [--rdn-attr RDN_ATTR] <br/> [--static-attr STATIC_ATTR [STATIC_ATTR ...]] <br/> [--mapped-attr MAPPED_ATTR [MAPPED_ATTR ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template</i> <i>add'</i></h2>
<dl> 
<dt><b>--rdn-attr</b> <i>RDN_ATTR</i></dt> 
<dd>Sets which attribute to use as the naming attribute in the automatically- generated entry (mepRDNAttr)  </dd> 
<dt><b>--static-attr</b> <i>STATIC_ATTR [STATIC_ATTR ...]</i></dt> 
<dd>Sets an attribute with a defined value that must be added to the automatically-generated entry (mepStaticAttr)  </dd> 
<dt><b>--mapped-attr</b> <i>MAPPED_ATTR [MAPPED_ATTR ...]</i></dt> 
<dd>Sets attributes in the Managed Entries template entry which must exist in the generated entry (mepMappedAttr)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries template DN set <br/> [-h] [--rdn-attr RDN_ATTR] <br/> [--static-attr STATIC_ATTR [STATIC_ATTR ...]] <br/> [--mapped-attr MAPPED_ATTR [MAPPED_ATTR ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template</i> <i>set'</i></h2>
<dl> 
<dt><b>--rdn-attr</b> <i>RDN_ATTR</i></dt> 
<dd>Sets which attribute to use as the naming attribute in the automatically- generated entry (mepRDNAttr)  </dd> 
<dt><b>--static-attr</b> <i>STATIC_ATTR [STATIC_ATTR ...]</i></dt> 
<dd>Sets an attribute with a defined value that must be added to the automatically-generated entry (mepStaticAttr)  </dd> 
<dt><b>--mapped-attr</b> <i>MAPPED_ATTR [MAPPED_ATTR ...]</i></dt> 
<dd>Sets attributes in the Managed Entries template entry which must exist in the generated entry (mepMappedAttr)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries template DN show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>managed-entries</i> <i>template</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin managed-entries template DN delete <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth'</i></h2>
<p>usage: dsconf instance [-v] [-j] plugin pam-pass-through-auth <br/> [-h] {show,enable,disable,status,list,config} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pam-pass-through-auth'</i></h2>
<dl> 
<dt><b>dsconf plugin pam-pass-through-auth</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin pam-pass-through-auth</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin pam-pass-through-auth</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin pam-pass-through-auth</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin pam-pass-through-auth</b> <i>list</i></dt> 
<dd>Lists PAM configurations</dd> 
<dt><b>dsconf plugin pam-pass-through-auth</b> <i>config</i></dt> 
<dd>Manage PAM PTA configurations.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth config <br/> [-h] NAME {add,set,show,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pam-pass-through-auth config'</i></h2>
<dl> 
<dt><b>dsconf plugin pam-pass-through-auth config</b> <i>add</i></dt> 
<dd>Add the config entry</dd> 
<dt><b>dsconf plugin pam-pass-through-auth config</b> <i>set</i></dt> 
<dd>Edit the config entry</dd> 
<dt><b>dsconf plugin pam-pass-through-auth config</b> <i>show</i></dt> 
<dd>Display the config entry</dd> 
<dt><b>dsconf plugin pam-pass-through-auth config</b> <i>delete</i></dt> 
<dd>Delete the config entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth config NAME add <br/> [-h] [--exclude-suffix EXCLUDE_SUFFIX [EXCLUDE_SUFFIX ...]] <br/> [--include-suffix INCLUDE_SUFFIX [INCLUDE_SUFFIX ...]] <br/> [--missing-suffix {ERROR,ALLOW,IGNORE,delete,}] [--filter FILTER] <br/> [--id-attr ID_ATTR] [--id_map_method ID_MAP_METHOD] <br/> [--fallback {TRUE,FALSE}] [--secure {TRUE,FALSE}] [--service SERVICE]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config</i> <i>add'</i></h2>
<dl> 
<dt><b>--exclude-suffix</b> <i>EXCLUDE_SUFFIX [EXCLUDE_SUFFIX ...]</i></dt> 
<dd>Specifies a suffix to exclude from PAM authentication (pamExcludeSuffix)  </dd> 
<dt><b>--include-suffix</b> <i>INCLUDE_SUFFIX [INCLUDE_SUFFIX ...]</i></dt> 
<dd>Sets a suffix to include for PAM authentication (pamIncludeSuffix)  </dd> 
<dt><b>--missing-suffix</b> <i>{ERROR,ALLOW,IGNORE,delete,}</i></dt> 
<dd>Identifies how to handle missing include or exclude suffixes (pamMissingSuffix)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets an LDAP filter to use to identify specific entries within the included suffixes for which to use PAM pass-through authentication (pamFilter)  </dd> 
<dt><b>--id-attr</b> <i>ID_ATTR</i></dt> 
<dd>Contains the attribute name which is used to hold the PAM user ID (pamIDAttr)  </dd> 
<dt><b>--id_map_method</b> <i>ID_MAP_METHOD</i></dt> 
<dd>Sets the method to use to map the LDAP bind DN to a PAM identity (pamIDMapMethod)  </dd> 
<dt><b>--fallback</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Sets whether to fallback to regular LDAP authentication if PAM authentication fails (pamFallback)  </dd> 
<dt><b>--secure</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Requires secure TLS connection for PAM authentication (pamSecure)  </dd> 
<dt><b>--service</b> <i>SERVICE</i></dt> 
<dd>Contains the service name to pass to PAM (pamService)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth config NAME set <br/> [-h] [--exclude-suffix EXCLUDE_SUFFIX [EXCLUDE_SUFFIX ...]] <br/> [--include-suffix INCLUDE_SUFFIX [INCLUDE_SUFFIX ...]] <br/> [--missing-suffix {ERROR,ALLOW,IGNORE,delete,}] [--filter FILTER] <br/> [--id-attr ID_ATTR] [--id_map_method ID_MAP_METHOD] <br/> [--fallback {TRUE,FALSE}] [--secure {TRUE,FALSE}] [--service SERVICE]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config</i> <i>set'</i></h2>
<dl> 
<dt><b>--exclude-suffix</b> <i>EXCLUDE_SUFFIX [EXCLUDE_SUFFIX ...]</i></dt> 
<dd>Specifies a suffix to exclude from PAM authentication (pamExcludeSuffix)  </dd> 
<dt><b>--include-suffix</b> <i>INCLUDE_SUFFIX [INCLUDE_SUFFIX ...]</i></dt> 
<dd>Sets a suffix to include for PAM authentication (pamIncludeSuffix)  </dd> 
<dt><b>--missing-suffix</b> <i>{ERROR,ALLOW,IGNORE,delete,}</i></dt> 
<dd>Identifies how to handle missing include or exclude suffixes (pamMissingSuffix)  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>Sets an LDAP filter to use to identify specific entries within the included suffixes for which to use PAM pass-through authentication (pamFilter)  </dd> 
<dt><b>--id-attr</b> <i>ID_ATTR</i></dt> 
<dd>Contains the attribute name which is used to hold the PAM user ID (pamIDAttr)  </dd> 
<dt><b>--id_map_method</b> <i>ID_MAP_METHOD</i></dt> 
<dd>Sets the method to use to map the LDAP bind DN to a PAM identity (pamIDMapMethod)  </dd> 
<dt><b>--fallback</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Sets whether to fallback to regular LDAP authentication if PAM authentication fails (pamFallback)  </dd> 
<dt><b>--secure</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Requires secure TLS connection for PAM authentication (pamSecure)  </dd> 
<dt><b>--service</b> <i>SERVICE</i></dt> 
<dd>Contains the service name to pass to PAM (pamService)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth config NAME show <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pam-pass-through-auth</i> <i>config</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pam-pass-through-auth config NAME delete <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog [-h] <br/> {show,enable,disable,status,set,add,del} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin retro-changelog'</i></h2>
<dl> 
<dt><b>dsconf plugin retro-changelog</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin retro-changelog</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin retro-changelog</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin retro-changelog</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin retro-changelog</b> <i>set</i></dt> 
<dd>Edit the plugin</dd> 
<dt><b>dsconf plugin retro-changelog</b> <i>add</i></dt> 
<dd>Add attributes to the plugin</dd> 
<dt><b>dsconf plugin retro-changelog</b> <i>del</i></dt> 
<dd>Delete an attribute from plugin scope  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog set <br/> [-h] [--is-replicated {TRUE,FALSE}] [--attribute ATTRIBUTE] <br/> [--directory DIRECTORY] [--max-age MAX_AGE] <br/> [--trim-interval TRIM_INTERVAL] [--exclude-suffix [EXCLUDE_SUFFIX ...]] <br/> [--exclude-attrs [EXCLUDE_ATTRS ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>set'</i></h2>
<dl> 
<dt><b>--is-replicated</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Sets a flag to indicate on a change in the changelog whether the change is newly made on that server or whether it was replicated over from another server (isReplicated)  </dd> 
<dt><b>--attribute</b> <i>ATTRIBUTE</i></dt> 
<dd>Specifies another Directory Server attribute which must be included in the retro changelog entries (nsslapd-attribute)  </dd> 
<dt><b>--directory</b> <i>DIRECTORY</i></dt> 
<dd>Specifies the name of the directory in which the changelog database is created the first time the plug-in is run  </dd> 
<dt><b>--max-age</b> <i>MAX_AGE</i></dt> 
<dd>Specifies the maximum age of any entry in the changelog. The value must be a number followed by a duration unit [sSmMhHdDwW]. Used to trim the changelog (nsslapd-changelogmaxage)  </dd> 
<dt><b>--trim-interval</b> <i>TRIM_INTERVAL</i></dt> 
 
<dt><b>--exclude-suffix</b> <i>[EXCLUDE_SUFFIX ...]</i></dt> 
<dd>Specifies the suffix which will be excluded from the scope of the plugin (nsslapd-exclude-suffix)  </dd> 
<dt><b>--exclude-attrs</b> <i>[EXCLUDE_ATTRS ...]</i></dt> 
<dd>Specifies the attributes which will be excluded from the scope of the plugin (nsslapd-exclude-attrs)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog add <br/> [-h] [--is-replicated {TRUE,FALSE}] [--attribute ATTRIBUTE] <br/> [--directory DIRECTORY] [--max-age MAX_AGE] <br/> [--trim-interval TRIM_INTERVAL] [--exclude-suffix [EXCLUDE_SUFFIX ...]] <br/> [--exclude-attrs [EXCLUDE_ATTRS ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>add'</i></h2>
<dl> 
<dt><b>--is-replicated</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Sets a flag to indicate on a change in the changelog whether the change is newly made on that server or whether it was replicated over from another server (isReplicated)  </dd> 
<dt><b>--attribute</b> <i>ATTRIBUTE</i></dt> 
<dd>Specifies another Directory Server attribute which must be included in the retro changelog entries (nsslapd-attribute)  </dd> 
<dt><b>--directory</b> <i>DIRECTORY</i></dt> 
<dd>Specifies the name of the directory in which the changelog database is created the first time the plug-in is run  </dd> 
<dt><b>--max-age</b> <i>MAX_AGE</i></dt> 
<dd>Specifies the maximum age of any entry in the changelog. The value must be a number followed by a duration unit [sSmMhHdDwW]. Used to trim the changelog (nsslapd-changelogmaxage)  </dd> 
<dt><b>--trim-interval</b> <i>TRIM_INTERVAL</i></dt> 
 
<dt><b>--exclude-suffix</b> <i>[EXCLUDE_SUFFIX ...]</i></dt> 
<dd>Specifies the suffix which will be excluded from the scope of the plugin (nsslapd-exclude-suffix)  </dd> 
<dt><b>--exclude-attrs</b> <i>[EXCLUDE_ATTRS ...]</i></dt> 
<dd>Specifies the attributes which will be excluded from the scope of the plugin (nsslapd-exclude-attrs)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>del'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin retro-changelog del <br/> [-h] [--is-replicated {TRUE,FALSE}] [--attribute ATTRIBUTE] <br/> [--directory DIRECTORY] [--max-age MAX_AGE] <br/> [--trim-interval TRIM_INTERVAL] [--exclude-suffix [EXCLUDE_SUFFIX ...]] <br/> [--exclude-attrs [EXCLUDE_ATTRS ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>retro-changelog</i> <i>del'</i></h2>
<dl> 
<dt><b>--is-replicated</b> <i>{TRUE,FALSE}</i></dt> 
<dd>Sets a flag to indicate on a change in the changelog whether the change is newly made on that server or whether it was replicated over from another server (isReplicated)  </dd> 
<dt><b>--attribute</b> <i>ATTRIBUTE</i></dt> 
<dd>Specifies another Directory Server attribute which must be included in the retro changelog entries (nsslapd-attribute)  </dd> 
<dt><b>--directory</b> <i>DIRECTORY</i></dt> 
<dd>Specifies the name of the directory in which the changelog database is created the first time the plug-in is run  </dd> 
<dt><b>--max-age</b> <i>MAX_AGE</i></dt> 
<dd>Specifies the maximum age of any entry in the changelog. The value must be a number followed by a duration unit [sSmMhHdDwW]. Used to trim the changelog (nsslapd-changelogmaxage)  </dd> 
<dt><b>--trim-interval</b> <i>TRIM_INTERVAL</i></dt> 
 
<dt><b>--exclude-suffix</b> <i>[EXCLUDE_SUFFIX ...]</i></dt> 
<dd>Specifies the suffix which will be excluded from the scope of the plugin (nsslapd-exclude-suffix)  </dd> 
<dt><b>--exclude-attrs</b> <i>[EXCLUDE_ATTRS ...]</i></dt> 
<dd>Specifies the attributes which will be excluded from the scope of the plugin (nsslapd-exclude-attrs)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync [-h] <br/> {show,enable,disable,status,set,fixup} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin posix-winsync'</i></h2>
<dl> 
<dt><b>dsconf plugin posix-winsync</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin posix-winsync</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin posix-winsync</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin posix-winsync</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin posix-winsync</b> <i>set</i></dt> 
<dd>Edit the plugin settings</dd> 
<dt><b>dsconf plugin posix-winsync</b> <i>fixup</i></dt> 
<dd>Run the memberOf fix-up task to correct mismatched member and uniquemember values for synced users  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync set [-h] <br/> [--create-memberof-task {true,false}] <br/> [--lower-case-uid {true,false}] <br/> [--map-member-uid {true,false}] <br/> [--map-nested-grouping {true,false}] <br/> [--ms-sfu-schema {true,false}]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>set'</i></h2>
<dl> 
<dt><b>--create-memberof-task</b> <i>{true,false}</i></dt> 
<dd>Sets whether to run the memberUID fix-up task immediately after a sync run in order to update group memberships for synced users (posixWinsyncCreateMemberOfTask)  </dd> 
<dt><b>--lower-case-uid</b> <i>{true,false}</i></dt> 
<dd>Sets whether to store (and, if necessary, convert) the UID value in the memberUID attribute in lower case.(posixWinsyncLowerCaseUID)  </dd> 
<dt><b>--map-member-uid</b> <i>{true,false}</i></dt> 
<dd>Sets whether to map the memberUID attribute in an Active Directory group to the uniqueMember attribute in a Directory Server group (posixWinsyncMapMemberUID)  </dd> 
<dt><b>--map-nested-grouping</b> <i>{true,false}</i></dt> 
<dd>Manages if nested groups are updated when memberUID attributes in an Active Directory POSIX group change (posixWinsyncMapNestedGrouping)  </dd> 
<dt><b>--ms-sfu-schema</b> <i>{true,false}</i></dt> 
<dd>Sets whether to the older Microsoft System Services for Unix 3.0 (msSFU30) schema when syncing Posix attributes from Active Directory (posixWinsyncMsSFUSchema)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>fixup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin posix-winsync fixup <br/> [-h] [-f FILTER] [--timeout TIMEOUT] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Set the base DN that contains entries to fix up  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>posix-winsync</i> <i>fixup'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Filter for entries to fix up. If omitted, all entries with objectclass inetuser/inetadmin/nsmemberof under the specified base will have their memberOf attribute regenerated.  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the fixup task. Default is 120 seconds  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync [-h] <br/> {show,enable,disable,status,set,add} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin contentsync'</i></h2>
<dl> 
<dt><b>dsconf plugin contentsync</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin contentsync</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin contentsync</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin contentsync</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin contentsync</b> <i>set</i></dt> 
<dd>Edit the plugin settings</dd> 
<dt><b>dsconf plugin contentsync</b> <i>add</i></dt> 
<dd>Add attributes to the plugin  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync set [-h] <br/> [--allow-openldap {on,off}] <br/> [--queue-max-size QUEUE_MAX_SIZE] <br/> [--max-concurrent MAX_CONCURRENT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>set'</i></h2>
<dl> 
<dt><b>--allow-openldap</b> <i>{on,off}</i></dt> 
<dd>Allows openldap servers to act as read only consumers of this server via syncrepl  </dd> 
<dt><b>--queue-max-size</b> <i>QUEUE_MAX_SIZE</i></dt> 
<dd>Limits the number of entries not yet processed (range [100, 100000])  </dd> 
<dt><b>--max-concurrent</b> <i>MAX_CONCURRENT</i></dt> 
<dd>Limits the number of persistent searches running at the same time  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin contentsync add [-h] <br/> [--allow-openldap {on,off}] <br/> [--queue-max-size QUEUE_MAX_SIZE] <br/> [--max-concurrent MAX_CONCURRENT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>contentsync</i> <i>add'</i></h2>
<dl> 
<dt><b>--allow-openldap</b> <i>{on,off}</i></dt> 
<dd>Allows openldap servers to act as read only consumers of this server via syncrepl  </dd> 
<dt><b>--queue-max-size</b> <i>QUEUE_MAX_SIZE</i></dt> 
<dd>Limits the number of entries not yet processed (range [100, 100000])  </dd> 
<dt><b>--max-concurrent</b> <i>MAX_CONCURRENT</i></dt> 
<dd>Limits the number of persistent searches running at the same time  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid [-h] <br/> {show,enable,disable,status,fixup,fixup-status} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin entryuuid'</i></h2>
<dl> 
<dt><b>dsconf plugin entryuuid</b> <i>show</i></dt> 
<dd>Displays the plugin configuration</dd> 
<dt><b>dsconf plugin entryuuid</b> <i>enable</i></dt> 
<dd>Enables the plugin</dd> 
<dt><b>dsconf plugin entryuuid</b> <i>disable</i></dt> 
<dd>Disables the plugin</dd> 
<dt><b>dsconf plugin entryuuid</b> <i>status</i></dt> 
<dd>Displays the plugin status</dd> 
<dt><b>dsconf plugin entryuuid</b> <i>fixup</i></dt> 
<dd>Run the fix-up task for EntryUUID plugin</dd> 
<dt><b>dsconf plugin entryuuid</b> <i>fixup-status</i></dt> 
<dd>Check the status of a fix-up task  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid show [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid status [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>fixup'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid fixup [-h] [-f FILTER] <br/> [--wait] <br/> [--timeout TIMEOUT] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Base DN that contains entries to fix up  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>fixup'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Filter for entries to fix up. If omitted, all entries under base DNwill have their EntryUUID attribute regenerated if not present.  </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for the task to finish, this could take a long time  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Sets the task timeout. Default is 0 (no timeout)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>fixup-status'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin entryuuid fixup-status <br/> [-h] [--dn DN] [--show-log] [--watch]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>entryuuid</i> <i>fixup-status'</i></h2>
<dl> 
<dt><b>--dn</b> <i>DN</i></dt> 
<dd>The task entry's DN  </dd> 
<dt><b>--show-log</b></dt> 
<dd>Display the task log  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the task's status and wait for it to finish  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme [-h] <br/> {pbkdf2,pbkdf2-sha1,pbkdf2-sha256,pbkdf2-sha256-legacy,pbkdf2-sha512} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pwstorage-scheme'</i></h2>
<dl> 
<dt><b>dsconf plugin pwstorage-scheme</b> <i>pbkdf2</i></dt> 
<dd>Manage legacy PBKDF2 scheme ({PBKDF2}); settings are independent of pbkdf2-sha1 even though both use SHA-1</dd> 
<dt><b>dsconf plugin pwstorage-scheme</b> <i>pbkdf2-sha1</i></dt> 
<dd>Manage PBKDF2-SHA1 scheme ({PBKDF2-SHA1}); settings are independent of legacy pbkdf2 even though both use SHA-1</dd> 
<dt><b>dsconf plugin pwstorage-scheme</b> <i>pbkdf2-sha256</i></dt> 
<dd>Manage PBKDF2-SHA256 scheme</dd> 
<dt><b>dsconf plugin pwstorage-scheme</b> <i>pbkdf2-sha256-legacy</i></dt> 
<dd>Manage PBKDF2-SHA256-LEGACY scheme</dd> 
<dt><b>dsconf plugin pwstorage-scheme</b> <i>pbkdf2-sha512</i></dt> 
<dd>Manage PBKDF2-SHA512 scheme  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2 <br/> [-h] <br/> {get-num-iterations,set-num-iterations,get-accept-max-iterations,set-accept-max-iterations,delete-accept-max-iterations} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pwstorage-scheme pbkdf2'</i></h2>
<dl> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2</b> <i>get-num-iterations</i></dt> 
<dd>Get number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2</b> <i>set-num-iterations</i></dt> 
<dd>Set number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2</b> <i>get-accept-max-iterations</i></dt> 
<dd>Get maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2</b> <i>set-accept-max-iterations</i></dt> 
<dd>Set maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2</b> <i>delete-accept-max-iterations</i></dt> 
<dd>Remove accept max iterations override, revert to default  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2</i> <i>get-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2 get-num-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2</i> <i>set-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2 set-num-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Number of iterations (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2</i> <i>get-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2 get-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2</i> <i>set-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2 set-accept-max-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Maximum iterations accepted on bind (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2</i> <i>delete-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2 delete-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha1'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha1 <br/> [-h] <br/> {get-num-iterations,set-num-iterations,get-accept-max-iterations,set-accept-max-iterations,delete-accept-max-iterations} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pwstorage-scheme pbkdf2-sha1'</i></h2>
<dl> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha1</b> <i>get-num-iterations</i></dt> 
<dd>Get number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha1</b> <i>set-num-iterations</i></dt> 
<dd>Set number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha1</b> <i>get-accept-max-iterations</i></dt> 
<dd>Get maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha1</b> <i>set-accept-max-iterations</i></dt> 
<dd>Set maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha1</b> <i>delete-accept-max-iterations</i></dt> 
<dd>Remove accept max iterations override, revert to default  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha1</i> <i>get-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha1 get-num-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha1</i> <i>set-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha1 set-num-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Number of iterations (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha1</i> <i>get-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha1 get-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha1</i> <i>set-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha1 set-accept-max-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Maximum iterations accepted on bind (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha1</i> <i>delete-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha1 delete-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256 <br/> [-h] <br/> {get-num-iterations,set-num-iterations,get-accept-max-iterations,set-accept-max-iterations,delete-accept-max-iterations} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pwstorage-scheme pbkdf2-sha256'</i></h2>
<dl> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256</b> <i>get-num-iterations</i></dt> 
<dd>Get number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256</b> <i>set-num-iterations</i></dt> 
<dd>Set number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256</b> <i>get-accept-max-iterations</i></dt> 
<dd>Get maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256</b> <i>set-accept-max-iterations</i></dt> 
<dd>Set maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256</b> <i>delete-accept-max-iterations</i></dt> 
<dd>Remove accept max iterations override, revert to default  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256</i> <i>get-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256 get-num-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256</i> <i>set-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256 set-num-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Number of iterations (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256</i> <i>get-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256 get-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256</i> <i>set-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256 set-accept-max-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Maximum iterations accepted on bind (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256</i> <i>delete-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256 delete-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256-legacy'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256-legacy <br/> [-h] {get-accept-max-iterations,set-accept-max-iterations} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pwstorage-scheme pbkdf2-sha256-legacy'</i></h2>
<dl> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256-legacy</b> <i>get-accept-max-iterations</i></dt> 
<dd>Get maximum accepted iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha256-legacy</b> <i>set-accept-max-iterations</i></dt> 
<dd>Set maximum accepted iterations  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256-legacy</i> <i>get-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256-legacy get-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha256-legacy</i> <i>set-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha256-legacy set-accept-max-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Maximum accepted iterations (2,048-2,147,483,647)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha512'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha512 <br/> [-h] <br/> {get-num-iterations,set-num-iterations,get-accept-max-iterations,set-accept-max-iterations,delete-accept-max-iterations} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf plugin pwstorage-scheme pbkdf2-sha512'</i></h2>
<dl> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha512</b> <i>get-num-iterations</i></dt> 
<dd>Get number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha512</b> <i>set-num-iterations</i></dt> 
<dd>Set number of iterations</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha512</b> <i>get-accept-max-iterations</i></dt> 
<dd>Get maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha512</b> <i>set-accept-max-iterations</i></dt> 
<dd>Set maximum iterations accepted from stored hashes on bind</dd> 
<dt><b>dsconf plugin pwstorage-scheme pbkdf2-sha512</b> <i>delete-accept-max-iterations</i></dt> 
<dd>Remove accept max iterations override, revert to default  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha512</i> <i>get-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha512 get-num-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha512</i> <i>set-num-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha512 set-num-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Number of iterations (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha512</i> <i>get-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha512 get-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha512</i> <i>set-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha512 set-accept-max-iterations <br/> [-h] iterations</p>

<dl> 
<dt><b>iterations</b></dt> 
<dd>Maximum iterations accepted on bind (10,000-10,000,000)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>pwstorage-scheme</i> <i>pbkdf2-sha512</i> <i>delete-accept-max-iterations'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin pwstorage-scheme pbkdf2-sha512 delete-accept-max-iterations <br/> [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>show'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin show [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The plugin to search for  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>plugin</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance plugin set [-h] [--type TYPE] <br/> [--enabled {on,off}] [--path PATH] <br/> [--initfunc INITFUNC] [--id ID] <br/> [--vendor VENDOR] <br/> [--version VERSION] <br/> [--description DESCRIPTION] <br/> [--depends-on-type DEPENDS_ON_TYPE] <br/> [--depends-on-named DEPENDS_ON_NAMED] <br/> [--precedence PRECEDENCE] <br/> [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The plugin to edit  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>plugin</i> <i>set'</i></h2>
<dl> 
<dt><b>--type</b> <i>TYPE</i></dt> 
<dd>The type of plugin.  </dd> 
<dt><b>--enabled</b> <i>{on,off}</i></dt> 
<dd>Identifies whether or not the plugin is enabled.  </dd> 
<dt><b>--path</b> <i>PATH</i></dt> 
<dd>The plugin library name (without the library suffix).  </dd> 
<dt><b>--initfunc</b> <i>INITFUNC</i></dt> 
<dd>An initialization function of the plugin.  </dd> 
<dt><b>--id</b> <i>ID</i></dt> 
<dd>The plugin ID.  </dd> 
<dt><b>--vendor</b> <i>VENDOR</i></dt> 
<dd>The vendor of plugin.  </dd> 
<dt><b>--version</b> <i>VERSION</i></dt> 
<dd>The version of plugin.  </dd> 
<dt><b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>The description of the plugin.  </dd> 
<dt><b>--depends-on-type</b> <i>DEPENDS_ON_TYPE</i></dt> 
<dd>All plug-ins with a type value which matches one of the values in the following valid range will be started by the server prior to this plug-in.  </dd> 
<dt><b>--depends-on-named</b> <i>DEPENDS_ON_NAMED</i></dt> 
<dd>The plug-in name matching one of the following values will be started by the server prior to this plug-in  </dd> 
<dt><b>--precedence</b> <i>PRECEDENCE</i></dt> 
<dd>The priority it has in the execution order of plug-ins  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>pwpolicy'</i></h2>
<p>usage: dsconf [-v] [-j] instance pwpolicy [-h] {get,set,list-schemes,fixup-shadow} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf pwpolicy'</i></h2>
<dl> 
<dt><b>dsconf pwpolicy</b> <i>get</i></dt> 
<dd>Get the global password policy entry</dd> 
<dt><b>dsconf pwpolicy</b> <i>set</i></dt> 
<dd>Set an attribute in a global password policy</dd> 
<dt><b>dsconf pwpolicy</b> <i>list-schemes</i></dt> 
<dd>Get a list of the current password storage schemes</dd> 
<dt><b>dsconf pwpolicy</b> <i>fixup-shadow</i></dt> 
<dd>Create a task to set shadowLastChange on ShadowAccount entries  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>pwpolicy</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance pwpolicy get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>pwpolicy</i> <i>set'</i></h2>
<p>usage: dsconf instance [-v] [-j] pwpolicy set [-h] [--pwdscheme PWDSCHEME] <br/> [--pwdchange PWDCHANGE] <br/> [--pwdmustchange PWDMUSTCHANGE] <br/> [--pwdhistory PWDHISTORY] <br/> [--pwdhistorycount PWDHISTORYCOUNT] <br/> [--pwdadmin PWDADMIN] <br/> [--pwdadminskipupdates PWDADMINSKIPUPDATES] <br/> [--pwdtrack PWDTRACK] <br/> [--pwdwarning PWDWARNING] <br/> [--pwdexpire PWDEXPIRE] <br/> [--pwdmaxage PWDMAXAGE] <br/> [--pwdminage PWDMINAGE] <br/> [--pwdgracelimit PWDGRACELIMIT] <br/> [--pwdsendexpiring PWDSENDEXPIRING] <br/> [--pwdlockout PWDLOCKOUT] <br/> [--pwdunlock PWDUNLOCK] <br/> [--pwdlockoutduration PWDLOCKOUTDURATION] <br/> [--pwdmaxfailures PWDMAXFAILURES] <br/> [--pwdresetfailcount PWDRESETFAILCOUNT] <br/> [--pwdchecksyntax PWDCHECKSYNTAX] <br/> [--pwdminlen PWDMINLEN] <br/> [--pwdmindigits PWDMINDIGITS] <br/> [--pwdminalphas PWDMINALPHAS] <br/> [--pwdminuppers PWDMINUPPERS] <br/> [--pwdminlowers PWDMINLOWERS] <br/> [--pwdminspecials PWDMINSPECIALS] <br/> [--pwdmin8bits PWDMIN8BITS] <br/> [--pwdmaxrepeats PWDMAXREPEATS] <br/> [--pwdpalindrome PWDPALINDROME] <br/> [--pwdmaxseq PWDMAXSEQ] <br/> [--pwdmaxseqsets PWDMAXSEQSETS] <br/> [--pwdmaxclasschars PWDMAXCLASSCHARS] <br/> [--pwdmincatagories PWDMINCATAGORIES] <br/> [--pwdmintokenlen PWDMINTOKENLEN] <br/> [--pwdbadwords PWDBADWORDS] <br/> [--pwduserattrs PWDUSERATTRS] <br/> [--pwddictcheck PWDDICTCHECK] <br/> [--pwddictpath PWDDICTPATH] <br/> [--pwptprmaxuse PWPTPRMAXUSE] <br/> [--pwptprdelayexpireat PWPTPRDELAYEXPIREAT] <br/> [--pwptprdelayvalidfrom PWPTPRDELAYVALIDFROM] <br/> [--pwdlocal PWDLOCAL] <br/> [--pwdisglobal PWDISGLOBAL] <br/> [--pwdallowhash PWDALLOWHASH] <br/> [--pwpinheritglobal PWPINHERITGLOBAL]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>pwpolicy</i> <i>set'</i></h2>
<dl> 
<dt><b>--pwdscheme</b> <i>PWDSCHEME</i></dt> 
<dd>The password storage scheme  </dd> 
<dt><b>--pwdchange</b> <i>PWDCHANGE</i></dt> 
<dd>Allow users to change their passwords  </dd> 
<dt><b>--pwdmustchange</b> <i>PWDMUSTCHANGE</i></dt> 
<dd>Users must change their password after it was reset by an administrator  </dd> 
<dt><b>--pwdhistory</b> <i>PWDHISTORY</i></dt> 
<dd>To enable password history set this to &quot;on&quot;, otherwise &quot;off&quot;  </dd> 
<dt><b>--pwdhistorycount</b> <i>PWDHISTORYCOUNT</i></dt> 
<dd>The number of passwords to keep in history  </dd> 
<dt><b>--pwdadmin</b> <i>PWDADMIN</i></dt> 
<dd>The DN of an entry or a group of account that can bypass password policy constraints  </dd> 
<dt><b>--pwdadminskipupdates</b> <i>PWDADMINSKIPUPDATES</i></dt> 
<dd>Set to &quot;on&quot; if the Password Admin's password update should not trigger updates to the password state attributes (passwordExpirationtime, passwordHistory, etc).  </dd> 
<dt><b>--pwdtrack</b> <i>PWDTRACK</i></dt> 
<dd>Set to &quot;on&quot; to track the time the password was last changed  </dd> 
<dt><b>--pwdwarning</b> <i>PWDWARNING</i></dt> 
<dd>Send an expiring warning if password expires within this time (in seconds)  </dd> 
<dt><b>--pwdexpire</b> <i>PWDEXPIRE</i></dt> 
<dd>Set to &quot;on&quot; to enable password expiration  </dd> 
<dt><b>--pwdmaxage</b> <i>PWDMAXAGE</i></dt> 
<dd>The password expiration time in seconds  </dd> 
<dt><b>--pwdminage</b> <i>PWDMINAGE</i></dt> 
<dd>The number of seconds that must pass before a user can change their password  </dd> 
<dt><b>--pwdgracelimit</b> <i>PWDGRACELIMIT</i></dt> 
<dd>The number of allowed logins after the password has expired  </dd> 
<dt><b>--pwdsendexpiring</b> <i>PWDSENDEXPIRING</i></dt> 
<dd>Set to &quot;on&quot; to always send the expiring control regardless of the warning period  </dd> 
<dt><b>--pwdlockout</b> <i>PWDLOCKOUT</i></dt> 
<dd>Set to &quot;on&quot; to enable account lockout  </dd> 
<dt><b>--pwdunlock</b> <i>PWDUNLOCK</i></dt> 
<dd>Set to &quot;on&quot; to allow an account to become unlocked after the lockout duration  </dd> 
<dt><b>--pwdlockoutduration</b> <i>PWDLOCKOUTDURATION</i></dt> 
<dd>The number of seconds an account stays locked out  </dd> 
<dt><b>--pwdmaxfailures</b> <i>PWDMAXFAILURES</i></dt> 
<dd>The maximum number of allowed failed password attempts before the account gets locked  </dd> 
<dt><b>--pwdresetfailcount</b> <i>PWDRESETFAILCOUNT</i></dt> 
<dd>The number of seconds to wait before reducing the failed login count on an account  </dd> 
<dt><b>--pwdchecksyntax</b> <i>PWDCHECKSYNTAX</i></dt> 
<dd>Set to &quot;on&quot; to enable password syntax checking  </dd> 
<dt><b>--pwdminlen</b> <i>PWDMINLEN</i></dt> 
<dd>The minimum number of characters required in a password  </dd> 
<dt><b>--pwdmindigits</b> <i>PWDMINDIGITS</i></dt> 
<dd>The minimum number of digit/number characters in a password  </dd> 
<dt><b>--pwdminalphas</b> <i>PWDMINALPHAS</i></dt> 
<dd>The minimum number of alpha characters required in a password  </dd> 
<dt><b>--pwdminuppers</b> <i>PWDMINUPPERS</i></dt> 
<dd>The minimum number of uppercase characters required in a password  </dd> 
<dt><b>--pwdminlowers</b> <i>PWDMINLOWERS</i></dt> 
<dd>The minimum number of lowercase characters required in a password  </dd> 
<dt><b>--pwdminspecials</b> <i>PWDMINSPECIALS</i></dt> 
<dd>The minimum number of special characters required in a password  </dd> 
<dt><b>--pwdmin8bits</b> <i>PWDMIN8BITS</i></dt> 
<dd>The minimum number of 8-bit characters required in a password  </dd> 
<dt><b>--pwdmaxrepeats</b> <i>PWDMAXREPEATS</i></dt> 
<dd>The maximum number of times the same character can appear sequentially in the password  </dd> 
<dt><b>--pwdpalindrome</b> <i>PWDPALINDROME</i></dt> 
<dd>Set to &quot;on&quot; to reject passwords that are palindromes  </dd> 
<dt><b>--pwdmaxseq</b> <i>PWDMAXSEQ</i></dt> 
<dd>The maximum number of allowed monotonic character sequences in a password  </dd> 
<dt><b>--pwdmaxseqsets</b> <i>PWDMAXSEQSETS</i></dt> 
<dd>The maximum number of allowed monotonic character sequences that can be duplicated in a password  </dd> 
<dt><b>--pwdmaxclasschars</b> <i>PWDMAXCLASSCHARS</i></dt> 
<dd>The maximum number of sequential characters from the same character class that is allowed in a password  </dd> 
<dt><b>--pwdmincatagories</b> <i>PWDMINCATAGORIES</i></dt> 
<dd>The minimum number of syntax category checks  </dd> 
<dt><b>--pwdmintokenlen</b> <i>PWDMINTOKENLEN</i></dt> 
<dd>Sets the smallest attribute value length that is used for trivial/user words checking. This also impacts &quot;--pwduserattrs&quot;  </dd> 
<dt><b>--pwdbadwords</b> <i>PWDBADWORDS</i></dt> 
<dd>A space-separated list of words that can not be in a password  </dd> 
<dt><b>--pwduserattrs</b> <i>PWDUSERATTRS</i></dt> 
<dd>A space-separated list of attributes whose values can not appear in the password (See &quot;--pwdmintokenlen&quot;)  </dd> 
<dt><b>--pwddictcheck</b> <i>PWDDICTCHECK</i></dt> 
<dd>Set to &quot;on&quot; to enforce CrackLib dictionary checking  </dd> 
<dt><b>--pwddictpath</b> <i>PWDDICTPATH</i></dt> 
<dd>Filesystem path to specific/custom CrackLib dictionary files  </dd> 
<dt><b>--pwptprmaxuse</b> <i>PWPTPRMAXUSE</i></dt> 
<dd>Number of times a reset password can be used for authentication  </dd> 
<dt><b>--pwptprdelayexpireat</b> <i>PWPTPRDELAYEXPIREAT</i></dt> 
<dd>Number of seconds after which a reset password expires  </dd> 
<dt><b>--pwptprdelayvalidfrom</b> <i>PWPTPRDELAYVALIDFROM</i></dt> 
<dd>Number of seconds to wait before using a reset password to authenticated  </dd> 
<dt><b>--pwdlocal</b> <i>PWDLOCAL</i></dt> 
<dd>Set to &quot;on&quot; to enable fine-grained (subtree/user-level) password policies  </dd> 
<dt><b>--pwdisglobal</b> <i>PWDISGLOBAL</i></dt> 
<dd>Set to &quot;on&quot; to enable password policy state attributes to be replicated  </dd> 
<dt><b>--pwdallowhash</b> <i>PWDALLOWHASH</i></dt> 
<dd>Set to &quot;on&quot; to allow adding prehashed passwords  </dd> 
<dt><b>--pwpinheritglobal</b> <i>PWPINHERITGLOBAL</i></dt> 
<dd>Set to &quot;on&quot; to allow local policies to inherit the global policy  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>pwpolicy</i> <i>list-schemes'</i></h2>
<p>usage: dsconf [-v] [-j] instance pwpolicy list-schemes [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>pwpolicy</i> <i>fixup-shadow'</i></h2>
<p>usage: dsconf [-v] [-j] instance pwpolicy fixup-shadow [-h] [--force] <br/> [--watch] <br/> suffix</p>

<dl> 
<dt><b>suffix</b></dt> 
<dd>LDAP suffix to search (subtree) for objectClass ShadowAccount  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>pwpolicy</i> <i>fixup-shadow'</i></h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Update all users under the suffix regardless if shadowLastChange is set.  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the task's status and wait for it to finish.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp [-h] <br/> {list,get,set,remove,adduser,addsubtree} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf localpwp'</i></h2>
<dl> 
<dt><b>dsconf localpwp</b> <i>list</i></dt> 
<dd>List all the local password policies</dd> 
<dt><b>dsconf localpwp</b> <i>get</i></dt> 
<dd>Get local password policy entry</dd> 
<dt><b>dsconf localpwp</b> <i>set</i></dt> 
<dd>Set an attribute in a local password policy</dd> 
<dt><b>dsconf localpwp</b> <i>remove</i></dt> 
<dd>Remove a local password policy</dd> 
<dt><b>dsconf localpwp</b> <i>adduser</i></dt> 
<dd>Add new user password policy</dd> 
<dt><b>dsconf localpwp</b> <i>addsubtree</i></dt> 
<dd>Add new subtree password policy  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp list [-h] [DN]</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Suffix to search for local password policies  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp get [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Get the local policy for this entry DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp set [-h] [--pwdscheme PWDSCHEME] <br/> [--pwdchange PWDCHANGE] <br/> [--pwdmustchange PWDMUSTCHANGE] <br/> [--pwdhistory PWDHISTORY] <br/> [--pwdhistorycount PWDHISTORYCOUNT] <br/> [--pwdadmin PWDADMIN] <br/> [--pwdadminskipupdates PWDADMINSKIPUPDATES] <br/> [--pwdtrack PWDTRACK] <br/> [--pwdwarning PWDWARNING] <br/> [--pwdexpire PWDEXPIRE] <br/> [--pwdmaxage PWDMAXAGE] <br/> [--pwdminage PWDMINAGE] <br/> [--pwdgracelimit PWDGRACELIMIT] <br/> [--pwdsendexpiring PWDSENDEXPIRING] <br/> [--pwdlockout PWDLOCKOUT] <br/> [--pwdunlock PWDUNLOCK] <br/> [--pwdlockoutduration PWDLOCKOUTDURATION] <br/> [--pwdmaxfailures PWDMAXFAILURES] <br/> [--pwdresetfailcount PWDRESETFAILCOUNT] <br/> [--pwdchecksyntax PWDCHECKSYNTAX] <br/> [--pwdminlen PWDMINLEN] <br/> [--pwdmindigits PWDMINDIGITS] <br/> [--pwdminalphas PWDMINALPHAS] <br/> [--pwdminuppers PWDMINUPPERS] <br/> [--pwdminlowers PWDMINLOWERS] <br/> [--pwdminspecials PWDMINSPECIALS] <br/> [--pwdmin8bits PWDMIN8BITS] <br/> [--pwdmaxrepeats PWDMAXREPEATS] <br/> [--pwdpalindrome PWDPALINDROME] <br/> [--pwdmaxseq PWDMAXSEQ] <br/> [--pwdmaxseqsets PWDMAXSEQSETS] <br/> [--pwdmaxclasschars PWDMAXCLASSCHARS] <br/> [--pwdmincatagories PWDMINCATAGORIES] <br/> [--pwdmintokenlen PWDMINTOKENLEN] <br/> [--pwdbadwords PWDBADWORDS] <br/> [--pwduserattrs PWDUSERATTRS] <br/> [--pwddictcheck PWDDICTCHECK] <br/> [--pwddictpath PWDDICTPATH] <br/> [--pwptprmaxuse PWPTPRMAXUSE] <br/> [--pwptprdelayexpireat PWPTPRDELAYEXPIREAT] <br/> [--pwptprdelayvalidfrom PWPTPRDELAYVALIDFROM] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Set the local policy for this entry DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>localpwp</i> <i>set'</i></h2>
<dl> 
<dt><b>--pwdscheme</b> <i>PWDSCHEME</i></dt> 
<dd>The password storage scheme  </dd> 
<dt><b>--pwdchange</b> <i>PWDCHANGE</i></dt> 
<dd>Allow users to change their passwords  </dd> 
<dt><b>--pwdmustchange</b> <i>PWDMUSTCHANGE</i></dt> 
<dd>Users must change their password after it was reset by an administrator  </dd> 
<dt><b>--pwdhistory</b> <i>PWDHISTORY</i></dt> 
<dd>To enable password history set this to &quot;on&quot;, otherwise &quot;off&quot;  </dd> 
<dt><b>--pwdhistorycount</b> <i>PWDHISTORYCOUNT</i></dt> 
<dd>The number of passwords to keep in history  </dd> 
<dt><b>--pwdadmin</b> <i>PWDADMIN</i></dt> 
<dd>The DN of an entry or a group of account that can bypass password policy constraints  </dd> 
<dt><b>--pwdadminskipupdates</b> <i>PWDADMINSKIPUPDATES</i></dt> 
<dd>Set to &quot;on&quot; if the Password Admin's password update should not trigger updates to the password state attributes (passwordExpirationtime, passwordHistory, etc).  </dd> 
<dt><b>--pwdtrack</b> <i>PWDTRACK</i></dt> 
<dd>Set to &quot;on&quot; to track the time the password was last changed  </dd> 
<dt><b>--pwdwarning</b> <i>PWDWARNING</i></dt> 
<dd>Send an expiring warning if password expires within this time (in seconds)  </dd> 
<dt><b>--pwdexpire</b> <i>PWDEXPIRE</i></dt> 
<dd>Set to &quot;on&quot; to enable password expiration  </dd> 
<dt><b>--pwdmaxage</b> <i>PWDMAXAGE</i></dt> 
<dd>The password expiration time in seconds  </dd> 
<dt><b>--pwdminage</b> <i>PWDMINAGE</i></dt> 
<dd>The number of seconds that must pass before a user can change their password  </dd> 
<dt><b>--pwdgracelimit</b> <i>PWDGRACELIMIT</i></dt> 
<dd>The number of allowed logins after the password has expired  </dd> 
<dt><b>--pwdsendexpiring</b> <i>PWDSENDEXPIRING</i></dt> 
<dd>Set to &quot;on&quot; to always send the expiring control regardless of the warning period  </dd> 
<dt><b>--pwdlockout</b> <i>PWDLOCKOUT</i></dt> 
<dd>Set to &quot;on&quot; to enable account lockout  </dd> 
<dt><b>--pwdunlock</b> <i>PWDUNLOCK</i></dt> 
<dd>Set to &quot;on&quot; to allow an account to become unlocked after the lockout duration  </dd> 
<dt><b>--pwdlockoutduration</b> <i>PWDLOCKOUTDURATION</i></dt> 
<dd>The number of seconds an account stays locked out  </dd> 
<dt><b>--pwdmaxfailures</b> <i>PWDMAXFAILURES</i></dt> 
<dd>The maximum number of allowed failed password attempts before the account gets locked  </dd> 
<dt><b>--pwdresetfailcount</b> <i>PWDRESETFAILCOUNT</i></dt> 
<dd>The number of seconds to wait before reducing the failed login count on an account  </dd> 
<dt><b>--pwdchecksyntax</b> <i>PWDCHECKSYNTAX</i></dt> 
<dd>Set to &quot;on&quot; to enable password syntax checking  </dd> 
<dt><b>--pwdminlen</b> <i>PWDMINLEN</i></dt> 
<dd>The minimum number of characters required in a password  </dd> 
<dt><b>--pwdmindigits</b> <i>PWDMINDIGITS</i></dt> 
<dd>The minimum number of digit/number characters in a password  </dd> 
<dt><b>--pwdminalphas</b> <i>PWDMINALPHAS</i></dt> 
<dd>The minimum number of alpha characters required in a password  </dd> 
<dt><b>--pwdminuppers</b> <i>PWDMINUPPERS</i></dt> 
<dd>The minimum number of uppercase characters required in a password  </dd> 
<dt><b>--pwdminlowers</b> <i>PWDMINLOWERS</i></dt> 
<dd>The minimum number of lowercase characters required in a password  </dd> 
<dt><b>--pwdminspecials</b> <i>PWDMINSPECIALS</i></dt> 
<dd>The minimum number of special characters required in a password  </dd> 
<dt><b>--pwdmin8bits</b> <i>PWDMIN8BITS</i></dt> 
<dd>The minimum number of 8-bit characters required in a password  </dd> 
<dt><b>--pwdmaxrepeats</b> <i>PWDMAXREPEATS</i></dt> 
<dd>The maximum number of times the same character can appear sequentially in the password  </dd> 
<dt><b>--pwdpalindrome</b> <i>PWDPALINDROME</i></dt> 
<dd>Set to &quot;on&quot; to reject passwords that are palindromes  </dd> 
<dt><b>--pwdmaxseq</b> <i>PWDMAXSEQ</i></dt> 
<dd>The maximum number of allowed monotonic character sequences in a password  </dd> 
<dt><b>--pwdmaxseqsets</b> <i>PWDMAXSEQSETS</i></dt> 
<dd>The maximum number of allowed monotonic character sequences that can be duplicated in a password  </dd> 
<dt><b>--pwdmaxclasschars</b> <i>PWDMAXCLASSCHARS</i></dt> 
<dd>The maximum number of sequential characters from the same character class that is allowed in a password  </dd> 
<dt><b>--pwdmincatagories</b> <i>PWDMINCATAGORIES</i></dt> 
<dd>The minimum number of syntax category checks  </dd> 
<dt><b>--pwdmintokenlen</b> <i>PWDMINTOKENLEN</i></dt> 
<dd>Sets the smallest attribute value length that is used for trivial/user words checking. This also impacts &quot;--pwduserattrs&quot;  </dd> 
<dt><b>--pwdbadwords</b> <i>PWDBADWORDS</i></dt> 
<dd>A space-separated list of words that can not be in a password  </dd> 
<dt><b>--pwduserattrs</b> <i>PWDUSERATTRS</i></dt> 
<dd>A space-separated list of attributes whose values can not appear in the password (See &quot;--pwdmintokenlen&quot;)  </dd> 
<dt><b>--pwddictcheck</b> <i>PWDDICTCHECK</i></dt> 
<dd>Set to &quot;on&quot; to enforce CrackLib dictionary checking  </dd> 
<dt><b>--pwddictpath</b> <i>PWDDICTPATH</i></dt> 
<dd>Filesystem path to specific/custom CrackLib dictionary files  </dd> 
<dt><b>--pwptprmaxuse</b> <i>PWPTPRMAXUSE</i></dt> 
<dd>Number of times a reset password can be used for authentication  </dd> 
<dt><b>--pwptprdelayexpireat</b> <i>PWPTPRDELAYEXPIREAT</i></dt> 
<dd>Number of seconds after which a reset password expires  </dd> 
<dt><b>--pwptprdelayvalidfrom</b> <i>PWPTPRDELAYVALIDFROM</i></dt> 
<dd>Number of seconds to wait before using a reset password to authenticated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp</i> <i>remove'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp remove [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Remove local policy for this entry DN  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp</i> <i>adduser'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp adduser [-h] [--pwdscheme PWDSCHEME] <br/> [--pwdchange PWDCHANGE] <br/> [--pwdmustchange PWDMUSTCHANGE] <br/> [--pwdhistory PWDHISTORY] <br/> [--pwdhistorycount PWDHISTORYCOUNT] <br/> [--pwdadmin PWDADMIN] <br/> [--pwdadminskipupdates PWDADMINSKIPUPDATES] <br/> [--pwdtrack PWDTRACK] <br/> [--pwdwarning PWDWARNING] <br/> [--pwdexpire PWDEXPIRE] <br/> [--pwdmaxage PWDMAXAGE] <br/> [--pwdminage PWDMINAGE] <br/> [--pwdgracelimit PWDGRACELIMIT] <br/> [--pwdsendexpiring PWDSENDEXPIRING] <br/> [--pwdlockout PWDLOCKOUT] <br/> [--pwdunlock PWDUNLOCK] <br/> [--pwdlockoutduration PWDLOCKOUTDURATION] <br/> [--pwdmaxfailures PWDMAXFAILURES] <br/> [--pwdresetfailcount PWDRESETFAILCOUNT] <br/> [--pwdchecksyntax PWDCHECKSYNTAX] <br/> [--pwdminlen PWDMINLEN] <br/> [--pwdmindigits PWDMINDIGITS] <br/> [--pwdminalphas PWDMINALPHAS] <br/> [--pwdminuppers PWDMINUPPERS] <br/> [--pwdminlowers PWDMINLOWERS] <br/> [--pwdminspecials PWDMINSPECIALS] <br/> [--pwdmin8bits PWDMIN8BITS] <br/> [--pwdmaxrepeats PWDMAXREPEATS] <br/> [--pwdpalindrome PWDPALINDROME] <br/> [--pwdmaxseq PWDMAXSEQ] <br/> [--pwdmaxseqsets PWDMAXSEQSETS] <br/> [--pwdmaxclasschars PWDMAXCLASSCHARS] <br/> [--pwdmincatagories PWDMINCATAGORIES] <br/> [--pwdmintokenlen PWDMINTOKENLEN] <br/> [--pwdbadwords PWDBADWORDS] <br/> [--pwduserattrs PWDUSERATTRS] <br/> [--pwddictcheck PWDDICTCHECK] <br/> [--pwddictpath PWDDICTPATH] <br/> [--pwptprmaxuse PWPTPRMAXUSE] <br/> [--pwptprdelayexpireat PWPTPRDELAYEXPIREAT] <br/> [--pwptprdelayvalidfrom PWPTPRDELAYVALIDFROM] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Add/replace the local password policy for this entry DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>localpwp</i> <i>adduser'</i></h2>
<dl> 
<dt><b>--pwdscheme</b> <i>PWDSCHEME</i></dt> 
<dd>The password storage scheme  </dd> 
<dt><b>--pwdchange</b> <i>PWDCHANGE</i></dt> 
<dd>Allow users to change their passwords  </dd> 
<dt><b>--pwdmustchange</b> <i>PWDMUSTCHANGE</i></dt> 
<dd>Users must change their password after it was reset by an administrator  </dd> 
<dt><b>--pwdhistory</b> <i>PWDHISTORY</i></dt> 
<dd>To enable password history set this to &quot;on&quot;, otherwise &quot;off&quot;  </dd> 
<dt><b>--pwdhistorycount</b> <i>PWDHISTORYCOUNT</i></dt> 
<dd>The number of passwords to keep in history  </dd> 
<dt><b>--pwdadmin</b> <i>PWDADMIN</i></dt> 
<dd>The DN of an entry or a group of account that can bypass password policy constraints  </dd> 
<dt><b>--pwdadminskipupdates</b> <i>PWDADMINSKIPUPDATES</i></dt> 
<dd>Set to &quot;on&quot; if the Password Admin's password update should not trigger updates to the password state attributes (passwordExpirationtime, passwordHistory, etc).  </dd> 
<dt><b>--pwdtrack</b> <i>PWDTRACK</i></dt> 
<dd>Set to &quot;on&quot; to track the time the password was last changed  </dd> 
<dt><b>--pwdwarning</b> <i>PWDWARNING</i></dt> 
<dd>Send an expiring warning if password expires within this time (in seconds)  </dd> 
<dt><b>--pwdexpire</b> <i>PWDEXPIRE</i></dt> 
<dd>Set to &quot;on&quot; to enable password expiration  </dd> 
<dt><b>--pwdmaxage</b> <i>PWDMAXAGE</i></dt> 
<dd>The password expiration time in seconds  </dd> 
<dt><b>--pwdminage</b> <i>PWDMINAGE</i></dt> 
<dd>The number of seconds that must pass before a user can change their password  </dd> 
<dt><b>--pwdgracelimit</b> <i>PWDGRACELIMIT</i></dt> 
<dd>The number of allowed logins after the password has expired  </dd> 
<dt><b>--pwdsendexpiring</b> <i>PWDSENDEXPIRING</i></dt> 
<dd>Set to &quot;on&quot; to always send the expiring control regardless of the warning period  </dd> 
<dt><b>--pwdlockout</b> <i>PWDLOCKOUT</i></dt> 
<dd>Set to &quot;on&quot; to enable account lockout  </dd> 
<dt><b>--pwdunlock</b> <i>PWDUNLOCK</i></dt> 
<dd>Set to &quot;on&quot; to allow an account to become unlocked after the lockout duration  </dd> 
<dt><b>--pwdlockoutduration</b> <i>PWDLOCKOUTDURATION</i></dt> 
<dd>The number of seconds an account stays locked out  </dd> 
<dt><b>--pwdmaxfailures</b> <i>PWDMAXFAILURES</i></dt> 
<dd>The maximum number of allowed failed password attempts before the account gets locked  </dd> 
<dt><b>--pwdresetfailcount</b> <i>PWDRESETFAILCOUNT</i></dt> 
<dd>The number of seconds to wait before reducing the failed login count on an account  </dd> 
<dt><b>--pwdchecksyntax</b> <i>PWDCHECKSYNTAX</i></dt> 
<dd>Set to &quot;on&quot; to enable password syntax checking  </dd> 
<dt><b>--pwdminlen</b> <i>PWDMINLEN</i></dt> 
<dd>The minimum number of characters required in a password  </dd> 
<dt><b>--pwdmindigits</b> <i>PWDMINDIGITS</i></dt> 
<dd>The minimum number of digit/number characters in a password  </dd> 
<dt><b>--pwdminalphas</b> <i>PWDMINALPHAS</i></dt> 
<dd>The minimum number of alpha characters required in a password  </dd> 
<dt><b>--pwdminuppers</b> <i>PWDMINUPPERS</i></dt> 
<dd>The minimum number of uppercase characters required in a password  </dd> 
<dt><b>--pwdminlowers</b> <i>PWDMINLOWERS</i></dt> 
<dd>The minimum number of lowercase characters required in a password  </dd> 
<dt><b>--pwdminspecials</b> <i>PWDMINSPECIALS</i></dt> 
<dd>The minimum number of special characters required in a password  </dd> 
<dt><b>--pwdmin8bits</b> <i>PWDMIN8BITS</i></dt> 
<dd>The minimum number of 8-bit characters required in a password  </dd> 
<dt><b>--pwdmaxrepeats</b> <i>PWDMAXREPEATS</i></dt> 
<dd>The maximum number of times the same character can appear sequentially in the password  </dd> 
<dt><b>--pwdpalindrome</b> <i>PWDPALINDROME</i></dt> 
<dd>Set to &quot;on&quot; to reject passwords that are palindromes  </dd> 
<dt><b>--pwdmaxseq</b> <i>PWDMAXSEQ</i></dt> 
<dd>The maximum number of allowed monotonic character sequences in a password  </dd> 
<dt><b>--pwdmaxseqsets</b> <i>PWDMAXSEQSETS</i></dt> 
<dd>The maximum number of allowed monotonic character sequences that can be duplicated in a password  </dd> 
<dt><b>--pwdmaxclasschars</b> <i>PWDMAXCLASSCHARS</i></dt> 
<dd>The maximum number of sequential characters from the same character class that is allowed in a password  </dd> 
<dt><b>--pwdmincatagories</b> <i>PWDMINCATAGORIES</i></dt> 
<dd>The minimum number of syntax category checks  </dd> 
<dt><b>--pwdmintokenlen</b> <i>PWDMINTOKENLEN</i></dt> 
<dd>Sets the smallest attribute value length that is used for trivial/user words checking. This also impacts &quot;--pwduserattrs&quot;  </dd> 
<dt><b>--pwdbadwords</b> <i>PWDBADWORDS</i></dt> 
<dd>A space-separated list of words that can not be in a password  </dd> 
<dt><b>--pwduserattrs</b> <i>PWDUSERATTRS</i></dt> 
<dd>A space-separated list of attributes whose values can not appear in the password (See &quot;--pwdmintokenlen&quot;)  </dd> 
<dt><b>--pwddictcheck</b> <i>PWDDICTCHECK</i></dt> 
<dd>Set to &quot;on&quot; to enforce CrackLib dictionary checking  </dd> 
<dt><b>--pwddictpath</b> <i>PWDDICTPATH</i></dt> 
<dd>Filesystem path to specific/custom CrackLib dictionary files  </dd> 
<dt><b>--pwptprmaxuse</b> <i>PWPTPRMAXUSE</i></dt> 
<dd>Number of times a reset password can be used for authentication  </dd> 
<dt><b>--pwptprdelayexpireat</b> <i>PWPTPRDELAYEXPIREAT</i></dt> 
<dd>Number of seconds after which a reset password expires  </dd> 
<dt><b>--pwptprdelayvalidfrom</b> <i>PWPTPRDELAYVALIDFROM</i></dt> 
<dd>Number of seconds to wait before using a reset password to authenticated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>localpwp</i> <i>addsubtree'</i></h2>
<p>usage: dsconf [-v] [-j] instance localpwp addsubtree [-h] <br/> [--pwdscheme PWDSCHEME] <br/> [--pwdchange PWDCHANGE] <br/> [--pwdmustchange PWDMUSTCHANGE] <br/> [--pwdhistory PWDHISTORY] <br/> [--pwdhistorycount PWDHISTORYCOUNT] <br/> [--pwdadmin PWDADMIN] <br/> [--pwdadminskipupdates PWDADMINSKIPUPDATES] <br/> [--pwdtrack PWDTRACK] <br/> [--pwdwarning PWDWARNING] <br/> [--pwdexpire PWDEXPIRE] <br/> [--pwdmaxage PWDMAXAGE] <br/> [--pwdminage PWDMINAGE] <br/> [--pwdgracelimit PWDGRACELIMIT] <br/> [--pwdsendexpiring PWDSENDEXPIRING] <br/> [--pwdlockout PWDLOCKOUT] <br/> [--pwdunlock PWDUNLOCK] <br/> [--pwdlockoutduration PWDLOCKOUTDURATION] <br/> [--pwdmaxfailures PWDMAXFAILURES] <br/> [--pwdresetfailcount PWDRESETFAILCOUNT] <br/> [--pwdchecksyntax PWDCHECKSYNTAX] <br/> [--pwdminlen PWDMINLEN] <br/> [--pwdmindigits PWDMINDIGITS] <br/> [--pwdminalphas PWDMINALPHAS] <br/> [--pwdminuppers PWDMINUPPERS] <br/> [--pwdminlowers PWDMINLOWERS] <br/> [--pwdminspecials PWDMINSPECIALS] <br/> [--pwdmin8bits PWDMIN8BITS] <br/> [--pwdmaxrepeats PWDMAXREPEATS] <br/> [--pwdpalindrome PWDPALINDROME] <br/> [--pwdmaxseq PWDMAXSEQ] <br/> [--pwdmaxseqsets PWDMAXSEQSETS] <br/> [--pwdmaxclasschars PWDMAXCLASSCHARS] <br/> [--pwdmincatagories PWDMINCATAGORIES] <br/> [--pwdmintokenlen PWDMINTOKENLEN] <br/> [--pwdbadwords PWDBADWORDS] <br/> [--pwduserattrs PWDUSERATTRS] <br/> [--pwddictcheck PWDDICTCHECK] <br/> [--pwddictpath PWDDICTPATH] <br/> [--pwptprmaxuse PWPTPRMAXUSE] <br/> [--pwptprdelayexpireat PWPTPRDELAYEXPIREAT] <br/> [--pwptprdelayvalidfrom PWPTPRDELAYVALIDFROM] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Add/replace the subtree policy for this entry DN  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>localpwp</i> <i>addsubtree'</i></h2>
<dl> 
<dt><b>--pwdscheme</b> <i>PWDSCHEME</i></dt> 
<dd>The password storage scheme  </dd> 
<dt><b>--pwdchange</b> <i>PWDCHANGE</i></dt> 
<dd>Allow users to change their passwords  </dd> 
<dt><b>--pwdmustchange</b> <i>PWDMUSTCHANGE</i></dt> 
<dd>Users must change their password after it was reset by an administrator  </dd> 
<dt><b>--pwdhistory</b> <i>PWDHISTORY</i></dt> 
<dd>To enable password history set this to &quot;on&quot;, otherwise &quot;off&quot;  </dd> 
<dt><b>--pwdhistorycount</b> <i>PWDHISTORYCOUNT</i></dt> 
<dd>The number of passwords to keep in history  </dd> 
<dt><b>--pwdadmin</b> <i>PWDADMIN</i></dt> 
<dd>The DN of an entry or a group of account that can bypass password policy constraints  </dd> 
<dt><b>--pwdadminskipupdates</b> <i>PWDADMINSKIPUPDATES</i></dt> 
<dd>Set to &quot;on&quot; if the Password Admin's password update should not trigger updates to the password state attributes (passwordExpirationtime, passwordHistory, etc).  </dd> 
<dt><b>--pwdtrack</b> <i>PWDTRACK</i></dt> 
<dd>Set to &quot;on&quot; to track the time the password was last changed  </dd> 
<dt><b>--pwdwarning</b> <i>PWDWARNING</i></dt> 
<dd>Send an expiring warning if password expires within this time (in seconds)  </dd> 
<dt><b>--pwdexpire</b> <i>PWDEXPIRE</i></dt> 
<dd>Set to &quot;on&quot; to enable password expiration  </dd> 
<dt><b>--pwdmaxage</b> <i>PWDMAXAGE</i></dt> 
<dd>The password expiration time in seconds  </dd> 
<dt><b>--pwdminage</b> <i>PWDMINAGE</i></dt> 
<dd>The number of seconds that must pass before a user can change their password  </dd> 
<dt><b>--pwdgracelimit</b> <i>PWDGRACELIMIT</i></dt> 
<dd>The number of allowed logins after the password has expired  </dd> 
<dt><b>--pwdsendexpiring</b> <i>PWDSENDEXPIRING</i></dt> 
<dd>Set to &quot;on&quot; to always send the expiring control regardless of the warning period  </dd> 
<dt><b>--pwdlockout</b> <i>PWDLOCKOUT</i></dt> 
<dd>Set to &quot;on&quot; to enable account lockout  </dd> 
<dt><b>--pwdunlock</b> <i>PWDUNLOCK</i></dt> 
<dd>Set to &quot;on&quot; to allow an account to become unlocked after the lockout duration  </dd> 
<dt><b>--pwdlockoutduration</b> <i>PWDLOCKOUTDURATION</i></dt> 
<dd>The number of seconds an account stays locked out  </dd> 
<dt><b>--pwdmaxfailures</b> <i>PWDMAXFAILURES</i></dt> 
<dd>The maximum number of allowed failed password attempts before the account gets locked  </dd> 
<dt><b>--pwdresetfailcount</b> <i>PWDRESETFAILCOUNT</i></dt> 
<dd>The number of seconds to wait before reducing the failed login count on an account  </dd> 
<dt><b>--pwdchecksyntax</b> <i>PWDCHECKSYNTAX</i></dt> 
<dd>Set to &quot;on&quot; to enable password syntax checking  </dd> 
<dt><b>--pwdminlen</b> <i>PWDMINLEN</i></dt> 
<dd>The minimum number of characters required in a password  </dd> 
<dt><b>--pwdmindigits</b> <i>PWDMINDIGITS</i></dt> 
<dd>The minimum number of digit/number characters in a password  </dd> 
<dt><b>--pwdminalphas</b> <i>PWDMINALPHAS</i></dt> 
<dd>The minimum number of alpha characters required in a password  </dd> 
<dt><b>--pwdminuppers</b> <i>PWDMINUPPERS</i></dt> 
<dd>The minimum number of uppercase characters required in a password  </dd> 
<dt><b>--pwdminlowers</b> <i>PWDMINLOWERS</i></dt> 
<dd>The minimum number of lowercase characters required in a password  </dd> 
<dt><b>--pwdminspecials</b> <i>PWDMINSPECIALS</i></dt> 
<dd>The minimum number of special characters required in a password  </dd> 
<dt><b>--pwdmin8bits</b> <i>PWDMIN8BITS</i></dt> 
<dd>The minimum number of 8-bit characters required in a password  </dd> 
<dt><b>--pwdmaxrepeats</b> <i>PWDMAXREPEATS</i></dt> 
<dd>The maximum number of times the same character can appear sequentially in the password  </dd> 
<dt><b>--pwdpalindrome</b> <i>PWDPALINDROME</i></dt> 
<dd>Set to &quot;on&quot; to reject passwords that are palindromes  </dd> 
<dt><b>--pwdmaxseq</b> <i>PWDMAXSEQ</i></dt> 
<dd>The maximum number of allowed monotonic character sequences in a password  </dd> 
<dt><b>--pwdmaxseqsets</b> <i>PWDMAXSEQSETS</i></dt> 
<dd>The maximum number of allowed monotonic character sequences that can be duplicated in a password  </dd> 
<dt><b>--pwdmaxclasschars</b> <i>PWDMAXCLASSCHARS</i></dt> 
<dd>The maximum number of sequential characters from the same character class that is allowed in a password  </dd> 
<dt><b>--pwdmincatagories</b> <i>PWDMINCATAGORIES</i></dt> 
<dd>The minimum number of syntax category checks  </dd> 
<dt><b>--pwdmintokenlen</b> <i>PWDMINTOKENLEN</i></dt> 
<dd>Sets the smallest attribute value length that is used for trivial/user words checking. This also impacts &quot;--pwduserattrs&quot;  </dd> 
<dt><b>--pwdbadwords</b> <i>PWDBADWORDS</i></dt> 
<dd>A space-separated list of words that can not be in a password  </dd> 
<dt><b>--pwduserattrs</b> <i>PWDUSERATTRS</i></dt> 
<dd>A space-separated list of attributes whose values can not appear in the password (See &quot;--pwdmintokenlen&quot;)  </dd> 
<dt><b>--pwddictcheck</b> <i>PWDDICTCHECK</i></dt> 
<dd>Set to &quot;on&quot; to enforce CrackLib dictionary checking  </dd> 
<dt><b>--pwddictpath</b> <i>PWDDICTPATH</i></dt> 
<dd>Filesystem path to specific/custom CrackLib dictionary files  </dd> 
<dt><b>--pwptprmaxuse</b> <i>PWPTPRMAXUSE</i></dt> 
<dd>Number of times a reset password can be used for authentication  </dd> 
<dt><b>--pwptprdelayexpireat</b> <i>PWPTPRDELAYEXPIREAT</i></dt> 
<dd>Number of seconds after which a reset password expires  </dd> 
<dt><b>--pwptprdelayvalidfrom</b> <i>PWPTPRDELAYVALIDFROM</i></dt> 
<dd>Number of seconds to wait before using a reset password to authenticated  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication [-h] <br/> {enable,disable,get-ruv,list,status,winsync-status,promote,create-manager,delete-manager,demote,get,set-changelog,get-changelog,export-changelog,import-changelog,set,monitor,lag-report} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf replication'</i></h2>
<dl> 
<dt><b>dsconf replication</b> <i>enable</i></dt> 
<dd>Enable replication for a suffix</dd> 
<dt><b>dsconf replication</b> <i>disable</i></dt> 
<dd>Disable replication for a suffix</dd> 
<dt><b>dsconf replication</b> <i>get-ruv</i></dt> 
<dd>Display the database RUV entry for a suffix</dd> 
<dt><b>dsconf replication</b> <i>list</i></dt> 
<dd>Lists all the replicated suffixes</dd> 
<dt><b>dsconf replication</b> <i>status</i></dt> 
<dd>Display the current status of all the replication agreements</dd> 
<dt><b>dsconf replication</b> <i>winsync-status</i></dt> 
<dd>Display the current status of all the replication agreements</dd> 
<dt><b>dsconf replication</b> <i>promote</i></dt> 
<dd>Promote a replica to a hub or supplier</dd> 
<dt><b>dsconf replication</b> <i>create-manager</i></dt> 
<dd>Create a replication manager entry</dd> 
<dt><b>dsconf replication</b> <i>delete-manager</i></dt> 
<dd>Delete a replication manager entry</dd> 
<dt><b>dsconf replication</b> <i>demote</i></dt> 
<dd>Demote replica to a hub or consumer</dd> 
<dt><b>dsconf replication</b> <i>get</i></dt> 
<dd>Display the replication configuration</dd> 
<dt><b>dsconf replication</b> <i>set-changelog</i></dt> 
<dd>Set replication changelog attributes</dd> 
<dt><b>dsconf replication</b> <i>get-changelog</i></dt> 
<dd>Display replication changelog attributes</dd> 
<dt><b>dsconf replication</b> <i>export-changelog</i></dt> 
<dd>Export the Directory Server replication changelog to an LDIF file</dd> 
<dt><b>dsconf replication</b> <i>import-changelog</i></dt> 
<dd>Restore/import Directory Server replication change log from an LDIF file. This is typically used when managing changelog encryption</dd> 
<dt><b>dsconf replication</b> <i>set</i></dt> 
<dd>Set an attribute in the replication configuration</dd> 
<dt><b>dsconf replication</b> <i>monitor</i></dt> 
<dd>Display the full replication topology report</dd> 
<dt><b>dsconf replication</b> <i>lag-report</i></dt> 
<dd>Generate detailed replication lag monitoring report  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication enable [-h] --suffix SUFFIX <br/> --role ROLE <br/> [--replica-id REPLICA_ID] <br/> [--bind-group-dn BIND_GROUP_DN] <br/> [--bind-dn BIND_DN] <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>enable'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the suffix to be enabled for replication  </dd> 
<dt><b>--role</b> <i>ROLE</i></dt> 
<dd>Sets the replication role: &quot;supplier&quot;, &quot;hub&quot;, or &quot;consumer&quot;  </dd> 
<dt><b>--replica-id</b> <i>REPLICA_ID</i></dt> 
<dd>Sets the replication identifier for a &quot;supplier&quot;. Values range from 1 - 65534  </dd> 
<dt><b>--bind-group-dn</b> <i>BIND_GROUP_DN</i></dt> 
<dd>Sets a group entry DN containing members that are &quot;bind/supplier&quot; DNs  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the bind or supplier DN that can make replication updates  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the password for replication manager (--bind-dn). This will create the manager entry if a value is set  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for password  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication disable [-h] --suffix SUFFIX</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>disable'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the suffix to have replication disabled  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>get-ruv'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication get-ruv [-h] --suffix SUFFIX</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>get-ruv'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replicated suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication status [-h] --suffix SUFFIX <br/> [--bind-dn BIND_DN] <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>status'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the DN to use to authenticate to the consumer. If not set, current instance's root DN will be used. It will be used for all agreements  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the password for the bind DN. It will be used for all agreements  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password. It will be used for all agreements  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for passwords for each agreement's instance separately  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>winsync-status'</i></h2>
<p>usage: dsconf instance [-v] [-j] replication winsync-status <br/> [-h] --suffix SUFFIX [--bind-dn BIND_DN] [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] [--bind-passwd-prompt]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>winsync-status'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the DN to use to authenticate to the consumer. Currectly not used  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the password of the bind DN. Currectly not used  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password. Currectly not used  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for password. Currectly not used  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>promote'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication promote [-h] --suffix SUFFIX <br/> --newrole NEWROLE <br/> [--replica-id REPLICA_ID] <br/> [--bind-group-dn BIND_GROUP_DN] <br/> [--bind-dn BIND_DN]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>promote'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix to promote  </dd> 
<dt><b>--newrole</b> <i>NEWROLE</i></dt> 
<dd>Sets the new replica role to &quot;hub&quot; or &quot;supplier&quot;  </dd> 
<dt><b>--replica-id</b> <i>REPLICA_ID</i></dt> 
<dd>Sets the replication identifier for a &quot;supplier&quot;. Values range from 1 - 65534  </dd> 
<dt><b>--bind-group-dn</b> <i>BIND_GROUP_DN</i></dt> 
<dd>Sets a group entry DN containing members that are &quot;bind/supplier&quot; DNs  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the bind or supplier DN that can make replication updates  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>create-manager'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication create-manager <br/> [-h] [--name NAME] [--passwd PASSWD] [--passwd-file PASSWD_FILE] <br/> [--bind-passwd-file BIND_PASSWD_FILE] [--suffix SUFFIX]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>create-manager'</i></h2>
<dl> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Sets the name of the new replication manager entry.For example, if the name is &quot;replication manager&quot; then the new manager entry's DN would be &quot;cn=replication manager,cn=config&quot;.  </dd> 
<dt><b>--passwd</b> <i>PASSWD</i></dt> 
<dd>Sets the password for replication manager. If not provided, you will be prompted for the password  </dd> 
<dt><b>--passwd-file</b> <i>PASSWD_FILE</i></dt> 
<dd>File containing the password for back compatibility  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>The DN of the replication suffix whose replication configuration you want to add this new manager to (OPTIONAL)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>delete-manager'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication delete-manager <br/> [-h] [--name NAME] [--suffix SUFFIX]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>delete-manager'</i></h2>
<dl> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Sets the name of the replication manager entry under cn=config: &quot;cn=NAME,cn=config&quot;  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix whose replication configuration you want to remove this manager from (OPTIONAL)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>demote'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication demote [-h] --suffix SUFFIX <br/> --newrole NEWROLE</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>demote'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--newrole</b> <i>NEWROLE</i></dt> 
<dd>Sets the new replication role to &quot;hub&quot;, or &quot;consumer&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication get [-h] --suffix SUFFIX</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>get'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the suffix DN for the replication configuration to display  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>set-changelog'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication set-changelog [-h] <br/> --suffix SUFFIX <br/> [--max-entries MAX_ENTRIES] <br/> [--max-age MAX_AGE] <br/> [--trim-interval TRIM_INTERVAL] <br/> [--encrypt] <br/> [--disable-encrypt]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>set-changelog'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the suffix that uses the changelog  </dd> 
<dt><b>--max-entries</b> <i>MAX_ENTRIES</i></dt> 
<dd>Sets the maximum number of entries to get in the replication changelog  </dd> 
<dt><b>--max-age</b> <i>MAX_AGE</i></dt> 
<dd>Specifies the maximum age of any entry in the changelog. The value must be a number followed by a duration unit [sSmMhHdDwW].  </dd> 
<dt><b>--trim-interval</b> <i>TRIM_INTERVAL</i></dt> 
<dd>Sets the interval to check if the replication changelog can be trimmed  </dd> 
<dt><b>--encrypt</b></dt> 
<dd>Sets the replication changelog to use encryption. You must export and import the changelog after setting this.  </dd> 
<dt><b>--disable-encrypt</b></dt> 
<dd>Sets the replication changelog to not use encryption. You must export and import the changelog after setting this.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>get-changelog'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication get-changelog [-h] <br/> --suffix SUFFIX</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>get-changelog'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the suffix that uses the changelog  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>export-changelog'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication export-changelog <br/> [-h] {to-ldif,default} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf replication export-changelog'</i></h2>
<dl> 
<dt><b>dsconf replication export-changelog</b> <i>to-ldif</i></dt> 
<dd>Sets the LDIF file name. This is typically used for setting up changelog encryption</dd> 
<dt><b>dsconf replication export-changelog</b> <i>default</i></dt> 
<dd>Export the replication changelog to the server's default LDIF directory  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>export-changelog</i> <i>to-ldif'</i></h2>
<p>usage: dsconf instance [-v] [-j] replication export-changelog to-ldif <br/> [-h] [-c] [-d] [-l] [-i CHANGELOG_LDIF] -o OUTPUT_FILE -r REPLICA_ROOT</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>export-changelog</i> <i>to-ldif'</i></h2>
<dl> 
<dt><b>-c</b>, <b>--csn-only</b></dt> 
<dd>Enables to export and interpret CSN only. This option can be used with or without -i option. The LDIF file that is generated can not be imported and is only used for debugging purposes.  </dd> 
<dt><b>-d</b>, <b>--decode</b></dt> 
<dd>Decodes the base64 values in each changelog entry. The LDIF file that is generated can not be imported and is only used for debugging purposes.  </dd> 
<dt><b>-l</b>, <b>--preserve-ldif-done</b></dt> 
<dd>Preserves generated LDIF &quot;files.done&quot; files in changelog directory.  </dd> 
<dt><b>-i</b> <i>CHANGELOG_LDIF</i>, <b>--changelog-ldif</b> <i>CHANGELOG_LDIF</i></dt> 
<dd>Decodes changes in an LDIF file. Use this option if you already have a changelog LDIF file, but the changes in that file are encoded.  </dd> 
<dt><b>-o</b> <i>OUTPUT_FILE</i>, <b>--output-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Sets the path name for the final result  </dd> 
<dt><b>-r</b> <i>REPLICA_ROOT</i>, <b>--replica-root</b> <i>REPLICA_ROOT</i></dt> 
<dd>Specifies the replica root whose changelog you want to export  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>export-changelog</i> <i>default'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication export-changelog default <br/> [-h] -r REPLICA_ROOT</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>export-changelog</i> <i>default'</i></h2>
<dl> 
<dt><b>-r</b> <i>REPLICA_ROOT</i>, <b>--replica-root</b> <i>REPLICA_ROOT</i></dt> 
<dd>Specifies the replica root whose changelog you want to export  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>import-changelog'</i></h2>
<p>usage: dsconf instance [-v] [-j] replication import-changelog <br/> [-h] {from-ldif,default} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf replication import-changelog'</i></h2>
<dl> 
<dt><b>dsconf replication import-changelog</b> <i>from-ldif</i></dt> 
<dd>Restore/import a specific single LDIF file</dd> 
<dt><b>dsconf replication import-changelog</b> <i>default</i></dt> 
<dd>Import the default changelog LDIF file created by the server  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>import-changelog</i> <i>from-ldif'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication import-changelog from-ldif <br/> [-h] -r REPLICA_ROOT LDIF_PATH</p>

<dl> 
<dt><b>LDIF_PATH</b></dt> 
<dd>The path of the changelog LDIF file  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>import-changelog</i> <i>from-ldif'</i></h2>
<dl> 
<dt><b>-r</b> <i>REPLICA_ROOT</i>, <b>--replica-root</b> <i>REPLICA_ROOT</i></dt> 
<dd>Specifies the replica root whose changelog you want to import  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>import-changelog</i> <i>default'</i></h2>
<p>usage: dsconf instance [-v] [-j] replication import-changelog default <br/> [-h] -r REPLICA_ROOT</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>import-changelog</i> <i>default'</i></h2>
<dl> 
<dt><b>-r</b> <i>REPLICA_ROOT</i>, <b>--replica-root</b> <i>REPLICA_ROOT</i></dt> 
<dd>Specifies the replica root whose changelog you want to import  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication set [-h] --suffix SUFFIX <br/> [--repl-add-bind-dn REPL_ADD_BIND_DN] <br/> [--repl-del-bind-dn REPL_DEL_BIND_DN] <br/> [--repl-add-ref REPL_ADD_REF] <br/> [--repl-del-ref REPL_DEL_REF] <br/> [--repl-purge-delay REPL_PURGE_DELAY] <br/> [--repl-tombstone-purge-interval REPL_TOMBSTONE_PURGE_INTERVAL] <br/> [--repl-fast-tombstone-purging REPL_FAST_TOMBSTONE_PURGING] <br/> [--repl-bind-group REPL_BIND_GROUP] <br/> [--repl-bind-group-interval REPL_BIND_GROUP_INTERVAL] <br/> [--repl-protocol-timeout REPL_PROTOCOL_TIMEOUT] <br/> [--repl-backoff-max REPL_BACKOFF_MAX] <br/> [--repl-backoff-min REPL_BACKOFF_MIN] <br/> [--repl-release-timeout REPL_RELEASE_TIMEOUT] <br/> [--repl-keepalive-update-interval REPL_KEEPALIVE_UPDATE_INTERVAL]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>set'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--repl-add-bind-dn</b> <i>REPL_ADD_BIND_DN</i></dt> 
<dd>Adds a bind (supplier) DN  </dd> 
<dt><b>--repl-del-bind-dn</b> <i>REPL_DEL_BIND_DN</i></dt> 
<dd>Removes a bind (supplier) DN  </dd> 
<dt><b>--repl-add-ref</b> <i>REPL_ADD_REF</i></dt> 
<dd>Adds a replication referral (for consumers only)  </dd> 
<dt><b>--repl-del-ref</b> <i>REPL_DEL_REF</i></dt> 
<dd>Removes a replication referral (for conusmers only)  </dd> 
<dt><b>--repl-purge-delay</b> <i>REPL_PURGE_DELAY</i></dt> 
<dd>Sets the replication purge delay  </dd> 
<dt><b>--repl-tombstone-purge-interval</b> <i>REPL_TOMBSTONE_PURGE_INTERVAL</i></dt> 
<dd>Sets the interval in seconds to check for tombstones that can be purged  </dd> 
<dt><b>--repl-fast-tombstone-purging</b> <i>REPL_FAST_TOMBSTONE_PURGING</i></dt> 
<dd>Enables or disables improving the tombstone purging performance  </dd> 
<dt><b>--repl-bind-group</b> <i>REPL_BIND_GROUP</i></dt> 
<dd>Sets a group entry DN containing members that are &quot;bind/supplier&quot; DNs  </dd> 
<dt><b>--repl-bind-group-interval</b> <i>REPL_BIND_GROUP_INTERVAL</i></dt> 
<dd>Sets an interval in seconds to check if the bind group has been updated  </dd> 
<dt><b>--repl-protocol-timeout</b> <i>REPL_PROTOCOL_TIMEOUT</i></dt> 
<dd>Sets a timeout in seconds on how long to wait before stopping replication when the server is under load  </dd> 
<dt><b>--repl-backoff-max</b> <i>REPL_BACKOFF_MAX</i></dt> 
<dd>The maximum time in seconds a replication agreement should stay in a backoff state while waiting to acquire the consumer. Default is 300 seconds  </dd> 
<dt><b>--repl-backoff-min</b> <i>REPL_BACKOFF_MIN</i></dt> 
<dd>The starting time in seconds a replication agreement should stay in a backoff state while waiting to acquire the consumer. Default is 3 seconds  </dd> 
<dt><b>--repl-release-timeout</b> <i>REPL_RELEASE_TIMEOUT</i></dt> 
<dd>A timeout in seconds a replication supplier should send updates before it yields its replication session  </dd> 
<dt><b>--repl-keepalive-update-interval</b> <i>REPL_KEEPALIVE_UPDATE_INTERVAL</i></dt> 
<dd>Interval in seconds for how often the server will apply an internal update to keep the RUV from getting stale. The default is 1 hour (3600 seconds)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>monitor'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication monitor [-h] <br/> [-c [CONNECTIONS ...]] <br/> [-a [ALIASES ...]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>replication</i> <i>monitor'</i></h2>
<dl> 
<dt><b>-c</b> <i>[CONNECTIONS ...]</i>, <b>--connections</b> <i>[CONNECTIONS ...]</i></dt> 
<dd>Sets the connection values for monitoring other not connected topologies. The format: 'host:port:binddn:bindpwd'. You can use regex for host and port. You can set bindpwd to * and it will be requested at the runtime or you can include the path to the password file in square brackets - [~/pwd.txt]  </dd> 
<dt><b>-a</b> <i>[ALIASES ...]</i>, <b>--aliases</b> <i>[ALIASES ...]</i></dt> 
<dd>Enables displaying an alias instead of host:port, if an alias is assigned to a host:port combination. The format: alias=host:port  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<p>usage: dsconf [-v] [-j] instance replication lag-report [-h] <br/> --log-dirs LOG_DIRS [LOG_DIRS ...] <br/> --suffixes SUFFIXES [SUFFIXES ...] <br/> --output-dir OUTPUT_DIR <br/> [--output-format OUTPUT_FORMAT [OUTPUT_FORMAT ...]] <br/> [--json] <br/> [--only-fully-replicated | <br/> --only-not-replicated] <br/> [--lag-time-lowest LAG_TIME_LOWEST] <br/> [--etime-lowest ETIME_LOWEST] <br/> [--start-time START_TIME] <br/> [--end-time END_TIME] <br/> [--utc-offset UTC_OFFSET] <br/> [--anonymous] <br/> [--precision {fast,balanced,full}] <br/> [--max-chart-points MAX_CHART_POINTS]</p>
 <h2>INPUT OPTIONS <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<dl> 
<dt><b>--log-dirs</b> <i>LOG_DIRS [LOG_DIRS ...]</i></dt> 
<dd>List of log directories to analyze  </dd> 
<dt><b>--suffixes</b> <i>SUFFIXES [SUFFIXES ...]</i></dt> 
<dd>List of suffixes to analyze  </dd>
</dl> <h2>OUTPUT OPTIONS <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<dl> 
<dt><b>--output-dir</b> <i>OUTPUT_DIR</i></dt> 
<dd>Directory to write analysis reports to  </dd> 
<dt><b>--output-format</b> <i>OUTPUT_FORMAT [OUTPUT_FORMAT ...]</i></dt> 
<dd>One or more output formats: html, json, png, csv. Default: html  </dd> 
<dt><b>--json</b></dt> 
<dd>Output the result as JSON (for UI integration/programmatic use)  </dd>
</dl> <h2>FILTERING OPTIONS <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<dl> 
<dt><b>--only-fully-replicated</b></dt> 
<dd>Show only fully replicated entries  </dd> 
<dt><b>--only-not-replicated</b></dt> 
<dd>Show only entries that failed to replicate  </dd> 
<dt><b>--lag-time-lowest</b> <i>LAG_TIME_LOWEST</i></dt> 
<dd>Filter entries with lag time above this threshold (seconds)  </dd> 
<dt><b>--etime-lowest</b> <i>ETIME_LOWEST</i></dt> 
<dd>Filter entries with etime above this threshold (seconds)  </dd>
</dl> <h2>TIME RANGE OPTIONS <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<dl> 
<dt><b>--start-time</b> <i>START_TIME</i></dt> 
<dd>Start time for analysis (YYYY-MM-DD HH:MM:SS)  </dd> 
<dt><b>--end-time</b> <i>END_TIME</i></dt> 
<dd>End time for analysis (YYYY-MM-DD HH:MM:SS)  </dd>
</dl> <h2>ADDITIONAL OPTIONS <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<dl> 
<dt><b>--utc-offset</b> <i>UTC_OFFSET</i></dt> 
<dd>UTC offset in ±HHMM format (e.g., -0400, +0530)  </dd> 
<dt><b>--anonymous</b></dt> 
<dd>Anonymize server names in the report  </dd>
</dl> <h2>PERFORMANCE OPTIONS <i>'dsconf</i> <i>replication</i> <i>lag-report'</i></h2>
<dl> 
<dt><b>--precision</b> <i>{fast,balanced,full}</i></dt> 
<dd>Analysis precision vs speed: fast (more sampling), balanced (default), full (no sampling)  </dd> 
<dt><b>--max-chart-points</b> <i>MAX_CHART_POINTS</i></dt> 
<dd>Maximum total data points to include across all chart series (sampling applied if exceeded). Default depends on --precision  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt [-h] <br/> {list,enable,disable,init,init-status,poke,status,delete,create,set,get} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf repl-agmt'</i></h2>
<dl> 
<dt><b>dsconf repl-agmt</b> <i>list</i></dt> 
<dd>List all replication agreements</dd> 
<dt><b>dsconf repl-agmt</b> <i>enable</i></dt> 
<dd>Enable replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>disable</i></dt> 
<dd>Disable replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>init</i></dt> 
<dd>Initialize replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>init-status</i></dt> 
<dd>Check the agreement initialization status</dd> 
<dt><b>dsconf repl-agmt</b> <i>poke</i></dt> 
<dd>Trigger replication to send updates now</dd> 
<dt><b>dsconf repl-agmt</b> <i>status</i></dt> 
<dd>Displays the current status of the replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>delete</i></dt> 
<dd>Delete replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>create</i></dt> 
<dd>Initialize replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>set</i></dt> 
<dd>Set an attribute in the replication agreement</dd> 
<dt><b>dsconf repl-agmt</b> <i>get</i></dt> 
<dd>Get replication configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt list [-h] --suffix SUFFIX <br/> [--entry ENTRY]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>list'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the suffix to look up replication agreements for  </dd> 
<dt><b>--entry</b> <i>ENTRY</i></dt> 
<dd>Returns the entire entry for each agreement  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt enable [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>enable'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt disable [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>disable'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>init'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt init [-h] --suffix SUFFIX AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>init'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>init-status'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt init-status [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>init-status'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>poke'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt poke [-h] --suffix SUFFIX AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>poke'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt status [-h] --suffix SUFFIX <br/> [--bind-dn BIND_DN] <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt] <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>status'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the DN to use to authenticate to the consumer. If not set, current instance's root DN will be used. It will be used for all agreements  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the password for the bind DN. It will be used for all agreements  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password. It will be used for all agreements  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for passwords for each agreement's instance separately  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt delete [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>delete'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>create'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt create [-h] --suffix SUFFIX <br/> --host HOST --port PORT <br/> --conn-protocol CONN_PROTOCOL <br/> [--bind-dn BIND_DN] <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt] <br/> --bind-method BIND_METHOD <br/> [--frac-list FRAC_LIST] <br/> [--frac-list-total FRAC_LIST_TOTAL] <br/> [--strip-list STRIP_LIST] <br/> [--schedule SCHEDULE] <br/> [--conn-timeout CONN_TIMEOUT] <br/> [--protocol-timeout PROTOCOL_TIMEOUT] <br/> [--wait-async-results WAIT_ASYNC_RESULTS] <br/> [--busy-wait-time BUSY_WAIT_TIME] <br/> [--session-pause-time SESSION_PAUSE_TIME] <br/> [--flow-control-window FLOW_CONTROL_WINDOW] <br/> [--flow-control-pause FLOW_CONTROL_PAUSE] <br/> [--bootstrap-bind-dn BOOTSTRAP_BIND_DN] <br/> [--bootstrap-bind-passwd BOOTSTRAP_BIND_PASSWD] <br/> [--bootstrap-bind-passwd-file BOOTSTRAP_BIND_PASSWD_FILE] <br/> [--bootstrap-bind-passwd-prompt] <br/> [--bootstrap-conn-protocol BOOTSTRAP_CONN_PROTOCOL] <br/> [--bootstrap-bind-method BOOTSTRAP_BIND_METHOD] <br/> [--init] <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>create'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--host</b> <i>HOST</i></dt> 
<dd>Sets the hostname of the remote replica  </dd> 
<dt><b>--port</b> <i>PORT</i></dt> 
<dd>Sets the port number of the remote replica  </dd> 
<dt><b>--conn-protocol</b> <i>CONN_PROTOCOL</i></dt> 
<dd>Sets the replication connection protocol: LDAP, LDAPS, or StartTLS  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the bind DN the agreement uses to authenticate to the replica  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the credentials for the bind DN  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for password  </dd> 
<dt><b>--bind-method</b> <i>BIND_METHOD</i></dt> 
<dd>Sets the bind method: &quot;SIMPLE&quot;, &quot;SSLCLIENTAUTH&quot;, &quot;SASL/DIGEST&quot;, or &quot;SASL/GSSAPI&quot;  </dd> 
<dt><b>--frac-list</b> <i>FRAC_LIST</i></dt> 
<dd>Sets the list of attributes to NOT replicate to the consumer during incremental updates  </dd> 
<dt><b>--frac-list-total</b> <i>FRAC_LIST_TOTAL</i></dt> 
<dd>Sets the list of attributes to NOT replicate during a total initialization  </dd> 
<dt><b>--strip-list</b> <i>STRIP_LIST</i></dt> 
<dd>Sets a list of attributes that are removed from updates only if the event would otherwise be empty. Typically this is set to &quot;modifiersname&quot; and &quot;modifytimestmap&quot;  </dd> 
<dt><b>--schedule</b> <i>SCHEDULE</i></dt> 
<dd>Sets the replication update schedule: 'HHMM-HHMM DDDDDDD' D = 0-6 (Sunday - Saturday).  </dd> 
<dt><b>--conn-timeout</b> <i>CONN_TIMEOUT</i></dt> 
<dd>Sets the timeout used for replication connections  </dd> 
<dt><b>--protocol-timeout</b> <i>PROTOCOL_TIMEOUT</i></dt> 
<dd>Sets a timeout in seconds on how long to wait before stopping replication when the server is under load  </dd> 
<dt><b>--wait-async-results</b> <i>WAIT_ASYNC_RESULTS</i></dt> 
<dd>Sets the amount of time in milliseconds the server waits if the consumer is not ready before resending data  </dd> 
<dt><b>--busy-wait-time</b> <i>BUSY_WAIT_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait after a consumer sends back a busy response before making another attempt to acquire access.  </dd> 
<dt><b>--session-pause-time</b> <i>SESSION_PAUSE_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait between update sessions.  </dd> 
<dt><b>--flow-control-window</b> <i>FLOW_CONTROL_WINDOW</i></dt> 
<dd>Sets the maximum number of entries and updates sent by a supplier, which are not acknowledged by the consumer.  </dd> 
<dt><b>--flow-control-pause</b> <i>FLOW_CONTROL_PAUSE</i></dt> 
<dd>Sets the time in milliseconds to pause after reaching the number of entries and updates set in &quot;--flow-control-window&quot;  </dd> 
<dt><b>--bootstrap-bind-dn</b> <i>BOOTSTRAP_BIND_DN</i></dt> 
<dd>Sets an optional bind DN the agreement can use to bootstrap initialization when bind groups are being used  </dd> 
<dt><b>--bootstrap-bind-passwd</b> <i>BOOTSTRAP_BIND_PASSWD</i></dt> 
<dd>Sets the bootstrap credentials for the bind DN  </dd> 
<dt><b>--bootstrap-bind-passwd-file</b> <i>BOOTSTRAP_BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bootstrap-bind-passwd-prompt</b></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bootstrap-conn-protocol</b> <i>BOOTSTRAP_CONN_PROTOCOL</i></dt> 
<dd>Sets the replication bootstrap connection protocol: LDAP, LDAPS, or StartTLS  </dd> 
<dt><b>--bootstrap-bind-method</b> <i>BOOTSTRAP_BIND_METHOD</i></dt> 
<dd>Sets the bind method: &quot;SIMPLE&quot;, or &quot;SSLCLIENTAUTH&quot;  </dd> 
<dt><b>--init</b></dt> 
<dd>Initializes the agreement after creating it  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt set [-h] --suffix SUFFIX <br/> [--host HOST] [--port PORT] <br/> [--conn-protocol CONN_PROTOCOL] <br/> [--bind-dn BIND_DN] <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt] <br/> [--bind-method BIND_METHOD] <br/> [--frac-list FRAC_LIST] <br/> [--frac-list-total FRAC_LIST_TOTAL] <br/> [--strip-list STRIP_LIST] <br/> [--schedule SCHEDULE] <br/> [--conn-timeout CONN_TIMEOUT] <br/> [--protocol-timeout PROTOCOL_TIMEOUT] <br/> [--wait-async-results WAIT_ASYNC_RESULTS] <br/> [--busy-wait-time BUSY_WAIT_TIME] <br/> [--session-pause-time SESSION_PAUSE_TIME] <br/> [--flow-control-window FLOW_CONTROL_WINDOW] <br/> [--flow-control-pause FLOW_CONTROL_PAUSE] <br/> [--bootstrap-bind-dn BOOTSTRAP_BIND_DN] <br/> [--bootstrap-bind-passwd BOOTSTRAP_BIND_PASSWD] <br/> [--bootstrap-bind-passwd-file BOOTSTRAP_BIND_PASSWD_FILE] <br/> [--bootstrap-bind-passwd-prompt] <br/> [--bootstrap-conn-protocol BOOTSTRAP_CONN_PROTOCOL] <br/> [--bootstrap-bind-method BOOTSTRAP_BIND_METHOD] <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>set'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd> 
<dt><b>--host</b> <i>HOST</i></dt> 
<dd>Sets the hostname of the remote replica  </dd> 
<dt><b>--port</b> <i>PORT</i></dt> 
<dd>Sets the port number of the remote replica  </dd> 
<dt><b>--conn-protocol</b> <i>CONN_PROTOCOL</i></dt> 
<dd>Sets the replication connection protocol: LDAP, LDAPS, or StartTLS  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the Bind DN the agreement uses to authenticate to the replica  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the credentials for the bind DN  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for password  </dd> 
<dt><b>--bind-method</b> <i>BIND_METHOD</i></dt> 
<dd>Sets the bind method: &quot;SIMPLE&quot;, &quot;SSLCLIENTAUTH&quot;, &quot;SASL/DIGEST&quot;, or &quot;SASL/GSSAPI&quot;  </dd> 
<dt><b>--frac-list</b> <i>FRAC_LIST</i></dt> 
<dd>Sets a list of attributes to NOT replicate to the consumer during incremental updates  </dd> 
<dt><b>--frac-list-total</b> <i>FRAC_LIST_TOTAL</i></dt> 
<dd>Sets a list of attributes to NOT replicate during a total initialization  </dd> 
<dt><b>--strip-list</b> <i>STRIP_LIST</i></dt> 
<dd>Sets a list of attributes that are removed from updates only if the event would otherwise be empty. Typically this is set to &quot;modifiersname&quot; and &quot;modifytimestmap&quot;  </dd> 
<dt><b>--schedule</b> <i>SCHEDULE</i></dt> 
<dd>Sets the replication update schedule: 'HHMM-HHMM DDDDDDD' D = 0-6 (Sunday - Saturday).  </dd> 
<dt><b>--conn-timeout</b> <i>CONN_TIMEOUT</i></dt> 
<dd>Sets the timeout used for replication connections  </dd> 
<dt><b>--protocol-timeout</b> <i>PROTOCOL_TIMEOUT</i></dt> 
<dd>Sets a timeout in seconds on how long to wait before stopping replication when the server is under load  </dd> 
<dt><b>--wait-async-results</b> <i>WAIT_ASYNC_RESULTS</i></dt> 
<dd>Sets the amount of time in milliseconds the server waits if the consumer is not ready before resending data  </dd> 
<dt><b>--busy-wait-time</b> <i>BUSY_WAIT_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait after a consumer sends back a busy response before making another attempt to acquire access.  </dd> 
<dt><b>--session-pause-time</b> <i>SESSION_PAUSE_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait between update sessions.  </dd> 
<dt><b>--flow-control-window</b> <i>FLOW_CONTROL_WINDOW</i></dt> 
<dd>Sets the maximum number of entries and updates sent by a supplier, which are not acknowledged by the consumer.  </dd> 
<dt><b>--flow-control-pause</b> <i>FLOW_CONTROL_PAUSE</i></dt> 
<dd>Sets the time in milliseconds to pause after reaching the number of entries and updates set in &quot;--flow-control-window&quot;  </dd> 
<dt><b>--bootstrap-bind-dn</b> <i>BOOTSTRAP_BIND_DN</i></dt> 
<dd>Sets an optional bind DN the agreement can use to bootstrap initialization when bind groups are being used  </dd> 
<dt><b>--bootstrap-bind-passwd</b> <i>BOOTSTRAP_BIND_PASSWD</i></dt> 
<dd>sets the bootstrap credentials for the bind DN  </dd> 
<dt><b>--bootstrap-bind-passwd-file</b> <i>BOOTSTRAP_BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bootstrap-bind-passwd-prompt</b></dt> 
<dd>Prompt for password  </dd> 
<dt><b>--bootstrap-conn-protocol</b> <i>BOOTSTRAP_CONN_PROTOCOL</i></dt> 
<dd>Sets the replication bootstrap connection protocol: LDAP, LDAPS, or StartTLS  </dd> 
<dt><b>--bootstrap-bind-method</b> <i>BOOTSTRAP_BIND_METHOD</i></dt> 
<dd>Sets the bind method: &quot;SIMPLE&quot;, or &quot;SSLCLIENTAUTH&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-agmt</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-agmt get [-h] --suffix SUFFIX AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The suffix DN for which to display the replication configuration  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-agmt</i> <i>get'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt [-h] <br/> {list,enable,disable,init,init-status,poke,status,delete,create,set,get} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf repl-winsync-agmt'</i></h2>
<dl> 
<dt><b>dsconf repl-winsync-agmt</b> <i>list</i></dt> 
<dd>List all the replication winsync agreements</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>enable</i></dt> 
<dd>Enable replication winsync agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>disable</i></dt> 
<dd>Disable replication winsync agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>init</i></dt> 
<dd>Initialize replication winsync agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>init-status</i></dt> 
<dd>Check the agreement initialization status</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>poke</i></dt> 
<dd>Trigger replication to send updates now</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>status</i></dt> 
<dd>Display the current status of the replication agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>delete</i></dt> 
<dd>Delete replication winsync agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>create</i></dt> 
<dd>Initialize replication winsync agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>set</i></dt> 
<dd>Set an attribute in the replication winsync agreement</dd> 
<dt><b>dsconf repl-winsync-agmt</b> <i>get</i></dt> 
<dd>Display replication configuration  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt list [-h] --suffix SUFFIX</p>
 <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>list'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the suffix to look up replication winsync agreements  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt enable [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>enable'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt disable [-h] <br/> --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>disable'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>init'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt init [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>init'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>init-status'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt init-status <br/> [-h] --suffix SUFFIX AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>init-status'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>poke'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt poke [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>poke'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>status'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt status [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>status'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt delete [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>delete'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>create'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt create [-h] --suffix SUFFIX <br/> --host HOST <br/> --port PORT <br/> --conn-protocol CONN_PROTOCOL <br/> --bind-dn BIND_DN <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt] <br/> [--frac-list FRAC_LIST] <br/> [--schedule SCHEDULE] <br/> --win-subtree WIN_SUBTREE <br/> --ds-subtree DS_SUBTREE <br/> --win-domain WIN_DOMAIN <br/> [--sync-users SYNC_USERS] <br/> [--sync-groups SYNC_GROUPS] <br/> [--sync-interval SYNC_INTERVAL] <br/> [--one-way-sync ONE_WAY_SYNC] <br/> [--move-action MOVE_ACTION] <br/> [--win-filter WIN_FILTER] <br/> [--ds-filter DS_FILTER] <br/> [--subtree-pair SUBTREE_PAIR] <br/> [--conn-timeout CONN_TIMEOUT] <br/> [--busy-wait-time BUSY_WAIT_TIME] <br/> [--session-pause-time SESSION_PAUSE_TIME] <br/> [--flatten-tree] <br/> [--init] <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>create'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd> 
<dt><b>--host</b> <i>HOST</i></dt> 
<dd>Sets the hostname of the AD server  </dd> 
<dt><b>--port</b> <i>PORT</i></dt> 
<dd>Sets the port number of the AD server  </dd> 
<dt><b>--conn-protocol</b> <i>CONN_PROTOCOL</i></dt> 
<dd>Sets the replication winsync connection protocol: LDAP, LDAPS, or StartTLS  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the bind DN the agreement uses to authenticate to the AD Server  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the credentials for the Bind DN  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for password  </dd> 
<dt><b>--frac-list</b> <i>FRAC_LIST</i></dt> 
<dd>Sets a list of attributes to NOT replicate to the consumer during incremental updates  </dd> 
<dt><b>--schedule</b> <i>SCHEDULE</i></dt> 
<dd>Sets the replication update schedule  </dd> 
<dt><b>--win-subtree</b> <i>WIN_SUBTREE</i></dt> 
<dd>Sets the suffix of the AD Server  </dd> 
<dt><b>--ds-subtree</b> <i>DS_SUBTREE</i></dt> 
<dd>Sets the Directory Server suffix  </dd> 
<dt><b>--win-domain</b> <i>WIN_DOMAIN</i></dt> 
<dd>Sets the AD Domain  </dd> 
<dt><b>--sync-users</b> <i>SYNC_USERS</i></dt> 
<dd>Synchronizes users between AD and DS  </dd> 
<dt><b>--sync-groups</b> <i>SYNC_GROUPS</i></dt> 
<dd>Synchronizes groups between AD and DS  </dd> 
<dt><b>--sync-interval</b> <i>SYNC_INTERVAL</i></dt> 
<dd>Sets the interval that DS checks AD for changes in entries  </dd> 
<dt><b>--one-way-sync</b> <i>ONE_WAY_SYNC</i></dt> 
<dd>Sets which direction to perform synchronization: &quot;toWindows&quot;, or &quot;fromWindows&quot;. By default sync occurs in both directions.  </dd> 
<dt><b>--move-action</b> <i>MOVE_ACTION</i></dt> 
<dd>Sets instructions on how to handle moved or deleted entries: &quot;none&quot;, &quot;unsync&quot;, or &quot;delete&quot;  </dd> 
<dt><b>--win-filter</b> <i>WIN_FILTER</i></dt> 
<dd>Sets a custom filter for finding users in AD Server  </dd> 
<dt><b>--ds-filter</b> <i>DS_FILTER</i></dt> 
<dd>Sets a custom filter for finding AD users in DS  </dd> 
<dt><b>--subtree-pair</b> <i>SUBTREE_PAIR</i></dt> 
<dd>Sets the subtree pair: &lt;DS_SUBTREE&gt;:&lt;WINDOWS_SUBTREE&gt;  </dd> 
<dt><b>--conn-timeout</b> <i>CONN_TIMEOUT</i></dt> 
<dd>Sets the timeout used for replicaton connections  </dd> 
<dt><b>--busy-wait-time</b> <i>BUSY_WAIT_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait after a consumer sends back a busy response before making another attempt to acquire access  </dd> 
<dt><b>--session-pause-time</b> <i>SESSION_PAUSE_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait between update sessions  </dd> 
<dt><b>--flatten-tree</b></dt> 
<dd>By default, the tree structure of AD is preserved into 389. This MAY cause replication to fail in some cases, as you may need to create missing OU's to recreate the same treestructure. This setting when enabled, removes the tree structure of AD and flattens all entries into the ds-subtree. This does NOT affect or change the tree structure of the AD directory.  </dd> 
<dt><b>--init</b></dt> 
<dd>Initializes the agreement after creating it  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt set [-h] [--suffix SUFFIX] <br/> [--host HOST] <br/> [--port PORT] <br/> [--conn-protocol CONN_PROTOCOL] <br/> [--bind-dn BIND_DN] <br/> [--bind-passwd BIND_PASSWD] <br/> [--bind-passwd-file BIND_PASSWD_FILE] <br/> [--bind-passwd-prompt] <br/> [--frac-list FRAC_LIST] <br/> [--schedule SCHEDULE] <br/> [--win-subtree WIN_SUBTREE] <br/> [--ds-subtree DS_SUBTREE] <br/> [--win-domain WIN_DOMAIN] <br/> [--sync-users SYNC_USERS] <br/> [--sync-groups SYNC_GROUPS] <br/> [--sync-interval SYNC_INTERVAL] <br/> [--one-way-sync ONE_WAY_SYNC] <br/> [--move-action MOVE_ACTION] <br/> [--win-filter WIN_FILTER] <br/> [--ds-filter DS_FILTER] <br/> [--subtree-pair SUBTREE_PAIR] <br/> [--conn-timeout CONN_TIMEOUT] <br/> [--busy-wait-time BUSY_WAIT_TIME] <br/> [--session-pause-time SESSION_PAUSE_TIME] <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The name of the replication winsync agreement  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>set'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication winsync suffix  </dd> 
<dt><b>--host</b> <i>HOST</i></dt> 
<dd>Sets the hostname of the AD server  </dd> 
<dt><b>--port</b> <i>PORT</i></dt> 
<dd>Sets the port number of the AD server  </dd> 
<dt><b>--conn-protocol</b> <i>CONN_PROTOCOL</i></dt> 
<dd>Sets the replication winsync connection protocol: LDAP, LDAPS, or StartTLS  </dd> 
<dt><b>--bind-dn</b> <i>BIND_DN</i></dt> 
<dd>Sets the bind DN the agreement uses to authenticate to the AD Server  </dd> 
<dt><b>--bind-passwd</b> <i>BIND_PASSWD</i></dt> 
<dd>Sets the credentials for the Bind DN  </dd> 
<dt><b>--bind-passwd-file</b> <i>BIND_PASSWD_FILE</i></dt> 
<dd>File containing the password  </dd> 
<dt><b>--bind-passwd-prompt</b></dt> 
<dd>Prompt for password  </dd> 
<dt><b>--frac-list</b> <i>FRAC_LIST</i></dt> 
<dd>Sets a list of attributes to NOT replicate to the consumer during incremental updates  </dd> 
<dt><b>--schedule</b> <i>SCHEDULE</i></dt> 
<dd>Sets the replication update schedule  </dd> 
<dt><b>--win-subtree</b> <i>WIN_SUBTREE</i></dt> 
<dd>Sets the suffix of the AD Server  </dd> 
<dt><b>--ds-subtree</b> <i>DS_SUBTREE</i></dt> 
<dd>Sets the Directory Server suffix  </dd> 
<dt><b>--win-domain</b> <i>WIN_DOMAIN</i></dt> 
<dd>Sets the AD Domain  </dd> 
<dt><b>--sync-users</b> <i>SYNC_USERS</i></dt> 
<dd>Synchronizes users between AD and DS  </dd> 
<dt><b>--sync-groups</b> <i>SYNC_GROUPS</i></dt> 
<dd>Synchronizes groups between AD and DS  </dd> 
<dt><b>--sync-interval</b> <i>SYNC_INTERVAL</i></dt> 
<dd>Sets the interval that DS checks AD for changes in entries  </dd> 
<dt><b>--one-way-sync</b> <i>ONE_WAY_SYNC</i></dt> 
<dd>Sets which direction to perform synchronization: &quot;toWindows&quot;, or &quot;fromWindows&quot;. By default sync occurs in both directions.  </dd> 
<dt><b>--move-action</b> <i>MOVE_ACTION</i></dt> 
<dd>Sets instructions on how to handle moved or deleted entries: &quot;none&quot;, &quot;unsync&quot;, or &quot;delete&quot;  </dd> 
<dt><b>--win-filter</b> <i>WIN_FILTER</i></dt> 
<dd>Sets a custom filter for finding users in AD Server  </dd> 
<dt><b>--ds-filter</b> <i>DS_FILTER</i></dt> 
<dd>Sets a custom filter for finding AD users in DS  </dd> 
<dt><b>--subtree-pair</b> <i>SUBTREE_PAIR</i></dt> 
<dd>Sets the subtree pair: &lt;DS_SUBTREE&gt;:&lt;WINDOWS_SUBTREE&gt;  </dd> 
<dt><b>--conn-timeout</b> <i>CONN_TIMEOUT</i></dt> 
<dd>Sets the timeout used for replicaton connections  </dd> 
<dt><b>--busy-wait-time</b> <i>BUSY_WAIT_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait after a consumer sends back a busy response before making another attempt to acquire access  </dd> 
<dt><b>--session-pause-time</b> <i>SESSION_PAUSE_TIME</i></dt> 
<dd>Sets the amount of time in seconds a supplier should wait between update sessions  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-winsync-agmt get [-h] --suffix SUFFIX <br/> AGMT_NAME</p>

<dl> 
<dt><b>AGMT_NAME</b></dt> 
<dd>The suffix DN for the replication configuration to display  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-winsync-agmt</i> <i>get'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the DN of the replication suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-tasks'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-tasks [-h] <br/> {cleanallruv,list-cleanruv-tasks,abort-cleanallruv,list-abortruv-tasks} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf repl-tasks'</i></h2>
<dl> 
<dt><b>dsconf repl-tasks</b> <i>cleanallruv</i></dt> 
<dd>Cleanup old/removed replica IDs</dd> 
<dt><b>dsconf repl-tasks</b> <i>list-cleanruv-tasks</i></dt> 
<dd>List all the running CleanAllRUV tasks</dd> 
<dt><b>dsconf repl-tasks</b> <i>abort-cleanallruv</i></dt> 
<dd>Abort cleanallruv tasks</dd> 
<dt><b>dsconf repl-tasks</b> <i>list-abortruv-tasks</i></dt> 
<dd>List all the running CleanAllRUV abort tasks  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-tasks</i> <i>cleanallruv'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-tasks cleanallruv [-h] --suffix SUFFIX <br/> --replica-id REPLICA_ID <br/> [--force-cleaning]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>repl-tasks</i> <i>cleanallruv'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the Directory Server suffix  </dd> 
<dt><b>--replica-id</b> <i>REPLICA_ID</i></dt> 
<dd>Sets the replica ID to remove/clean  </dd> 
<dt><b>--force-cleaning</b></dt> 
<dd>Ignores errors and make a best attempt to clean all replicas  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-tasks</i> <i>list-cleanruv-tasks'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-tasks list-cleanruv-tasks <br/> [-h] [--suffix SUFFIX]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>repl-tasks</i> <i>list-cleanruv-tasks'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Lists only tasks for the specified suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-tasks</i> <i>abort-cleanallruv'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-tasks abort-cleanallruv <br/> [-h] --suffix SUFFIX --replica-id REPLICA_ID [--certify]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>repl-tasks</i> <i>abort-cleanallruv'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Sets the Directory Server suffix  </dd> 
<dt><b>--replica-id</b> <i>REPLICA_ID</i></dt> 
<dd>Sets the replica ID of the cleaning task to abort  </dd> 
<dt><b>--certify</b></dt> 
<dd>Enforces that the abort task completed on all replicas  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-tasks</i> <i>list-abortruv-tasks'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-tasks list-abortruv-tasks <br/> [-h] [--suffix SUFFIX]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>repl-tasks</i> <i>list-abortruv-tasks'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>Lists only tasks for the specified suffix  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict [-h] <br/> {list,compare,delete,delete-all,swap,convert,list-glue,delete-glue,convert-glue} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf repl-conflict'</i></h2>
<dl> 
<dt><b>dsconf repl-conflict</b> <i>list</i></dt> 
<dd>List conflict entries</dd> 
<dt><b>dsconf repl-conflict</b> <i>compare</i></dt> 
<dd>Compare the conflict entry with its valid counterpart</dd> 
<dt><b>dsconf repl-conflict</b> <i>delete</i></dt> 
<dd>Delete a conflict entry</dd> 
<dt><b>dsconf repl-conflict</b> <i>delete-all</i></dt> 
<dd>Delete all conflict entries</dd> 
<dt><b>dsconf repl-conflict</b> <i>swap</i></dt> 
<dd>Replace the valid entry with the conflict entry</dd> 
<dt><b>dsconf repl-conflict</b> <i>convert</i></dt> 
<dd>Convert the conflict entry to a valid entry, while keeping the original valid entry counterpart. This requires that the converted conflict entry have a new RDN value. For example: &quot;cn=my_new_rdn_value&quot;.</dd> 
<dt><b>dsconf repl-conflict</b> <i>list-glue</i></dt> 
<dd>List replication glue entries</dd> 
<dt><b>dsconf repl-conflict</b> <i>delete-glue</i></dt> 
<dd>Delete the glue entry and its child entries</dd> 
<dt><b>dsconf repl-conflict</b> <i>convert-glue</i></dt> 
<dd>Convert the glue entry into a regular entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict list [-h] suffix</p>

<dl> 
<dt><b>suffix</b></dt> 
<dd>Sets the backend name, or suffix, to look for conflict entries  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>compare'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict compare [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The DN of the conflict entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict delete [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The DN of the conflict entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>delete-all'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict delete-all [-h] suffix</p>

<dl> 
<dt><b>suffix</b></dt> 
<dd>Sets the backend name, or suffix, to remove all conflict entries from  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>swap'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict swap [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The DN of the conflict entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>convert'</i></h2>
<p>usage: dsconf instance [-v] [-j] repl-conflict convert [-h] --new-rdn NEW_RDN <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The DN of the conflict entry  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>repl-conflict</i> <i>convert'</i></h2>
<dl> 
<dt><b>--new-rdn</b> <i>NEW_RDN</i></dt> 
<dd>Sets the new RDN for the converted conflict entry. For example: &quot;cn=my_new_rdn_value&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>list-glue'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict list-glue [-h] suffix</p>

<dl> 
<dt><b>suffix</b></dt> 
<dd>The backend name, or suffix, to look for glue entries  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>delete-glue'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict delete-glue [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The DN of the glue entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>repl-conflict</i> <i>convert-glue'</i></h2>
<p>usage: dsconf [-v] [-j] instance repl-conflict convert-glue [-h] DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>The DN of the glue entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>sasl'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl [-h] <br/> {list,get-mechs,get-available-mechs,get,create,delete} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf sasl'</i></h2>
<dl> 
<dt><b>dsconf sasl</b> <i>list</i></dt> 
<dd>Display available SASL mappings</dd> 
<dt><b>dsconf sasl</b> <i>get-mechs</i></dt> 
<dd>Display the SASL mechanisms that the server will accept</dd> 
<dt><b>dsconf sasl</b> <i>get-available-mechs</i></dt> 
<dd>Display the SASL mechanisms that are available to the server</dd> 
<dt><b>dsconf sasl</b> <i>get</i></dt> 
<dd>Displays SASL mappings</dd> 
<dt><b>dsconf sasl</b> <i>create</i></dt> 
<dd>Create a SASL mapping</dd> 
<dt><b>dsconf sasl</b> <i>delete</i></dt> 
<dd>Deletes the SASL object  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>sasl</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl list [-h] [--details]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>sasl</i> <i>list'</i></h2>
<dl> 
<dt><b>--details</b></dt> 
<dd>Displays each SASL mapping in detail  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>sasl</i> <i>get-mechs'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl get-mechs [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>sasl</i> <i>get-available-mechs'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl get-available-mechs [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>sasl</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl get [-h] [selector]</p>

<dl> 
<dt><b>selector</b></dt> 
<dd>The SASL mapping name to display  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>sasl</i> <i>create'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl create [-h] [--cn [CN]] <br/> [--nsSaslMapRegexString [NSSASLMAPREGEXSTRING]] <br/> [--nsSaslMapBaseDNTemplate [NSSASLMAPBASEDNTEMPLATE]] <br/> [--nsSaslMapFilterTemplate [NSSASLMAPFILTERTEMPLATE]] <br/> [--nsSaslMapPriority [NSSASLMAPPRIORITY]]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>sasl</i> <i>create'</i></h2>
<dl> 
<dt><b>--cn</b> <i>[CN]</i></dt> 
<dd>Value of cn  </dd> 
<dt><b>--nsSaslMapRegexString</b> <i>[NSSASLMAPREGEXSTRING]</i></dt> 
<dd>Value of nsSaslMapRegexString  </dd> 
<dt><b>--nsSaslMapBaseDNTemplate</b> <i>[NSSASLMAPBASEDNTEMPLATE]</i></dt> 
<dd>Value of nsSaslMapBaseDNTemplate  </dd> 
<dt><b>--nsSaslMapFilterTemplate</b> <i>[NSSASLMAPFILTERTEMPLATE]</i></dt> 
<dd>Value of nsSaslMapFilterTemplate  </dd> 
<dt><b>--nsSaslMapPriority</b> <i>[NSSASLMAPPRIORITY]</i></dt> 
<dd>Value of nsSaslMapPriority  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>sasl</i> <i>delete'</i></h2>
<p>usage: dsconf [-v] [-j] instance sasl delete [-h] map_name</p>

<dl> 
<dt><b>map_name</b></dt> 
<dd>The SASL mapping name (&quot;cn&quot; value)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security'</i></h2>
<p>usage: dsconf [-v] [-j] instance security [-h] <br/> {set,get,enable,disable,disable_plain_port,certificate,ca-certificate,rsa,encryption-module,ciphers,csr,key,export-cert} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security'</i></h2>
<dl> 
<dt><b>dsconf security</b> <i>set</i></dt> 
<dd>Set general security options</dd> 
<dt><b>dsconf security</b> <i>get</i></dt> 
<dd>Display general security options</dd> 
<dt><b>dsconf security</b> <i>enable</i></dt> 
<dd>Enable security</dd> 
<dt><b>dsconf security</b> <i>disable</i></dt> 
<dd>Disable security</dd> 
<dt><b>dsconf security</b> <i>disable_plain_port</i></dt> 
<dd>Disables the plain text LDAP port, allowing only LDAPS to function</dd> 
<dt><b>dsconf security</b> <i>certificate</i></dt> 
<dd>Manage TLS certificates</dd> 
<dt><b>dsconf security</b> <i>ca-certificate</i></dt> 
<dd>Manage TLS certificate authorities</dd> 
<dt><b>dsconf security</b> <i>rsa</i></dt> 
<dd>Query and update RSA security options</dd> 
<dt><b>dsconf security</b> <i>encryption-module</i></dt> 
<dd>Manage encryption modules</dd> 
<dt><b>dsconf security</b> <i>ciphers</i></dt> 
<dd>Manage secure ciphers</dd> 
<dt><b>dsconf security</b> <i>csr</i></dt> 
<dd>Manage certificate signing requests</dd> 
<dt><b>dsconf security</b> <i>key</i></dt> 
<dd>Manage keys in NSS DB</dd> 
<dt><b>dsconf security</b> <i>export-cert</i></dt> 
<dd>Export a certificate to PEM or DER/Binary format. PEM format is the default  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance security set [-h] [--security SECURITY] <br/> [--listen-host LISTEN_HOST] <br/> [--secure-port SECURE_PORT] <br/> [--tls-client-auth TLS_CLIENT_AUTH] <br/> [--tls-client-renegotiation TLS_CLIENT_RENEGOTIATION] <br/> [--require-secure-authentication REQUIRE_SECURE_AUTHENTICATION] <br/> [--check-hostname CHECK_HOSTNAME] <br/> [--extract-pemfiles EXTRACT_PEMFILES] <br/> [--verify-cert-chain-on-startup VERIFY_CERT_CHAIN_ON_STARTUP] <br/> [--session-timeout SESSION_TIMEOUT] <br/> [--tls-protocol-min TLS_PROTOCOL_MIN] <br/> [--tls-protocol-max TLS_PROTOCOL_MAX] <br/> [--allow-insecure-ciphers ALLOW_INSECURE_CIPHERS] <br/> [--allow-weak-dh-param ALLOW_WEAK_DH_PARAM] <br/> [--cipher-pref CIPHER_PREF]</p>
<p>Use this command for setting security related options located in cn=config and cn=encryption,cn=config.</p>
<p>To enable/disable security you can use enable and disable commands instead.</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>set'</i></h2>
<dl> 
<dt><b>--security</b> <i>SECURITY</i></dt> 
<dd>Enables or disables security (nsslapd-security)  </dd> 
<dt><b>--listen-host</b> <i>LISTEN_HOST</i></dt> 
<dd>Sets the host or IP address to listen on for LDAPS (nsslapd-securelistenhost)  </dd> 
<dt><b>--secure-port</b> <i>SECURE_PORT</i></dt> 
<dd>Sets the port for LDAPS to listen on (nsslapd-securePort)  </dd> 
<dt><b>--tls-client-auth</b> <i>TLS_CLIENT_AUTH</i></dt> 
<dd>Configures client authentication requirement (nsSSLClientAuth)  </dd> 
<dt><b>--tls-client-renegotiation</b> <i>TLS_CLIENT_RENEGOTIATION</i></dt> 
<dd>Allows client TLS renegotiation (nsTLSAllowClientRenegotiation)  </dd> 
<dt><b>--require-secure-authentication</b> <i>REQUIRE_SECURE_AUTHENTICATION</i></dt> 
<dd>Configures whether binds over LDAPS, StartTLS, or SASL are required (nsslapd- require-secure-binds)  </dd> 
<dt><b>--check-hostname</b> <i>CHECK_HOSTNAME</i></dt> 
<dd>Checks the subject of remote certificate against the hostname (nsslapd-ssl- check-hostname)  </dd> 
<dt><b>--extract-pemfiles</b> <i>EXTRACT_PEMFILES</i></dt> 
<dd>At server shutdown extract the server's certificates and keys to PEM files (nsslapd-extract-pemfiles)  </dd> 
<dt><b>--verify-cert-chain-on-startup</b> <i>VERIFY_CERT_CHAIN_ON_STARTUP</i></dt> 
<dd>Validates the server certificate during startup (nsslapd-validate-cert)  </dd> 
<dt><b>--session-timeout</b> <i>SESSION_TIMEOUT</i></dt> 
<dd>Sets the secure session timeout (nsSSLSessionTimeout)  </dd> 
<dt><b>--tls-protocol-min</b> <i>TLS_PROTOCOL_MIN</i></dt> 
<dd>Sets the minimal allowed secure protocol version (sslVersionMin)  </dd> 
<dt><b>--tls-protocol-max</b> <i>TLS_PROTOCOL_MAX</i></dt> 
<dd>Sets the maximal allowed secure protocol version (sslVersionMax)  </dd> 
<dt><b>--allow-insecure-ciphers</b> <i>ALLOW_INSECURE_CIPHERS</i></dt> 
<dd>Allows weak ciphers for legacy use (allowWeakCipher)  </dd> 
<dt><b>--allow-weak-dh-param</b> <i>ALLOW_WEAK_DH_PARAM</i></dt> 
<dd>Allows short DH params for legacy use (allowWeakDHParam)  </dd> 
<dt><b>--cipher-pref</b> <i>CIPHER_PREF</i></dt> 
<dd>Directly sets the nsSSL3Ciphers attribute. It is a comma-separated list of cipher names (prefixed with + or -), optionally including +all or -all. The attribute may optionally be prefixed by keyword &quot;default&quot;. Please refer to documentation of the attribute for a more detailed description. (nsSSL3Ciphers)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance security get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>enable'</i></h2>
<p>usage: dsconf instance [-v] [-j] security enable [-h] [--cert-name CERT_NAME]</p>
<p>If missing, create security database, then turn on security functionality. Please note this is usually not enough for TLS connections to work - proper setup of CA and server certificate is necessary.</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>enable'</i></h2>
<dl> 
<dt><b>--cert-name</b> <i>CERT_NAME</i></dt> 
<dd>Sets the name of the certificate the server should use  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>disable'</i></h2>
<p>usage: dsconf instance [-v] [-j] security disable [-h]</p>
<p>Turn off security functionality. The rest of the configuration will be left untouched.</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>disable_plain_port'</i></h2>
<p>usage: dsconf instance [-v] [-j] security disable_plain_port [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>certificate'</i></h2>
<p>usage: dsconf [-v] [-j] instance security certificate [-h] <br/> {add,set-trust-flags,del,get,list} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security certificate'</i></h2>
<dl> 
<dt><b>dsconf security certificate</b> <i>add</i></dt> 
<dd>Add a server certificate</dd> 
<dt><b>dsconf security certificate</b> <i>set-trust-flags</i></dt> 
<dd>Set the Trust flags</dd> 
<dt><b>dsconf security certificate</b> <i>del</i></dt> 
<dd>Delete a certificate</dd> 
<dt><b>dsconf security certificate</b> <i>get</i></dt> 
<dd>Display a server certificate's information</dd> 
<dt><b>dsconf security certificate</b> <i>list</i></dt> 
<dd>List the server certificates  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>add'</i></h2>
<p>usage: dsconf instance [-v] [-j] security certificate add [-h] --file FILE <br/> --name NAME <br/> [--primary-cert] <br/> [--pkcs12-pin-text PKCS12_PIN_TEXT] <br/> [--pkcs12-pin-stdin] <br/> [--pkcs12-pin-path PKCS12_PIN_PATH] <br/> [--do-it]</p>
<p>Add a server certificate to the NSS database</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>add'</i></h2>
<dl> 
<dt><b>--file</b> <i>FILE</i></dt> 
<dd>Sets the file name of the certificate  </dd> 
<dt><b>--name</b> <i>NAME</i></dt> 
<dd>Sets the name/nickname of the certificate  </dd> 
<dt><b>--primary-cert</b></dt> 
<dd>Sets this certificate as the server's certificate  </dd> 
<dt><b>--pkcs12-pin-text</b> <i>PKCS12_PIN_TEXT</i></dt> 
<dd>The PKCS#12 password as plain text. WARNING: Password may appear in process list or shell history. Use --pkcs12-pin-stdin or --pkcs12-pin-path to prevent password exposure.  </dd> 
<dt><b>--pkcs12-pin-stdin</b></dt> 
<dd>Read the PKCS#12 password from stdin  </dd> 
<dt><b>--pkcs12-pin-path</b> <i>PKCS12_PIN_PATH</i></dt> 
<dd>Path to a file containing the PKCS#12 password  </dd> 
<dt><b>--do-it</b></dt> 
<dd>Force the addition of a certificate that cannot be verified  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>set-trust-flags'</i></h2>
<p>usage: dsconf instance [-v] [-j] security certificate set-trust-flags <br/> [-h] --flags FLAGS name</p>
<p>Change the trust flags of a server certificate</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name/nickname of the certificate  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>set-trust-flags'</i></h2>
<dl> 
<dt><b>--flags</b> <i>FLAGS</i></dt> 
<dd>Sets the trust flags for the server certificate  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>del'</i></h2>
<p>usage: dsconf instance [-v] [-j] security certificate del [-h] name</p>
<p>Delete a server certificate from the NSS database or DynamicCerts backend.</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name/nickname of the certificate  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>get'</i></h2>
<p>usage: dsconf instance [-v] [-j] security certificate get [-h] name</p>
<p>Displays detailed information about a certificate, such as trust attributes, expiration dates, Subject and Issuer DNs</p>

<dl> 
<dt><b>name</b></dt> 
<dd>Set the name/nickname of the certificate  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>certificate</i> <i>list'</i></h2>
<p>usage: dsconf instance [-v] [-j] security certificate list [-h]</p>
<p>List all server certificates in the NSS database or DynamicCerts backend.</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ca-certificate'</i></h2>
<p>usage: dsconf [-v] [-j] instance security ca-certificate [-h] <br/> {add,set-trust-flags,del,get,list} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security ca-certificate'</i></h2>
<dl> 
<dt><b>dsconf security ca-certificate</b> <i>add</i></dt> 
<dd>Add a Certificate Authority</dd> 
<dt><b>dsconf security ca-certificate</b> <i>set-trust-flags</i></dt> 
<dd>Set the Trust flags</dd> 
<dt><b>dsconf security ca-certificate</b> <i>del</i></dt> 
<dd>Delete a certificate</dd> 
<dt><b>dsconf security ca-certificate</b> <i>get</i></dt> 
<dd>Displays a Certificate Authority's information</dd> 
<dt><b>dsconf security ca-certificate</b> <i>list</i></dt> 
<dd>List the Certificate Authorities  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>add'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ca-certificate add <br/> [-h] --file FILE --name NAME [NAME ...] [--do-it]</p>
<p>Add a CA certificate (PEM or DER only) to the NSS database or DynamicCerts backend.</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>add'</i></h2>
<dl> 
<dt><b>--file</b> <i>FILE</i></dt> 
<dd>Path to the CA certificate file (PEM or DER). If adding a PEM bundle then specify multiple names one for each certificate, otherwise a number increment will be added to the previous name.  </dd> 
<dt><b>--name</b> <i>NAME [NAME ...]</i></dt> 
<dd>Sets the name/nickname of the CA certificate  </dd> 
<dt><b>--do-it</b></dt> 
<dd>Force the addition of a certificate that cannot be verified  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>set-trust-flags'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ca-certificate set-trust-flags <br/> [-h] --flags FLAGS name</p>
<p>Change the trust attributes of a CA certificate. Certificate Authorities typically use &quot;CT,,&quot;</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name/nickname of the CA certificate  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>set-trust-flags'</i></h2>
<dl> 
<dt><b>--flags</b> <i>FLAGS</i></dt> 
<dd>Sets the trust flags for the CA certificate  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>del'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ca-certificate del [-h] name</p>
<p>Delete a CA certificate from the NSS database</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name/nickname of the CA certificate  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>get'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ca-certificate get [-h] name</p>
<p>Get detailed information about a CA certificate, like trust attributes, expiration dates, Subject and Issuer DN</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name/nickname of the CA certificate  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ca-certificate</i> <i>list'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ca-certificate list [-h]</p>
<p>List the CA certificates in the NSS database</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>rsa'</i></h2>
<p>usage: dsconf [-v] [-j] instance security rsa [-h] <br/> {set,get,enable,disable} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security rsa'</i></h2>
<dl> 
<dt><b>dsconf security rsa</b> <i>set</i></dt> 
<dd>Set RSA security options</dd> 
<dt><b>dsconf security rsa</b> <i>get</i></dt> 
<dd>Get RSA security options</dd> 
<dt><b>dsconf security rsa</b> <i>enable</i></dt> 
<dd>Enable RSA</dd> 
<dt><b>dsconf security rsa</b> <i>disable</i></dt> 
<dd>Disable RSA  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>rsa</i> <i>set'</i></h2>
<p>usage: dsconf [-v] [-j] instance security rsa set [-h] <br/> [--tls-allow-rsa-certificates TLS_ALLOW_RSA_CERTIFICATES] <br/> [--nss-cert-name NSS_CERT_NAME] <br/> [--nss-token NSS_TOKEN]</p>
<p>Use this command for setting RSA (private key) related options located in cn=RSA,cn=encryption,cn=config.</p>
<p>To enable/disable RSA you can use enable and disable commands instead.</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>rsa</i> <i>set'</i></h2>
<dl> 
<dt><b>--tls-allow-rsa-certificates</b> <i>TLS_ALLOW_RSA_CERTIFICATES</i></dt> 
<dd>Activates the use of RSA certificates (nsSSLActivation)  </dd> 
<dt><b>--nss-cert-name</b> <i>NSS_CERT_NAME</i></dt> 
<dd>Sets the server certificate name in NSS DB (nsSSLPersonalitySSL)  </dd> 
<dt><b>--nss-token</b> <i>NSS_TOKEN</i></dt> 
<dd>Sets the security token name (module of NSS DB) (nsSSLToken)  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>rsa</i> <i>get'</i></h2>
<p>usage: dsconf [-v] [-j] instance security rsa get [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>rsa</i> <i>enable'</i></h2>
<p>usage: dsconf [-v] [-j] instance security rsa enable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>rsa</i> <i>disable'</i></h2>
<p>usage: dsconf [-v] [-j] instance security rsa disable [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>encryption-module'</i></h2>
<p>usage: dsconf [-v] [-j] instance security encryption-module <br/> [-h] {add,delete,edit,list,get} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security encryption-module'</i></h2>
<dl> 
<dt><b>dsconf security encryption-module</b> <i>add</i></dt> 
<dd>Add an encryption module</dd> 
<dt><b>dsconf security encryption-module</b> <i>delete</i></dt> 
<dd>Delete an encryption module</dd> 
<dt><b>dsconf security encryption-module</b> <i>edit</i></dt> 
<dd>Edit an encryption module</dd> 
<dt><b>dsconf security encryption-module</b> <i>list</i></dt> 
<dd>List encryption modules</dd> 
<dt><b>dsconf security encryption-module</b> <i>get</i></dt> 
<dd>Get an encryption module  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>add'</i></h2>
<p>usage: dsconf instance [-v] [-j] security encryption-module add <br/> [-h] --cert-nickname CERT_NICKNAME [--activated] [--token TOKEN] <br/> [--server-key-extract-file SERVER_KEY_EXTRACT_FILE] <br/> [--server-cert-extract-file SERVER_CERT_EXTRACT_FILE] <br/> name</p>
<p>Add a new encryption module to the encryption module list.</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name of the encryption module  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>add'</i></h2>
<dl> 
<dt><b>--cert-nickname</b> <i>CERT_NICKNAME</i></dt> 
<dd>The personality or nickname of the server certificate  </dd> 
<dt><b>--activated</b></dt> 
<dd>Activate the encryption module.  </dd> 
<dt><b>--token</b> <i>TOKEN</i></dt> 
<dd>The token of the encryption module. Default is &quot;internal (software)&quot;.  </dd> 
<dt><b>--server-key-extract-file</b> <i>SERVER_KEY_EXTRACT_FILE</i></dt> 
<dd>The file name of the server key extract file  </dd> 
<dt><b>--server-cert-extract-file</b> <i>SERVER_CERT_EXTRACT_FILE</i></dt> 
<dd>The file name of the server cert extract file  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>delete'</i></h2>
<p>usage: dsconf instance [-v] [-j] security encryption-module delete [-h] name</p>
<p>Delete an encryption module from the encryption module list.</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name of the encryption module  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>edit'</i></h2>
<p>usage: dsconf instance [-v] [-j] security encryption-module edit <br/> [-h] [--cert-nickname CERT_NICKNAME] [--activate] [--deactivate] <br/> [--token TOKEN] [--server-key-extract-file SERVER_KEY_EXTRACT_FILE] <br/> [--server-cert-extract-file SERVER_CERT_EXTRACT_FILE] <br/> name</p>
<p>Edit an encryption module in the encryption module list.</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name of the encryption module  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>edit'</i></h2>
<dl> 
<dt><b>--cert-nickname</b> <i>CERT_NICKNAME</i></dt> 
<dd>The personality or nickname of the server certificate  </dd> 
<dt><b>--activate</b></dt> 
<dd>Activate the encryption module  </dd> 
<dt><b>--deactivate</b></dt> 
<dd>Deactivate the encryption module  </dd> 
<dt><b>--token</b> <i>TOKEN</i></dt> 
<dd>The token of the encryption module.  </dd> 
<dt><b>--server-key-extract-file</b> <i>SERVER_KEY_EXTRACT_FILE</i></dt> 
<dd>The file name of the server key extract file  </dd> 
<dt><b>--server-cert-extract-file</b> <i>SERVER_CERT_EXTRACT_FILE</i></dt> 
<dd>The file name of the server cert extract file  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>list'</i></h2>
<p>usage: dsconf instance [-v] [-j] security encryption-module list <br/> [-h] [--just-names]</p>
<p>List all encryption modules in the encryption module list.</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>list'</i></h2>
<dl> 
<dt><b>--just-names</b></dt> 
<dd>Just list the modules by its name and not the full entry  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>encryption-module</i> <i>get'</i></h2>
<p>usage: dsconf instance [-v] [-j] security encryption-module get [-h] name</p>
<p>Get an encryption module from the encryption module list.</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The name of the encryption module  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ciphers'</i></h2>
<p>usage: dsconf [-v] [-j] instance security ciphers [-h] <br/> {enable,disable,get,set,list} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security ciphers'</i></h2>
<dl> 
<dt><b>dsconf security ciphers</b> <i>enable</i></dt> 
<dd>Enable ciphers</dd> 
<dt><b>dsconf security ciphers</b> <i>disable</i></dt> 
<dd>Disable ciphers</dd> 
<dt><b>dsconf security ciphers</b> <i>get</i></dt> 
<dd>Get ciphers attribute</dd> 
<dt><b>dsconf security ciphers</b> <i>set</i></dt> 
<dd>Set ciphers attribute</dd> 
<dt><b>dsconf security ciphers</b> <i>list</i></dt> 
<dd>List ciphers  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ciphers</i> <i>enable'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ciphers enable [-h] <br/> cipher [cipher ...]</p>
<p>Use this command to enable specific ciphers.</p>

<dl> 
<dt><b>cipher</b></dt> 

</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ciphers</i> <i>disable'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ciphers disable [-h] <br/> cipher [cipher ...]</p>
<p>Use this command to disable specific ciphers.</p>

<dl> 
<dt><b>cipher</b></dt> 

</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ciphers</i> <i>get'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ciphers get [-h]</p>
<p>Use this command to get contents of nsSSL3Ciphers attribute.</p>
 <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ciphers</i> <i>set'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ciphers set [-h] cipher-string</p>
<p>Use this command to directly set nsSSL3Ciphers attribute. It is a comma separated list of cipher names (prefixed with + or -), optionally including +all or -all. The attribute may optionally be set to keyword default. Please refer to documentation of the attribute for a more detailed description.</p>

<dl> 
<dt><b>cipher-string</b></dt> 

</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>ciphers</i> <i>list'</i></h2>
<p>usage: dsconf instance [-v] [-j] security ciphers list [-h] [--enabled | <br/> --supported | <br/> --disabled]</p>
<p>List secure ciphers. Without arguments, list ciphers as configured in nsSSL3Ciphers attribute.</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>ciphers</i> <i>list'</i></h2>
<dl> 
<dt><b>--enabled</b></dt> 
<dd>Lists only enabled ciphers  </dd> 
<dt><b>--supported</b></dt> 
<dd>Lists only supported ciphers  </dd> 
<dt><b>--disabled</b></dt> 
<dd>Lists only supported ciphers but without enabled ciphers  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>csr'</i></h2>
<p>usage: dsconf [-v] [-j] instance security csr [-h] {list,get,req,del} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security csr'</i></h2>
<dl> 
<dt><b>dsconf security csr</b> <i>list</i></dt> 
<dd>List CSRs</dd> 
<dt><b>dsconf security csr</b> <i>get</i></dt> 
<dd>Display CSR content</dd> 
<dt><b>dsconf security csr</b> <i>req</i></dt> 
<dd>Generate a Certificate Signing Request</dd> 
<dt><b>dsconf security csr</b> <i>del</i></dt> 
<dd>Delete a CSR file  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>csr</i> <i>list'</i></h2>
<p>usage: dsconf instance [-v] [-j] security csr list [-h] [--path PATH]</p>
<p>List all CSR files in instance configuration directiory</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>csr</i> <i>list'</i></h2>
<dl> 
<dt><b>--path</b> <i>PATH</i>, <b>-p</b> <i>PATH</i></dt> 
<dd>Directory contanining CSR file  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>csr</i> <i>get'</i></h2>
<p>usage: dsconf instance [-v] [-j] security csr get [-h] name</p>
<p>Displays the contents of a CSR, which can be used for submittal to CA</p>

<dl> 
<dt><b>name</b></dt> 
<dd>Name of the CSR file to display  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>csr</i> <i>req'</i></h2>
<p>usage: dsconf instance [-v] [-j] security csr req [-h] --subject SUBJECT <br/> --name NAME <br/> [alt_names ...]</p>
<p>Generate a CSR that can be submitted to a CA for verification</p>

<dl> 
<dt><b>alt_names</b></dt> 
<dd>CSR alternative names. These are auto-detected if not provided  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>csr</i> <i>req'</i></h2>
<dl> 
<dt><b>--subject</b> <i>SUBJECT</i>, <b>-s</b> <i>SUBJECT</i></dt> 
<dd>Subject field  </dd> 
<dt><b>--name</b> <i>NAME</i>, <b>-n</b> <i>NAME</i></dt> 
<dd>Name  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>csr</i> <i>del'</i></h2>
<p>usage: dsconf [-v] [-j] instance security csr del [-h] name</p>
<p>Delete a CSR file</p>

<dl> 
<dt><b>name</b></dt> 
<dd>Name of the CSR file to delete  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>key'</i></h2>
<p>usage: dsconf [-v] [-j] instance security key [-h] {list,del} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf security key'</i></h2>
<dl> 
<dt><b>dsconf security key</b> <i>list</i></dt> 
<dd>List all keys in NSS DB</dd> 
<dt><b>dsconf security key</b> <i>del</i></dt> 
<dd>Delete a key from NSS DB  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>key</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance security key list [-h] [--orphan]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>key</i> <i>list'</i></h2>
<dl> 
<dt><b>--orphan</b></dt> 
<dd>List orphan keys (An orphan key is a private key in the NSS DB for which there is NO cert with the corresponding public key). An orphan key is created during CSR generation, when the associated certificate is imported into the NSS DB, its orphan state will be removed.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>key</i> <i>del'</i></h2>
<p>usage: dsconf instance [-v] [-j] security key del [-h] key_id</p>
<p>Remove a key from the NSS DB. Make sure the key is not in use before you delete</p>

<dl> 
<dt><b>key_id</b></dt> 
<dd>This is the key ID displayed when listing keys  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>security</i> <i>export-cert'</i></h2>
<p>usage: dsconf instance [-v] [-j] security export-cert [-h] [--binary-format] <br/> [--output-file OUTPUT_FILE] <br/> nickname</p>

<dl> 
<dt><b>nickname</b></dt> 
<dd>The name of the certificate to export  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>security</i> <i>export-cert'</i></h2>
<dl> 
<dt><b>--binary-format</b></dt> 
<dd>Export certificate in DER/binary format  </dd> 
<dt><b>--output-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>The name for the exported certificate. Default name is the certificate nickname with an extension of &quot;.pem&quot; or &quot;.crt&quot;  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema [-h] <br/> {list,attributetypes,objectclasses,matchingrules,reload,validate-syntax,import-openldap-file} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf schema'</i></h2>
<dl> 
<dt><b>dsconf schema</b> <i>list</i></dt> 
<dd>List all schema objects on this system</dd> 
<dt><b>dsconf schema</b> <i>attributetypes</i></dt> 
<dd>Work with attribute types on this system</dd> 
<dt><b>dsconf schema</b> <i>objectclasses</i></dt> 
<dd>Work with objectClasses on this system</dd> 
<dt><b>dsconf schema</b> <i>matchingrules</i></dt> 
<dd>Work with matching rules on this system</dd> 
<dt><b>dsconf schema</b> <i>reload</i></dt> 
<dd>Dynamically reload schema while server is running</dd> 
<dt><b>dsconf schema</b> <i>validate-syntax</i></dt> 
<dd>Run a task to check that all attributes in an entry have the correct syntax</dd> 
<dt><b>dsconf schema</b> <i>import-openldap-file</i></dt> 
<dd>Import an openldap formatted dynamic schema ldifs. These will contain values like olcAttributeTypes and olcObjectClasses.  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema list [-h] [--include-oc-sup]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>list'</i></h2>
<dl> 
<dt><b>--include-oc-sup</b></dt> 
<dd>Include the superior objectclasses' &quot;may&quot; and &quot;must&quot; attributes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes [-h] <br/> {get_syntaxes,list,query,add,replace,remove} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf schema attributetypes'</i></h2>
<dl> 
<dt><b>dsconf schema attributetypes</b> <i>get_syntaxes</i></dt> 
<dd>List all available attribute type syntaxes</dd> 
<dt><b>dsconf schema attributetypes</b> <i>list</i></dt> 
<dd>List available attribute types on this system</dd> 
<dt><b>dsconf schema attributetypes</b> <i>query</i></dt> 
<dd>Query an attribute to determine object classes that may or must take it</dd> 
<dt><b>dsconf schema attributetypes</b> <i>add</i></dt> 
<dd>Add an attribute type to this system</dd> 
<dt><b>dsconf schema attributetypes</b> <i>replace</i></dt> 
<dd>Replace an attribute type on this system</dd> 
<dt><b>dsconf schema attributetypes</b> <i>remove</i></dt> 
<dd>Remove an attribute type on this system  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>get_syntaxes'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes get_syntaxes [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>query'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes query [-h] [name]</p>

<dl> 
<dt><b>name</b></dt> 
<dd>Attribute type to query  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes add [-h] [--oid OID] <br/> [--desc DESC] <br/> [--x-origin X_ORIGIN] <br/> [--aliases ALIASES [ALIASES ...]] <br/> [--single-value] <br/> [--multi-value] <br/> [--no-user-mod] <br/> [--user-mod] <br/> [--equality EQUALITY] <br/> [--substr SUBSTR] <br/> [--ordering ORDERING] <br/> [--usage USAGE] <br/> [--sup SUP] <br/> --syntax SYNTAX <br/> name</p>

<dl> 
<dt><b>name</b></dt> 
<dd>NAME of the object  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>add'</i></h2>
<dl> 
<dt><b>--oid</b> <i>OID</i></dt> 
<dd>OID assigned to the object  </dd> 
<dt><b>--desc</b> <i>DESC</i></dt> 
<dd>Description text(DESC) of the object  </dd> 
<dt><b>--x-origin</b> <i>X_ORIGIN</i></dt> 
<dd>Provides information about where the attribute type is defined  </dd> 
<dt><b>--aliases</b> <i>ALIASES [ALIASES ...]</i></dt> 
<dd>Additional NAMEs of the object.  </dd> 
<dt><b>--single-value</b></dt> 
<dd>True if the matching rule must have only one valueOnly one of the flags this or --multi-value should be specified  </dd> 
<dt><b>--multi-value</b></dt> 
<dd>True if the matching rule may have multiple values (default)Only one of the flags this or --single-value should be specified  </dd> 
<dt><b>--no-user-mod</b></dt> 
<dd>True if the attribute is not modifiable by a client applicationOnly one of the flags this or --user-mod should be specified  </dd> 
<dt><b>--user-mod</b></dt> 
<dd>True if the attribute is modifiable by a client application (default)Only one of the flags this or --no-user-mode should be specified  </dd> 
<dt><b>--equality</b> <i>EQUALITY</i></dt> 
<dd>NAME or OID of the matching rule used for checkingwhether attribute values are equal  </dd> 
<dt><b>--substr</b> <i>SUBSTR</i></dt> 
<dd>NAME or OID of the matching rule used for checkingwhether an attribute value contains another value  </dd> 
<dt><b>--ordering</b> <i>ORDERING</i></dt> 
<dd>NAME or OID of the matching rule used for checkingwhether attribute values are lesser - equal than  </dd> 
<dt><b>--usage</b> <i>USAGE</i></dt> 
<dd>The flag indicates how the attribute type is to be used. Choose from the list: userApplications (default), directoryOperation, distributedOperation, dSAOperation  </dd> 
<dt><b>--sup</b> <i>SUP</i></dt> 
<dd>The NAME or OID of attribute type this attribute type is derived from  </dd> 
<dt><b>--syntax</b> <i>SYNTAX</i></dt> 
<dd>OID of the LDAP syntax assigned to the attribute  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>replace'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes replace <br/> [-h] [--oid OID] [--desc DESC] [--x-origin X_ORIGIN] <br/> [--aliases ALIASES [ALIASES ...]] [--single-value] [--multi-value] <br/> [--no-user-mod] [--user-mod] [--equality EQUALITY] [--substr SUBSTR] <br/> [--ordering ORDERING] [--usage USAGE] [--sup SUP] [--syntax SYNTAX] <br/> name</p>

<dl> 
<dt><b>name</b></dt> 
<dd>NAME of the object  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>replace'</i></h2>
<dl> 
<dt><b>--oid</b> <i>OID</i></dt> 
<dd>OID assigned to the object  </dd> 
<dt><b>--desc</b> <i>DESC</i></dt> 
<dd>Description text(DESC) of the object  </dd> 
<dt><b>--x-origin</b> <i>X_ORIGIN</i></dt> 
<dd>Provides information about where the attribute type is defined  </dd> 
<dt><b>--aliases</b> <i>ALIASES [ALIASES ...]</i></dt> 
<dd>Additional NAMEs of the object.  </dd> 
<dt><b>--single-value</b></dt> 
<dd>True if the matching rule must have only one valueOnly one of the flags this or --multi-value should be specified  </dd> 
<dt><b>--multi-value</b></dt> 
<dd>True if the matching rule may have multiple values (default)Only one of the flags this or --single-value should be specified  </dd> 
<dt><b>--no-user-mod</b></dt> 
<dd>True if the attribute is not modifiable by a client applicationOnly one of the flags this or --user-mod should be specified  </dd> 
<dt><b>--user-mod</b></dt> 
<dd>True if the attribute is modifiable by a client application (default)Only one of the flags this or --no-user-mode should be specified  </dd> 
<dt><b>--equality</b> <i>EQUALITY</i></dt> 
<dd>NAME or OID of the matching rule used for checkingwhether attribute values are equal  </dd> 
<dt><b>--substr</b> <i>SUBSTR</i></dt> 
<dd>NAME or OID of the matching rule used for checkingwhether an attribute value contains another value  </dd> 
<dt><b>--ordering</b> <i>ORDERING</i></dt> 
<dd>NAME or OID of the matching rule used for checkingwhether attribute values are lesser - equal than  </dd> 
<dt><b>--usage</b> <i>USAGE</i></dt> 
<dd>The flag indicates how the attribute type is to be used. Choose from the list: userApplications (default), directoryOperation, distributedOperation, dSAOperation  </dd> 
<dt><b>--sup</b> <i>SUP</i></dt> 
<dd>The NAME or OID of attribute type this attribute type is derived from  </dd> 
<dt><b>--syntax</b> <i>SYNTAX</i></dt> 
<dd>OID of the LDAP syntax assigned to the attribute  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>attributetypes</i> <i>remove'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema attributetypes remove [-h] name</p>

<dl> 
<dt><b>name</b></dt> 
<dd>NAME of the object  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>objectclasses'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema objectclasses [-h] <br/> {list,query,add,replace,remove} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf schema objectclasses'</i></h2>
<dl> 
<dt><b>dsconf schema objectclasses</b> <i>list</i></dt> 
<dd>List available objectClasses on this system</dd> 
<dt><b>dsconf schema objectclasses</b> <i>query</i></dt> 
<dd>Query an objectClass</dd> 
<dt><b>dsconf schema objectclasses</b> <i>add</i></dt> 
<dd>Add an objectClass to this system</dd> 
<dt><b>dsconf schema objectclasses</b> <i>replace</i></dt> 
<dd>Replace an objectClass on this system</dd> 
<dt><b>dsconf schema objectclasses</b> <i>remove</i></dt> 
<dd>Remove an objectClass on this system  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema objectclasses list [-h] <br/> [--include-sup]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>list'</i></h2>
<dl> 
<dt><b>--include-sup</b></dt> 
<dd>Include the superior objectclasses' &quot;may&quot; and &quot;must&quot; attributes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>query'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema objectclasses query <br/> [-h] [--include-sup] [name]</p>

<dl> 
<dt><b>name</b></dt> 
<dd>ObjectClass to query  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>query'</i></h2>
<dl> 
<dt><b>--include-sup</b></dt> 
<dd>Include the superior objectclasses' &quot;may&quot; and &quot;must&quot; attributes  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>add'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema objectclasses add [-h] [--oid OID] <br/> [--desc DESC] <br/> [--x-origin X_ORIGIN] <br/> [--must MUST [MUST ...]] <br/> [--may MAY [MAY ...]] <br/> [--kind KIND] <br/> [--sup SUP [SUP ...]] <br/> name</p>

<dl> 
<dt><b>name</b></dt> 
<dd>NAME of the object  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>add'</i></h2>
<dl> 
<dt><b>--oid</b> <i>OID</i></dt> 
<dd>OID assigned to the object  </dd> 
<dt><b>--desc</b> <i>DESC</i></dt> 
<dd>Description text(DESC) of the object  </dd> 
<dt><b>--x-origin</b> <i>X_ORIGIN</i></dt> 
<dd>Provides information about where the attribute type is defined  </dd> 
<dt><b>--must</b> <i>MUST [MUST ...]</i></dt> 
<dd>NAMEs or OIDs of all attributes an entry of the object must have  </dd> 
<dt><b>--may</b> <i>MAY [MAY ...]</i></dt> 
<dd>NAMEs or OIDs of additional attributes an entry of the object may have  </dd> 
<dt><b>--kind</b> <i>KIND</i></dt> 
<dd>Kind of an object. STRUCTURAL (default), ABSTRACT, AUXILIARY  </dd> 
<dt><b>--sup</b> <i>SUP [SUP ...]</i></dt> 
<dd>NAME or OIDs of object classes this object is derived from  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>replace'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema objectclasses replace <br/> [-h] [--oid OID] [--desc DESC] [--x-origin X_ORIGIN] <br/> [--must MUST [MUST ...]] [--may MAY [MAY ...]] [--kind KIND] <br/> [--sup SUP [SUP ...]] <br/> name</p>

<dl> 
<dt><b>name</b></dt> 
<dd>NAME of the object  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>replace'</i></h2>
<dl> 
<dt><b>--oid</b> <i>OID</i></dt> 
<dd>OID assigned to the object  </dd> 
<dt><b>--desc</b> <i>DESC</i></dt> 
<dd>Description text(DESC) of the object  </dd> 
<dt><b>--x-origin</b> <i>X_ORIGIN</i></dt> 
<dd>Provides information about where the attribute type is defined  </dd> 
<dt><b>--must</b> <i>MUST [MUST ...]</i></dt> 
<dd>NAMEs or OIDs of all attributes an entry of the object must have  </dd> 
<dt><b>--may</b> <i>MAY [MAY ...]</i></dt> 
<dd>NAMEs or OIDs of additional attributes an entry of the object may have  </dd> 
<dt><b>--kind</b> <i>KIND</i></dt> 
<dd>Kind of an object. STRUCTURAL (default), ABSTRACT, AUXILIARY  </dd> 
<dt><b>--sup</b> <i>SUP [SUP ...]</i></dt> 
<dd>NAME or OIDs of object classes this object is derived from  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>objectclasses</i> <i>remove'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema objectclasses remove [-h] name</p>

<dl> 
<dt><b>name</b></dt> 
<dd>NAME of the object  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>matchingrules'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema matchingrules [-h] {list,query} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsconf schema matchingrules'</i></h2>
<dl> 
<dt><b>dsconf schema matchingrules</b> <i>list</i></dt> 
<dd>List available matching rules on this system</dd> 
<dt><b>dsconf schema matchingrules</b> <i>query</i></dt> 
<dd>Query a matching rule  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>matchingrules</i> <i>list'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema matchingrules list [-h]</p>
 <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>matchingrules</i> <i>query'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema matchingrules query [-h] [name]</p>

<dl> 
<dt><b>name</b></dt> 
<dd>Matching rule to query  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>reload'</i></h2>
<p>usage: dsconf [-v] [-j] instance schema reload [-h] [-d SCHEMADIR] [--wait] <br/> [--timeout TIMEOUT]</p>
 <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>reload'</i></h2>
<dl> 
<dt><b>-d</b> <i>SCHEMADIR</i>, <b>--schemadir</b> <i>SCHEMADIR</i></dt> 
<dd>directory where schema files are located  </dd> 
<dt><b>--wait</b></dt> 
<dd>Wait for the reload task to complete  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the reload task. Default is 120 seconds  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>validate-syntax'</i></h2>
<p>usage: dsconf instance [-v] [-j] schema validate-syntax [-h] [-f FILTER] <br/> [--timeout TIMEOUT] <br/> DN</p>

<dl> 
<dt><b>DN</b></dt> 
<dd>Base DN that contains entries to validate  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>validate-syntax'</i></h2>
<dl> 
<dt><b>-f</b> <i>FILTER</i>, <b>--filter</b> <i>FILTER</i></dt> 
<dd>Filter for entries to validate. If omitted, all entries with filter &quot;(objectclass=*)&quot; are validated  </dd> 
<dt><b>--timeout</b> <i>TIMEOUT</i></dt> 
<dd>Set a timeout to wait for the validation task. Default is 120 seconds  </dd>
</dl> <h2>COMMAND <i>'dsconf</i> <i>schema</i> <i>import-openldap-file'</i></h2>
<p>usage: dsconf instance [-v] [-j] schema import-openldap-file <br/> [-h] [--confirm] schema_file</p>

<dl> 
<dt><b>schema_file</b></dt> 
<dd>Path to the openldap dynamic schema ldif to import  </dd>
</dl> <h2>OPTIONS <i>'dsconf</i> <i>schema</i> <i>import-openldap-file'</i></h2>
<dl> 
<dt><b>--confirm</b></dt> 
<dd>Confirm that you want to apply these schema migration actions to the 389-ds instance. By default no actions are taken.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose operation tracing during command execution  </dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Return result in JSON object  </dd> 
<dt><b>-D</b> <i>BINDDN</i>, <b>--binddn</b> <i>BINDDN</i></dt> 
<dd>The account to bind as for executing operations  </dd> 
<dt><b>-w</b> <i>BINDPW</i>, <b>--bindpw</b> <i>BINDPW</i></dt> 
<dd>Password for the bind DN  </dd> 
<dt><b>-W</b>, <b>--prompt</b></dt> 
<dd>Prompt for password of the bind DN  </dd> 
<dt><b>-y</b> <i>PWDFILE</i>, <b>--pwdfile</b> <i>PWDFILE</i></dt> 
<dd>Specifies a file containing the password of the bind DN  </dd> 
<dt><b>-b</b> <i>BASEDN</i>, <b>--basedn</b> <i>BASEDN</i></dt> 
<dd>Base DN (root naming context) of the instance to manage  </dd> 
<dt><b>-Z</b>, <b>--starttls</b></dt> 
<dd>Connect with StartTLS  </dd>
</dl> <h2>AUTHOR</h2>
<pre>&quot;Red Hat, Inc., and William Brown&quot; &lt;389-devel@lists.fedoraproject.org&gt;</pre>
