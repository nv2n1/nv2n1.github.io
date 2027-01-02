---
title: "Catmandu::FileStore(3)"
name: "catmandu-filestore"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-filestore/"
description: "Catmandu::FileStore – Namespace for packages that can make files persistent"
---

<p>Catmandu::FileStore – Namespace for packages that can make files persistent</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Export a list of all file containers
    $ catmandu export File::Simple --root t/data to YAML
    # Export a list of all files in container '1234'
    $ catmandu export File::Simple --root t/data --bag 1234 to YAML
    # Add a file to the container '1234'
    $ catmandu stream /tmp/myfile.txt to File::Simple --root t/data --bag 1234 --id myfile.txt
    # Download the file 'myfile.txt' from the container '1234'
    $ catmandu stream File::Simple --root t/data --bag 1234 --id myfile.txt to /tmp/output.txt
    # Delete the file 'myfile.txt' from the container '1234'
    $ catmandu delete File::Simple --root t/data --bag 1234 --id myfile.txt
    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('File::Simple' , root =&gt; 't/data');
    # List all containers
    $store-&gt;index-&gt;each(sub {
        my $container = shift;
        print "%s\n" , $container-&gt;{_id};
    });
    # Add a new container
    $store-&gt;index-&gt;add({ _id =&gt; '1234' });
    # Get the container
    my $files = $store-&gt;index-&gt;files('1234');
    # Add a file to the container
    $files-&gt;upload(IO::File-&gt;new('&lt;foobar.txt'), 'foobar.txt');
    my $file = $files-&gt;get('foobar.txt');
    # Stream the contents of a file
    $files-&gt;stream(IO::File-&gt;new('&gt;foobar.txt'), $file);
    # Delete a file
    $files-&gt;delete('foobar.txt');
    # Delete a container
    $store-&gt;index-&gt;delete('1234');</code></pre><h2>DESCRIPTION</h2>
<p>Each Catmandu::FileStore is a Catmandu::Store and inherits all its methods,</p>
<p>A Catmandu::FileStore is package to store and retrieve binary content in an filesystem, memory or a network. A &quot;Catmandu::FileStore&quot; contains one or more &quot;Catmandu::FileBag&quot; which is a kind of folder.</p>
<p>Each &quot;Catmandu::FileBag&quot; contains one or more files.</p>
<p>One special &quot;Catmandu::FileBag&quot; is the &quot;index&quot; and contains the listing of all &quot;Catmandu::FileBag&quot; in the &quot;Catmandu::FileStore&quot;.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>index_bag</dt> 
<dd>The name of the index bag to use when no bag name is give. The index bag is a bag containing a listing of all &quot;Catmandu::FileBag&quot;-s in the Store.  <pre>    my $index = $store-&gt;index;
    $index-&gt;each(sub {
        my $bag = shift;
        printf &quot;%s\n&quot; , $bag-&gt;{_id};
    });
    </pre> </dd> 
<dt>index_class</dt> 
<dd>The default class implementation to use for an index of &quot;Catmandu::FileBag&quot;-s. By default this is the &quot;Catmandu::FileStore&quot; implementation with '::Index' added.</dd>
</dl> <h2>METHODS</h2> <h3>bag($name)</h3>
<p>Create or retieve a bag with name $name. Returns a Catmandu::FileBag.</p> <h3>index</h3>
<p>Returns the index Catmandu::FileBag for the Catmandu::FileStore.</p>

<pre>  my $index = $store-&gt;index;
  # Add a new file container
  $index-&gt;add({ _id =&gt; '1234'});
  # Anf use it...
  my $container = $store-&gt;bag('1234');
  $container-&gt;upload(IO::File-&gt;new('data.txt') , 'data.txt');
</pre> <h3>log</h3>
<p>Return the current logger. Can be used when creating your own Stores.</p>
<p>E.g.</p>

<pre>    package Catmandu::Store::Hash;
    ...
    sub generator {
        my ($self) = @_;
        $self-&gt;log-&gt;debug(&quot;generating record&quot;);
        ...
    }
</pre>
<p>See also: Catmandu for activating the logger in your main code.</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p>
<p>Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store::File::Simple, Catmandu::Store::File::Memory, Catmandu::FileBag</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
