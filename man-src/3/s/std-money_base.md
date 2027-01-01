---
title: "std::money_base(3)"
name: "std-money_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-money_base/"
description: "std::money_base – Money format ordering data."
---

<p>std::money_base – Money format ordering data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherited by std::moneypunct&lt; _CharT, _Intl &gt;.</p><h3>Public Types</h3><p>enum { _S_minus, _S_zero, _S_end } enum part { none, space, symbol, sign, value }</p><h3>Static Public Member Functions</h3><pre><code>static pattern _S_construct_pattern (char __precedes, char __space, char __posn) throw ()</code></pre><h3>Static Public Attributes</h3><p>static const char * _S_atoms static const pattern _S_default_pattern</p><h2>Detailed Description</h2>
<p>Money format ordering data.</p>
<p>This class contains an ordered array of 4 fields to represent the pattern for formatting a money amount. Each field may contain one entry from the part enum. symbol, sign, and value must be present and the remaining field must contain either none or space.</p>
<p><b>See also</b></p>
<p>moneypunct::pos_format() and moneypunct::neg_format() for details of how these fields are interpreted.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
