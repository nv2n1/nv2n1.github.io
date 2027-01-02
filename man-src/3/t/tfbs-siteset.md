---
title: "TFBS::SiteSet(3)"
name: "tfbs-siteset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-siteset/"
description: "TFBS::SiteSet – a set of TFBS::Site objects"
---

<p>TFBS::SiteSet – a set of TFBS::Site objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $site_set = TFBS::SiteSet-&gt;new(@list_of_site_objects);
    # add a TFBS::Site object to set:
    
    $site_set-&gt;add_site($site_obj);
    # append another TFBS::SiteSet contents: 
    $site_pair_set-&gt;add_site_set($site_obj);
    # create an iterator:
    my $it = $site_set-&gt;Iterator(-sort_by =&gt; 'start');</code></pre><h2>DESCRIPTION</h2>
<p>TFBS::SiteSet is an aggregate class that contains a collection of TFBS::Site objects. It can be created anew and filled with TFBS::Site object. It is also returned by <b>search_seq()</b> method call of some TFBS::PatternI subclasses (e.g. TFBS::Matrix::PWM).</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>add_site</h3>
<pre> Title   : add_site
 Usage   : $siteset-&gt;add_site($site_object)
           $siteset-&gt;add_site(@list_of_site_objects)
 Function: adds TFBS::Site objects to an existing TFBS::SiteSet object
 Returns : $sitepair object (usually ignored)
 Args    : A list of TFBS::Site objects to add
</pre> <h3>add_site_set</h3>
<pre> Title   : add_site_set
 Usage   : $siteset-&gt;add_site_set($site_set_object)
           $siteset-&gt;add_site(@list_of_site_set_objects)
 Function: adds the contents of other TFBS::SiteSet objects 
           to an existing TFBS::SiteSet object
 Returns : $siteset object (usually ignored)
 Args    : A list of TFBS::SiteSet objects whose contents should be 
           added to $siteset
</pre> <h3>size</h3>
<pre> Title   : size
 Usage   : my $size = $siteset-&gt;size()
 Function: returns a number of TFBS::Site objects contained in the set
 Returns : a scalar (integer) 
 Args    : none
</pre> <h3>Iterator</h3>
<pre> Title   : Iterator
 Usage   : my $siteset_iterator = 
                   $siteset-&gt;Iterator(-sort_by =&gt;'start');
           while (my $site = $siteset_iterator-&gt;next) {
               # do whatever you want with individual matrix objects
           }
 Function: Returns an iterator object that can be used to go through
           all members of the set (TFBS::Site objects)
 Returns : an iterator object (currently undocumentened in TFBS -
                               but understands the 'next' method)
 Args    : -sort_by # optional - currently it accepts 
                    #   (default sort order in parenthetse)
                    #    'name' (pattern name, alphabetically)
                    #    'ID' (pattern/matrix ID, alphabetically)
                    #    'start' (site start in sequence, 
                    #             numerically,increasing order)
                    #    'end' (site end in sequence, 
                    #           numerically, increasing order)
                    #    'score' (numerically, decreasing order)
                    
           -reverse # optional - reverses the default sorting order if true
</pre> <h3>GFF</h3>
<pre> Title   : GFF
 Usage   : print $siteset-&gt;GFF();
         : print $siteset-&gt;GFF($gff_formatter)
 Function: returns a &quot;standard&quot; multiline GFF string 
 Returns : a string (multiline, newline terminated)
 Args    : a $gff_formatter function reference (optional)
</pre>
