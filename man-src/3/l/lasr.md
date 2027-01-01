---
title: "lasr(3)"
name: "lasr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lasr/"
description: "lasr – lasr: apply series of plane rotations"
---

<p>lasr – lasr: apply series of plane rotations</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clasr (side, pivot, direct, m, n, c, s, a, lda) CLASR applies a sequence of plane rotations to a general rectangular matrix. subroutine dlasr (side, pivot, direct, m, n, c, s, a, lda) DLASR applies a sequence of plane rotations to a general rectangular matrix. subroutine slasr (side, pivot, direct, m, n, c, s, a, lda) SLASR applies a sequence of plane rotations to a general rectangular matrix. subroutine zlasr (side, pivot, direct, m, n, c, s, a, lda) ZLASR applies a sequence of plane rotations to a general rectangular matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clasr (character side, character pivot, character direct, integer m, integer n, real, dimension( * ) c, real, dimension( * ) s, complex, dimension( lda, * ) a, integer lda)</h3>
<p><b>CLASR</b> applies a sequence of plane rotations to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASR applies a sequence of real plane rotations to a complex matrix
!&gt; A, from either the left or the right.
!&gt;
!&gt; When SIDE = 'L', the transformation takes the form
!&gt;
!&gt;    A := P*A
!&gt;
!&gt; and when SIDE = 'R', the transformation takes the form
!&gt;
!&gt;    A := A*P**T
!&gt;
!&gt; where P is an orthogonal matrix consisting of a sequence of z plane
!&gt; rotations, with z = M when SIDE = 'L' and z = N when SIDE = 'R',
!&gt; and P**T is the transpose of P.
!&gt;
!&gt; When DIRECT = 'F' (Forward sequence), then
!&gt;
!&gt;    P = P(z-1) * ... * P(2) * P(1)
!&gt;
!&gt; and when DIRECT = 'B' (Backward sequence), then
!&gt;
!&gt;    P = P(1) * P(2) * ... * P(z-1)
!&gt;
!&gt; where P(k) is a plane rotation matrix defined by the 2-by-2 rotation
!&gt;
!&gt;    R(k) = (  c(k)  s(k) )
!&gt;         = ( -s(k)  c(k) ).
!&gt;
!&gt; When PIVOT = 'V' (Variable pivot), the rotation is performed
!&gt; for the plane (k,k+1), i.e., P(k) has the form
!&gt;
!&gt;    P(k) = (  1                                            )
!&gt;           (       ...                                     )
!&gt;           (              1                                )
!&gt;           (                   c(k)  s(k)                  )
!&gt;           (                  -s(k)  c(k)                  )
!&gt;           (                                1              )
!&gt;           (                                     ...       )
!&gt;           (                                            1  )
!&gt;
!&gt; where R(k) appears as a rank-2 modification to the identity matrix in
!&gt; rows and columns k and k+1.
!&gt;
!&gt; When PIVOT = 'T' (Top pivot), the rotation is performed for the
!&gt; plane (1,k+1), so P(k) has the form
!&gt;
!&gt;    P(k) = (  c(k)                    s(k)                 )
!&gt;           (         1                                     )
!&gt;           (              ...                              )
!&gt;           (                     1                         )
!&gt;           ( -s(k)                    c(k)                 )
!&gt;           (                                 1             )
!&gt;           (                                      ...      )
!&gt;           (                                             1 )
!&gt;
!&gt; where R(k) appears in rows and columns 1 and k+1.
!&gt;
!&gt; Similarly, when PIVOT = 'B' (Bottom pivot), the rotation is
!&gt; performed for the plane (k,z), giving P(k) the form
!&gt;
!&gt;    P(k) = ( 1                                             )
!&gt;           (      ...                                      )
!&gt;           (             1                                 )
!&gt;           (                  c(k)                    s(k) )
!&gt;           (                         1                     )
!&gt;           (                              ...              )
!&gt;           (                                     1         )
!&gt;           (                 -s(k)                    c(k) )
!&gt;
!&gt; where R(k) appears in rows and columns k and z.  The rotations are
!&gt; performed without ever forming P(k) explicitly.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          Specifies whether the plane rotation matrix P is applied to
!&gt;          A on the left or the right.
!&gt;          = 'L':  Left, compute A := P*A
!&gt;          = 'R':  Right, compute A:= A*P**T
!&gt; </pre>
<p><i>PIVOT</i></p>

