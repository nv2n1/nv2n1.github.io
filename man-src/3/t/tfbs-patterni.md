---
title: "TFBS::PatternI(3)"
name: "tfbs-patterni"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-patterni/"
description: "TFBS::PatternI – interface definition for all pattern objects (currently includes matrices and word (consensus and regular expressions )"
---

<p>TFBS::PatternI – interface definition for all pattern objects (currently includes matrices and word (consensus and regular expressions )</p> <h2>DESCRIPTION</h2>
<p>TFBS::PatternI is a draft class that should contain general interface for matrix and other (future) pattern objects. It is not defined and not used yet, as I need to ponder over certain unresolved issues in general pattern definition. User feedback is more than welcome.</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>ID</h3>
<pre> Title   : ID
 Usage   : my $ID = $icm-&gt;ID()
           $pfm-&gt;ID('M00119');
 Function: Get/set on the ID of the pattern (unique in a DB or a set)
 Returns : pattern ID (a string)
 Args    : none for get, string for set
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : my $name = $pwm-&gt;name()
           $pfm-&gt;name('PPARgamma');
 Function: Get/set on the name of the pattern
 Returns : pattern name (a string)
 Args    : none for get, string for set
</pre> <h3>class</h3>
<pre> Title   : class
 Usage   : my $class = $pwm-&gt;class()
           $pfm-&gt;class('forkhead');
 Function: Get/set on the structural class of the pattern
 Returns : class name (a string)
 Args    : none for get, string for set
</pre> <h3>tag</h3>
<pre> Title   : tag
 Usage   : my $acc = $pwm-&gt;tag('acc')
           $pfm-&gt;tag(source =&gt; &quot;Gibbs&quot;);
 Function: Get/set on the structural class of the pattern
 Returns : tag value (a scalar/reference)
 Args    : tag name (string) for get,
           tag name (string) and value (any scalar/reference) for set
</pre> <h3>all_tags</h3>
<pre> Title   : all_tags
 Usage   : my %tag = $pfm-&gt;all_tags();
 Function: get a hash of all tags for a matrix
 Returns : a hash of all tag values keyed by tag name
 Args    : none
</pre> <h3>delete_tag</h3>
<pre> Title   : delete_tag
 Usage   : $pfm-&gt;delete_tag('score');
 Function: get a hash of all tags for a matrix
 Returns : nothing
 Args    : a string (tag name)
</pre>
