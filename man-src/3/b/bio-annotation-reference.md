---
title: "Bio::Annotation::Reference(3)"
name: "bio-annotation-reference"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-reference/"
description: "Bio::Annotation::Reference – Specialised DBLink object for Literature References"
---

<p>Bio::Annotation::Reference – Specialised DBLink object for Literature References</p> <h2>SYNOPSIS</h2>
<pre><code>    $reg = Bio::Annotation::Reference-&gt;new( -title    =&gt; 'title line',
                                            -location =&gt; 'location line',
                                            -authors  =&gt; 'author line',
                                            -medline  =&gt; 998122 );</code></pre><h2>DESCRIPTION</h2>
<p>Object which presents a literature reference. This is considered to be a specialised form of database link. The additional methods provided are all set/get methods to store strings commonly associated with references, in particular title, location (ie, journal page) and authors line.</p>
<p>There is no attempt to do anything more than store these things as strings for processing elsewhere. This is mainly because parsing these things suck and generally are specific to the specific format one is using. To provide an easy route to go format --&gt; object --&gt; format without losing data, we keep them as strings. Feel free to post the list for a better solution, but in general this gets very messy very fast...</p> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $ref = Bio::Annotation::Reference-&gt;new( -title =&gt; 'title line',
                           -authors =&gt; 'author line',
                           -location =&gt; 'location line',
                           -medline =&gt; 9988812);
 Function:
 Example :
 Returns : a new Bio::Annotation::Reference object
 Args    : a hash with optional title, authors, location, medline, pubmed,
           start, end, consortium, rp and rg attributes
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
           Setting this is optional. If set, it obviates the need to provide
           a tag to Bio::AnnotationCollectionI when adding this object. When
           obtaining an AnnotationI object from the collection, the collection
           will set the value to the tag under which it was stored unless the
           object has a tag stored already.
 Example :
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Specific accessors for References</h2> <h3>start</h3>
<pre> Title   : start
 Usage   : $self-&gt;start($newval)
 Function: Gives the reference start base
 Example :
 Returns : value of start
 Args    : newvalue (optional)
</pre> <h3>end</h3>
<pre> Title   : end
 Usage   : $self-&gt;end($newval)
 Function: Gives the reference end base
 Example :
 Returns : value of end
 Args    : newvalue (optional)
</pre> <h3>rp</h3>
<pre> Title   : rp
 Usage   : $self-&gt;rp($newval)
 Function: Gives the RP line. No attempt is made to parse this line.
 Example :
 Returns : value of rp
 Args    : newvalue (optional)
</pre> <h3>rg</h3>
<pre> Title   : rg
 Usage   : $obj-&gt;rg($newval)
 Function: Gives the RG line. This is Swissprot/Uniprot specific, and
           if set will usually be identical to the authors attribute,
           but the swissprot manual does allow both RG and RA (author)
           to be present for the same reference.
 Example :
 Returns : value of rg (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>authors</h3>
<pre> Title   : authors
 Usage   : $self-&gt;authors($newval)
 Function: Gives the author line. No attempt is made to parse the author line
 Example :
 Returns : value of authors
 Args    : newvalue (optional)
</pre> <h3>location</h3>
<pre> Title   : location
 Usage   : $self-&gt;location($newval)
 Function: Gives the location line. No attempt is made to parse the location line
 Example :
 Returns : value of location
 Args    : newvalue (optional)
</pre> <h3>title</h3>
<pre> Title   : title
 Usage   : $self-&gt;title($newval)
 Function: Gives the title line (if exists)
 Example :
 Returns : value of title
 Args    : newvalue (optional)
</pre> <h3>medline</h3>
<pre> Title   : medline
 Usage   : $self-&gt;medline($newval)
 Function: Gives the medline number
 Example :
 Returns : value of medline
 Args    : newvalue (optional)
</pre> <h3>pubmed</h3>
<pre> Title   : pubmed
 Usage   : $refobj-&gt;pubmed($newval)
 Function: Get/Set the PubMed number, if it is different from the MedLine
           number.
 Example :
 Returns : value of medline
 Args    : newvalue (optional)
</pre> <h3>database</h3>
<pre> Title   : database
 Usage   :
 Function: Overrides DBLink database to be hard coded to 'MEDLINE' (or 'PUBMED'
           if only pubmed id has been supplied), unless the database has been
           set explicitly before.
 Example :
 Returns :
 Args    :
</pre> <h3>primary_id</h3>
<pre> Title   : primary_id
 Usage   :
 Function: Overrides DBLink primary_id to provide medline number, or pubmed
           number if only that has been defined
 Example :
 Returns :
 Args    :
</pre> <h3>optional_id</h3>
<pre> Title   : optional_id
 Usage   :
 Function: Overrides DBLink optional_id to provide the PubMed number.
 Example :
 Returns :
 Args    :
</pre> <h3>publisher</h3>
<pre> Title   : publisher
 Usage   : $self-&gt;publisher($newval)
 Function: Gives the publisher line. No attempt is made to parse the publisher line
 Example :
 Returns : value of publisher
 Args    : newvalue (optional)
</pre> <h3>editors</h3>
<pre> Title   : editors
 Usage   : $self-&gt;editors($newval)
 Function: Gives the editors line. No attempt is made to parse the editors line
 Example :
 Returns : value of editors
 Args    : newvalue (optional)
</pre> <h3>encoded_ref</h3>
<pre> Title   : encoded_ref
 Usage   : $self-&gt;encoded_ref($newval)
 Function: Gives the encoded_ref line. No attempt is made to parse the encoded_ref line
    (this is added for reading PDB records (REFN record), where this contains
     ISBN/ISSN/ASTM code)
 Example :
 Returns : value of encoded_ref
 Args    : newvalue (optional)
</pre> <h3>doi</h3>
<pre> Title   : doi
 Usage   : $self-&gt;doi($newval)
 Function: Gives the DOI (Digital Object Identifier) from the International
           DOI Foundation (http://www.doi.org/), which can be used to resolve
                   URL links for the full-text documents using:
                   http://dx.doi.org/&lt;doi&gt;
 Example :
 Returns : value of doi
 Args    : newvalue (optional)
</pre> <h3>consortium</h3>
<pre> Title   : consortium
 Usage   : $self-&gt;consortium($newval)
 Function: Gives the consortium line. No attempt is made to parse the consortium line
 Example :
 Returns : value of consortium
 Args    : newvalue (optional)
</pre> <h3>gb_reference</h3>
<pre> Title   : gb_reference
 Usage   : $obj-&gt;gb_reference($newval)
 Function: Gives the generic GenBank REFERENCE line. This is GenBank-specific.
           If set, this includes everything on the reference line except
                   the REFERENCE tag and the reference count.  This is mainly a
                   fallback for the few instances when REFERENCE lines have unusual
                   additional information such as split sequence locations, feature
                   references, etc.  See Bug 2020 in Bugzilla for more information.
 Example :
 Returns : value of gb_reference (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
