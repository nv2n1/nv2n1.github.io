---
title: "RDF::Redland::Storage(3)"
name: "rdf-redland-storage"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-storage/"
description: "RDF::Redland::Storage – Redland RDF Storage Class"
---

<p>RDF::Redland::Storage – Redland RDF Storage Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $storage=new RDF::Redland::Storage("hashes", "test", "new='yes',hash-type='memory'");
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Create objects for storing RDF::Redland::Model objects either persistently or in memory.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new STORAGE_NAME [NAME [OPTIONS_STRING]]</dt> 
<dd>Create a new RDF::Redland::Storage object for the storage factory named <i>STORAGE_NAME</i> with storage named <i>NAME</i> and storage options <i>OPTIONS_STRING</i> which are specific to the storage factory type. <p>The storage options may be given either as a Perl hash or as a string. The string form are formatted in the form key1='value1',key2='value2' and the single quotes are required. The Perl hash form follows normal Perl conventions, and the boolean options use normal Perl concepts of truth.</p> <p>Currently defined storage options:</p> </dd>
</dl> <dl> 
<dt>new='yes'</dt> 
<dd>Create a new storage erasing any existing one (boolean, default).</dd> 
<dt>write='yes'</dt> 
<dd>Provide write access to store (boolean, default) otherwise is read only.</dd> 
<dt>dir='DIR'</dt> 
<dd>Work in DIR directory when creating files.</dd> 
<dt>mode='MODE'</dt> 
<dd>File creation mode, default is (octal) 0644 Takes decimal (123), hex (0x123) or octal (0123).</dd> 
<dt>contexts='yes'</dt> 
<dd>Enable statement contexts. Each statement can be stored with an optional context Node and the context retrieved after queries. Boolean.</dd> 
<dt>hash-type='TYPE' (<i>hashes</i> storage only)</dt> 
<dd>Use the TYPE hash-type for <i>hashes</i> storage. Current defined types are 'memory' and 'bdb' but is dependent on the hash factories available.</dd> 
<dt>index-predicates='yes' (<i>hashes</i> storage only)</dt> 
<dd>Enable indexing from predicates to (subject,object) which can in particular be useful for rdf:type relations. Boolean.</dd> 
<dt>bulk='no' (<i>mysql</i> storage only)</dt> 
<dd>Whether model/storage method add_statements should be optimized, until a model/storage sync operation. Boolean.</dd> 
<dt>merge='no' (<i>mysql</i> storage only)</dt> 
<dd>Whether to maintain a table with merged models. Boolean.</dd>
</dl> <p>Example, string form:</p>

<pre>  $storage=new RDF::Redland::Storage(&quot;hashes&quot;, &quot;test&quot;, 
                            &quot;new='yes',hash-type='bdb',dir='.'&quot;);
</pre>
<p>Example, Perl hash form:</p>

<pre>  $storage=new RDF::Redland::Storage(&quot;hashes&quot;, &quot;test&quot;, 
                            {new=&gt;1,hash-type=&gt;'bdb',dir=&gt;'.'});
</pre>
<p>Creates a new storage of the <i>hashes</i> type (indexed hashes) named <i>test</i> (these will be file names or URIs if the storage is persistent) and with options <i>new='yes',hash-type='bdb',dir='.'</i> so a new storage is created with BerkeleyDB (BDB) key:value hashes i.e. persistent and in the current directory.</p>
<p>Example, Perl hash form:</p>

<pre>  $storage=new RDF::Redland::Storage(&quot;mysql&quot;, &quot;test&quot;, {host=&gt;'localhost',database=&gt;'testdb',user=&gt;'testuser',new=&gt;0,password=&gt;'',contexts=&gt;1});
</pre>
<p>Uses an existing storage of the <i>mysql</i> type, named <i>test</i> on localhost with database name <i>testdb</i> using a user <i>testuser</i> and no password. Contexts are enabled.</p> <dl> 
<dt>new_from_storage STORAGE</dt> 
<dd>Create a new RDF::Redland::Storage object from RDF::Redland::Storage <i>STORAGE</i> (copy constructor). The new storage may have a new name chosen by the storage factory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Model</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
