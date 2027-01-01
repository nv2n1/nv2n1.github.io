---
title: "la_transtype(3)"
name: "la_transtype"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_transtype/"
description: "la_transtype – la_transtype: BLAST const to string"
---

<p>la_transtype – la_transtype: BLAST const to string</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>character *1 function chla_transtype (trans) CHLA_TRANSTYPE</p> <h2>Function Documentation</h2> <h3>character*1 function chla_transtype (integer trans)</h3>
<p><b>CHLA_TRANSTYPE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; This subroutine translates from a BLAST-specified integer constant to
!&gt; the character string specifying a transposition operation.
!&gt;
!&gt; CHLA_TRANSTYPE returns an CHARACTER*1.  If CHLA_TRANSTYPE is 'X',
!&gt; then input is not an integer indicating a transposition operator.
!&gt; Otherwise CHLA_TRANSTYPE returns the constant value corresponding to
!&gt; TRANS.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
