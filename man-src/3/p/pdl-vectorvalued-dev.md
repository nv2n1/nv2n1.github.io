---
title: "PDL::VectorValued::Dev(3)"
name: "pdl-vectorvalued-dev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-vectorvalued-dev/"
description: "PDL::VectorValued::Dev – development utilities for vector-valued PDLs"
---

<p>PDL::VectorValued::Dev – development utilities for vector-valued PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::VectorValued::Dev;
 ##---------------------------------------------------------------------
 ## ... stuff happens</code></pre><h2>DESCRIPTION</h2>
<p>PDL::VectorValued::Dev provides some developer utilities for vector-valued PDLs. It produces code for processing with PDL::PP.</p> <h2>PDL::PP Utilities</h2> <h3>vvpp_def($funcName,%args)</h3>
<p>Wrapper for <b>pp_def()</b> which calls <b>vvpp_expand()</b> on 'Code' and 'BadCode' values in %args.</p> <h3>$pp_code = vvpp_expand($vvpp_code)</h3>
<p>Expand PDL::VectorValued macros in $vvpp_code. Currently known PDL::VectorValued macros include:</p>

<pre>  MACRO_NAME            EXPANSION_SUBROUTINE
  ----------------------------------------------------------------------
  $CMPVEC(...)          vvpp_expand_cmpvec(...)
  $CMPVAL(...)          vvpp_expand_cmpval(...)
  $LB(...)              vvpp_expand_lb(...)
</pre>
<p>See the documentation of the individual expansion subroutines for details on calling conventions.</p>
<p>You can add your own expansion macros by pushing an expansion manipulating the array</p>

<pre> @PDL::VectorValued::Dev::MACROS
</pre>
<p>which is just a list of expansion subroutines which take a single argument (string for Code or BadCode) and should return the expanded string.</p> <h2>Type Utilities</h2> <h3><b>vv_indx_sig()</b></h3>
<p>Returns a signature type for representing PDL indices. For PDL &gt;= v2.007 this should be &quot;PDL_Indx&quot;, otherwise it will be &quot;int&quot;.</p> <h3><b>vv_indx_typedef()</b></h3>
<p>Returns a C typedef for the &quot;PDL_Indx&quot; type if running under PDL &lt;= v2.007, otherwise just a comment. You can call this from client PDL::PP modules as</p>

<pre> pp_addhdr(PDL::VectorValued::Dev::vv_indx_typedef);
</pre> <h2>Macro Expansion Utilities</h2> <h3>vvpp_pdlvar_basename($pdlVarString)</h3>
<p>Gets basename of a PDL::PP variable by removing leading '$' and anything at or following the first open parenthesis:</p>

<pre> $base = vvpp_pdlvar_basename('$a(n=&gt;0)'); ##-- $base is now 'a'
</pre> <h3>vvpp_cmpvec_code($vec1,$vec2,$dimName,$retvar,%options)</h3>
<p>Returns PDL::PP code for lexicographically comparing two vectors $vec1 and $vec2 along the dimension named $dim, storing the comparison result in the C variable $retvar, similar to what:</p>

<pre> $retvar = ($vec1 &lt;=&gt; $vec2);
</pre>
<p>&quot;ought to&quot; do.</p>
<p>Parameters:</p>
<dl> 
<dt>$vec1</dt> 
 
<dt>$vec2</dt> 
<dd>PDL::PP string forms of vector PDLs to be compared. Need not be physical.</dd> 
<dt>$dimName</dt> 
<dd>Name of the dimension along which vectors should be compared.</dd> 
<dt>$retvar</dt> 
<dd>Name of a C variable to store the comparison result.</dd> 
<dt>$options{cvar1}</dt> 
 
<dt>$options{cvar2}</dt> 
<dd>If specified, temporary values for $vec1 (rsp. $vec2) will be stored in the C variable $options{cvar1} (rsp. $options{cvar2}). If unspecified, a new locally scoped C variable &quot;_vvpp_cmpvec_val1&quot; (rsp. &quot;_vvpp_cmpvec_val2&quot;) will be declared and used.</dd>
</dl>
<p>The PDL::PP code for <b>cmpvec()</b> looks something like this:</p>