<pre>!&gt;          PIVOT is CHARACTER*1
!&gt;          Specifies the plane for which P(k) is a plane rotation
!&gt;          matrix.
!&gt;          = 'V':  Variable pivot, the plane (k,k+1)
!&gt;          = 'T':  Top pivot, the plane (1,k+1)
!&gt;          = 'B':  Bottom pivot, the plane (k,z)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies whether P is a forward or backward sequence of
!&gt;          plane rotations.
!&gt;          = 'F':  Forward, P = P(z-1)*...*P(2)*P(1)
!&gt;          = 'B':  Backward, P = P(1)*P(2)*...*P(z-1)
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  If m &lt;= 1, an immediate
!&gt;          return is effected.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  If n &lt;= 1, an
!&gt;          immediate return is effected.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The cosines c(k) of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The sines s(k) of the plane rotations.  The 2-by-2 plane
!&gt;          rotation part of the matrix P(k), R(k), has the form
!&gt;          R(k) = (  c(k)  s(k) )
!&gt;                 ( -s(k)  c(k) ).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The M-by-N matrix A.  On exit, A is overwritten by P*A if
!&gt;          SIDE = 'R' or by A*P**T if SIDE = 'L'.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlasr (character side, character pivot, character direct, integer m, integer n, double precision, dimension( * ) c, double precision, dimension( * ) s, double precision, dimension( lda, * ) a, integer lda)</h3>
<p><b>DLASR</b> applies a sequence of plane rotations to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASR applies a sequence of plane rotations to a real matrix A,
!&gt; from either the left or the right.
!&gt;
!&gt; When SIDE = 'L', the transformation takes the form
!&gt;
!&gt;    A := P*A
!&gt;
!&gt; and when SIDE = 'R', the transformation takes the form
!&gt;
!&gt;    A := A*P**T
!&gt;
!&gt; where P is an orthogonal matrix consisting of a sequence of z plane
!&gt; rotations, with z = M when SIDE = 'L' and z = N when SIDE = 'R',
!&gt; and P**T is the transpose of P.
!&gt;
!&gt; When DIRECT = 'F' (Forward sequence), then
!&gt;
!&gt;    P = P(z-1) * ... * P(2) * P(1)
!&gt;
!&gt; and when DIRECT = 'B' (Backward sequence), then
!&gt;
!&gt;    P = P(1) * P(2) * ... * P(z-1)
!&gt;
!&gt; where P(k) is a plane rotation matrix defined by the 2-by-2 rotation
!&gt;
!&gt;    R(k) = (  c(k)  s(k) )
!&gt;         = ( -s(k)  c(k) ).
!&gt;
!&gt; When PIVOT = 'V' (Variable pivot), the rotation is performed
!&gt; for the plane (k,k+1), i.e., P(k) has the form
!&gt;
!&gt;    P(k) = (  1                                            )
!&gt;           (       ...                                     )
!&gt;           (              1                                )
!&gt;           (                   c(k)  s(k)                  )
!&gt;           (                  -s(k)  c(k)                  )
!&gt;           (                                1              )
!&gt;           (                                     ...       )
!&gt;           (                                            1  )
!&gt;
!&gt; where R(k) appears as a rank-2 modification to the identity matrix in
!&gt; rows and columns k and k+1.
!&gt;
!&gt; When PIVOT = 'T' (Top pivot), the rotation is performed for the
!&gt; plane (1,k+1), so P(k) has the form
!&gt;
!&gt;    P(k) = (  c(k)                    s(k)                 )
!&gt;           (         1                                     )
!&gt;           (              ...                              )
!&gt;           (                     1                         )
!&gt;           ( -s(k)                    c(k)                 )
!&gt;           (                                 1             )
!&gt;           (                                      ...      )
!&gt;           (                                             1 )
!&gt;
!&gt; where R(k) appears in rows and columns 1 and k+1.
!&gt;
!&gt; Similarly, when PIVOT = 'B' (Bottom pivot), the rotation is
!&gt; performed for the plane (k,z), giving P(k) the form
!&gt;
!&gt;    P(k) = ( 1                                             )
!&gt;           (      ...                                      )
!&gt;           (             1                                 )
!&gt;           (                  c(k)                    s(k) )
!&gt;           (                         1                     )
!&gt;           (                              ...              )
!&gt;           (                                     1         )
!&gt;           (                 -s(k)                    c(k) )
!&gt;
!&gt; where R(k) appears in rows and columns k and z.  The rotations are
!&gt; performed without ever forming P(k) explicitly.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          Specifies whether the plane rotation matrix P is applied to
!&gt;          A on the left or the right.
!&gt;          = 'L':  Left, compute A := P*A
!&gt;          = 'R':  Right, compute A:= A*P**T
!&gt; </pre>
<p><i>PIVOT</i></p>

