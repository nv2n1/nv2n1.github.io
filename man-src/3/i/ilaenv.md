---

title: "ilaenv(3)"
name: "ilaenv"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilaenv/"
description: "ilaenv – ilaenv: tuning parameters"
---

<p>ilaenv – ilaenv: tuning parameters</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilaenv (ispec, name, opts, n1, n2, n3, n4) ILAENV</p> <h2>Function Documentation</h2> <h3>integer function ilaenv (integer ispec, character*( * ) name, character*( * ) opts, integer n1, integer n2, integer n3, integer n4)</h3>
<p><b>ILAENV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILAENV is called from the LAPACK routines to choose problem-dependent
!&gt; parameters for the local environment.  See ISPEC for a description of
!&gt; the parameters.
!&gt;
!&gt; ILAENV returns an INTEGER
!&gt; if ILAENV &gt;= 0: ILAENV returns the value of the parameter specified by ISPEC
!&gt; if ILAENV &lt; 0:  if ILAENV = -k, the k-th argument had an illegal value.
!&gt;
!&gt; This version provides a set of parameters which should give good,
!&gt; but not optimal, performance on many of the currently available
!&gt; computers.  Users are encouraged to modify this subroutine to set
!&gt; the tuning parameters for their particular machine using the option
!&gt; and problem size information in the arguments.
!&gt;
!&gt; This routine will not function correctly if it is converted to all
!&gt; lower case.  Converting it to all upper case is allowed.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISPEC</i></p>
<pre>!&gt;          ISPEC is INTEGER
!&gt;          Specifies the parameter to be returned as the value of
!&gt;          ILAENV.
!&gt;          = 1: the optimal blocksize; if this value is 1, an unblocked
!&gt;               algorithm will give the best performance.
!&gt;          = 2: the minimum block size for which the block routine
!&gt;               should be used; if the usable block size is less than
!&gt;               this value, an unblocked routine should be used.
!&gt;          = 3: the crossover point (in a block routine, for N less
!&gt;               than this value, an unblocked routine should be used)
!&gt;          = 4: the number of shifts, used in the nonsymmetric
!&gt;               eigenvalue routines (DEPRECATED)
!&gt;          = 5: the minimum column dimension for blocking to be used;
!&gt;               rectangular blocks must have dimension at least k by m,
!&gt;               where k is given by ILAENV(2,...) and m by ILAENV(5,...)
!&gt;          = 6: the crossover point for the SVD (when reducing an m by n
!&gt;               matrix to bidiagonal form, if max(m,n)/min(m,n) exceeds
!&gt;               this value, a QR factorization is used first to reduce
!&gt;               the matrix to a triangular form.)
!&gt;          = 7: the number of processors
!&gt;          = 8: the crossover point for the multishift QR method
!&gt;               for nonsymmetric eigenvalue problems (DEPRECATED)
!&gt;          = 9: maximum size of the subproblems at the bottom of the
!&gt;               computation tree in the divide-and-conquer algorithm
!&gt;               (used by xGELSD and xGESDD)
!&gt;          =10: ieee infinity and NaN arithmetic can be trusted not to trap
!&gt;          =11: infinity arithmetic can be trusted not to trap
!&gt;          12 &lt;= ISPEC &lt;= 17:
!&gt;               xHSEQR or related subroutines,
!&gt;               see IPARMQ for detailed explanation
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The following conventions have been used when calling ILAENV from the
!&gt;  LAPACK routines:
!&gt;  1)  OPTS is a concatenation of all of the character options to
!&gt;      subroutine NAME, in the same order that they appear in the
!&gt;      argument list for NAME, even if they are not used in determining
!&gt;      the value of the parameter specified by ISPEC.
!&gt;  2)  The problem dimensions N1, N2, N3, N4 are specified in the order
!&gt;      that they appear in the argument list for NAME.  N1 is used
!&gt;      first, N2 second, and so on, and unused problem dimensions are
!&gt;      passed a value of -1.
!&gt;  3)  The parameter value returned by ILAENV is checked for validity in
!&gt;      the calling subroutine.  For example, ILAENV is used to retrieve
!&gt;      the optimal blocksize for STRTRI as follows:
!&gt;
!&gt;      NB = ILAENV( 1, 'STRTRI', UPLO // DIAG, N, -1, -1, -1 )
!&gt;      IF( NB.LE.1 ) NB = MAX( 1, N )
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
