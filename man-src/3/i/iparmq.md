---

title: "iparmq(3)"
name: "iparmq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iparmq/"
description: "iparmq – iparmq: set parameters for hseqr"
---

<p>iparmq – iparmq: set parameters for hseqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function iparmq (ispec, name, opts, n, ilo, ihi, lwork) IPARMQ</p> <h2>Function Documentation</h2> <h3>integer function iparmq (integer ispec, character, dimension( * ) name, character, dimension( * ) opts, integer n, integer ilo, integer ihi, integer lwork)</h3>
<p><b>IPARMQ</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      This program sets problem and machine dependent parameters
!&gt;      useful for xHSEQR and related subroutines for eigenvalue
!&gt;      problems. It is called whenever
!&gt;      IPARMQ is called with 12 &lt;= ISPEC &lt;= 16
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISPEC</i></p>
<pre>!&gt;          ISPEC is INTEGER
!&gt;              ISPEC specifies which tunable parameter IPARMQ should
!&gt;              return.
!&gt;
!&gt;              ISPEC=12: (INMIN)  Matrices of order nmin or less
!&gt;                        are sent directly to xLAHQR, the implicit
!&gt;                        double shift QR algorithm.  NMIN must be
!&gt;                        at least 11.
!&gt;
!&gt;              ISPEC=13: (INWIN)  Size of the deflation window.
!&gt;                        This is best set greater than or equal to
!&gt;                        the number of simultaneous shifts NS.
!&gt;                        Larger matrices benefit from larger deflation
!&gt;                        windows.
!&gt;
!&gt;              ISPEC=14: (INIBL) Determines when to stop nibbling and
!&gt;                        invest in an (expensive) multi-shift QR sweep.
!&gt;                        If the aggressive early deflation subroutine
!&gt;                        finds LD converged eigenvalues from an order
!&gt;                        NW deflation window and LD &gt; (NW*NIBBLE)/100,
!&gt;                        then the next QR sweep is skipped and early
!&gt;                        deflation is applied immediately to the
!&gt;                        remaining active diagonal block.  Setting
!&gt;                        IPARMQ(ISPEC=14) = 0 causes TTQRE to skip a
!&gt;                        multi-shift QR sweep whenever early deflation
!&gt;                        finds a converged eigenvalue.  Setting
!&gt;                        IPARMQ(ISPEC=14) greater than or equal to 100
!&gt;                        prevents TTQRE from skipping a multi-shift
!&gt;                        QR sweep.
!&gt;
!&gt;              ISPEC=15: (NSHFTS) The number of simultaneous shifts in
!&gt;                        a multi-shift QR iteration.
!&gt;
!&gt;              ISPEC=16: (IACC22) IPARMQ is set to 0, 1 or 2 with the
!&gt;                        following meanings.
!&gt;                        0:  During the multi-shift QR/QZ sweep,
!&gt;                            blocked eigenvalue reordering, blocked
!&gt;                            Hessenberg-triangular reduction,
!&gt;                            reflections and/or rotations are not
!&gt;                            accumulated when updating the
!&gt;                            far-from-diagonal matrix entries.
!&gt;                        1:  During the multi-shift QR/QZ sweep,
!&gt;                            blocked eigenvalue reordering, blocked
!&gt;                            Hessenberg-triangular reduction,
!&gt;                            reflections and/or rotations are
!&gt;                            accumulated, and matrix-matrix
!&gt;                            multiplication is used to update the
!&gt;                            far-from-diagonal matrix entries.
!&gt;                        2:  During the multi-shift QR/QZ sweep,
!&gt;                            blocked eigenvalue reordering, blocked
!&gt;                            Hessenberg-triangular reduction,
!&gt;                            reflections and/or rotations are
!&gt;                            accumulated, and 2-by-2 block structure
!&gt;                            is exploited during matrix-matrix
!&gt;                            multiplies.
!&gt;                        (If xTRMM is slower than xGEMM, then
!&gt;                        IPARMQ(ISPEC=16)=1 may be more efficient than
!&gt;                        IPARMQ(ISPEC=16)=2 despite the greater level of
!&gt;                        arithmetic work implied by the latter choice.)
!&gt;
!&gt;              ISPEC=17: (ICOST) An estimate of the relative cost of flops
!&gt;                        within the near-the-diagonal shift chase compared
!&gt;                        to flops within the BLAS calls of a QZ sweep.
!&gt; </pre>
<p><i>NAME</i></p>

