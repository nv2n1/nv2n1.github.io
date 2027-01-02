---
title: "TFBS::SitePairSet(3)"
name: "tfbs-sitepairset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-sitepairset/"
description: "TFBS::SitePairSet – a set of TFBS::SitePair objects"
---

<p>TFBS::SitePairSet – a set of TFBS::SitePair objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $site_pair_set = TFBS::SitePairSet-&gt;new(@list_of_site_pair_objects);
    # add a TFBS::SitePair object to set:
    
    $site_pair_set-&gt;add_site_pair($site_pair_obj);
    # append another TFBS::SitePairSet contents: 
    $site_pair_set-&gt;add_site_pair_set($site_pair_obj);
    # create an iterator:
    my $it = $site_pair_set-&gt;Iterator(-sort_by =&gt; 'start');</code></pre><h2>DESCRIPTION</h2>
<p>TFBS::SitePairSet is an aggregate class that contains a collection of TFBS::SitePair objects. It can be created anew and filled with TFBS::Site::Pair object. It is also returned by <b>search_aln()</b> method call of TFBS::PatternI subclasses (e.g. TFBS::Matrix::PWM).</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>size</h3>
<pre> Title   : size
 Usage   : my $size = $sitepairset-&gt;size()
 Function: returns a number of TFBS::SitePair objects contained in the set
 Returns : a scalar (integer) 
 Args    : none
</pre> <h3>add_site_pair</h3>
<pre> Title   : add_site_pair
 Usage   : $sitepairset-&gt;add_site_pair($site_pair_object)
           $sitepairset-&gt;add_site_pair(@list_of_site_pair_objects)
 Function: adds TFBS::SitePair objects to an existing TFBS::SitePairSet object
 Returns : $sitepairset object (usually ignored)
 Args    : A list of TFBS::SitePair objects to add
</pre> <h3>add_site_pair_set</h3>
<pre> Title   : add_site_pair_set
 Usage   : $sitepairset-&gt;add_site_pair_set($site_pair_set_object)
           $sitepairset-&gt;add_site_pair(@list_of_site_pair_set_objects)
 Function: adds the contents of other TFBS::SitePairSet objects 
           to an existing TFBS::SitePairSet object
 Returns : $sitepairset object (usually ignored)
 Args    : A list of TFBS::SitePairSet objects whose contents should be 
           added to $sitepairset
</pre> <h3>Iterator</h3>
<pre>  Title   : Iterator
  Usage   : my $it = $sitepairset-&gt;Iterator(-sort_by=&gt;'start');
            while (my $site_pair = $it-&gt;next()) { #... 
  Function: Returns an iterator object, used to iterate thorugh elements 
            (TFBS::SitePair objects)
  Returns : a TFBS::_Iterator object
  Args    : -sort_by # optional - currently it accepts 
                    #   (default sort order in parenthetse)
                    #    'name' (pattern name, alphabetically)
                    #    'ID' (pattern/matrix ID, alphabetically)
                    #    'start' (site start in sequence, 
                    #             numerically,increasing order)
                    #    'end' (site end in sequence, 
                    #           numerically, increasing order)
                    #    'score' (1st site in pair,
                    #             numerically, decreasing order)
            -reverse # optional - reverses the default sorting order if true
</pre> <h3>set1</h3> <h3>set2</h3>
<pre>  Title   : set1
            set2
  Usage   : my $siteset1 = $sitepairset-&gt;set1();
          : my $siteset2 = $sitepairset-&gt;set2()
  Function: Returns individual TFBS::SiteSet objects, from the site set pair
  Returns : A TFBS::SiteSet object
  Args    : none
</pre> <h3>GFF</h3>
<pre> Title   : GFF
 Usage   : print $site-&gt;GFF();
         : print $site-&gt;GFF($gff_formatter)
 Function: returns a &quot;standard&quot; multiline GFF string 
 Returns : a string (multiline, newline terminated)
 Args    : a $gff_formatter function reference (optional)
</pre>
