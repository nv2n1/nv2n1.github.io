---
title: "Bio::IdentifiableI(3)"
name: "bio-identifiablei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-identifiablei/"
description: "Bio::IdentifiableI – interface for objects with identifiers"
---

<p>Bio::IdentifiableI – interface for objects with identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    # to test this is an identifiable object
    $obj-&gt;isa("Bio::IdentifiableI") ||
      $obj-&gt;throw("$obj does not implement the Bio::IdentifiableI interface");
    # Accessors
    $object_id = $obj-&gt;object_id();
    $namespace = $obj-&gt;namespace();
    $authority = $obj-&gt;authority();
    $version   = $obj-&gt;version();
    # Gets authority:namespace:object_id
    $lsid = $obj-&gt;lsid_string();
    # Gets namespace:object_id.version
    $ns_string = $obj-&gt;namespace_string();</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes methods expected on identifiable objects, i.e. ones which have identifiers expected to make sense across a number of instances and/or domains. This interface is modeled after pretty much ubiquitous ideas for names in bioinformatics being</p>

<pre> databasename:object_id.version
</pre>
<p>Example:</p>

<pre> swissprot:P012334.2
</pre>
<p>or:</p>

<pre> GO:0007048
</pre>
<p>The object will also work with LSID proposals which adds the concept of an authority, being the DNS name of the organisation assigning the namespace. See &lt;http://lsid.sourceforge.net/&gt;.</p>
<p>Helper functions are provided to make useful strings:</p>

<pre>  lsid_string - string complying to the LSID standard
  namespace_string - string complying to the usual convention of
                     namespace:object_id.version
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>Implementation Specific Functions</h2>
<p>These functions are the ones that a specific implementation must define.</p> <h3>object_id</h3>
<pre> Title   : object_id
 Usage   : $string    = $obj-&gt;object_id()
 Function: a string which represents the stable primary identifier
           in this namespace of this object. For DNA sequences this
           is its accession_number, similarly for protein sequences
 Returns : A scalar
 Status  : Virtual
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $version    = $obj-&gt;version()
 Function: a number which differentiates between versions of
           the same object. Higher numbers are considered to be
           later and more relevant, but a single object described
           the same identifier should represent the same concept
 Returns : A number
 Status  : Virtual
</pre> <h3>authority</h3>
<pre> Title   : authority
 Usage   : $authority    = $obj-&gt;authority()
 Function: a string which represents the organisation which
           granted the namespace, written as the DNS name for
           organisation (eg, wormbase.org)
 Returns : A scalar
 Status  : Virtual
</pre> <h3>namespace</h3>
<pre> Title   : namespace
 Usage   : $string    = $obj-&gt;namespace()
 Function: A string representing the name space this identifier
           is valid in, often the database name or the name
           describing the collection
 Returns : A scalar
 Status  : Virtual
</pre> <h2>Implementation optional functions</h2>
<p>These functions are helper functions that are provided by the interface but can be overridden if so wished</p> <h3>lsid_string</h3>
<pre> Title   : lsid_string
 Usage   : $string   = $obj-&gt;lsid_string()
 Function: a string which gives the LSID standard
           notation for the identifier of interest
 Returns : A scalar
</pre> <h3>namespace_string</h3>
<pre> Title   : namespace_string
 Usage   : $string   = $obj-&gt;namespace_string()
 Function: a string which gives the common notation of
           namespace:object_id.version
 Returns : A scalar
</pre>
