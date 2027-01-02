---
title: "TFBS::SitePair(3)"
name: "tfbs-sitepair"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-sitepair/"
description: "TFBS::SitePair"
---

<h3>pattern</h3>
<pre> Title   : pattern
 Usage   : my $pattern = $sitepair-&gt;pattern();  # gets the pattern
                                                # sets the pattern to $pwm
 Function: gets the pattern object associated with the site pair
 Returns : pattern object, here TFBS::Matrix::PWM object
 Args    : none (get-only method)
</pre> <h3>GFF</h3>
<pre> Title   : GFF
 Usage   : print $site-&gt;GFF();
         : print $site-&gt;GFF($gff_formatter)
 Function: returns a &quot;standard&quot; multiline GFF string 
 Returns : a string (multiline, newline terminated)
 Args    : a $gff_formatter function reference (optional)
</pre> <h3>site1 =head2 site2</h3>
<pre> Title   : site1
           site2
 Usage   : my $site1 = $sitepair-&gt;site1();      
                                                
 Function:  Returns individual TFBS::Site objects, from the site pair
 Returns : a TFBS::Site
 Args    : none
</pre>
