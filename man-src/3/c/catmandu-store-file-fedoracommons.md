---
title: "Catmandu::Store::File::FedoraCommons(3)"
name: "catmandu-store-file-fedoracommons"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-file-fedoracommons/"
description: "Catmandu::Store::File::FedoraCommons – A Catmandu::FileStore to store files on disk into a Fedora3 server"
---

<p>Catmandu::Store::File::FedoraCommons – A Catmandu::FileStore to store files on disk into a Fedora3 server</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Create a configuration file
    $ cat catmandu.yml
    ---
    store:
     files:
       package: File::FedoraCommons
       options:
         baseurl: http://localhost:8080/fedora
         username: fedoraAdmin
         password: fedoraAdmin
         namespace: demo
         model: DC
         purge: 1
    # Export a list of all file containers
    $ catmandu export files to YAML
    # Export a list of all files in container 'demo:1234'
    $ catmandu export files --bag 1234 to YAML
    # Add a file to the container 'demo:1234'
    $ catmandu stream /tmp/myfile.txt to files --bag 1234 --id myfile.txt
    # Download the file 'myfile.txt' from the container 'demo:1234'
    $ catmandu stream files --bag 1234 --id myfile.txt to /tmp/output.txt
    # Delete the file 'myfile.txt' from the container 'demo:1234'
    $ catmandu delete files --root t/data --bag 1234 --id myfile.txt
    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('File::FedoraCommons'
                        , baseurl   =&gt; 'http://localhost:8080/fedora'
                        , username  =&gt; 'fedoraAdmin'
                        , password  =&gt; 'fedoraAdmin'
                        , namespace =&gt; 'demo'
                        , purge     =&gt; 1);
    my $index = $store-&gt;index;
    # List all folder
    $index-&gt;bag-&gt;each(sub {
        my $container = shift;
        print "%s\n" , $container-&gt;{_id};
    });
    # Add a new folder
    $index-&gt;add({ _id =&gt; '1234' });
    # Get the folder
    my $files = $index-&gt;files('1234');
    # Add a file to the folder
    $files-&gt;upload(IO::File-&gt;new('&lt;foobar.txt'), 'foobar.txt');
    # Retrieve a file
    my $file = $files-&gt;get('foobar.txt');
    # Stream the contents of a file
    $files-&gt;stream(IO::File-&gt;new('&gt;foobar.txt'), $file);
    # Delete a file
    $files-&gt;delete('foobar.txt');
    # Delete a folder
    $index-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Store::File::FedoraCommons is a Catmandu::FileStore implementation to store files in a Fedora Commons 3 server. Each Catmandu::FileBag.</p> <h2>METHODS</h2> <h3>new(%connection_parameters)</h3>
<p>Create a new Catmandu::Store::FedoraCommons. The following connection parameters can be provided:</p>
<dl> 
<dt>baseurl</dt> 
<dd>The location of the Fedora Commons endpoint. Default: http://localhost:8080/fedora</dd> 
<dt>user</dt> 
<dd>The username to connect to Fedora Commons</dd> 
<dt>password</dt> 
<dd>The password to connect to Fedora Commons</dd> 
<dt>namespace</dt> 
<dd>The namespace in which all bag identifiers live. Default: demo</dd> 
<dt>dsnamespace</dt> 
<dd>The namespace used to create new data streams. Default: DS</dd> 
<dt>md5enabled</dt> 
<dd>Calculate and add a MD5 checksum when uploading content. Default: 1</dd> 
<dt>versionable</dt> 
<dd>Make data streams in Fedora versionable. Default: 0</dd> 
<dt>purge</dt> 
<dd>When purge is active, deletion of datastreams and records will purge the content in FedoraCommons. Otherwise it will set the status to 'D' (deleted). Default: 0</dd> 
<dt>model</dt> 
<dd>When a model is set, then descriptive metadata can be added to the File::Store folders. Only one type of model is currenty available 'DC'. <p>Examples:</p>  <pre>    $ cat record.yml
    ---
    _id: 1234
    title:
      - My title
    creator:
      - John Brown
      - Max Musterman
    description:
      - Files and more things
    ...
    $ catmandu import YAML to files &lt; record.yml
    $ catmandu export files to YAML --id 1234
    ---
    _id: 1234
    title:
      - My title
    creator:
      - John Brown
      - Max Musterman
    description:
      - Files and more things
    ...
    $ catmandu stream foobar.pdf to files --bag 1234 --id foobar.pdf
    $ catmandu export files --bag 1234
    ---
    _id: foobar.pdf
    _stream: !!perl/code '{ &quot;DUMMY&quot; }'
    content_type: application/pdf
    control_group: M
    created: '1504170797'
    format_uri: ''
    info_type: ''
    location: demo:1234+DS.0+DS.0.0
    locationType: INTERNAL_ID
    md5: 6112b4f1b1a439917b8bbacc93b7d3fa
    modified: '1504170797'
    size: '534'
    state: A
    version_id: DS.0.0
    versionable: 'false'
    ...
    $ catmandu stream files --bag 1234 --id foobar.pdf &gt; foobar.pdf
    </pre> </dd>
</dl> <h2>INHERITED METHODS</h2>
<p>This Catmandu::FileStore implements:</p>
<dl> 
<dt>Catmandu::FileStore</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
<p>The index Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::FileBag::Index</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl>
<p>The file Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 
 
<dt>Catmandu::FileBag</dt> 
 
<dt>Catmandu::Droppable</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store::File::FedoraCommons::Index, Catmandu::Store::File::FedoraCommons::Bag, Catmandu::FileStore</p>