<pre> use PDL::VectorValued::Dev;
 pp_def('cmpvec',
        Pars =&gt; 'a(n); b(n); int [o]cmp()',
        Code =&gt; (
                 'int cmpval;'
                 .vvpp_cmpvec_code( '$a()', '$b()', 'n', 'cmpval' )
                 .$cmp() = cmpval'
                );
        );
</pre> <h3>vvpp_cmpval_code($val1,$val2)</h3>
<p>Returns PDL::PP expression code for lexicographically comparing two values $val1 and $val2, storing the comparison result in the C variable $retvar, similar to what:</p>

<pre> ($vec1 &lt;=&gt; $vec2);
</pre>
<p>&quot;ought to&quot; do.</p>
<p>Parameters:</p>
<dl> 
<dt>$val1</dt> 
 
<dt>$val2</dt> 
<dd>PDL::PP string forms of values to be compared. Need not be physical.</dd>
</dl> <h3>vvpp_lb_code($find,$vals, $imin,$imax, $retvar, %options)</h3>
<p>Returns PDL::PP code for binary lower-bound search for the value $<b>find()</b> in the sorted pdl $vals($imin:$imax-1). Parameters:</p>
<dl> 
<dt>$find</dt> 
<dd>Value to search for or PDL::PP string form of such a value.</dd> 
<dt>$vals</dt> 
<dd>PDL::PP string form of PDL to be searched. $vals should contain a placeholder $_ representing the dimension to be searched.</dd> 
<dt>$retvar</dt> 
<dd>Name of a C variable to store the result. On return, $retvar holds the maximum value for $_ in $vals($imin:$imax-1) such that &quot;$vals($_=$retvar) &lt;= $find&quot; and &quot;$vals($_=$j) &lt; $find&quot; for all $j with &quot;$imin &lt;= $j &lt; $retvar&quot;, or $imin if no such value for $retvar exists, &quot;$imin &lt;= $retvar &lt; $imax&quot;. In other words, returns the least index $_ of a match for $find in $vals($imin:$imax-1) whenever a match exists, otherwise the greatest index whose value in $vals($imin:$imax-1) is strictly less than $find if that exists, and $imin if all values in $vals($imin:$imax-1) are strictly greater than $find.</dd> 
<dt>$options{lovar}</dt> 
 
<dt>$options{hivar}</dt> 
 
<dt>$options{midvar}</dt> 
 
<dt>$options{cmpvar}</dt> 
<dd>If specified, temporary indices and comparison values will be stored in the C variables $options{lovar}, $options{hivar}, $options{midvar}, and $options{cmpvar}. If unspecified, new locally scoped C variables &quot;_vvpp_lb_loval&quot; etc. will be declared and used.</dd> 
<dt>$options{ubmaxvar}</dt> 
<dd>If specified, should be a C variable to hold the index of the last inspected value for $_ in $vals($imin:$imax-1) strictly greater than $find.</dd>
</dl> <h3>Low-Level Functions</h3>
<p>Some additional low-level functions are provided in the PDL::Ngrams::Utils package. See PDL::Ngrams::Utils for details.</p> <h2>KNOWN BUGS</h2> <h3>Why not PDL::PP macros?</h3>
<p>All of these functions would be more intuitive if implemented directly as PDL::PP macros, and thus expanded directly by <b>pp_def()</b> rather than requiring <b>vvpp_def()</b>.</p>
<p>At the time of this module's writing, I was unable to figure out how to use the (then undocumented) PDL::PP macro expansion mechanism. As of 2022, PDL::PP offers support for user-defined macros, and this module should be refactored to take advantage of that... but that hasn't happened yet.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>perl by Larry Wall.</p> <h2>AUTHOR</h2>
<p>Bryan Jurish &lt;moocow@cpan.org&gt;</p>
<p>PDL by Karl Glazebrook, Tuomas J. Lukka, Christian Soeller, and others.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2022, Bryan Jurish. All rights reserved.</p>
<p>This package is free software. You may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>PDL::PP</b>(3perl).</p>
