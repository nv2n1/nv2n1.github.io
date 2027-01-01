---
title: "larzt(3)"
name: "larzt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larzt/"
description: "larzt – larzt: generate T matrix"
---

<p>larzt – larzt: generate T matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarzt (direct, storev, n, k, v, ldv, tau, t, ldt) CLARZT forms the triangular factor T of a block reflector H = I - vtvH. subroutine dlarzt (direct, storev, n, k, v, ldv, tau, t, ldt) DLARZT forms the triangular factor T of a block reflector H = I - vtvH. subroutine slarzt (direct, storev, n, k, v, ldv, tau, t, ldt) SLARZT forms the triangular factor T of a block reflector H = I - vtvH. subroutine zlarzt (direct, storev, n, k, v, ldv, tau, t, ldt) ZLARZT forms the triangular factor T of a block reflector H = I - vtvH.</p> <h2>Function Documentation</h2> <h3>subroutine clarzt (character direct, character storev, integer n, integer k, complex, dimension( ldv, * ) v, integer ldv, complex, dimension( * ) tau, complex, dimension( ldt, * ) t, integer ldt)</h3>
<p><b>CLARZT</b> forms the triangular factor T of a block reflector H = I - vtvH.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARZT forms the triangular factor T of a complex block reflector
!&gt; H of order &gt; n, which is defined as a product of k elementary
!&gt; reflectors.
!&gt;
!&gt; If DIRECT = 'F', H = H(1) H(2) . . . H(k) and T is upper triangular;
!&gt;
!&gt; If DIRECT = 'B', H = H(k) . . . H(2) H(1) and T is lower triangular.
!&gt;
!&gt; If STOREV = 'C', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th column of the array V, and
!&gt;
!&gt;    H  =  I - V * T * V**H
!&gt;
!&gt; If STOREV = 'R', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th row of the array V, and
!&gt;
!&gt;    H  =  I - V**H * T * V
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>DIRECT</i></p>
<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies the order in which the elementary reflectors are
!&gt;          multiplied to form the block reflector:
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Specifies how the vectors which define the elementary
!&gt;          reflectors are stored (see also Further Details):
!&gt;          = 'C': columnwise                        (not supported yet)
!&gt;          = 'R': rowwise
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the block reflector H. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the triangular factor T (= the number of
!&gt;          elementary reflectors). K &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension
!&gt;                               (LDV,K) if STOREV = 'C'
!&gt;                               (LDV,N) if STOREV = 'R'
!&gt;          The matrix V. See further details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= max(1,N); if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,K)
!&gt;          The k by k triangular factor T of the block reflector.
!&gt;          If DIRECT = 'F', T is upper triangular; if DIRECT = 'B', T is
!&gt;          lower triangular. The rest of the array is not used.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The elements equal to 1 are not stored; the corresponding
!&gt;  array elements are modified but restored on exit. The rest of the
!&gt;  array is not used.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;                                              ______V_____
!&gt;         ( v1 v2 v3 )                        /            \
!&gt;         ( v1 v2 v3 )                      ( v1 v1 v1 v1 v1 . . . . 1 )
!&gt;     V = ( v1 v2 v3 )                      ( v2 v2 v2 v2 v2 . . . 1   )
!&gt;         ( v1 v2 v3 )                      ( v3 v3 v3 v3 v3 . . 1     )
!&gt;         ( v1 v2 v3 )
!&gt;            .  .  .
!&gt;            .  .  .
!&gt;            1  .  .
!&gt;               1  .
!&gt;                  1
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;                                                        ______V_____
!&gt;            1                                          /            \
!&gt;            .  1                           ( 1 . . . . v1 v1 v1 v1 v1 )
!&gt;            .  .  1                        ( . 1 . . . v2 v2 v2 v2 v2 )
!&gt;            .  .  .                        ( . . 1 . . v3 v3 v3 v3 v3 )
!&gt;            .  .  .
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;     V = ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt; </pre> <h3>subroutine dlarzt (character direct, character storev, integer n, integer k, double precision, dimension( ldv, * ) v, integer ldv, double precision, dimension( * ) tau, double precision, dimension( ldt, * ) t, integer ldt)</h3>
<p><b>DLARZT</b> forms the triangular factor T of a block reflector H = I - vtvH.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARZT forms the triangular factor T of a real block reflector
!&gt; H of order &gt; n, which is defined as a product of k elementary
!&gt; reflectors.
!&gt;
!&gt; If DIRECT = 'F', H = H(1) H(2) . . . H(k) and T is upper triangular;
!&gt;
!&gt; If DIRECT = 'B', H = H(k) . . . H(2) H(1) and T is lower triangular.
!&gt;
!&gt; If STOREV = 'C', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th column of the array V, and
!&gt;
!&gt;    H  =  I - V * T * V**T
!&gt;
!&gt; If STOREV = 'R', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th row of the array V, and
!&gt;
!&gt;    H  =  I - V**T * T * V
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>DIRECT</i></p>
<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies the order in which the elementary reflectors are
!&gt;          multiplied to form the block reflector:
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Specifies how the vectors which define the elementary
!&gt;          reflectors are stored (see also Further Details):
!&gt;          = 'C': columnwise                        (not supported yet)
!&gt;          = 'R': rowwise
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the block reflector H. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the triangular factor T (= the number of
!&gt;          elementary reflectors). K &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension
!&gt;                               (LDV,K) if STOREV = 'C'
!&gt;                               (LDV,N) if STOREV = 'R'
!&gt;          The matrix V. See further details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= max(1,N); if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,K)
!&gt;          The k by k triangular factor T of the block reflector.
!&gt;          If DIRECT = 'F', T is upper triangular; if DIRECT = 'B', T is
!&gt;          lower triangular. The rest of the array is not used.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The elements equal to 1 are not stored; the corresponding
!&gt;  array elements are modified but restored on exit. The rest of the
!&gt;  array is not used.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;                                              ______V_____
!&gt;         ( v1 v2 v3 )                        /            \
!&gt;         ( v1 v2 v3 )                      ( v1 v1 v1 v1 v1 . . . . 1 )
!&gt;     V = ( v1 v2 v3 )                      ( v2 v2 v2 v2 v2 . . . 1   )
!&gt;         ( v1 v2 v3 )                      ( v3 v3 v3 v3 v3 . . 1     )
!&gt;         ( v1 v2 v3 )
!&gt;            .  .  .
!&gt;            .  .  .
!&gt;            1  .  .
!&gt;               1  .
!&gt;                  1
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;                                                        ______V_____
!&gt;            1                                          /            \
!&gt;            .  1                           ( 1 . . . . v1 v1 v1 v1 v1 )
!&gt;            .  .  1                        ( . 1 . . . v2 v2 v2 v2 v2 )
!&gt;            .  .  .                        ( . . 1 . . v3 v3 v3 v3 v3 )
!&gt;            .  .  .
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;     V = ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt; </pre> <h3>subroutine slarzt (character direct, character storev, integer n, integer k, real, dimension( ldv, * ) v, integer ldv, real, dimension( * ) tau, real, dimension( ldt, * ) t, integer ldt)</h3>
<p><b>SLARZT</b> forms the triangular factor T of a block reflector H = I - vtvH.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARZT forms the triangular factor T of a real block reflector
!&gt; H of order &gt; n, which is defined as a product of k elementary
!&gt; reflectors.
!&gt;
!&gt; If DIRECT = 'F', H = H(1) H(2) . . . H(k) and T is upper triangular;
!&gt;
!&gt; If DIRECT = 'B', H = H(k) . . . H(2) H(1) and T is lower triangular.
!&gt;
!&gt; If STOREV = 'C', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th column of the array V, and
!&gt;
!&gt;    H  =  I - V * T * V**T
!&gt;
!&gt; If STOREV = 'R', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th row of the array V, and
!&gt;
!&gt;    H  =  I - V**T * T * V
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>DIRECT</i></p>
<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies the order in which the elementary reflectors are
!&gt;          multiplied to form the block reflector:
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Specifies how the vectors which define the elementary
!&gt;          reflectors are stored (see also Further Details):
!&gt;          = 'C': columnwise                        (not supported yet)
!&gt;          = 'R': rowwise
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the block reflector H. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the triangular factor T (= the number of
!&gt;          elementary reflectors). K &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension
!&gt;                               (LDV,K) if STOREV = 'C'
!&gt;                               (LDV,N) if STOREV = 'R'
!&gt;          The matrix V. See further details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= max(1,N); if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,K)
!&gt;          The k by k triangular factor T of the block reflector.
!&gt;          If DIRECT = 'F', T is upper triangular; if DIRECT = 'B', T is
!&gt;          lower triangular. The rest of the array is not used.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The elements equal to 1 are not stored; the corresponding
!&gt;  array elements are modified but restored on exit. The rest of the
!&gt;  array is not used.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;                                              ______V_____
!&gt;         ( v1 v2 v3 )                        /            \
!&gt;         ( v1 v2 v3 )                      ( v1 v1 v1 v1 v1 . . . . 1 )
!&gt;     V = ( v1 v2 v3 )                      ( v2 v2 v2 v2 v2 . . . 1   )
!&gt;         ( v1 v2 v3 )                      ( v3 v3 v3 v3 v3 . . 1     )
!&gt;         ( v1 v2 v3 )
!&gt;            .  .  .
!&gt;            .  .  .
!&gt;            1  .  .
!&gt;               1  .
!&gt;                  1
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;                                                        ______V_____
!&gt;            1                                          /            \
!&gt;            .  1                           ( 1 . . . . v1 v1 v1 v1 v1 )
!&gt;            .  .  1                        ( . 1 . . . v2 v2 v2 v2 v2 )
!&gt;            .  .  .                        ( . . 1 . . v3 v3 v3 v3 v3 )
!&gt;            .  .  .
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;     V = ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt; </pre> <h3>subroutine zlarzt (character direct, character storev, integer n, integer k, complex*16, dimension( ldv, * ) v, integer ldv, complex*16, dimension( * ) tau, complex*16, dimension( ldt, * ) t, integer ldt)</h3>
<p><b>ZLARZT</b> forms the triangular factor T of a block reflector H = I - vtvH.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARZT forms the triangular factor T of a complex block reflector
!&gt; H of order &gt; n, which is defined as a product of k elementary
!&gt; reflectors.
!&gt;
!&gt; If DIRECT = 'F', H = H(1) H(2) . . . H(k) and T is upper triangular;
!&gt;
!&gt; If DIRECT = 'B', H = H(k) . . . H(2) H(1) and T is lower triangular.
!&gt;
!&gt; If STOREV = 'C', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th column of the array V, and
!&gt;
!&gt;    H  =  I - V * T * V**H
!&gt;
!&gt; If STOREV = 'R', the vector which defines the elementary reflector
!&gt; H(i) is stored in the i-th row of the array V, and
!&gt;
!&gt;    H  =  I - V**H * T * V
!&gt;
!&gt; Currently, only STOREV = 'R' and DIRECT = 'B' are supported.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>DIRECT</i></p>
<pre>!&gt;          DIRECT is CHARACTER*1
!&gt;          Specifies the order in which the elementary reflectors are
!&gt;          multiplied to form the block reflector:
!&gt;          = 'F': H = H(1) H(2) . . . H(k) (Forward, not supported yet)
!&gt;          = 'B': H = H(k) . . . H(2) H(1) (Backward)
!&gt; </pre>
<p><i>STOREV</i></p>

