---

title: "hfind(1)"
name: "hfind"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfind/"
description: "hfind – Lookup a hash value in a hash database"
---

<p>hfind – Lookup a hash value in a hash database</p> <h2>SYNOPSIS</h2>
<pre><code>hfind [-i db_type ] [-f lookup_file ] [-eq] db_file [hashes]</code></pre><h2>DESCRIPTION</h2>
<p><b>hfind</b> looks up hash values in a database using a binary search algorithm. This allows one to easily create a hash database and identify if a file is known or not. It works with the NIST National Software Reference Library (NSRL) and the output of 'md5sum'.</p>
<p>Before the database can be used by 'hfind', an index file must be created with the '-i' option.</p>
<p>This tool is needed for efficiency. Most text-based databases do not have fixed length entries and are sometimes not sorted. The hfind tool will create an index file that is sorted and has fixed-length entries. This allows for fast lookups using a binary search algorithm instead of a linear search such as 'grep'.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>-i db_type</dt> 
<dd>Create an index file for the database. This step must be done before a lookup can be performed. The 'db_type' argument specifies the database type (i.e. nsrl-md5 or md5sum). See section below.</dd> 
<dt>-f lookup_file</dt> 
<dd>Specify the location of a file that contains one hash value per line. These hashes will be looked up in the database.</dd> 
<dt>-e</dt> 
<dd>Extended mode. Additional information besides just the name is printed. (Does not apply for all hash database types).</dd> 
<dt>-q</dt> 
<dd>Quick mode. Instead of displaying the corresponding information with the hash, just display 0 if the hash was not found and 1 if it was. If this flag is used, then only one hash can be given at a time.</dd> 
<dt>-V</dt> 
<dd>Display version</dd> 
<dt>db_file</dt> 
<dd>The location of the hash database file.</dd> 
<dt>[hashes]</dt> 
<dd>The hashes to lookup. If they are not supplied on the command line, STDIN is used. If index files exist for both SHA-1 and MD5 hashes, then both types of hashes can be given at runtime.  </dd>
</dl> <h2>INDEX FILE</h2>
<p><b>hfind</b> uses an index file to perform a binary search for a hash value. This is much faster than using 'grep', which will do a linear search. Before a hash database is used, a corresponding index file must be created. This is done with the '-i' option to hfind.</p>
<p>The resulting index file will be named based on the database file name. The name will have the original name following by the hash type (sha1 or md5) followed by '.idx'. For example, creating an MD5 hash index of the NIST NSRL results in 'NSRLFile.txt-md5.idx' and the SHA-1 index results in 'NSRLFile.txt-sha1.idx'.</p>
<p>The file has two columns. Each entry is sorted by the first column, which is the hash value. The second column has the byte offset of the corresponding entry in the original file. So, when a hash is found in the index, the offset is recorded and then 'hfind' seeks to the entry in the original database.</p>
<p>The following input types are valid. For NSRL, 'nsrl-md5' and 'nsrl-sha1' can be used. The difference is which hash value the index is sorted by. The 'md5sum' value can also be used to sort and index &quot;home made&quot; databases. 'hfind' can take data in both common formats:</p>
<p> <br/> MD5 (test.txt) = 76b1f4de1522c20b67acc132937cf82e</p>
<p>and</p>
<p> <br/> 76b1f4de1522c20b67acc132937cf82e test.txt</p>
 <h2>EXAMPLES</h2>
<p>To create an MD5 index file for NIST NSRL:</p>
<p> <br/> # hfind -i nsrl-md5 /usr/local/hash/nsrl/NSRLFile.txt</p>
<p>To lookup a value in the NSRL:</p>
<p> <br/> # hfind /usr/local/hash/nsrl/NSRLFile.txt 76b1f4de1522c20b67acc132937cf82e</p>
<p> <br/> 76b1f4de1522c20b67acc132937cf82e Hash Not Found</p>
<p>You can even do both SHA-1 and MD5 if you want:</p>
<p> <br/> # hfind -i nsrl-sha1 /usr/local/hash/nsrl/NSRLFile.txt</p>
<p> <br/> # hfind /usr/local/hash/nsrl/NSRLFile.txt <br/> 76b1f4de1522c20b67acc132937cf82e <br/> 80001A80B3F1B80076B297CEE8805AAA04E1B5BA</p>
<p> <br/> 76b1f4de1522c20b67acc132937cf82e Hash Not Found</p>
<p> <br/> 80001A80B3F1B80076B297CEE8805AAA04E1B5BA thrdcore.cpp</p>
<p>To make a database of critical binaries of a trusted system, use 'md5sum':</p>
<p> <br/> # md5sum /bin/* /sbin/* /usr/bin/* /usr/bin/* /usr/local/bin/* /usr/local/sbin/* &gt; system.md5</p>
<p> <br/> # hfind -i md5sum system.md5</p>
<p>To look entries up, the following will work:</p>
<p> <br/> # hfind system.md5 76b1f4de1522c20b67acc132937cf82e</p>
<p> <br/> 76b1f4de1522c20b67acc132937cf82e Hash Not Found</p>
<p>or</p>
<p> <br/> # md5sum -q /bin/* | hfind system.md5</p>
<p> <br/> 928682269cd3edb1acdf9a7f7e606ff2 /bin/bash</p>
<p> <br/> &lt;...&gt;</p>
<p>or</p>
<p> <br/> # md5sum -q /bin/* &gt; bin.md5</p>
<p> <br/> # hfind -f bin.md5 system.md5</p>
<p> <br/> 928682269cd3edb1acdf9a7f7e606ff2 /bin/bash</p>
<p> <br/> &lt;...&gt;</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sorter/">sorter</a></b>(1)</p>
<p>The NIST National Software Reference Library (NSRL) can be found at www.nsrl.nist.gov.</p>

 <h2>LICENSE</h2>
<p>Distributed under the Common Public License, found in the <i>cpl1.0.txt</i> file in the The Sleuth Kit licenses directory.</p>
 <h2>AUTHOR</h2>
<p>Brian Carrier &lt;carrier at sleuthkit dot org&gt;</p>
<p>Send documentation updates to &lt;doc-updates at sleuthkit dot org&gt;</p>
