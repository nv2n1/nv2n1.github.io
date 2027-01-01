---
title: "Bio::DescribableI(3)"
name: "bio-describablei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-describablei/"
description: "Bio::DescribableI – interface for objects with human readable names and descriptions"
---

<p>Bio::DescribableI – interface for objects with human readable names and descriptions</p> <h2>SYNOPSIS</h2>
<pre><code>    # to test this is a describable object
    $obj-&gt;isa("Bio::DescribableI") || 
      $obj-&gt;throw("$obj does not implement the Bio::DescribableI interface");
    # accessors
    $name = $obj-&gt;display_name();
    $desc = $obj-&gt;description();</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes methods expected on describable objects, ie ones which have human displayable names and descriptions</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email birney@sanger.ac.uk</p> <h2>Implementation Specific Functions</h2>
<p>These functions are the ones that a specific implementation must define.</p> <h3>display_name</h3>
<pre> Title   : display_name
 Usage   : $string    = $obj-&gt;display_name()
 Function: A string which is what should be displayed to the user
           the string should have no spaces (ideally, though a cautious
           user of this interface would not assume this) and should be
           less than thirty characters (though again, double checking 
           this is a good idea)
 Returns : A scalar
 Status  : Virtual
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $string    = $obj-&gt;description()
 Function: A text string suitable for displaying to the user a 
           description. This string is likely to have spaces, but
           should not have any newlines or formatting - just plain
           text. The string should not be greater than 255 characters
           and clients can feel justified at truncating strings at 255
           characters for the purposes of display
 Returns : A scalar
 Status  : Virtual
</pre>
