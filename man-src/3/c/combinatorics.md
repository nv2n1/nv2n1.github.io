---
title: "combinatorics(3)"
name: "combinatorics"
section: "3"
letter: "c"
url: "/docs/linux/man/3-combinatorics/"
description: "math::combinatorics – Combinatorial functions in the Tcl Math Library"
---

<p>math::combinatorics – Combinatorial functions in the Tcl Math Library</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math ?1.2.6?</p><p>package require Tcl 8.6 9</p><p>package require TclOO</p><p>package require math::combinatorics ?2.1?</p><p>::math::ln_Gamma z</p><p>::math::factorial x</p><p>::math::choose n k</p><p>::math::Beta z w</p><p>::math::combinatorics::permutations n</p><p>::math::combinatorics::variations n k</p><p>::math::combinatorics::combinations n k</p><p>::math::combinatorics::derangements n</p><p>::math::combinatorics::catalan n</p><p>::math::combinatorics::firstStirling n m</p><p>::math::combinatorics::secondStirling n m</p><p>::math::combinatorics::partitionP n</p><p>::math::combinatorics::list-permutations n</p><p>::math::combinatorics::list-variations n k</p><p>::math::combinatorics::list-combinations n k</p><p>::math::combinatorics::list-derangements n</p><p>::math::combinatorics::list-powerset n</p><p>::math::combinatorics::permutationObj new/create NAME n</p><p>$perm next</p><p>$perm reset</p><p>$perm setElements elements</p><p>$perm setElements</p><p>::math::combinatorics::combinationObj new/create NAME n k</p><p>$combin next</p><p>$combin reset</p><p>$combin setElements elements</p><p>$combin setElements</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>math</b> package contains implementations of several functions useful in combinatorial problems. The <b>math::combinatorics</b> extends the collections based on features in Tcl 8.6. Note: the meaning of the partitionP function, Catalan and Stirling numbers is explained on the <i>MathWorld website</i> [http://mathworld.wolfram.com]</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::math::ln_Gamma</b> <i>z</i></dt> 
<dd>Returns the natural logarithm of the Gamma function for the argument <i>z</i>. <p>The Gamma function is defined as the improper integral from zero to positive infinity of</p> </dd>
</dl> <pre>  t**(x-1)*exp(-t) dt
</pre> <p>The approximation used in the Tcl Math Library is from Lanczos, <i>ISIAM J. Numerical Analysis, series B,</i> volume 1, p. 86. For &quot;<b>x</b> &gt; 1&quot;, the absolute error of the result is claimed to be smaller than 5.5*10**-10 -- that is, the resulting value of Gamma when</p> <pre>  exp( ln_Gamma( x) )
</pre> <dl> 
 
<dd>is computed is expected to be precise to better than nine significant figures.</dd>
</dl>
<dl> 
<dt><b>::math::factorial</b> <i>x</i></dt> 
<dd>Returns the factorial of the argument <i>x</i>. <p>For integer <i>x</i>, 0 &lt;= <i>x</i> &lt;= 12, an exact integer result is returned.</p> <p>For integer <i>x</i>, 13 &lt;= <i>x</i> &lt;= 21, an exact floating-point result is returned on machines with IEEE floating point.</p> <p>For integer <i>x</i>, 22 &lt;= <i>x</i> &lt;= 170, the result is exact to 1 ULP.</p> <p>For real <i>x</i>, <i>x</i> &gt;= 0, the result is approximated by computing <i>Gamma(x+1)</i> using the <b>::math::ln_Gamma</b> function, and the result is expected to be precise to better than nine significant figures.</p> <p>It is an error to present <i>x</i> &lt;= -1 or <i>x</i> &gt; 170, or a value of <i>x</i> that is not numeric.</p> </dd> 
<dt><b>::math::choose</b> <i>n k</i></dt> 
<dd>Returns the binomial coefficient <i>C(n, k)</i></dd>
</dl> <pre>   C(n,k) = n! / k! (n-k)!
</pre> <dl> 
 
<dd>If both parameters are integers and the result fits in 32 bits, the result is rounded to an integer. <p>Integer results are exact up to at least <i>n</i> = 34. Floating point results are precise to better than nine significant figures.</p> </dd>
</dl>
<dl> 
<dt><b>::math::Beta</b> <i>z w</i></dt> 
<dd>Returns the Beta function of the parameters <i>z</i> and <i>w</i>.</dd>
</dl> <pre>   Beta(z,w) = Beta(w,z) = Gamma(z) * Gamma(w) / Gamma(z+w)
</pre> <dl> 
 
<dd>Results are returned as a floating point number precise to better than nine significant digits provided that <i>w</i> and <i>z</i> are both at least 1.</dd>
</dl>
<dl> 
<dt><b>::math::combinatorics::permutations</b> <i>n</i></dt> 
<dd>Return the number of permutations of n items. The returned number is always an integer, it is not limited by the range of 32-or 64-bits integers using the arbitrary precision integers available in Tcl 8.5 and later.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be permuted.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::variations</b> <i>n</i> <i>k</i></dt> 
<dd>Return the number of variations k items selected from the total of n items. The order of the items is taken into account.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be selected from.</dd> 
<dt>int <i>k</i></dt> 
<dd>The number of items to be selected in each variation.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::combinations</b> <i>n</i> <i>k</i></dt> 
<dd>Return the number of combinations of k items selected from the total of n items. The order of the items is not important.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be selected from.</dd> 
<dt>int <i>k</i></dt> 
<dd>The number of items to be selected in each combination.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::derangements</b> <i>n</i></dt> 
<dd>Return the number of derangements of n items. A derangement is a permutation where each item is displaced from the original position.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be rearranged.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::catalan</b> <i>n</i></dt> 
<dd>Return the n'th Catalan number. The number n is expected to be 1 or larger. These numbers occur in various combinatorial problems.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The index of the Catalan number</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::firstStirling</b> <i>n</i> <i>m</i></dt> 
<dd>Calculate a Stirling number of the first kind (signed version, m cycles in a permutation of n items)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Number of items</dd> 
<dt>int <i>m</i></dt> 
<dd>Number of cycles</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::secondStirling</b> <i>n</i> <i>m</i></dt> 
<dd>Calculate a Stirling number of the second kind (m non-empty subsets from n items)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Number of items</dd> 
<dt>int <i>m</i></dt> 
<dd>Number of subsets</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::partitionP</b> <i>n</i></dt> 
<dd>Calculate the number of ways an integer n can be written as the sum of positive integers.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Number in question</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::list-permutations</b> <i>n</i></dt> 
<dd>Return the list of permutations of the numbers 0, ..., n-1.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be permuted.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::list-variations</b> <i>n</i> <i>k</i></dt> 
<dd>Return the list of variations of k numbers selected from the numbers 0, ..., n-1. The order of the items is taken into account.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be selected from.</dd> 
<dt>int <i>k</i></dt> 
<dd>The number of items to be selected in each variation.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::list-combinations</b> <i>n</i> <i>k</i></dt> 
<dd>Return the list of combinations of k numbers selected from the numbers 0, ..., n-1. The order of the items is ignored.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be selected from.</dd> 
<dt>int <i>k</i></dt> 
<dd>The number of items to be selected in each combination.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::list-derangements</b> <i>n</i></dt> 
<dd>Return the list of derangements of the numbers 0, ..., n-1.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be rearranged.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::list-powerset</b> <i>n</i></dt> 
<dd>Return the list of all subsets of the numbers 0, ..., n-1.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be rearranged.</dd>
</dl> <dl> 
<dt><b>::math::combinatorics::permutationObj</b> new/create NAME <i>n</i></dt> 
<dd>Create a TclOO object for returning permutations one by one. If the last permutation has been reached an empty list is returned.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be rearranged.</dd>
</dl> <dl> 
<dt><b>$perm</b> next</dt> 
<dd>Return the next permutation of n objects.</dd> 
<dt><b>$perm</b> reset</dt> 
<dd>Reset the object, so that the command <i>next</i> returns the complete list again.</dd> 
<dt><b>$perm</b> setElements <i>elements</i></dt> 
<dd>Register a list of items to be permuted, using the <i>nextElements</i> command.</dd>
</dl> <dl> 
<dt>list <i>elements</i></dt> 
<dd>The list of n items that will be permuted.</dd>
</dl> <dl> 
<dt><b>$perm</b> setElements</dt> 
<dd>Return the next permulation of the registered items.</dd> 
<dt><b>::math::combinatorics::combinationObj</b> new/create NAME <i>n</i> <i>k</i></dt> 
<dd>Create a TclOO object for returning combinations one by one. If the last combination has been reached an empty list is returned.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>The number of items to be rearranged.</dd>
</dl> <dl> 
<dt><b>$combin</b> next</dt> 
<dd>Return the next combination of n objects.</dd> 
<dt><b>$combin</b> reset</dt> 
<dd>Reset the object, so that the command <i>next</i> returns the complete list again.</dd> 
<dt><b>$combin</b> setElements <i>elements</i></dt> 
<dd>Register a list of items to be permuted, using the <i>nextElements</i> command.</dd>
</dl> <dl> 
<dt>list <i>elements</i></dt> 
<dd>The list of n items that will be permuted.</dd>
</dl> <dl> 
<dt><b>$combin</b> setElements</dt> 
<dd>Return the next combination of the registered items.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
