---
title: "Catmandu::Plugin::SideCar(3)"
name: "catmandu-plugin-sidecar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-plugin-sidecar/"
description: "Catmandu::Plugin::SideCar – Automatically update a parallel Catmandu::Store with metadata"
---

<p>Catmandu::Plugin::SideCar – Automatically update a parallel Catmandu::Store with metadata</p> <h2>SYNOPSIS</h2>
<pre><code> # Using the command line
 $ cat catmandu.yml
 ---
 store:
     files:
      package: File::Simple
      options:
          root: /data/test123
          bags:
              index:
                  plugins:
                      - SideCar
                  sidecar:
                          package: ElasticSearch
                          options:
                              client: '1_0::Direct'
                              index_name: catmandu
    ...
 # Add files to the FileStore in bag 1234
 $ catmandu stream /tmp/test.txt to files --bag 1234 --id test.txt
 # Add metadata to the FileStore for bag 1234
 $ cat metadata.yml
 ---
 _id: 1234
 colors:
    - red
    - green
    - blue
 name: test
 ...
 $ catmandu import YAML to files &lt; metadata.yml
 # Export the metadata again from the FileStore
 $ catmandu export files to YAML
 ---
 _id: 1234
 colors:
    - red
    - green
    - blue
 name: test
 ...
 # Or in your Perl program
 my $store = Catmandu-&gt;store('File::Simple',
            root =&gt; 'data/test123'
            bags =&gt; {
                index =&gt; {
                    plugins =&gt; [qw(SideCar)],
                    sidecar =&gt; {
                        package =&gt; "ElasticSearch",
                        options =&gt; {
                            client =&gt; '1_0::Direct',
                            index_name =&gt; 'catmandu',
                        }
                    }
               }
            });
 my $index = $store-&gt;index;
 $index-&gt;add({ _id =&gt; '1234' , colors =&gt; [qw(red green blue)] , name =&gt; 'test'});
 my $files = $index-&gt;files('1234');
 $files-&gt;upload(IO::File-&gt;new('&lt;/tmp/test.txt'), 'test.txt');
 my $file = $files-&gt;get('text.txt');
 $files-&gt;steam(IO::File-&gt;new('&gt;/tmp/test.txt'),$file);</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Plugin::SideCar can be used to combine Catmandu::Store-s , Catmandu::FileStore-s (and Catmandu::Store::Multi , Catmandu::Store::File::Multi) as one access point. Every get,add,delete,drop and commit action in the store will be first executed in the original store and re-executed in the SideCar store.</p> <h2>COMBINING A FILESTORE WITH A STORE</h2>
<p>To add metadata to a Catmandu::FileStore a SideCar needs to be added to the &quot;index&quot; bag of the FileStore:</p>

<pre>    package: File::Simple
    options:
        root: /data/test123
        bags:
            index:
                plugins:
                    - SideCar
                sidecar:
                        package: ElasticSearch
                        options:
                            client: '1_0::Direct'
                            index_name: catmandu
                sidecar_bag: data
</pre> <h2>COMBINING A STORE WITH A FILESTORE</h2>
<p>To add files to a Catmandu::Store a SideCar needs to be added to the bag containing the metadata (by default &quot;data&quot;):</p>

<pre>    package: ElasticSearch
    options:
        client: '1_0::Direct'
        index_name: catmandu
        bags:
            data:
                plugins:
                    - SideCar
                sidecar:
                        package: File::Simple
                        options:
                            root: /data/test123
                            uuid: 1
                sidecar_bag: index
</pre>
<p>Notice that we added for the Catmandu::Store::File::Simple the requires &quot;uuid&quot; options because the Catmandu::Store::ElasticSearch is using UUIDs as default identifiers.</p> <h2>RESTRICTIONS</h2>
<p>Some Catmandu::FileStore-s may set restrictions on the &quot;_id&quot;-s that can be used in records.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>sidecar STRING</dt> 
 
<dt>sidecar HASH</dt> 
 
<dt>sidecar Catmandu::Store | Catmandu::FileStore</dt> 
<dd>The pointer to a configured Catmandu::Store or Catmandu::FileStore.</dd> 
<dt>sidecar_bag</dt> 
<dd>The SideCar Catmandu::Bag into which to store the data (default 'bag').</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store, Catmandu::Bag, Catmandu::FileStore</p>
