---
title: "PDL::CCS::Ufunc(3)"
name: "pdl-ccs-ufunc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-ccs-ufunc/"
description: "PDL::CCS::Ufunc – Ufuncs for compressed storage sparse PDLs"
---

<p>PDL::CCS::Ufunc – Ufuncs for compressed storage sparse PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::CCS::Ufunc;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre><h2>FUNCTIONS</h2> <h3>ccs_accum_prod</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_prod($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_prod($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_prod($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_prod($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated product over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, then the quantity:</p>

<pre> $missing ** ($N - (rlevec($ixIn))[0])
</pre>
<p>is multiplied into $nzvalsOut: this is probably What You Want if you are computing the product over a virtual dimension in a sparse index-encoded PDL (see PDL::CCS::Nd for a wrapper class).</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_prod&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_dprod</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    double [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_dprod($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_dprod($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_dprod($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_dprod($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated double-precision product over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, then the quantity:</p>

<pre> $missing ** ($N - (rlevec($ixIn))[0])
</pre>
<p>is multiplied into $nzvalsOut: this is probably What You Want if you are computing the product over a virtual dimension in a sparse index-encoded PDL (see PDL::CCS::Nd for a wrapper class).</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_dprod&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_sum</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_sum($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_sum($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_sum($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_sum($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated sum over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, then the quantity:</p>

<pre> $missing * ($N - (rlevec($ixIn))[0])
</pre>
<p>is added to $nzvalsOut: this is probably What You Want if you are summing over a virtual dimension in a sparse index-encoded PDL (see PDL::CCS::Nd for a wrapper class).</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_sum&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_dsum</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    double [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_dsum($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_dsum($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_dsum($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_dsum($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated double-precision sum over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, then the quantity:</p>

<pre> $missing * ($N - (rlevec($ixIn))[0])
</pre>
<p>is added to $nzvalsOut: this is probably What You Want if you are summing over a virtual dimension in a sparse index-encoded PDL (see PDL::CCS::Nd for a wrapper class).</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_dsum&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_or</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_or($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_or($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_or($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_or($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated logical &quot;or&quot; over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, $<b>missing()</b> is logically (or)ed into each result value at each output index with a run length of less than $N() in $<b>ixIn()</b>. This is probably What You Want.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_or&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_and</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_and($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_and($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_and($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_and($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated logical &quot;and&quot; over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, $<b>missing()</b> is logically (and)ed into each result value at each output index with a run length of less than $N() in $<b>ixIn()</b>. This is probably What You Want.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_and&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_bor</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_bor($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_bor($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_bor($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_bor($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated bitwise &quot;or&quot; over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, $<b>missing()</b> is bitwise (or)ed into each result value at each output index with a run length of less than $N() in $<b>ixIn()</b>. This is probably What You Want.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_bor&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_band</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_band($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_band($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_band($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_band($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated bitwise &quot;and&quot; over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, $<b>missing()</b> is bitwise (and)ed into each result value at each output index with a run length of less than $N() in $<b>ixIn()</b>. This is probably What You Want.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_band&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_maximum</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_maximum($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_maximum($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_maximum($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_maximum($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated maximum over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, and if $<b>missing()</b> is greater than any listed value for a vector key with a run-length of less than $N(), then $<b>missing()</b> is used as the output value for that key. This is probably What You Want.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_maximum&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_minimum</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
       [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_minimum($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_minimum($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_minimum($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_minimum($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated minimum over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, and if $<b>missing()</b> is less than any listed value for a vector key with a run-length of less than $N(), then $<b>missing()</b> is used as the output value for that key. This is probably What You Want.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_minimum&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_maximum_nz_ind</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    indx [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_maximum_nz_ind($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_maximum_nz_ind($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_maximum_nz_ind($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_maximum_nz_ind($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated maximum_nz_ind over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>Output indices index $nzvalsIn, -1 indicates that the missing value is maximal.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_maximum_nz_ind&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_minimum_nz_ind</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    indx [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_minimum_nz_ind($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_minimum_nz_ind($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_minimum_nz_ind($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_minimum_nz_ind($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated minimum_nz_ind over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>Output indices index $nzvalsIn, -1 indicates that the missing value is minimal.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_minimum_nz_ind&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_nbad</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    indx [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_nbad($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_nbad($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_nbad($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_nbad($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated number of bad values over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>Should handle missing values appropriately.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_nbad&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_ngood</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    indx [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_ngood($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_ngood($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_ngood($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_ngood($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated number of good values over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>Should handle missing values appropriately.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_ngood&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_nnz</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    indx [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_nnz($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_nnz($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_nnz($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_nnz($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated number of non-zero values over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>Should handle missing values appropriately.</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_nnz&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>ccs_accum_average</h3>
<pre> Signature: (
    indx ixIn(Ndims,NnzIn);
         nzvalsIn(NnzIn);
         missing();
    indx N();
    indx [o]ixOut(Ndims,NnzOut);
    float+ [o]nzvalsOut(NnzOut);
    indx [o]nOut();
    )
 Types: (sbyte byte short ushort long ulong indx ulonglong longlong
   float double ldouble)
</pre>

<pre> ($ixOut, $nzvalsOut, $nOut) = ccs_accum_average($ixIn, $nzvalsIn, $missing, $N);
 ccs_accum_average($ixIn, $nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);    # all arguments given
 ($ixOut, $nzvalsOut, $nOut) = $ixIn-&gt;ccs_accum_average($nzvalsIn, $missing, $N); # method call
 $ixIn-&gt;ccs_accum_average($nzvalsIn, $missing, $N, $ixOut, $nzvalsOut, $nOut);
</pre>
<p>Accumulated average over values $<b>nzvalsIn()</b> associated with non-missing vector-valued keys $<b>ixIn()</b>. On return, $<b>ixOut()</b> holds the unique non-&quot;missing&quot; values of $<b>ixIn()</b>, $<b>nzvalsOut()</b> holds the associated values, and $<b>nOut()</b> stores the number of unique non-missing values computed.</p>
<p>If $N() is specified and greater than zero, then the quantity:</p>

<pre> $missing * ($N - (rlevec($ixIn))[0]) / $N
</pre>
<p>is added to $nzvalsOut: this is probably What You Want if you are averaging over a virtual dimension in a sparse index-encoded PDL (see PDL::CCS::Nd for a wrapper class).</p>
<p>Returned PDLs are implicitly sliced such that NnzOut==$<b>nOut()</b>.</p>
<p>In scalar context, returns only $<b>nzvalsOut()</b>.</p>
<p>Broadcasts over its inputs.</p>
<p>&quot;ccs_accum_average&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h2>TODO / NOT YET IMPLEMENTED</h2>
<dl> 
<dt>extrema indices</dt> 
<dd>maximum_ind, minimum_ind: not quite compatible...</dd> 
<dt>statistical aggregates</dt> 
<dd>daverage, medover, oddmedover, pctover, ...</dd> 
<dt>cumulative functions</dt> 
<dd>cumusumover, cumuprodover, ...</dd> 
<dt>other stuff</dt> 
<dd>zcover, intover, minmaximum</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Perl by Larry Wall.</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>KNOWN BUGS</h2>
<p>Probably many.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p> <h3>Copyright Policy</h3>
<p>Copyright (C) 2007-2024, Bryan Jurish. All rights reserved.</p>
<p>This package is free software, and entirely without warranty. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-pdl/">PDL</a></b>(3perl)</p>
