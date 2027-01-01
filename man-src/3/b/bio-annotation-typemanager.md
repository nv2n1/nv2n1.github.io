---
title: "Bio::Annotation::TypeManager(3)"
name: "bio-annotation-typemanager"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-typemanager/"
description: "Bio::Annotation::TypeManager – Manages types for annotation collections"
---

<p>Bio::Annotation::TypeManager – Manages types for annotation collections</p> <h2>SYNOPSIS</h2>
<pre><code>    # default type manager
    $tm = Bio::Annotation::TypeManager-&gt;new();
    # $key is a string or a Bio::Ontology::TermI compliant object
    print "The type for $key is ",$tm-&gt;type_for_key($key),"\n";
    if( !$tm-&gt;is_valid($key,$object) ) {
        $self-&gt;throw("Invalid object for key $key");
    }</code></pre><h2>DESCRIPTION</h2>
<p>Manages types for annotation collections.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>type_for_key</h3>
<pre> Title   : type_for_key
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>is_valid</h3>
<pre> Title   : is_valid
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre> <h3>_add_type_map</h3>
<pre> Title   : _add_type_map
 Usage   :
 Function:
 Example :
 Returns :
 Args    :
</pre>