<pre>!&gt;          PIVOT is CHARACTER*1
!&gt;          Specifies the plane for which P(k) is a plane rotation
!&gt;          matrix.
!&gt;          = 'V':  Variable pivot, the plane (k,k+1)
!&gt;          = 'T':  Top pivot, the plane (1,k+1)
!&gt;          = 'B':  Bottom pivot, the plane (k,z)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies whether P is a forward or backward sequence of
!&gt;          plane rotations.
!&gt;          = 'F':  Forward, P = P(z-1)*...*P(2)*P(1)
!&gt;          = 'B':  Backward, P = P(1)*P(2)*...*P(z-1)
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  If m &lt;= 1, an immediate
!&gt;          return is effected.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  If n &lt;= 1, an
!&gt;          immediate return is effected.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The cosines c(k) of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The sines s(k) of the plane rotations.  The 2-by-2 plane
!&gt;          rotation part of the matrix P(k), R(k), has the form
!&gt;          R(k) = (  c(k)  s(k) )
!&gt;                 ( -s(k)  c(k) ).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The M-by-N matrix A.  On exit, A is overwritten by P*A if
!&gt;          SIDE = 'L' or by A*P**T if SIDE = 'R'.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasr (character side, character pivot, character direct, integer m, integer n, real, dimension( * ) c, real, dimension( * ) s, real, dimension( lda, * ) a, integer lda)</h3>
<p><b>SLASR</b> applies a sequence of plane rotations to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASR applies a sequence of plane rotations to a real matrix A,
!&gt; from either the left or the right.
!&gt;
!&gt; When SIDE = 'L', the transformation takes the form
!&gt;
!&gt;    A := P*A
!&gt;
!&gt; and when SIDE = 'R', the transformation takes the form
!&gt;
!&gt;    A := A*P**T
!&gt;
!&gt; where P is an orthogonal matrix consisting of a sequence of z plane
!&gt; rotations, with z = M when SIDE = 'L' and z = N when SIDE = 'R',
!&gt; and P**T is the transpose of P.
!&gt;
!&gt; When DIRECT = 'F' (Forward sequence), then
!&gt;
!&gt;    P = P(z-1) * ... * P(2) * P(1)
!&gt;
!&gt; and when DIRECT = 'B' (Backward sequence), then
!&gt;
!&gt;    P = P(1) * P(2) * ... * P(z-1)
!&gt;
!&gt; where P(k) is a plane rotation matrix defined by the 2-by-2 rotation
!&gt;
!&gt;    R(k) = (  c(k)  s(k) )
!&gt;         = ( -s(k)  c(k) ).
!&gt;
!&gt; When PIVOT = 'V' (Variable pivot), the rotation is performed
!&gt; for the plane (k,k+1), i.e., P(k) has the form
!&gt;
!&gt;    P(k) = (  1                                            )
!&gt;           (       ...                                     )
!&gt;           (              1                                )
!&gt;           (                   c(k)  s(k)                  )
!&gt;           (                  -s(k)  c(k)                  )
!&gt;           (                                1              )
!&gt;           (                                     ...       )
!&gt;           (                                            1  )
!&gt;
!&gt; where R(k) appears as a rank-2 modification to the identity matrix in
!&gt; rows and columns k and k+1.
!&gt;
!&gt; When PIVOT = 'T' (Top pivot), the rotation is performed for the
!&gt; plane (1,k+1), so P(k) has the form
!&gt;
!&gt;    P(k) = (  c(k)                    s(k)                 )
!&gt;           (         1                                     )
!&gt;           (              ...                              )
!&gt;           (                     1                         )
!&gt;           ( -s(k)                    c(k)                 )
!&gt;           (                                 1             )
!&gt;           (                                      ...      )
!&gt;           (                                             1 )
!&gt;
!&gt; where R(k) appears in rows and columns 1 and k+1.
!&gt;
!&gt; Similarly, when PIVOT = 'B' (Bottom pivot), the rotation is
!&gt; performed for the plane (k,z), giving P(k) the form
!&gt;
!&gt;    P(k) = ( 1                                             )
!&gt;           (      ...                                      )
!&gt;           (             1                                 )
!&gt;           (                  c(k)                    s(k) )
!&gt;           (                         1                     )
!&gt;           (                              ...              )
!&gt;           (                                     1         )
!&gt;           (                 -s(k)                    c(k) )
!&gt;
!&gt; where R(k) appears in rows and columns k and z.  The rotations are
!&gt; performed without ever forming P(k) explicitly.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          Specifies whether the plane rotation matrix P is applied to
!&gt;          A on the left or the right.
!&gt;          = 'L':  Left, compute A := P*A
!&gt;          = 'R':  Right, compute A:= A*P**T
!&gt; </pre>
<p><i>PIVOT</i></p>

