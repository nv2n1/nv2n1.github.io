---
title: "roundup_lwork(3)"
name: "roundup_lwork"
section: "3"
letter: "r"
url: "/docs/linux/man/3-roundup_lwork/"
description: "roundup_lwork – roundup_lwork: fix rounding integer to float"
---

<p>roundup_lwork – roundup_lwork: fix rounding integer to float</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>double precision function droundup_lwork (lwork) DROUNDUP_LWORK real function sroundup_lwork (lwork) SROUNDUP_LWORK</p> <h2>Function Documentation</h2> <h3>double precision function droundup_lwork (integer lwork)</h3>
<p><b>DROUNDUP_LWORK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DROUNDUP_LWORK deals with a subtle bug with returning LWORK as a Float.
!&gt; This routine guarantees it is rounded up instead of down by
!&gt; multiplying LWORK by 1+eps when it is necessary, where eps is the relative machine precision.
!&gt; E.g.,
!&gt;
!&gt;        float( 9007199254740993            ) == 9007199254740992
!&gt;        float( 9007199254740993 ) * (1.+eps) == 9007199254740994
!&gt;
!&gt; \return DROUNDUP_LWORK
!&gt; \verbatim
!&gt;         DROUNDUP_LWORK &gt;= LWORK.
!&gt;         DROUNDUP_LWORK is guaranteed to have zero decimal part.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LWORK</i> Workspace size.</p>
<p><b>Author</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;  This routine was inspired in the method `magma_zmake_lwork` from MAGMA.
!&gt;  \see https://bitbucket.org/icl/magma/src/master/control/magma_zauxiliary.cpp
!&gt; </pre> <h3>real function sroundup_lwork (integer lwork)</h3>
<p><b>SROUNDUP_LWORK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SROUNDUP_LWORK deals with a subtle bug with returning LWORK as a Float.
!&gt; This routine guarantees it is rounded up instead of down by
!&gt; multiplying LWORK by 1+eps when it is necessary, where eps is the relative machine precision.
!&gt; E.g.,
!&gt;
!&gt;        float( 16777217            ) == 16777216
!&gt;        float( 16777217 ) * (1.+eps) == 16777218
!&gt;
!&gt; \return SROUNDUP_LWORK
!&gt; \verbatim
!&gt;         SROUNDUP_LWORK &gt;= LWORK.
!&gt;         SROUNDUP_LWORK is guaranteed to have zero decimal part.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LWORK</i> Workspace size.</p>
<p><b>Author</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;  This routine was inspired in the method `magma_zmake_lwork` from MAGMA.
!&gt;  \see https://bitbucket.org/icl/magma/src/master/control/magma_zauxiliary.cpp
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
