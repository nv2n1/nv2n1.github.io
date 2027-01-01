---
title: "larfb_gett(3)"
name: "larfb_gett"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larfb_gett/"
description: "larfb_gett – larfb_gett: step in ungtsqr_row"
---

<p>larfb_gett – larfb_gett: step in ungtsqr_row</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarfb_gett (ident, m, n, k, t, ldt, a, lda, b, ldb, work, ldwork) CLARFB_GETT subroutine dlarfb_gett (ident, m, n, k, t, ldt, a, lda, b, ldb, work, ldwork) DLARFB_GETT subroutine slarfb_gett (ident, m, n, k, t, ldt, a, lda, b, ldb, work, ldwork) SLARFB_GETT subroutine zlarfb_gett (ident, m, n, k, t, ldt, a, lda, b, ldb, work, ldwork) ZLARFB_GETT</p> <h2>Function Documentation</h2> <h3>subroutine clarfb_gett (character ident, integer m, integer n, integer k, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>CLARFB_GETT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARFB_GETT applies a complex Householder block reflector H from the
!&gt; left to a complex (K+M)-by-N   matrix
!&gt; composed of two block matrices: an upper trapezoidal K-by-N matrix A
!&gt; stored in the array A, and a rectangular M-by-(N-K) matrix B, stored
!&gt; in the array B. The block reflector H is stored in a compact
!&gt; WY-representation, where the elementary reflectors are in the
!&gt; arrays A, B and T. See Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDENT</i></p>
<pre>!&gt;          IDENT is CHARACTER*1
!&gt;          If IDENT = not 'I', or not 'i', then V1 is unit
!&gt;             lower-triangular and stored in the left K-by-K block of
!&gt;             the input matrix A,
!&gt;          If IDENT = 'I' or 'i', then  V1 is an identity matrix and
!&gt;             not stored.
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number or rows of the matrix A.
!&gt;          K is also order of the matrix T, i.e. the number of
!&gt;          elementary reflectors whose product defines the block
!&gt;          reflector. 0 &lt;= K &lt;= N.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,K)
!&gt;          The upper-triangular K-by-K matrix T in the representation
!&gt;          of the block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;           a) In the K-by-N upper-trapezoidal part A: input matrix A.
!&gt;           b) In the columns below the diagonal: columns of V1
!&gt;              (ones are not stored on the diagonal).
!&gt;
!&gt;          On exit:
!&gt;            A is overwritten by rectangular K-by-N product H*A.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;
!&gt;          On entry:
!&gt;            a) In the M-by-(N-K) right block: input matrix B.
!&gt;            b) In the M-by-N left block: columns of V2.
!&gt;
!&gt;          On exit:
!&gt;            B is overwritten by rectangular M-by-N product H*B.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array,
!&gt;          dimension (LDWORK,max(K,N-K))
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK. LDWORK&gt;=max(1,K).
!&gt;
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;    (1) Description of the Algebraic Operation.
!&gt;
!&gt;    The matrix A is a K-by-N matrix composed of two column block
!&gt;    matrices, A1, which is K-by-K, and A2, which is K-by-(N-K):
!&gt;    A = ( A1, A2 ).
!&gt;    The matrix B is an M-by-N matrix composed of two column block
!&gt;    matrices, B1, which is M-by-K, and B2, which is M-by-(N-K):
!&gt;    B = ( B1, B2 ).
!&gt;
!&gt;    Perform the operation:
!&gt;
!&gt;       ( A_out ) := H * ( A_in ) = ( I - V * T * V**H ) * ( A_in ) =
!&gt;       ( B_out )        ( B_in )                          ( B_in )
!&gt;                  = ( I - ( V1 ) * T * ( V1**H, V2**H ) ) * ( A_in )
!&gt;                          ( V2 )                            ( B_in )
!&gt;     On input:
!&gt;
!&gt;    a) ( A_in )  consists of two block columns:
!&gt;       ( B_in )
!&gt;
!&gt;       ( A_in ) = (( A1_in ) ( A2_in )) = (( A1_in ) ( A2_in ))
!&gt;       ( B_in )   (( B1_in ) ( B2_in ))   ((     0 ) ( B2_in )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       (  A1_in )  is a K-by-K upper-triangular matrix stored in the
!&gt;                   upper triangular part of the array A(1:K,1:K).
!&gt;       (  B1_in )  is an M-by-K rectangular ZERO matrix and not stored.
!&gt;
!&gt;       ( A2_in )  is a K-by-(N-K) rectangular matrix stored
!&gt;                  in the array A(1:K,K+1:N).
!&gt;       ( B2_in )  is an M-by-(N-K) rectangular matrix stored
!&gt;                  in the array B(1:M,K+1:N).
!&gt;
!&gt;    b) V = ( V1 )
!&gt;           ( V2 )
!&gt;
!&gt;       where:
!&gt;       1) if IDENT == 'I',V1 is a K-by-K identity matrix, not stored;
!&gt;       2) if IDENT != 'I',V1 is a K-by-K unit lower-triangular matrix,
!&gt;          stored in the lower-triangular part of the array
!&gt;          A(1:K,1:K) (ones are not stored),
!&gt;       and V2 is an M-by-K rectangular stored the array B(1:M,1:K),
!&gt;                 (because on input B1_in is a rectangular zero
!&gt;                  matrix that is not stored and the space is
!&gt;                  used to store V2).
!&gt;
!&gt;    c) T is a K-by-K upper-triangular matrix stored
!&gt;       in the array T(1:K,1:K).
!&gt;
!&gt;    On output:
!&gt;
!&gt;    a) ( A_out ) consists of two  block columns:
!&gt;       ( B_out )
!&gt;
!&gt;       ( A_out ) = (( A1_out ) ( A2_out ))
!&gt;       ( B_out )   (( B1_out ) ( B2_out )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       ( A1_out )  is a K-by-K square matrix, or a K-by-K
!&gt;                   upper-triangular matrix, if V1 is an
!&gt;                   identity matrix. AiOut is stored in
!&gt;                   the array A(1:K,1:K).
!&gt;       ( B1_out )  is an M-by-K rectangular matrix stored
!&gt;                   in the array B(1:M,K:N).
!&gt;
!&gt;       ( A2_out )  is a K-by-(N-K) rectangular matrix stored
!&gt;                   in the array A(1:K,K+1:N).
!&gt;       ( B2_out )  is an M-by-(N-K) rectangular matrix stored
!&gt;                   in the array B(1:M,K+1:N).
!&gt;
!&gt;
!&gt;    The operation above can be represented as the same operation
!&gt;    on each block column:
!&gt;
!&gt;       ( A1_out ) := H * ( A1_in ) = ( I - V * T * V**H ) * ( A1_in )
!&gt;       ( B1_out )        (     0 )                          (     0 )
!&gt;
!&gt;       ( A2_out ) := H * ( A2_in ) = ( I - V * T * V**H ) * ( A2_in )
!&gt;       ( B2_out )        ( B2_in )                          ( B2_in )
!&gt;
!&gt;    If IDENT != 'I':
!&gt;
!&gt;       The computation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T*(V1**H)*A1_in
!&gt;
!&gt;       B1_out: = - V2*T*(V1**H)*A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - V1*T*( (V1**H)*A2_in + (V2**H)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( (V1**H)*A2_in + (V2**H)*B2_in )
!&gt;
!&gt;    If IDENT == 'I':
!&gt;
!&gt;       The operation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T*A1_in
!&gt;
!&gt;       B1_out: = - V2*T*A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - T*( A2_in + (V2**H)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( A2_in + (V2**H)*B2_in )
!&gt;
!&gt;    (2) Description of the Algorithmic Computation.
!&gt;
!&gt;    In the first step, we compute column block 2, i.e. A2 and B2.
!&gt;    Here, we need to use the K-by-(N-K) rectangular workspace
!&gt;    matrix W2 that is of the same size as the matrix A2.
!&gt;    W2 is stored in the array WORK(1:K,1:(N-K)).
!&gt;
!&gt;    In the second step, we compute column block 1, i.e. A1 and B1.
!&gt;    Here, we need to use the K-by-K square workspace matrix W1
!&gt;    that is of the same size as the as the matrix A1.
!&gt;    W1 is stored in the array WORK(1:K,1:K).
!&gt;
!&gt;    NOTE: Hence, in this routine, we need the workspace array WORK
!&gt;    only of size WORK(1:K,1:max(K,N-K)) so it can hold both W2 from
!&gt;    the first step and W1 from the second step.
!&gt;
!&gt;    Case (A), when V1 is unit lower-triangular, i.e. IDENT != 'I',
!&gt;    more computations than in the Case (B).
!&gt;
!&gt;    if( IDENT != 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(2) W2: = (V1**H) * W2 = (unit_lower_tr_of_(A1)**H) * W2
!&gt;       col2_(3) W2: = W2 + (V2**H) * B2 = W2 + (B1**H) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(6) W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(2) W1: = (V1**H) * W1 = (unit_lower_tr_of_(A1)**H) * W1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;       col1_(6) square A1: = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Case (B), when V1 is an identity matrix, i.e. IDENT == 'I',
!&gt;    less computations than in the Case (A)
!&gt;
!&gt;    if( IDENT == 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(3) W2: = W2 + (V2**H) * B2 = W2 + (B1**H) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(6) upper-triangular_of_(A1): = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Combine these cases (A) and (B) together, this is the resulting
!&gt;    algorithm:
!&gt;
!&gt;    if ( N &gt; K ) then
!&gt;
!&gt;      (First Step - column block 2)
!&gt;
!&gt;      col2_(1)  W2: = A2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(2)  W2: = (V1**H) * W2
!&gt;                      = (unit_lower_tr_of_(A1)**H) * W2
!&gt;      end if
!&gt;      col2_(3)  W2: = W2 + (V2**H) * B2 = W2 + (B1**H) * B2]
!&gt;      col2_(4)  W2: = T * W2
!&gt;      col2_(5)  B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(6)    W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;      end if
!&gt;      col2_(7) A2: = A2 - W2
!&gt;
!&gt;    else
!&gt;
!&gt;    (Second Step - column block 1)
!&gt;
!&gt;      col1_(1) W1: = A1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(2) W1: = (V1**H) * W1
!&gt;                    = (unit_lower_tr_of_(A1)**H) * W1
!&gt;      end if
!&gt;      col1_(3) W1: = T * W1
!&gt;      col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;        col1_(6_a) below_diag_of_(A1): =  - below_diag_of_(W1)
!&gt;      end if
!&gt;      col1_(6_b) up_tr_of_(A1): = up_tr_of_(A1) - up_tr_of_(W1)
!&gt;
!&gt;    end if
!&gt;
!&gt; </pre> <h3>subroutine dlarfb_gett (character ident, integer m, integer n, integer k, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>DLARFB_GETT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARFB_GETT applies a real Householder block reflector H from the
!&gt; left to a real (K+M)-by-N   matrix
!&gt; composed of two block matrices: an upper trapezoidal K-by-N matrix A
!&gt; stored in the array A, and a rectangular M-by-(N-K) matrix B, stored
!&gt; in the array B. The block reflector H is stored in a compact
!&gt; WY-representation, where the elementary reflectors are in the
!&gt; arrays A, B and T. See Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDENT</i></p>
<pre>!&gt;          IDENT is CHARACTER*1
!&gt;          If IDENT = not 'I', or not 'i', then V1 is unit
!&gt;             lower-triangular and stored in the left K-by-K block of
!&gt;             the input matrix A,
!&gt;          If IDENT = 'I' or 'i', then  V1 is an identity matrix and
!&gt;             not stored.
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number or rows of the matrix A.
!&gt;          K is also order of the matrix T, i.e. the number of
!&gt;          elementary reflectors whose product defines the block
!&gt;          reflector. 0 &lt;= K &lt;= N.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,K)
!&gt;          The upper-triangular K-by-K matrix T in the representation
!&gt;          of the block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;           a) In the K-by-N upper-trapezoidal part A: input matrix A.
!&gt;           b) In the columns below the diagonal: columns of V1
!&gt;              (ones are not stored on the diagonal).
!&gt;
!&gt;          On exit:
!&gt;            A is overwritten by rectangular K-by-N product H*A.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;
!&gt;          On entry:
!&gt;            a) In the M-by-(N-K) right block: input matrix B.
!&gt;            b) In the M-by-N left block: columns of V2.
!&gt;
!&gt;          On exit:
!&gt;            B is overwritten by rectangular M-by-N product H*B.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array,
!&gt;          dimension (LDWORK,max(K,N-K))
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK. LDWORK&gt;=max(1,K).
!&gt;
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;    (1) Description of the Algebraic Operation.
!&gt;
!&gt;    The matrix A is a K-by-N matrix composed of two column block
!&gt;    matrices, A1, which is K-by-K, and A2, which is K-by-(N-K):
!&gt;    A = ( A1, A2 ).
!&gt;    The matrix B is an M-by-N matrix composed of two column block
!&gt;    matrices, B1, which is M-by-K, and B2, which is M-by-(N-K):
!&gt;    B = ( B1, B2 ).
!&gt;
!&gt;    Perform the operation:
!&gt;
!&gt;       ( A_out ) := H * ( A_in ) = ( I - V * T * V**T ) * ( A_in ) =
!&gt;       ( B_out )        ( B_in )                          ( B_in )
!&gt;                  = ( I - ( V1 ) * T * ( V1**T, V2**T ) ) * ( A_in )
!&gt;                          ( V2 )                            ( B_in )
!&gt;     On input:
!&gt;
!&gt;    a) ( A_in )  consists of two block columns:
!&gt;       ( B_in )
!&gt;
!&gt;       ( A_in ) = (( A1_in ) ( A2_in )) = (( A1_in ) ( A2_in ))
!&gt;       ( B_in )   (( B1_in ) ( B2_in ))   ((     0 ) ( B2_in )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       (  A1_in )  is a K-by-K upper-triangular matrix stored in the
!&gt;                   upper triangular part of the array A(1:K,1:K).
!&gt;       (  B1_in )  is an M-by-K rectangular ZERO matrix and not stored.
!&gt;
!&gt;       ( A2_in )  is a K-by-(N-K) rectangular matrix stored
!&gt;                  in the array A(1:K,K+1:N).
!&gt;       ( B2_in )  is an M-by-(N-K) rectangular matrix stored
!&gt;                  in the array B(1:M,K+1:N).
!&gt;
!&gt;    b) V = ( V1 )
!&gt;           ( V2 )
!&gt;
!&gt;       where:
!&gt;       1) if IDENT == 'I',V1 is a K-by-K identity matrix, not stored;
!&gt;       2) if IDENT != 'I',V1 is a K-by-K unit lower-triangular matrix,
!&gt;          stored in the lower-triangular part of the array
!&gt;          A(1:K,1:K) (ones are not stored),
!&gt;       and V2 is an M-by-K rectangular stored the array B(1:M,1:K),
!&gt;                 (because on input B1_in is a rectangular zero
!&gt;                  matrix that is not stored and the space is
!&gt;                  used to store V2).
!&gt;
!&gt;    c) T is a K-by-K upper-triangular matrix stored
!&gt;       in the array T(1:K,1:K).
!&gt;
!&gt;    On output:
!&gt;
!&gt;    a) ( A_out ) consists of two  block columns:
!&gt;       ( B_out )
!&gt;
!&gt;       ( A_out ) = (( A1_out ) ( A2_out ))
!&gt;       ( B_out )   (( B1_out ) ( B2_out )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       ( A1_out )  is a K-by-K square matrix, or a K-by-K
!&gt;                   upper-triangular matrix, if V1 is an
!&gt;                   identity matrix. AiOut is stored in
!&gt;                   the array A(1:K,1:K).
!&gt;       ( B1_out )  is an M-by-K rectangular matrix stored
!&gt;                   in the array B(1:M,K:N).
!&gt;
!&gt;       ( A2_out )  is a K-by-(N-K) rectangular matrix stored
!&gt;                   in the array A(1:K,K+1:N).
!&gt;       ( B2_out )  is an M-by-(N-K) rectangular matrix stored
!&gt;                   in the array B(1:M,K+1:N).
!&gt;
!&gt;
!&gt;    The operation above can be represented as the same operation
!&gt;    on each block column:
!&gt;
!&gt;       ( A1_out ) := H * ( A1_in ) = ( I - V * T * V**T ) * ( A1_in )
!&gt;       ( B1_out )        (     0 )                          (     0 )
!&gt;
!&gt;       ( A2_out ) := H * ( A2_in ) = ( I - V * T * V**T ) * ( A2_in )
!&gt;       ( B2_out )        ( B2_in )                          ( B2_in )
!&gt;
!&gt;    If IDENT != 'I':
!&gt;
!&gt;       The computation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T*(V1**T)*A1_in
!&gt;
!&gt;       B1_out: = - V2*T*(V1**T)*A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - V1*T*( (V1**T)*A2_in + (V2**T)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( (V1**T)*A2_in + (V2**T)*B2_in )
!&gt;
!&gt;    If IDENT == 'I':
!&gt;
!&gt;       The operation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T**A1_in
!&gt;
!&gt;       B1_out: = - V2*T**A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - T*( A2_in + (V2**T)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( A2_in + (V2**T)*B2_in )
!&gt;
!&gt;    (2) Description of the Algorithmic Computation.
!&gt;
!&gt;    In the first step, we compute column block 2, i.e. A2 and B2.
!&gt;    Here, we need to use the K-by-(N-K) rectangular workspace
!&gt;    matrix W2 that is of the same size as the matrix A2.
!&gt;    W2 is stored in the array WORK(1:K,1:(N-K)).
!&gt;
!&gt;    In the second step, we compute column block 1, i.e. A1 and B1.
!&gt;    Here, we need to use the K-by-K square workspace matrix W1
!&gt;    that is of the same size as the as the matrix A1.
!&gt;    W1 is stored in the array WORK(1:K,1:K).
!&gt;
!&gt;    NOTE: Hence, in this routine, we need the workspace array WORK
!&gt;    only of size WORK(1:K,1:max(K,N-K)) so it can hold both W2 from
!&gt;    the first step and W1 from the second step.
!&gt;
!&gt;    Case (A), when V1 is unit lower-triangular, i.e. IDENT != 'I',
!&gt;    more computations than in the Case (B).
!&gt;
!&gt;    if( IDENT != 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(2) W2: = (V1**T) * W2 = (unit_lower_tr_of_(A1)**T) * W2
!&gt;       col2_(3) W2: = W2 + (V2**T) * B2 = W2 + (B1**T) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(6) W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(2) W1: = (V1**T) * W1 = (unit_lower_tr_of_(A1)**T) * W1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;       col1_(6) square A1: = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Case (B), when V1 is an identity matrix, i.e. IDENT == 'I',
!&gt;    less computations than in the Case (A)
!&gt;
!&gt;    if( IDENT == 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(3) W2: = W2 + (V2**T) * B2 = W2 + (B1**T) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(6) upper-triangular_of_(A1): = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Combine these cases (A) and (B) together, this is the resulting
!&gt;    algorithm:
!&gt;
!&gt;    if ( N &gt; K ) then
!&gt;
!&gt;      (First Step - column block 2)
!&gt;
!&gt;      col2_(1)  W2: = A2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(2)  W2: = (V1**T) * W2
!&gt;                      = (unit_lower_tr_of_(A1)**T) * W2
!&gt;      end if
!&gt;      col2_(3)  W2: = W2 + (V2**T) * B2 = W2 + (B1**T) * B2]
!&gt;      col2_(4)  W2: = T * W2
!&gt;      col2_(5)  B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(6)    W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;      end if
!&gt;      col2_(7) A2: = A2 - W2
!&gt;
!&gt;    else
!&gt;
!&gt;    (Second Step - column block 1)
!&gt;
!&gt;      col1_(1) W1: = A1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(2) W1: = (V1**T) * W1
!&gt;                    = (unit_lower_tr_of_(A1)**T) * W1
!&gt;      end if
!&gt;      col1_(3) W1: = T * W1
!&gt;      col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;        col1_(6_a) below_diag_of_(A1): =  - below_diag_of_(W1)
!&gt;      end if
!&gt;      col1_(6_b) up_tr_of_(A1): = up_tr_of_(A1) - up_tr_of_(W1)
!&gt;
!&gt;    end if
!&gt;
!&gt; </pre> <h3>subroutine slarfb_gett (character ident, integer m, integer n, integer k, real, dimension( ldt, * ) t, integer ldt, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>SLARFB_GETT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARFB_GETT applies a real Householder block reflector H from the
!&gt; left to a real (K+M)-by-N   matrix
!&gt; composed of two block matrices: an upper trapezoidal K-by-N matrix A
!&gt; stored in the array A, and a rectangular M-by-(N-K) matrix B, stored
!&gt; in the array B. The block reflector H is stored in a compact
!&gt; WY-representation, where the elementary reflectors are in the
!&gt; arrays A, B and T. See Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDENT</i></p>
<pre>!&gt;          IDENT is CHARACTER*1
!&gt;          If IDENT = not 'I', or not 'i', then V1 is unit
!&gt;             lower-triangular and stored in the left K-by-K block of
!&gt;             the input matrix A,
!&gt;          If IDENT = 'I' or 'i', then  V1 is an identity matrix and
!&gt;             not stored.
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number or rows of the matrix A.
!&gt;          K is also order of the matrix T, i.e. the number of
!&gt;          elementary reflectors whose product defines the block
!&gt;          reflector. 0 &lt;= K &lt;= N.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,K)
!&gt;          The upper-triangular K-by-K matrix T in the representation
!&gt;          of the block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;           a) In the K-by-N upper-trapezoidal part A: input matrix A.
!&gt;           b) In the columns below the diagonal: columns of V1
!&gt;              (ones are not stored on the diagonal).
!&gt;
!&gt;          On exit:
!&gt;            A is overwritten by rectangular K-by-N product H*A.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;
!&gt;          On entry:
!&gt;            a) In the M-by-(N-K) right block: input matrix B.
!&gt;            b) In the M-by-N left block: columns of V2.
!&gt;
!&gt;          On exit:
!&gt;            B is overwritten by rectangular M-by-N product H*B.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array,
!&gt;          dimension (LDWORK,max(K,N-K))
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK. LDWORK&gt;=max(1,K).
!&gt;
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;    (1) Description of the Algebraic Operation.
!&gt;
!&gt;    The matrix A is a K-by-N matrix composed of two column block
!&gt;    matrices, A1, which is K-by-K, and A2, which is K-by-(N-K):
!&gt;    A = ( A1, A2 ).
!&gt;    The matrix B is an M-by-N matrix composed of two column block
!&gt;    matrices, B1, which is M-by-K, and B2, which is M-by-(N-K):
!&gt;    B = ( B1, B2 ).
!&gt;
!&gt;    Perform the operation:
!&gt;
!&gt;       ( A_out ) := H * ( A_in ) = ( I - V * T * V**T ) * ( A_in ) =
!&gt;       ( B_out )        ( B_in )                          ( B_in )
!&gt;                  = ( I - ( V1 ) * T * ( V1**T, V2**T ) ) * ( A_in )
!&gt;                          ( V2 )                            ( B_in )
!&gt;     On input:
!&gt;
!&gt;    a) ( A_in )  consists of two block columns:
!&gt;       ( B_in )
!&gt;
!&gt;       ( A_in ) = (( A1_in ) ( A2_in )) = (( A1_in ) ( A2_in ))
!&gt;       ( B_in )   (( B1_in ) ( B2_in ))   ((     0 ) ( B2_in )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       (  A1_in )  is a K-by-K upper-triangular matrix stored in the
!&gt;                   upper triangular part of the array A(1:K,1:K).
!&gt;       (  B1_in )  is an M-by-K rectangular ZERO matrix and not stored.
!&gt;
!&gt;       ( A2_in )  is a K-by-(N-K) rectangular matrix stored
!&gt;                  in the array A(1:K,K+1:N).
!&gt;       ( B2_in )  is an M-by-(N-K) rectangular matrix stored
!&gt;                  in the array B(1:M,K+1:N).
!&gt;
!&gt;    b) V = ( V1 )
!&gt;           ( V2 )
!&gt;
!&gt;       where:
!&gt;       1) if IDENT == 'I',V1 is a K-by-K identity matrix, not stored;
!&gt;       2) if IDENT != 'I',V1 is a K-by-K unit lower-triangular matrix,
!&gt;          stored in the lower-triangular part of the array
!&gt;          A(1:K,1:K) (ones are not stored),
!&gt;       and V2 is an M-by-K rectangular stored the array B(1:M,1:K),
!&gt;                 (because on input B1_in is a rectangular zero
!&gt;                  matrix that is not stored and the space is
!&gt;                  used to store V2).
!&gt;
!&gt;    c) T is a K-by-K upper-triangular matrix stored
!&gt;       in the array T(1:K,1:K).
!&gt;
!&gt;    On output:
!&gt;
!&gt;    a) ( A_out ) consists of two  block columns:
!&gt;       ( B_out )
!&gt;
!&gt;       ( A_out ) = (( A1_out ) ( A2_out ))
!&gt;       ( B_out )   (( B1_out ) ( B2_out )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       ( A1_out )  is a K-by-K square matrix, or a K-by-K
!&gt;                   upper-triangular matrix, if V1 is an
!&gt;                   identity matrix. AiOut is stored in
!&gt;                   the array A(1:K,1:K).
!&gt;       ( B1_out )  is an M-by-K rectangular matrix stored
!&gt;                   in the array B(1:M,K:N).
!&gt;
!&gt;       ( A2_out )  is a K-by-(N-K) rectangular matrix stored
!&gt;                   in the array A(1:K,K+1:N).
!&gt;       ( B2_out )  is an M-by-(N-K) rectangular matrix stored
!&gt;                   in the array B(1:M,K+1:N).
!&gt;
!&gt;
!&gt;    The operation above can be represented as the same operation
!&gt;    on each block column:
!&gt;
!&gt;       ( A1_out ) := H * ( A1_in ) = ( I - V * T * V**T ) * ( A1_in )
!&gt;       ( B1_out )        (     0 )                          (     0 )
!&gt;
!&gt;       ( A2_out ) := H * ( A2_in ) = ( I - V * T * V**T ) * ( A2_in )
!&gt;       ( B2_out )        ( B2_in )                          ( B2_in )
!&gt;
!&gt;    If IDENT != 'I':
!&gt;
!&gt;       The computation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T*(V1**T)*A1_in
!&gt;
!&gt;       B1_out: = - V2*T*(V1**T)*A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - V1*T*( (V1**T)*A2_in + (V2**T)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( (V1**T)*A2_in + (V2**T)*B2_in )
!&gt;
!&gt;    If IDENT == 'I':
!&gt;
!&gt;       The operation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T**A1_in
!&gt;
!&gt;       B1_out: = - V2*T**A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - T*( A2_in + (V2**T)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( A2_in + (V2**T)*B2_in )
!&gt;
!&gt;    (2) Description of the Algorithmic Computation.
!&gt;
!&gt;    In the first step, we compute column block 2, i.e. A2 and B2.
!&gt;    Here, we need to use the K-by-(N-K) rectangular workspace
!&gt;    matrix W2 that is of the same size as the matrix A2.
!&gt;    W2 is stored in the array WORK(1:K,1:(N-K)).
!&gt;
!&gt;    In the second step, we compute column block 1, i.e. A1 and B1.
!&gt;    Here, we need to use the K-by-K square workspace matrix W1
!&gt;    that is of the same size as the as the matrix A1.
!&gt;    W1 is stored in the array WORK(1:K,1:K).
!&gt;
!&gt;    NOTE: Hence, in this routine, we need the workspace array WORK
!&gt;    only of size WORK(1:K,1:max(K,N-K)) so it can hold both W2 from
!&gt;    the first step and W1 from the second step.
!&gt;
!&gt;    Case (A), when V1 is unit lower-triangular, i.e. IDENT != 'I',
!&gt;    more computations than in the Case (B).
!&gt;
!&gt;    if( IDENT != 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(2) W2: = (V1**T) * W2 = (unit_lower_tr_of_(A1)**T) * W2
!&gt;       col2_(3) W2: = W2 + (V2**T) * B2 = W2 + (B1**T) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(6) W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(2) W1: = (V1**T) * W1 = (unit_lower_tr_of_(A1)**T) * W1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;       col1_(6) square A1: = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Case (B), when V1 is an identity matrix, i.e. IDENT == 'I',
!&gt;    less computations than in the Case (A)
!&gt;
!&gt;    if( IDENT == 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(3) W2: = W2 + (V2**T) * B2 = W2 + (B1**T) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(6) upper-triangular_of_(A1): = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Combine these cases (A) and (B) together, this is the resulting
!&gt;    algorithm:
!&gt;
!&gt;    if ( N &gt; K ) then
!&gt;
!&gt;      (First Step - column block 2)
!&gt;
!&gt;      col2_(1)  W2: = A2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(2)  W2: = (V1**T) * W2
!&gt;                      = (unit_lower_tr_of_(A1)**T) * W2
!&gt;      end if
!&gt;      col2_(3)  W2: = W2 + (V2**T) * B2 = W2 + (B1**T) * B2]
!&gt;      col2_(4)  W2: = T * W2
!&gt;      col2_(5)  B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(6)    W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;      end if
!&gt;      col2_(7) A2: = A2 - W2
!&gt;
!&gt;    else
!&gt;
!&gt;    (Second Step - column block 1)
!&gt;
!&gt;      col1_(1) W1: = A1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(2) W1: = (V1**T) * W1
!&gt;                    = (unit_lower_tr_of_(A1)**T) * W1
!&gt;      end if
!&gt;      col1_(3) W1: = T * W1
!&gt;      col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;        col1_(6_a) below_diag_of_(A1): =  - below_diag_of_(W1)
!&gt;      end if
!&gt;      col1_(6_b) up_tr_of_(A1): = up_tr_of_(A1) - up_tr_of_(W1)
!&gt;
!&gt;    end if
!&gt;
!&gt; </pre> <h3>subroutine zlarfb_gett (character ident, integer m, integer n, integer k, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldwork, * ) work, integer ldwork)</h3>
<p><b>ZLARFB_GETT</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARFB_GETT applies a complex Householder block reflector H from the
!&gt; left to a complex (K+M)-by-N   matrix
!&gt; composed of two block matrices: an upper trapezoidal K-by-N matrix A
!&gt; stored in the array A, and a rectangular M-by-(N-K) matrix B, stored
!&gt; in the array B. The block reflector H is stored in a compact
!&gt; WY-representation, where the elementary reflectors are in the
!&gt; arrays A, B and T. See Further Details section.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDENT</i></p>
<pre>!&gt;          IDENT is CHARACTER*1
!&gt;          If IDENT = not 'I', or not 'i', then V1 is unit
!&gt;             lower-triangular and stored in the left K-by-K block of
!&gt;             the input matrix A,
!&gt;          If IDENT = 'I' or 'i', then  V1 is an identity matrix and
!&gt;             not stored.
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix B.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrices A and B.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The number or rows of the matrix A.
!&gt;          K is also order of the matrix T, i.e. the number of
!&gt;          elementary reflectors whose product defines the block
!&gt;          reflector. 0 &lt;= K &lt;= N.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,K)
!&gt;          The upper-triangular K-by-K matrix T in the representation
!&gt;          of the block reflector.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;           a) In the K-by-N upper-trapezoidal part A: input matrix A.
!&gt;           b) In the columns below the diagonal: columns of V1
!&gt;              (ones are not stored on the diagonal).
!&gt;
!&gt;          On exit:
!&gt;            A is overwritten by rectangular K-by-N product H*A.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,K).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;
!&gt;          On entry:
!&gt;            a) In the M-by-(N-K) right block: input matrix B.
!&gt;            b) In the M-by-N left block: columns of V2.
!&gt;
!&gt;          On exit:
!&gt;            B is overwritten by rectangular M-by-N product H*B.
!&gt;
!&gt;          See Further Details section.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array,
!&gt;          dimension (LDWORK,max(K,N-K))
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK. LDWORK&gt;=max(1,K).
!&gt;
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2020, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;    (1) Description of the Algebraic Operation.
!&gt;
!&gt;    The matrix A is a K-by-N matrix composed of two column block
!&gt;    matrices, A1, which is K-by-K, and A2, which is K-by-(N-K):
!&gt;    A = ( A1, A2 ).
!&gt;    The matrix B is an M-by-N matrix composed of two column block
!&gt;    matrices, B1, which is M-by-K, and B2, which is M-by-(N-K):
!&gt;    B = ( B1, B2 ).
!&gt;
!&gt;    Perform the operation:
!&gt;
!&gt;       ( A_out ) := H * ( A_in ) = ( I - V * T * V**H ) * ( A_in ) =
!&gt;       ( B_out )        ( B_in )                          ( B_in )
!&gt;                  = ( I - ( V1 ) * T * ( V1**H, V2**H ) ) * ( A_in )
!&gt;                          ( V2 )                            ( B_in )
!&gt;     On input:
!&gt;
!&gt;    a) ( A_in )  consists of two block columns:
!&gt;       ( B_in )
!&gt;
!&gt;       ( A_in ) = (( A1_in ) ( A2_in )) = (( A1_in ) ( A2_in ))
!&gt;       ( B_in )   (( B1_in ) ( B2_in ))   ((     0 ) ( B2_in )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       (  A1_in )  is a K-by-K upper-triangular matrix stored in the
!&gt;                   upper triangular part of the array A(1:K,1:K).
!&gt;       (  B1_in )  is an M-by-K rectangular ZERO matrix and not stored.
!&gt;
!&gt;       ( A2_in )  is a K-by-(N-K) rectangular matrix stored
!&gt;                  in the array A(1:K,K+1:N).
!&gt;       ( B2_in )  is an M-by-(N-K) rectangular matrix stored
!&gt;                  in the array B(1:M,K+1:N).
!&gt;
!&gt;    b) V = ( V1 )
!&gt;           ( V2 )
!&gt;
!&gt;       where:
!&gt;       1) if IDENT == 'I',V1 is a K-by-K identity matrix, not stored;
!&gt;       2) if IDENT != 'I',V1 is a K-by-K unit lower-triangular matrix,
!&gt;          stored in the lower-triangular part of the array
!&gt;          A(1:K,1:K) (ones are not stored),
!&gt;       and V2 is an M-by-K rectangular stored the array B(1:M,1:K),
!&gt;                 (because on input B1_in is a rectangular zero
!&gt;                  matrix that is not stored and the space is
!&gt;                  used to store V2).
!&gt;
!&gt;    c) T is a K-by-K upper-triangular matrix stored
!&gt;       in the array T(1:K,1:K).
!&gt;
!&gt;    On output:
!&gt;
!&gt;    a) ( A_out ) consists of two  block columns:
!&gt;       ( B_out )
!&gt;
!&gt;       ( A_out ) = (( A1_out ) ( A2_out ))
!&gt;       ( B_out )   (( B1_out ) ( B2_out )),
!&gt;
!&gt;       where the column blocks are:
!&gt;
!&gt;       ( A1_out )  is a K-by-K square matrix, or a K-by-K
!&gt;                   upper-triangular matrix, if V1 is an
!&gt;                   identity matrix. AiOut is stored in
!&gt;                   the array A(1:K,1:K).
!&gt;       ( B1_out )  is an M-by-K rectangular matrix stored
!&gt;                   in the array B(1:M,K:N).
!&gt;
!&gt;       ( A2_out )  is a K-by-(N-K) rectangular matrix stored
!&gt;                   in the array A(1:K,K+1:N).
!&gt;       ( B2_out )  is an M-by-(N-K) rectangular matrix stored
!&gt;                   in the array B(1:M,K+1:N).
!&gt;
!&gt;
!&gt;    The operation above can be represented as the same operation
!&gt;    on each block column:
!&gt;
!&gt;       ( A1_out ) := H * ( A1_in ) = ( I - V * T * V**H ) * ( A1_in )
!&gt;       ( B1_out )        (     0 )                          (     0 )
!&gt;
!&gt;       ( A2_out ) := H * ( A2_in ) = ( I - V * T * V**H ) * ( A2_in )
!&gt;       ( B2_out )        ( B2_in )                          ( B2_in )
!&gt;
!&gt;    If IDENT != 'I':
!&gt;
!&gt;       The computation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T*(V1**H)*A1_in
!&gt;
!&gt;       B1_out: = - V2*T*(V1**H)*A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - V1*T*( (V1**H)*A2_in + (V2**H)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( (V1**H)*A2_in + (V2**H)*B2_in )
!&gt;
!&gt;    If IDENT == 'I':
!&gt;
!&gt;       The operation for column block 1:
!&gt;
!&gt;       A1_out: = A1_in - V1*T*A1_in
!&gt;
!&gt;       B1_out: = - V2*T*A1_in
!&gt;
!&gt;       The computation for column block 2, which exists if N &gt; K:
!&gt;
!&gt;       A2_out: = A2_in - T*( A2_in + (V2**H)*B2_in )
!&gt;
!&gt;       B2_out: = B2_in - V2*T*( A2_in + (V2**H)*B2_in )
!&gt;
!&gt;    (2) Description of the Algorithmic Computation.
!&gt;
!&gt;    In the first step, we compute column block 2, i.e. A2 and B2.
!&gt;    Here, we need to use the K-by-(N-K) rectangular workspace
!&gt;    matrix W2 that is of the same size as the matrix A2.
!&gt;    W2 is stored in the array WORK(1:K,1:(N-K)).
!&gt;
!&gt;    In the second step, we compute column block 1, i.e. A1 and B1.
!&gt;    Here, we need to use the K-by-K square workspace matrix W1
!&gt;    that is of the same size as the as the matrix A1.
!&gt;    W1 is stored in the array WORK(1:K,1:K).
!&gt;
!&gt;    NOTE: Hence, in this routine, we need the workspace array WORK
!&gt;    only of size WORK(1:K,1:max(K,N-K)) so it can hold both W2 from
!&gt;    the first step and W1 from the second step.
!&gt;
!&gt;    Case (A), when V1 is unit lower-triangular, i.e. IDENT != 'I',
!&gt;    more computations than in the Case (B).
!&gt;
!&gt;    if( IDENT != 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(2) W2: = (V1**H) * W2 = (unit_lower_tr_of_(A1)**H) * W2
!&gt;       col2_(3) W2: = W2 + (V2**H) * B2 = W2 + (B1**H) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(6) W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(2) W1: = (V1**H) * W1 = (unit_lower_tr_of_(A1)**H) * W1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;       col1_(6) square A1: = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Case (B), when V1 is an identity matrix, i.e. IDENT == 'I',
!&gt;    less computations than in the Case (A)
!&gt;
!&gt;    if( IDENT == 'I' ) then
!&gt;     if ( N &gt; K ) then
!&gt;       (First Step - column block 2)
!&gt;       col2_(1) W2: = A2
!&gt;       col2_(3) W2: = W2 + (V2**H) * B2 = W2 + (B1**H) * B2
!&gt;       col2_(4) W2: = T * W2
!&gt;       col2_(5) B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;       col2_(7) A2: = A2 - W2
!&gt;     else
!&gt;       (Second Step - column block 1)
!&gt;       col1_(1) W1: = A1
!&gt;       col1_(3) W1: = T * W1
!&gt;       col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;       col1_(6) upper-triangular_of_(A1): = A1 - W1
!&gt;     end if
!&gt;    end if
!&gt;
!&gt;    Combine these cases (A) and (B) together, this is the resulting
!&gt;    algorithm:
!&gt;
!&gt;    if ( N &gt; K ) then
!&gt;
!&gt;      (First Step - column block 2)
!&gt;
!&gt;      col2_(1)  W2: = A2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(2)  W2: = (V1**H) * W2
!&gt;                      = (unit_lower_tr_of_(A1)**H) * W2
!&gt;      end if
!&gt;      col2_(3)  W2: = W2 + (V2**H) * B2 = W2 + (B1**H) * B2]
!&gt;      col2_(4)  W2: = T * W2
!&gt;      col2_(5)  B2: = B2 - V2 * W2 = B2 - B1 * W2
!&gt;      if( IDENT != 'I' ) then
!&gt;        col2_(6)    W2: = V1 * W2 = unit_lower_tr_of_(A1) * W2
!&gt;      end if
!&gt;      col2_(7) A2: = A2 - W2
!&gt;
!&gt;    else
!&gt;
!&gt;    (Second Step - column block 1)
!&gt;
!&gt;      col1_(1) W1: = A1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(2) W1: = (V1**H) * W1
!&gt;                    = (unit_lower_tr_of_(A1)**H) * W1
!&gt;      end if
!&gt;      col1_(3) W1: = T * W1
!&gt;      col1_(4) B1: = - V2 * W1 = - B1 * W1
!&gt;      if( IDENT != 'I' ) then
!&gt;        col1_(5) square W1: = V1 * W1 = unit_lower_tr_of_(A1) * W1
!&gt;        col1_(6_a) below_diag_of_(A1): =  - below_diag_of_(W1)
!&gt;      end if
!&gt;      col1_(6_b) up_tr_of_(A1): = up_tr_of_(A1) - up_tr_of_(W1)
!&gt;
!&gt;    end if
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
