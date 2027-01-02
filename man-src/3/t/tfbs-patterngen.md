---
title: "TFBS::PatternGen(3)"
name: "tfbs-patterngen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-patterngen/"
description: "TFBS::PatternGen – a base class for pattern generators"
---

<p>TFBS::PatternGen – a base class for pattern generators</p> <h2>DESCRIPTION</h2>
<p>TFBS::PatternGen is a base class providing methods common to all pattern generating modules. It is meant to be inherited by a concrete pattern generator, which must have its own constructor.</p> <h3>pattern</h3>
<pre> Title   : pattern
 Usage   : my $pattern_obj = $patterngen-&gt;pattern()
 Function: retrieves a pattern object produced by the pattern generator
 Returns : a pattern object (currently available pattern generators
           return a TFBS::Matrix::PFM object)
 Args    : none
 Warning : If a pattern generator produces more than one pattern,
           this method call returns only the first one and prints
           a warning on STDERR, In those cases you should use
           I&lt;all_patterns&gt; or I&lt;patternSet&gt; methods.
</pre> <h3>patternSet</h3>
<pre> Title   : patternSet
 Usage   : my $patternSet = $patterngen-&gt;patternSet()
 Function: retrieves a pattern set object containing all the patterns
           produced by the pattern generator
 Returns : a pattern set object (currently available pattern generators
           return a TFBS::MatrixSet object)
 Args    : none
</pre> <h3>all_patterns</h3>
<pre> Title   : all_patterns
 Usage   : my @patterns = $patterngen-&gt;all_patterns()
 Function: retrieves an array of pattern objects
           produced by the pattern generator
 Returns : an array of pattern set objects (currently available 
           pattern generators return an array of
           TFBS::Matrix::PFM objects)
 Args    : none
</pre>
