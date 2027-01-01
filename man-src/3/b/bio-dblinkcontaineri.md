---
title: "Bio::DBLinkContainerI(3)"
name: "bio-dblinkcontaineri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-dblinkcontaineri/"
description: "Bio::DBLinkContainerI – Abstract interface for any object wanting to use database cross references"
---

<p>Bio::DBLinkContainerI – Abstract interface for any object wanting to use <br/> database cross references</p> <h2>SYNOPSIS</h2>
<pre><code>    # get an objects containing database cross reference
        foreach $obj ( @objs ) {
                if( $obj-&gt;isa('Bio::DBLinkContainerI') ) {
                        foreach $dblink ( $obj-&gt;each_DBLink() ) {
                                # do stuff
                        }
                }
        }</code></pre><h2>DESCRIPTION</h2>
<p>This interface defines the functions one can expect for any object wanting to use database cross-references. This class does not actually provide any implementation, it just provides the definitions of what methods one can call.</p>
<p>The database cross-references are implemented as Bio::Annotation::DBLink objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>each_DBLink</h3>
<pre> Title   : each_DBLink
 Usage   : foreach $ref ( $self-&gt;each_DBlink() )
 Function: gets an array of DBlink of objects
 Example :
 Returns : an array of Bio::Annotation::DBLink objects
 Args    : none
</pre>
