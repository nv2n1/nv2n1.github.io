---
title: "ilaenv2stage(3)"
name: "ilaenv2stage"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilaenv2stage/"
description: "ilaenv2stage – ilaenv2stage: tuning parameters for 2-stage eig"
---

<p>ilaenv2stage – ilaenv2stage: tuning parameters for 2-stage eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilaenv2stage (ispec, name, opts, n1, n2, n3, n4) ILAENV2STAGE</p> <h2>Function Documentation</h2> <h3>integer function ilaenv2stage (integer ispec, character*( * ) name, character*( * ) opts, integer n1, integer n2, integer n3, integer n4)</h3>
<p><b>ILAENV2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILAENV2STAGE is called from the LAPACK routines to choose problem-dependent
!&gt; parameters for the local environment.  See ISPEC for a description of
!&gt; the parameters.
!&gt; It sets problem and machine dependent parameters useful for *_2STAGE and
!&gt; related subroutines.
!&gt;
!&gt; ILAENV2STAGE returns an INTEGER
!&gt; if ILAENV2STAGE &gt;= 0: ILAENV2STAGE returns the value of the parameter
!&gt;                       specified by ISPEC
!&gt; if ILAENV2STAGE &lt; 0:  if ILAENV2STAGE = -k, the k-th argument had an
!&gt;                       illegal value.
!&gt;
!&gt; This version provides a set of parameters which should give good,
!&gt; but not optimal, performance on many of the currently available
!&gt; computers for the 2-stage solvers. Users are encouraged to modify this
!&gt; subroutine to set the tuning parameters for their particular machine using
!&gt; the option and problem size information in the arguments.
!&gt;
!&gt; This routine will not function correctly if it is converted to all
!&gt; lower case.  Converting it to all upper case is allowed.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISPEC</i></p>
<pre>!&gt;          ISPEC is INTEGER
!&gt;          Specifies the parameter to be returned as the value of
!&gt;          ILAENV2STAGE.
!&gt;          = 1: the optimal blocksize nb for the reduction to BAND
!&gt;
!&gt;          = 2: the optimal blocksize ib for the eigenvectors
!&gt;               singular vectors update routine
!&gt;
!&gt;          = 3: The length of the array that store the Housholder
!&gt;               representation for the second stage
!&gt;               Band to Tridiagonal or Bidiagonal
!&gt;
!&gt;          = 4: The workspace needed for the routine in input.
!&gt;
!&gt;          = 5: For future release.
!&gt; </pre>
<p><i>NAME</i></p>

<pre>!&gt;          NAME is CHARACTER*(*)
!&gt;          The name of the calling subroutine, in either upper case or
!&gt;          lower case.
!&gt; </pre>
<p><i>OPTS</i></p>

<pre>!&gt;          OPTS is CHARACTER*(*)
!&gt;          The character options to the subroutine NAME, concatenated
!&gt;          into a single character string.  For example, UPLO = 'U',
!&gt;          TRANS = 'T', and DIAG = 'N' for a triangular routine would
!&gt;          be specified as OPTS = 'UTN'.
!&gt; </pre>
<p><i>N1</i></p>

<pre>!&gt;          N1 is INTEGER
!&gt; </pre>
<p><i>N2</i></p>

<pre>!&gt;          N2 is INTEGER
!&gt; </pre>
<p><i>N3</i></p>

<pre>!&gt;          N3 is INTEGER
!&gt; </pre>
<p><i>N4</i></p>

<pre>!&gt;          N4 is INTEGER
!&gt;          Problem dimensions for the subroutine NAME; these may not all
!&gt;          be required.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p>

<p>Nick R. Papior</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The following conventions have been used when calling ILAENV2STAGE
!&gt; from the LAPACK routines:
!&gt;  1)  OPTS is a concatenation of all of the character options to
!&gt;      subroutine NAME, in the same order that they appear in the
!&gt;      argument list for NAME, even if they are not used in determining
!&gt;      the value of the parameter specified by ISPEC.
!&gt;  2)  The problem dimensions N1, N2, N3, N4 are specified in the order
!&gt;      that they appear in the argument list for NAME.  N1 is used
!&gt;      first, N2 second, and so on, and unused problem dimensions are
!&gt;      passed a value of -1.
!&gt;  3)  The parameter value returned by ILAENV2STAGE is checked for validity in
!&gt;      the calling subroutine.
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
