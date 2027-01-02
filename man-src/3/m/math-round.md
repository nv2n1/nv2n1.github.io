---
title: "Math::Round(3)"
name: "math-round"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-round/"
description: "Math::Round – Perl extension for rounding numbers"
---

<p>Math::Round – Perl extension for rounding numbers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Round qw(...those desired... or :all);
  $rounded = round($scalar);
  @rounded = round(LIST...);
  $rounded = nearest($target, $scalar);
  @rounded = nearest($target, LIST...);
  # and other functions as described below</code></pre><h2>DESCRIPTION</h2>
<p><b>Math::Round</b> supplies functions that will round numbers in different ways. The functions <b>round</b> and <b>nearest</b> are exported by default; others are available as described below. &quot;use ... qw(:all)&quot; exports all functions.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>round</b> LIST</dt> 
<dd>Rounds the number(s) to the nearest integer. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two integers are rounded &quot;to infinity&quot;; i.e., positive values are rounded up (e.g., 2.5 becomes 3) and negative values down (e.g., -2.5 becomes -3). <p>Starting in Perl 5.22, the POSIX module by default exports all functions, including one named &quot;round&quot;. If you use both POSIX and this module, exercise due caution.</p> </dd> 
<dt><b>round_even</b> LIST</dt> 
<dd>Rounds the number(s) to the nearest integer. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two integers are rounded to the nearest even number; e.g., 2.5 becomes 2, 3.5 becomes 4, and -2.5 becomes -2.</dd> 
<dt><b>round_odd</b> LIST</dt> 
<dd>Rounds the number(s) to the nearest integer. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two integers are rounded to the nearest odd number; e.g., 3.5 becomes 3, 4.5 becomes 5, and -3.5 becomes -3.</dd> 
<dt><b>round_rand</b> LIST</dt> 
<dd>Rounds the number(s) to the nearest integer. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two integers are rounded up or down in a random fashion. For example, in a large number of trials, 2.5 will become 2 half the time and 3 half the time.</dd> 
<dt><b>nearest</b> TARGET, LIST</dt> 
<dd>Rounds the number(s) to the nearest multiple of the target value. TARGET must be positive. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two multiples of the target will be rounded to infinity. For example:  <pre>  nearest(10, 44)    yields  40
  nearest(10, 46)            50
  nearest(10, 45)            50
  nearest(25, 328)          325
  nearest(.1, 4.567)          4.6
  nearest(10, -45)          -50
    </pre> </dd> 
<dt><b>nearest_ceil</b> TARGET, LIST</dt> 
<dd>Rounds the number(s) to the nearest multiple of the target value. TARGET must be positive. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two multiples of the target will be rounded to the ceiling, i.e. the next algebraically higher multiple. For example:  <pre>  nearest_ceil(10, 44)    yields  40
  nearest_ceil(10, 45)            50
  nearest_ceil(10, -45)          -40
    </pre> </dd> 
<dt><b>nearest_floor</b> TARGET, LIST</dt> 
<dd>Rounds the number(s) to the nearest multiple of the target value. TARGET must be positive. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two multiples of the target will be rounded to the floor, i.e. the next algebraically lower multiple. For example:  <pre>  nearest_floor(10, 44)    yields  40
  nearest_floor(10, 45)            40
  nearest_floor(10, -45)          -50
    </pre> </dd> 
<dt><b>nearest_rand</b> TARGET, LIST</dt> 
<dd>Rounds the number(s) to the nearest multiple of the target value. TARGET must be positive. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are halfway between two multiples of the target will be rounded up or down in a random fashion. For example, in a large number of trials, &quot;nearest(10, 45)&quot; will yield 40 half the time and 50 half the time.</dd> 
<dt><b>nlowmult</b> TARGET, LIST</dt> 
<dd>Returns the next lower multiple of the number(s) in LIST. TARGET must be positive. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are between two multiples of the target will be adjusted to the nearest multiples of LIST that are algebraically lower. For example:  <pre>  nlowmult(10, 44)    yields  40
  nlowmult(10, 46)            40
  nlowmult(25, 328)          325
  nlowmult(.1, 4.567)          4.5
  nlowmult(10, -41)          -50
    </pre> </dd> 
<dt><b>nhimult</b> TARGET, LIST</dt> 
<dd>Returns the next higher multiple of the number(s) in LIST. TARGET must be positive. In scalar context, returns a single value; in list context, returns a list of values. Numbers that are between two multiples of the target will be adjusted to the nearest multiples of LIST that are algebraically higher. For example:  <pre>  nhimult(10, 44)    yields  50
  nhimult(10, 46)            50
  nhimult(25, 328)          350
  nhimult(.1, 4.512)          4.6
  nhimult(10, -49)          -40
    </pre> </dd>
</dl> <h2>VARIABLE</h2>
<p>The variable <b></b><b>$Math::Round::half</b><b></b> is used by most routines in this module. Its value is very slightly larger than 0.5, for reasons explained below. If you find that your application does not deliver the expected results, you may reset this variable at will.</p> <h2>STANDARD FLOATING-POINT DISCLAIMER</h2>
<p>Floating-point numbers are, of course, a rational subset of the real numbers, so calculations with them are not always exact. Numbers that are supposed to be halfway between two others may surprise you; for instance, 0.85 may not be exactly halfway between 0.8 and 0.9, and (0.75 - 0.7) may not be the same as (0.85 - 0.8).</p>
<p>In order to give more predictable results, these routines use a value for one-half that is slightly larger than 0.5. Nevertheless, if the numbers to be rounded are stored as floating-point, they will be subject as usual to the mercies of your hardware, your C compiler, etc.</p> <h2>AUTHOR</h2>
<p>Math::Round was written by Geoffrey Rommel &lt;GROMMEL@cpan.org&gt; in October 2000.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Geoffrey Rommel &lt;grommel@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