<pre>!&gt;          NAME is CHARACTER string
!&gt;               Name of the calling subroutine
!&gt; </pre>
<p><i>OPTS</i></p>

<pre>!&gt;          OPTS is CHARACTER string
!&gt;               This is a concatenation of the string arguments to
!&gt;               TTQRE.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;               N is the order of the Hessenberg matrix H.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;               It is assumed that H is already upper triangular
!&gt;               in rows and columns 1:ILO-1 and IHI+1:N.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;               The amount of workspace available.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;       Little is known about how best to choose these parameters.
!&gt;       It is possible to use different values of the parameters
!&gt;       for each of CHSEQR, DHSEQR, SHSEQR and ZHSEQR.
!&gt;
!&gt;       It is probably best to choose different parameters for
!&gt;       different matrices and different parameters at different
!&gt;       times during the iteration, but this has not been
!&gt;       implemented --- yet.
!&gt;
!&gt;
!&gt;       The best choices of most of the parameters depend
!&gt;       in an ill-understood way on the relative execution
!&gt;       rate of xLAQR3 and xLAQR5 and on the nature of each
!&gt;       particular eigenvalue problem.  Experiment may be the
!&gt;       only practical way to determine which choices are most
!&gt;       effective.
!&gt;
!&gt;       Following is a list of default values supplied by IPARMQ.
!&gt;       These defaults may be adjusted in order to attain better
!&gt;       performance in any particular computational environment.
!&gt;
!&gt;       IPARMQ(ISPEC=12) The xLAHQR vs xLAQR0 crossover point.
!&gt;                        Default: 75. (Must be at least 11.)
!&gt;
!&gt;       IPARMQ(ISPEC=13) Recommended deflation window size.
!&gt;                        This depends on ILO, IHI and NS, the
!&gt;                        number of simultaneous shifts returned
!&gt;                        by IPARMQ(ISPEC=15).  The default for
!&gt;                        (IHI-ILO+1) &lt;= 500 is NS.  The default
!&gt;                        for (IHI-ILO+1) &gt; 500 is 3*NS/2.
!&gt;
!&gt;       IPARMQ(ISPEC=14) Nibble crossover point.  Default: 14.
!&gt;
!&gt;       IPARMQ(ISPEC=15) Number of simultaneous shifts, NS.
!&gt;                        a multi-shift QR iteration.
!&gt;
!&gt;                        If IHI-ILO+1 is ...
!&gt;
!&gt;                        greater than      ...but less    ... the
!&gt;                        or equal to ...      than        default is
!&gt;
!&gt;                                0               30       NS =   2+
!&gt;                               30               60       NS =   4+
!&gt;                               60              150       NS =  10
!&gt;                              150              590       NS =  **
!&gt;                              590             3000       NS =  64
!&gt;                             3000             6000       NS = 128
!&gt;                             6000             infinity   NS = 256
!&gt;
!&gt;                    (+)  By default matrices of this order are
!&gt;                         passed to the implicit double shift routine
!&gt;                         xLAHQR.  See IPARMQ(ISPEC=12) above.   These
!&gt;                         values of NS are used only in case of a rare
!&gt;                         xLAHQR failure.
!&gt;
!&gt;                    (**) The asterisks (**) indicate an ad-hoc
!&gt;                         function increasing from 10 to 64.
!&gt;
!&gt;       IPARMQ(ISPEC=16) Select structured matrix multiply.
!&gt;                        (See ISPEC=16 above for details.)
!&gt;                        Default: 3.
!&gt;
!&gt;       IPARMQ(ISPEC=17) Relative cost heuristic for blocksize selection.
!&gt;                        Expressed as a percentage.
!&gt;                        Default: 10.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
