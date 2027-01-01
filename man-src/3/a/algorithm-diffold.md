---
title: "Algorithm::DiffOld(3)"
name: "algorithm-diffold"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-diffold/"
description: "Algorithm::DiffOld – Compute `intelligent' differences between two files / lists but use the old (<=0.59) interface."
---

<p>Algorithm::DiffOld – Compute `intelligent' differences between two files / lists but use the old (&lt;=0.59) interface.</p> <h2>NOTE</h2>
<p>This has been provided as part of the Algorithm::Diff package by Ned Konz. This particular module is <b>ONLY</b> for people who <b>HAVE</b> to have the old interface, which uses a comparison function rather than a key generating function.</p>
<p>Because each of the lines in one array have to be compared with each of the lines in the other array, this does M*N comparisons. This can be very slow. I clocked it at taking 18 times as long as the stock version of Algorithm::Diff for a 4000-line file. It will get worse quadratically as array sizes increase.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Algorithm::DiffOld qw(diff LCS traverse_sequences);
  @lcs    = LCS( \@seq1, \@seq2, $comparison_function );
  $lcsref = LCS( \@seq1, \@seq2, $comparison_function );
  @diffs = diff( \@seq1, \@seq2, $comparison_function );
  
  traverse_sequences( \@seq1, \@seq2,
                     { MATCH =&gt; $callback,
                       DISCARD_A =&gt; $callback,
                       DISCARD_B =&gt; $callback,
                     },
                     $comparison_function );</code></pre><h2>COMPARISON FUNCTIONS</h2>
<p>Each of the main routines should be passed a comparison function. If you aren't passing one in, <b>use Algorithm::Diff instead</b>.</p>
<p>These functions should return a true value when two items should compare as equal.</p>
<p>For instance,</p>

<pre>  @lcs    = LCS( \@seq1, \@seq2, sub { my ($a, $b) = @_; $a eq $b } );
</pre>
<p>but if that is all you're doing with your comparison function, just use Algorithm::Diff and let it do this (this is its default).</p>
<p>Or:</p>

<pre>  sub someFunkyComparisonFunction
  {
        my ($a, $b) = @_;
        $a =~ m{$b};
  }
  @diffs = diff( \@lines, \@patterns, \&amp;someFunkyComparisonFunction );
</pre>
<p>which would allow you to diff an array @lines which consists of text lines with an array @patterns which consists of regular expressions.</p>
<p>This is actually the reason I wrote this version -- there is no way to do this with a key generation function as in the stock Algorithm::Diff.</p>
