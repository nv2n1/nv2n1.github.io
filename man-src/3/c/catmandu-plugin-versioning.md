---
title: "Catmandu::Plugin::Versioning(3)"
name: "catmandu-plugin-versioning"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-plugin-versioning/"
description: "Catmandu::Plugin::Versioning – Automatically adds versioning to Catmandu::Store records"
---

<p>Catmandu::Plugin::Versioning – Automatically adds versioning to Catmandu::Store records</p> <h2>SYNOPSIS</h2>
<pre><code> # Using configuration files
 $ cat catmandu.yml
 ---
 store:
  test:
    package: MongoDB
    options:
      database_name: test
      bags:
        data:
          plugins:
            - Versioning
 # Add two version of record 001 to the store
 $ echo '{"_id":"001",hello":"world"}' | catmandu import JSON to test
 $ echo '{"_id":"001",hello":"world2"}' | catmandu import JSON to test
 # In the store we see only the latest version
 $ catmandu export test to YAML
 ---
 _id: '001'
 _version: 2
 hello: world2
 # In the '_version' store we'll find all the previous versions
 $ catmandu export test --bag data_version to YAML
 ---
 _id: '001.1'
 data:
  _id: '001'
  _version: 1
  hello: world
 # Or in your Perl program
 my $store = Catmandu-&gt;store('MongoDB',
            database_name =&gt; 'test' ,
            bags =&gt; {
                data =&gt; {
                plugins =&gt; [qw(Versioning)]
            }
        });
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , hello =&gt; 'world'});
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , hello =&gt; 'world2'});
 print "Versions:\n";
 for (@{$store-&gt;bag-&gt;get_history('001')}) {
    print Dumper($_);
 }</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Plugin::Versioning plugin automatically adds a new 'version' bag to your Catmandu::Store containing previous versions of newly created records. The name of the version is created by appending '_version' to your original bag name. E.g. when add the Versioning plugin to a 'test' bag then 'test_version' will contain the previous version of all your records.</p>
<p>When using Catmandu::Store-s that don't have dynamic schema's (e.g. Solr , DBI) these new bags need to be predefined (e.g. create new Solr cores or database tables).</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>version_compare_ignore</dt> 
<dd>By default every change to a record with trigger the creation of a new version. Use the version_compare_ignore option to specify fields that should be ignored when testing for new updates. E.g. in the example below we configured the MongoDB store to add versioning to the default 'data' bag. We want to ignore changes to the 'date_updated' field when creating new version records  <pre> # catmandu.yml
 ---
 store:
  test:
    package: MongoDB
    options:
      database_name: test
      bags:
        data:
          plugins:
            - Versioning
          version_compare_ignore:
            - date_updated
 # In your perl
 # First version
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , name =&gt; 'test' , date_updated =&gt; '10:00' });
 # Second version (name has changed)
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , name =&gt; 'test123' , date_updated =&gt; '10:00' });
 # Second version (date_updated has changed but we ignored that in our configuration)
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , name =&gt; 'test123' , date_updated =&gt; '10:15' });
    </pre> </dd> 
<dt>version_transfer</dt> 
<dd>This option autmatically copies the configured fields from the previous version of a record to the new version of the record. E.g. in the example below we will create a versioning on the default bag and add a rights statement that can not be deleted.  <pre> # catmandu.yml
 ---
 store:
  test:
    package: MongoDB
    options:
      database_name: test
      bags:
        data:
          plugins:
            - Versioning
          version_transfer:
            - rights:
 # In your perl
 # First version
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , name =&gt; 'test' , rights =&gt; 'Acme Corp.' });
 # Second version we will try you delete rights but this is copied to the new version
 $store-&gt;bag-&gt;add({ _id =&gt; '001' , name =&gt; 'test'});
 print &quot;Rights: %s\n&quot; , $store-&gt;bag-&gt;get('001')-&gt;{rights}; # Rights: Acme Corp.
    </pre> </dd> 
<dt>version_bag</dt> 
<dd>The name of the bag that stores the versions. Default is the name of the versioned bag with '_version' appended.  <pre>    my $store = Catmandu::Store::MyDB-&gt;new(bags =&gt; {book =&gt; {plugins =&gt;
        ['Versioning'], version_bag =&gt; 'book_history'}});
    $store-&gt;bag('book')-&gt;version_bag-&gt;name # returns 'book_history'
    </pre> </dd> 
<dt>version_key</dt> 
<dd>Use a custom key to hold the version number in this bag. Default is '_version' unless the store has a custom &quot;key_prefix&quot;. Also aliased as &quot;version_field&quot;.</dd>
</dl> <h2>METHODS</h2>
<p>Every bag that is configured with the Catmandu::Plugin::Versioning plugin can use the following methods:</p> <h3>get_version(ID,VERSION)</h3>
<p>Retrieve a record with identifier ID and version identifier VERSION. E.g.</p>

<pre>    my $obj = $store-&gt;bag('test')-&gt;get_version('001',1);
</pre> <h3>get_previous_version(ID)</h3>
<p>Retrieve the previous version of a record with identifier ID. E.g.</p> <h3>get_history(ID)</h3>
<p>Returns an ARRAY reference with all the versions of the record with identifier ID.</p> <h3>restore_version(ID,VERSION)</h3>
<p>Overwrites the current version of the stored record with identifier ID with a version with identifier VERSION.</p> <h3>restore_previous_version(ID)</h3>
<p>Overwrites the current version of the stored record with identifier ID with its previous version.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store, Catmandu::Bag</p>
