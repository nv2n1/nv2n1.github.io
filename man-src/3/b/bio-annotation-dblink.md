---
title: "Bio::Annotation::DBLink(3)"
name: "bio-annotation-dblink"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-dblink/"
description: "Bio::Annotation::DBLink – untyped links between databases"
---

<p>Bio::Annotation::DBLink – untyped links between databases</p> <h2>SYNOPSIS</h2>
<pre><code>   $link1 = Bio::Annotation::DBLink-&gt;new(-database =&gt; 'TSC',
                                        -primary_id =&gt; 'TSC0000030'
                                        );
   #or 
   $link2 = Bio::Annotation::DBLink-&gt;new();
   $link2-&gt;database('dbSNP');
   $link2-&gt;primary_id('2367');
   # DBLink is-a Bio::AnnotationI object, can be added to annotation
   # collections, e.g. the one on features or seqs
   $feat-&gt;annotation-&gt;add_Annotation('dblink', $link2);</code></pre><h2>DESCRIPTION</h2>
<p>Provides an object which represents a link from one object to something in another database without prescribing what is in the other database.</p>
<p>Aside from Bio::AnnotationI, this class also implements Bio::IdentifiableI.</p> <h2>AUTHOR - Ewan Birney</h2>
<p>Ewan Birney - birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $dblink = Bio::Annotation::DBLink-&gt;new(-database =&gt;&quot;GenBank&quot;,
                                                  -primary_id =&gt; &quot;M123456&quot;);
 Function: Creates a new instance of this class.
 Example :
 Returns : A new instance of Bio::Annotation::DBLink.
 Args    : Named parameters. At present, the following parameters are
           recognized.
             -database    the name of the database referenced by the xref
             -primary_id  the primary (main) id of the referenced entry
                          (usually this will be an accession number)
             -optional_id a secondary ID under which the referenced entry
                          is known in the same database
             -comment     comment text for the dbxref
             -tagname     the name of the tag under which to add this
                          instance to an annotation bundle (usually 'dblink')
             -type        the type of information in the referenced entry
                          (e.g. protein, mRNA, structure)
             -namespace   synonymous with -database (also overrides)
             -version     version of the referenced entry
             -authority   attribute of the Bio::IdentifiableI interface
             -url         attribute of the Bio::IdentifiableI interface
</pre> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>display_text</h3>
<pre> Title   : display_text
 Usage   : my $str = $ann-&gt;display_text();
 Function: returns a string. Unlike as_text(), this method returns a string
           formatted as would be expected for te specific implementation.
           One can pass a callback as an argument which allows custom text
           generation; the callback is passed the current instance and any text
           returned
 Example :
 Returns : a string
 Args    : [optional] callback
</pre> <h3>hash_tree</h3>
<pre> Title   : hash_tree
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>tagname</h3>
<pre> Title   : tagname
 Usage   : $obj-&gt;tagname($newval)
 Function: Get/set the tagname for this annotation value.
           Setting this is optional. If set, it obviates the need to
           provide a tag to Bio::AnnotationCollectionI when adding
           this object. When obtaining an AnnotationI object from the
           collection, the collection will set the value to the tag
           under which it was stored unless the object has a tag
           stored already.
 Example : 
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Specific accessors for DBLinks</h2> <h3>database</h3>
<pre> Title   : database
 Usage   : $self-&gt;database($newval)
 Function: set/get on the database string. Databases are just
           a string here which can then be interpreted elsewhere
 Example : 
 Returns : value of database
 Args    : newvalue (optional)
</pre> <h3>primary_id</h3>
<pre> Title   : primary_id
 Usage   : $self-&gt;primary_id($newval)
 Function: set/get on the primary id (a string)
           The primary id is the main identifier used for this object in 
           the database. Good examples would be accession numbers. The id
           is meant to be the main, stable identifier for this object
 Example : 
 Returns : value of primary_id
 Args    : newvalue (optional)
</pre> <h3>optional_id</h3>
<pre> Title   : optional_id
 Usage   : $self-&gt;optional_id($newval)
 Function: get/set for the optional_id (a string)
           optional id is a slot for people to use as they wish. The
           main issue is that some databases do not have a clean
           single string identifier scheme. It is hoped that the
           primary_id can behave like a reasonably sane &quot;single string
           identifier&quot; of objects, and people can use/abuse optional
           ids to their heart's content to provide precise mappings.
 Example : 
 Returns : value of optional_id
 Args    : newvalue (optional)
</pre> <h3>comment</h3>
<pre> Title   : comment
 Usage   : $self-&gt;comment($newval)
 Function: get/set of comments (comment object)
           Sets or gets comments of this dblink, which is sometimes relevant
 Example : 
 Returns : value of comment (Bio::Annotation::Comment)
 Args    : newvalue (optional)
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $self-&gt;type($newval)
 Function: get/set of type
           Sets or gets the type of this dblink.
 Example : $self-&gt;type('protein')
 Returns : value of type
 Args    : newvalue (optional)
</pre> <h2>Methods for Bio::IdentifiableI compliance</h2> <h3>object_id</h3>
<pre> Title   : object_id
 Usage   : $string    = $obj-&gt;object_id()
 Function: a string which represents the stable primary identifier
           in this namespace of this object. For DNA sequences this
           is its accession_number, similarly for protein sequences
           This is aliased to primary_id().
 Returns : A scalar
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $version    = $obj-&gt;version()
 Function: a number which differentiates between versions of
           the same object. Higher numbers are considered to be
           later and more relevant, but a single object described
           the same identifier should represent the same concept
 Returns : A number
</pre> <h3>url</h3>
<pre> Title   : url
 Usage   : $url    = $obj-&gt;url()
 Function: URL which is associated with this DB link
 Returns : string, full URL descriptor
</pre> <h3>authority</h3>
<pre> Title   : authority
 Usage   : $authority    = $obj-&gt;authority()
 Function: a string which represents the organisation which
           granted the namespace, written as the DNS name for  
           organisation (eg, wormbase.org)
 Returns : A scalar
</pre> <h3>namespace</h3>
<pre> Title   : namespace
 Usage   : $string    = $obj-&gt;namespace()
 Function: A string representing the name space this identifier
           is valid in, often the database name or the name
           describing the collection 
           For DBLink this is the same as database().
 Returns : A scalar
</pre>