<pre>!&gt;          STOREV is CHARACTER*1
!&gt;          Specifies how the vectors which define the elementary
!&gt;          reflectors are stored (see also Further Details):
!&gt;          = 'C': columnwise                        (not supported yet)
!&gt;          = 'R': rowwise
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the block reflector H. N &gt;= 0.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;          The order of the triangular factor T (= the number of
!&gt;          elementary reflectors). K &gt;= 1.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension
!&gt;                               (LDV,K) if STOREV = 'C'
!&gt;                               (LDV,N) if STOREV = 'R'
!&gt;          The matrix V. See further details.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V.
!&gt;          If STOREV = 'C', LDV &gt;= max(1,N); if STOREV = 'R', LDV &gt;= K.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (K)
!&gt;          TAU(i) must contain the scalar factor of the elementary
!&gt;          reflector H(i).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,K)
!&gt;          The k by k triangular factor T of the block reflector.
!&gt;          If DIRECT = 'F', T is upper triangular; if DIRECT = 'B', T is
!&gt;          lower triangular. The rest of the array is not used.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= K.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The shape of the matrix V and the storage of the vectors which define
!&gt;  the H(i) is best illustrated by the following example with n = 5 and
!&gt;  k = 3. The elements equal to 1 are not stored; the corresponding
!&gt;  array elements are modified but restored on exit. The rest of the
!&gt;  array is not used.
!&gt;
!&gt;  DIRECT = 'F' and STOREV = 'C':         DIRECT = 'F' and STOREV = 'R':
!&gt;
!&gt;                                              ______V_____
!&gt;         ( v1 v2 v3 )                        /            \
!&gt;         ( v1 v2 v3 )                      ( v1 v1 v1 v1 v1 . . . . 1 )
!&gt;     V = ( v1 v2 v3 )                      ( v2 v2 v2 v2 v2 . . . 1   )
!&gt;         ( v1 v2 v3 )                      ( v3 v3 v3 v3 v3 . . 1     )
!&gt;         ( v1 v2 v3 )
!&gt;            .  .  .
!&gt;            .  .  .
!&gt;            1  .  .
!&gt;               1  .
!&gt;                  1
!&gt;
!&gt;  DIRECT = 'B' and STOREV = 'C':         DIRECT = 'B' and STOREV = 'R':
!&gt;
!&gt;                                                        ______V_____
!&gt;            1                                          /            \
!&gt;            .  1                           ( 1 . . . . v1 v1 v1 v1 v1 )
!&gt;            .  .  1                        ( . 1 . . . v2 v2 v2 v2 v2 )
!&gt;            .  .  .                        ( . . 1 . . v3 v3 v3 v3 v3 )
!&gt;            .  .  .
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;     V = ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt;         ( v1 v2 v3 )
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