<pre>!&gt;          PIVOT is CHARACTER*1
!&gt;          Specifies the plane for which P(k) is a plane rotation
!&gt;          matrix.
!&gt;          = 'V':  Variable pivot, the plane (k,k+1)
!&gt;          = 'T':  Top pivot, the plane (1,k+1)
!&gt;          = 'B':  Bottom pivot, the plane (k,z)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies whether P is a forward or backward sequence of
!&gt;          plane rotations.
!&gt;          = 'F':  Forward, P = P(z-1)*...*P(2)*P(1)
!&gt;          = 'B':  Backward, P = P(1)*P(2)*...*P(z-1)
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  If m &lt;= 1, an immediate
!&gt;          return is effected.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  If n &lt;= 1, an
!&gt;          immediate return is effected.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The cosines c(k) of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The sines s(k) of the plane rotations.  The 2-by-2 plane
!&gt;          rotation part of the matrix P(k), R(k), has the form
!&gt;          R(k) = (  c(k)  s(k) )
!&gt;                 ( -s(k)  c(k) ).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The M-by-N matrix A.  On exit, A is overwritten by P*A if
!&gt;          SIDE = 'R' or by A*P**T if SIDE = 'L'.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlasr (character side, character pivot, character direct, integer m, integer n, double precision, dimension( * ) c, double precision, dimension( * ) s, complex*16, dimension( lda, * ) a, integer lda)</h3>
<p><b>ZLASR</b> applies a sequence of plane rotations to a general rectangular matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASR applies a sequence of real plane rotations to a complex matrix
!&gt; A, from either the left or the right.
!&gt;
!&gt; When SIDE = 'L', the transformation takes the form
!&gt;
!&gt;    A := P*A
!&gt;
!&gt; and when SIDE = 'R', the transformation takes the form
!&gt;
!&gt;    A := A*P**T
!&gt;
!&gt; where P is an orthogonal matrix consisting of a sequence of z plane
!&gt; rotations, with z = M when SIDE = 'L' and z = N when SIDE = 'R',
!&gt; and P**T is the transpose of P.
!&gt;
!&gt; When DIRECT = 'F' (Forward sequence), then
!&gt;
!&gt;    P = P(z-1) * ... * P(2) * P(1)
!&gt;
!&gt; and when DIRECT = 'B' (Backward sequence), then
!&gt;
!&gt;    P = P(1) * P(2) * ... * P(z-1)
!&gt;
!&gt; where P(k) is a plane rotation matrix defined by the 2-by-2 rotation
!&gt;
!&gt;    R(k) = (  c(k)  s(k) )
!&gt;         = ( -s(k)  c(k) ).
!&gt;
!&gt; When PIVOT = 'V' (Variable pivot), the rotation is performed
!&gt; for the plane (k,k+1), i.e., P(k) has the form
!&gt;
!&gt;    P(k) = (  1                                            )
!&gt;           (       ...                                     )
!&gt;           (              1                                )
!&gt;           (                   c(k)  s(k)                  )
!&gt;           (                  -s(k)  c(k)                  )
!&gt;           (                                1              )
!&gt;           (                                     ...       )
!&gt;           (                                            1  )
!&gt;
!&gt; where R(k) appears as a rank-2 modification to the identity matrix in
!&gt; rows and columns k and k+1.
!&gt;
!&gt; When PIVOT = 'T' (Top pivot), the rotation is performed for the
!&gt; plane (1,k+1), so P(k) has the form
!&gt;
!&gt;    P(k) = (  c(k)                    s(k)                 )
!&gt;           (         1                                     )
!&gt;           (              ...                              )
!&gt;           (                     1                         )
!&gt;           ( -s(k)                    c(k)                 )
!&gt;           (                                 1             )
!&gt;           (                                      ...      )
!&gt;           (                                             1 )
!&gt;
!&gt; where R(k) appears in rows and columns 1 and k+1.
!&gt;
!&gt; Similarly, when PIVOT = 'B' (Bottom pivot), the rotation is
!&gt; performed for the plane (k,z), giving P(k) the form
!&gt;
!&gt;    P(k) = ( 1                                             )
!&gt;           (      ...                                      )
!&gt;           (             1                                 )
!&gt;           (                  c(k)                    s(k) )
!&gt;           (                         1                     )
!&gt;           (                              ...              )
!&gt;           (                                     1         )
!&gt;           (                 -s(k)                    c(k) )
!&gt;
!&gt; where R(k) appears in rows and columns k and z.  The rotations are
!&gt; performed without ever forming P(k) explicitly.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SIDE</i></p>
<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          Specifies whether the plane rotation matrix P is applied to
!&gt;          A on the left or the right.
!&gt;          = 'L':  Left, compute A := P*A
!&gt;          = 'R':  Right, compute A:= A*P**T
!&gt; </pre>
<p><i>PIVOT</i></p>

