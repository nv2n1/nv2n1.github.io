---
title: "Catmandu::Plugin::Datestamps(3)"
name: "catmandu-plugin-datestamps"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-plugin-datestamps/"
description: "Catmandu::Plugin::Datestamps – Automatically add datestamps to Catmandu::Store records"
---

<p>Catmandu::Plugin::Datestamps – Automatically add datestamps to Catmandu::Store records</p> <h2>SYNOPSIS</h2>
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
            - Datestamps
 $ echo '{"hello":"world"}' | catmandu import JSON to test
 $ catmandu export test to YAML
 ---
 _id: ADA305D8-697D-11E3-B0C3-97AD572FA7E3
 date_created: 2013-12-20T13:50:25Z
 date_updated: 2013-12-20T13:50:25Z
 hello: world
 # Or in your Perl program
 my $store = Catmandu::Store::MongoDB-&gt;new(
            database_name =&gt; 'test' ,
            bags =&gt; {
                data =&gt; {
                plugins =&gt; [qw(Datestamps)]
            }
        });
 $store-&gt;bag-&gt;add({
        '_id'  =&gt; '123',
        'name' =&gt; 'John Doe'
 });
 my $obj = $store-&gt;bag-&gt;get('123');
 print "%s created at %s\n" , $obj-&gt;{name} , $obj-&gt;{date_created};</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Plugin::Datestamps plugin automatically adds/updates datestamp fields in your records. If you add this plugin to your Catmandu::Store configuration then automatically a 'date_created' and 'date_updated' field gets added to newly ingested records.</p>
<p>The plugin should be set for every bag defined in your Catmandu::Store. In the examples above we've set the plugin to the default bag 'data' that is created in every Catmandu::Store.</p>
<p>In Catmandu::Store-s that don't have a dynamic schema (e.g. Solr, DBI) these new date fields should be predefined (e.g by changing the schema.xml or tables fields).</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>datestamp_created_key</dt> 
<dd>Field name where the creation date is stored. Defaults to 'date_created'. Also aliased as &quot;datestamp_created_field&quot;.</dd> 
<dt>datestamp_updated_key</dt> 
<dd>Field name where the update date is stored. Defaults to 'date_updated'. Also aliased as &quot;datestamp_updated_field&quot;.</dd> 
<dt>datestamp_format</dt> 
<dd>Use a custom &quot;strftime&quot; format. See Catmandu::Util::now for possible format values.  <pre>    my $store = Catmandu::Store::MyDB-&gt;new(bags =&gt; {book =&gt; {plugins =&gt;
        ['Datestamps'], datestamp_format =&gt; '%Y/%m/%d'}});
    my $store = Catmandu::Store::MyDB-&gt;new(bags =&gt; {book =&gt; {plugins =&gt;
        ['Datestamps'], datestamp_format =&gt; 'iso_date_time_millis'}});
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store, Catmandu::Bag</p>
