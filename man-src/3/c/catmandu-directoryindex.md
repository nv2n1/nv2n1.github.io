---
title: "Catmandu::DirectoryIndex(3)"
name: "catmandu-directoryindex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-directoryindex/"
description: "Catmandu::DirectoryIndex – A base role to store relations between id's and directories"
---

<p>Catmandu::DirectoryIndex – A base role to store relations between id's and directories</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyDirectory;
    use Moo;
    use File::Spec;
    use File:Basename;
    use Path::Tiny qw(path);
    with "Catmandu::DirectoryIndex";
    # translate id to directory
    sub _to_path {
        my ( $self, $id ) = @_;
        File::Spec-&gt;catdir( $self-&gt;base_dir(), $id );
    }
    sub get {
        my ( $self, $id ) = @_;
        my $path = $self-&gt;_to_path( $id );
        is_string( $path ) &amp;&amp; -d $path ? { _id =&gt; $id, _path =&gt; $path } : undef;
    }
    sub add {
        my ( $self, $id ) = @_;
        my $path = $self-&gt;_to_path( $id );
        path( $path )-&gt;mkpath unless -d $path;
        { _id =&gt; $id, _path =&gt; $path };
    }
    sub delete {
        my ( $self, $id ) = @_;
        my $path = $self-&gt;_to_path( $id );
        if ( is_string( $path ) &amp;&amp; -d $path ) {
            path( $path )-&gt;remove_tree();
        }
    }
    sub delete_all {
        path( $_[0]-&gt;base_dir )-&gt;remove_tree({ keep_root =&gt; 1 });
    }
    # return a generator that returns list of records, that maps _id and _path
    sub generator {
        my $self = $_[0];
        return sub {
            state $records;
            if ( !defined( $records ) ) {
                $records = [];
                opendir my $dh, $self-&gt;base_dir() or die($!);
                while( my $entry = readdir( $dh ) ){
                    if ( -d $entry ) {
                        push @$records, {
                            _id =&gt; $entry,
                            _path =&gt; File::Spec-&gt;catfile( $self-&gt;base_dir, $entry )
                        };
                    }
                }
                closedir $dh;
            }
            shift( @$records );
        };
    }
    package main;
    my $p = MyDirectory-&gt;new( base_dir =&gt; "/tmp" );
    Catmandu-&gt;store-&gt;bag-&gt;each(sub {
        my $r = $_[0];
        my $mapping = $p-&gt;get( $r-&gt;{_id} ) || $p-&gt;add( $r-&gt;{_id} );
        say $id . " =&gt; " . $mapping-&gt;{path};
    });</code></pre><h2>CLASS METHODS AVAILABLE</h2> <h3>new( base_dir =&gt; $base_dir )</h3>
<dl> 
<dt>base_dir</dt> 
<dd>The base directory where the files are stored. Required</dd>
</dl> <h2>METHODS AVAILABLE</h2>
<dl> 
<dt>base_dir</dt> 

</dl> <h2>METHODS TO IMPLEMENT</h2>
<p>Implementors must implement these methods</p>
<dl> 
<dt>add( $id ) : $mapping</dt> 
<dd>* Accepts $id as string <p>* Translates $id to directory path</p> <p>* Creates directory if necessary</p> <p>* Returns HASH with keys &quot;_id&quot; and &quot;_path&quot;</p> <p>This method should throw an Catmandu::Error when it detects an invalid id.</p> <p>It should either return the mapping or throw an error.</p> </dd> 
<dt>get( $id ) : $mapping</dt> 
<dd>* Accepts $id as string <p>* Translates $id to directory path</p> <p>* Returns HASH with keys &quot;_id&quot; and &quot;_path&quot;, if a path exists for $id</p> <p>This method should throw an Catmandu::Error when it detects an invalid id.</p> <p>Difference with method &quot;add&quot;:</p> <p>* no directory created</p> <p>* no mapping returned if no existing directory could be found</p> </dd> 
<dt>delete ( $id )</dt> 
<dd>* Accepts id as string <p>* Translates id to directory</p> <p>* Removes directory if it exists</p> <p>* Do other internal cleanup actions if any required</p> <p>This method should throw an Catmandu::Error when at failure.</p> </dd> 
<dt><b>delete_all()</b></dt> 
<dd>* Deletes files/directories in base_dir. Please keep the base_dir. <p>* Do other internal cleanup actions if any required</p> <p>This method should throw an Catmandu::Error when at failure.</p> </dd> 
<dt><b>generator()</b></dt> 
<dd>Inherited requirement from Catmandu::Iterable: <p>* return function reference</p> <p>* every call to this function must return the next directory entry in the index as a HASH with keys &quot;_id&quot; and &quot;path&quot;</p> </dd>
</dl> <h2>INHERITED METHODS</h2>
<p>This Catmandu::DirectoryIndex inherits:</p>
<dl> 
<dt>Catmandu::Iterable</dt> 
<dd>So all functions from Catmandu::Iterable are available to these objects.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store::File::Simple , Catmandu::DirectoryIndex::UUID , Catmandu::DirectoryIndex::Number , Catmandu::DirectoryIndex::Map</p>