<pre>!&gt;          PIVOT is CHARACTER*1
!&gt;          Specifies the plane for which P(k) is a plane rotation
!&gt;          matrix.
!&gt;          = 'V':  Variable pivot, the plane (k,k+1)
!&gt;          = 'T':  Top pivot, the plane (1,k+1)
!&gt;          = 'B':  Bottom pivot, the plane (k,z)
!&gt; </pre>
<p><i>DIRECT</i></p>

<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies whether P is a forward or backward sequence of
!&gt;          plane rotations.
!&gt;          = 'F':  Forward, P = P(z-1)*...*P(2)*P(1)
!&gt;          = 'B':  Backward, P = P(1)*P(2)*...*P(z-1)
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  If m &lt;= 1, an immediate
!&gt;          return is effected.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  If n &lt;= 1, an
!&gt;          immediate return is effected.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The cosines c(k) of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension
!&gt;                  (M-1) if SIDE = 'L'
!&gt;                  (N-1) if SIDE = 'R'
!&gt;          The sines s(k) of the plane rotations.  The 2-by-2 plane
!&gt;          rotation part of the matrix P(k), R(k), has the form
!&gt;          R(k) = (  c(k)  s(k) )
!&gt;                 ( -s(k)  c(k) ).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The M-by-N matrix A.  On exit, A is overwritten by P*A if
!&gt;          SIDE = 'R' or by A*P**T if SIDE = 'L'.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
