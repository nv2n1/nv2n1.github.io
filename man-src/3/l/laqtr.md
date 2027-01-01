---
title: "laqtr(3)"
name: "laqtr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqtr/"
description: "laqtr – laqtr: quasi-triangular solve"
---

<p>laqtr – laqtr: quasi-triangular solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaqtr (ltran, lreal, n, t, ldt, b, w, scale, x, work, info) DLAQTR solves a real quasi-triangular system of equations, or a complex quasi-triangular system of special form, in real arithmetic. subroutine slaqtr (ltran, lreal, n, t, ldt, b, w, scale, x, work, info) SLAQTR solves a real quasi-triangular system of equations, or a complex quasi-triangular system of special form, in real arithmetic.</p> <h2>Function Documentation</h2> <h3>subroutine dlaqtr (logical ltran, logical lreal, integer n, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) b, double precision w, double precision scale, double precision, dimension( * ) x, double precision, dimension( * ) work, integer info)</h3>
<p><b>DLAQTR</b> solves a real quasi-triangular system of equations, or a complex quasi-triangular system of special form, in real arithmetic.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQTR solves the real quasi-triangular system
!&gt;
!&gt;              op(T)*p = scale*c,               if LREAL = .TRUE.
!&gt;
!&gt; or the complex quasi-triangular systems
!&gt;
!&gt;            op(T + iB)*(p+iq) = scale*(c+id),  if LREAL = .FALSE.
!&gt;
!&gt; in real arithmetic, where T is upper quasi-triangular.
!&gt; If LREAL = .FALSE., then the first diagonal block of T must be
!&gt; 1 by 1, B is the specially structured matrix
!&gt;
!&gt;                B = [ b(1) b(2) ... b(n) ]
!&gt;                    [       w            ]
!&gt;                    [           w        ]
!&gt;                    [              .     ]
!&gt;                    [                 w  ]
!&gt;
!&gt; op(A) = A or A**T, A**T denotes the transpose of
!&gt; matrix A.
!&gt;
!&gt; On input, X = [ c ].  On output, X = [ p ].
!&gt;               [ d ]                  [ q ]
!&gt;
!&gt; This subroutine is designed for the condition number estimation
!&gt; in routine DTRSNA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LTRAN</i></p>
<pre>!&gt;          LTRAN is LOGICAL
!&gt;          On entry, LTRAN specifies the option of conjugate transpose:
!&gt;             = .FALSE.,    op(T+i*B) = T+i*B,
!&gt;             = .TRUE.,     op(T+i*B) = (T+i*B)**T.
!&gt; </pre>
<p><i>LREAL</i></p>

<pre>!&gt;          LREAL is LOGICAL
!&gt;          On entry, LREAL specifies the input matrix structure:
!&gt;             = .FALSE.,    the input is complex
!&gt;             = .TRUE.,     the input is real
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the order of T+i*B. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          On entry, T contains a matrix in Schur canonical form.
!&gt;          If LREAL = .FALSE., then the first diagonal block of T mu
!&gt;          be 1 by 1.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the matrix T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, B contains the elements to form the matrix
!&gt;          B as described above.
!&gt;          If LREAL = .TRUE., B is not referenced.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION
!&gt;          On entry, W is the diagonal element of the matrix B.
!&gt;          If LREAL = .TRUE., W is not referenced.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          On exit, SCALE is the scale factor.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (2*N)
!&gt;          On entry, X contains the right hand side of the system.
!&gt;          On exit, X is overwritten by the solution.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO is set to
!&gt;             0: successful exit.
!&gt;               1: the some diagonal 1 by 1 block has been perturbed by
!&gt;                  a small number SMIN to keep nonsingularity.
!&gt;               2: the some diagonal 2 by 2 block has been perturbed by
!&gt;                  a small number in DLALN2 to keep nonsingularity.
!&gt;          NOTE: In the interests of speed, this routine does not
!&gt;                check the inputs for errors.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaqtr (logical ltran, logical lreal, integer n, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) b, real w, real scale, real, dimension( * ) x, real, dimension( * ) work, integer info)</h3>
<p><b>SLAQTR</b> solves a real quasi-triangular system of equations, or a complex quasi-triangular system of special form, in real arithmetic.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQTR solves the real quasi-triangular system
!&gt;
!&gt;              op(T)*p = scale*c,               if LREAL = .TRUE.
!&gt;
!&gt; or the complex quasi-triangular systems
!&gt;
!&gt;            op(T + iB)*(p+iq) = scale*(c+id),  if LREAL = .FALSE.
!&gt;
!&gt; in real arithmetic, where T is upper quasi-triangular.
!&gt; If LREAL = .FALSE., then the first diagonal block of T must be
!&gt; 1 by 1, B is the specially structured matrix
!&gt;
!&gt;                B = [ b(1) b(2) ... b(n) ]
!&gt;                    [       w            ]
!&gt;                    [           w        ]
!&gt;                    [              .     ]
!&gt;                    [                 w  ]
!&gt;
!&gt; op(A) = A or A**T, A**T denotes the transpose of
!&gt; matrix A.
!&gt;
!&gt; On input, X = [ c ].  On output, X = [ p ].
!&gt;               [ d ]                  [ q ]
!&gt;
!&gt; This subroutine is designed for the condition number estimation
!&gt; in routine STRSNA.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LTRAN</i></p>
<pre>!&gt;          LTRAN is LOGICAL
!&gt;          On entry, LTRAN specifies the option of conjugate transpose:
!&gt;             = .FALSE.,    op(T+i*B) = T+i*B,
!&gt;             = .TRUE.,     op(T+i*B) = (T+i*B)**T.
!&gt; </pre>
<p><i>LREAL</i></p>

<pre>!&gt;          LREAL is LOGICAL
!&gt;          On entry, LREAL specifies the input matrix structure:
!&gt;             = .FALSE.,    the input is complex
!&gt;             = .TRUE.,     the input is real
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the order of T+i*B. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          On entry, T contains a matrix in Schur canonical form.
!&gt;          If LREAL = .FALSE., then the first diagonal block of T must
!&gt;          be 1 by 1.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the matrix T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (N)
!&gt;          On entry, B contains the elements to form the matrix
!&gt;          B as described above.
!&gt;          If LREAL = .TRUE., B is not referenced.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL
!&gt;          On entry, W is the diagonal element of the matrix B.
!&gt;          If LREAL = .TRUE., W is not referenced.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          On exit, SCALE is the scale factor.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (2*N)
!&gt;          On entry, X contains the right hand side of the system.
!&gt;          On exit, X is overwritten by the solution.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          On exit, INFO is set to
!&gt;             0: successful exit.
!&gt;               1: the some diagonal 1 by 1 block has been perturbed by
!&gt;                  a small number SMIN to keep nonsingularity.
!&gt;               2: the some diagonal 2 by 2 block has been perturbed by
!&gt;                  a small number in SLALN2 to keep nonsingularity.
!&gt;          NOTE: In the interests of speed, this routine does not
!&gt;                check the inputs for errors.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
