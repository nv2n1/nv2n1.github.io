---
title: "lascl(3)"
name: "lascl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lascl/"
description: "lascl – lascl: scale matrix"
---

<p>lascl – lascl: scale matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clascl (type, kl, ku, cfrom, cto, m, n, a, lda, info) CLASCL multiplies a general rectangular matrix by a real scalar defined as cto/cfrom. subroutine dlascl (type, kl, ku, cfrom, cto, m, n, a, lda, info) DLASCL multiplies a general rectangular matrix by a real scalar defined as cto/cfrom. subroutine slascl (type, kl, ku, cfrom, cto, m, n, a, lda, info) SLASCL multiplies a general rectangular matrix by a real scalar defined as cto/cfrom. subroutine zlascl (type, kl, ku, cfrom, cto, m, n, a, lda, info) ZLASCL multiplies a general rectangular matrix by a real scalar defined as cto/cfrom.</p> <h2>Function Documentation</h2> <h3>subroutine clascl (character type, integer kl, integer ku, real cfrom, real cto, integer m, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CLASCL</b> multiplies a general rectangular matrix by a real scalar defined as cto/cfrom.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASCL multiplies the M by N complex matrix A by the real scalar
!&gt; CTO/CFROM.  This is done without over/underflow as long as the final
!&gt; result CTO*A(I,J)/CFROM does not over/underflow. TYPE specifies that
!&gt; A may be full, upper triangular, lower triangular, upper Hessenberg,
!&gt; or banded.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TYPE</i></p>
<pre>!&gt;          TYPE is CHARACTER*1
!&gt;          TYPE indices the storage type of the input matrix.
!&gt;          = 'G':  A is a full matrix.
!&gt;          = 'L':  A is a lower triangular matrix.
!&gt;          = 'U':  A is an upper triangular matrix.
!&gt;          = 'H':  A is an upper Hessenberg matrix.
!&gt;          = 'B':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the lower
!&gt;                  half stored.
!&gt;          = 'Q':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the upper
!&gt;                  half stored.
!&gt;          = 'Z':  A is a band matrix with lower bandwidth KL and upper
!&gt;                  bandwidth KU. See CGBTRF for storage details.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The lower bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The upper bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>CFROM</i></p>

<pre>!&gt;          CFROM is REAL
!&gt; </pre>
<p><i>CTO</i></p>

<pre>!&gt;          CTO is REAL
!&gt;
!&gt;          The matrix A is multiplied by CTO/CFROM. A(I,J) is computed
!&gt;          without over/underflow if the final result CTO*A(I,J)/CFROM
!&gt;          can be represented without over/underflow.  CFROM must be
!&gt;          nonzero.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The matrix to be multiplied by CTO/CFROM.  See TYPE for the
!&gt;          storage type.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If TYPE = 'G', 'L', 'U', 'H', LDA &gt;= max(1,M);
!&gt;             TYPE = 'B', LDA &gt;= KL+1;
!&gt;             TYPE = 'Q', LDA &gt;= KU+1;
!&gt;             TYPE = 'Z', LDA &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          0  - successful exit
!&gt;          &lt;0 - if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlascl (character type, integer kl, integer ku, double precision cfrom, double precision cto, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DLASCL</b> multiplies a general rectangular matrix by a real scalar defined as cto/cfrom.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASCL multiplies the M by N real matrix A by the real scalar
!&gt; CTO/CFROM.  This is done without over/underflow as long as the final
!&gt; result CTO*A(I,J)/CFROM does not over/underflow. TYPE specifies that
!&gt; A may be full, upper triangular, lower triangular, upper Hessenberg,
!&gt; or banded.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TYPE</i></p>
<pre>!&gt;          TYPE is CHARACTER*1
!&gt;          TYPE indices the storage type of the input matrix.
!&gt;          = 'G':  A is a full matrix.
!&gt;          = 'L':  A is a lower triangular matrix.
!&gt;          = 'U':  A is an upper triangular matrix.
!&gt;          = 'H':  A is an upper Hessenberg matrix.
!&gt;          = 'B':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the lower
!&gt;                  half stored.
!&gt;          = 'Q':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the upper
!&gt;                  half stored.
!&gt;          = 'Z':  A is a band matrix with lower bandwidth KL and upper
!&gt;                  bandwidth KU. See DGBTRF for storage details.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The lower bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The upper bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>CFROM</i></p>

<pre>!&gt;          CFROM is DOUBLE PRECISION
!&gt; </pre>
<p><i>CTO</i></p>

<pre>!&gt;          CTO is DOUBLE PRECISION
!&gt;
!&gt;          The matrix A is multiplied by CTO/CFROM. A(I,J) is computed
!&gt;          without over/underflow if the final result CTO*A(I,J)/CFROM
!&gt;          can be represented without over/underflow.  CFROM must be
!&gt;          nonzero.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The matrix to be multiplied by CTO/CFROM.  See TYPE for the
!&gt;          storage type.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If TYPE = 'G', 'L', 'U', 'H', LDA &gt;= max(1,M);
!&gt;             TYPE = 'B', LDA &gt;= KL+1;
!&gt;             TYPE = 'Q', LDA &gt;= KU+1;
!&gt;             TYPE = 'Z', LDA &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          0  - successful exit
!&gt;          &lt;0 - if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slascl (character type, integer kl, integer ku, real cfrom, real cto, integer m, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>SLASCL</b> multiplies a general rectangular matrix by a real scalar defined as cto/cfrom.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASCL multiplies the M by N real matrix A by the real scalar
!&gt; CTO/CFROM.  This is done without over/underflow as long as the final
!&gt; result CTO*A(I,J)/CFROM does not over/underflow. TYPE specifies that
!&gt; A may be full, upper triangular, lower triangular, upper Hessenberg,
!&gt; or banded.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TYPE</i></p>
<pre>!&gt;          TYPE is CHARACTER*1
!&gt;          TYPE indices the storage type of the input matrix.
!&gt;          = 'G':  A is a full matrix.
!&gt;          = 'L':  A is a lower triangular matrix.
!&gt;          = 'U':  A is an upper triangular matrix.
!&gt;          = 'H':  A is an upper Hessenberg matrix.
!&gt;          = 'B':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the lower
!&gt;                  half stored.
!&gt;          = 'Q':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the upper
!&gt;                  half stored.
!&gt;          = 'Z':  A is a band matrix with lower bandwidth KL and upper
!&gt;                  bandwidth KU. See SGBTRF for storage details.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The lower bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The upper bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>CFROM</i></p>

<pre>!&gt;          CFROM is REAL
!&gt; </pre>
<p><i>CTO</i></p>

<pre>!&gt;          CTO is REAL
!&gt;
!&gt;          The matrix A is multiplied by CTO/CFROM. A(I,J) is computed
!&gt;          without over/underflow if the final result CTO*A(I,J)/CFROM
!&gt;          can be represented without over/underflow.  CFROM must be
!&gt;          nonzero.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The matrix to be multiplied by CTO/CFROM.  See TYPE for the
!&gt;          storage type.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If TYPE = 'G', 'L', 'U', 'H', LDA &gt;= max(1,M);
!&gt;             TYPE = 'B', LDA &gt;= KL+1;
!&gt;             TYPE = 'Q', LDA &gt;= KU+1;
!&gt;             TYPE = 'Z', LDA &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          0  - successful exit
!&gt;          &lt;0 - if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlascl (character type, integer kl, integer ku, double precision cfrom, double precision cto, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZLASCL</b> multiplies a general rectangular matrix by a real scalar defined as cto/cfrom.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASCL multiplies the M by N complex matrix A by the real scalar
!&gt; CTO/CFROM.  This is done without over/underflow as long as the final
!&gt; result CTO*A(I,J)/CFROM does not over/underflow. TYPE specifies that
!&gt; A may be full, upper triangular, lower triangular, upper Hessenberg,
!&gt; or banded.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TYPE</i></p>
<pre>!&gt;          TYPE is CHARACTER*1
!&gt;          TYPE indices the storage type of the input matrix.
!&gt;          = 'G':  A is a full matrix.
!&gt;          = 'L':  A is a lower triangular matrix.
!&gt;          = 'U':  A is an upper triangular matrix.
!&gt;          = 'H':  A is an upper Hessenberg matrix.
!&gt;          = 'B':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the lower
!&gt;                  half stored.
!&gt;          = 'Q':  A is a symmetric band matrix with lower bandwidth KL
!&gt;                  and upper bandwidth KU and with the only the upper
!&gt;                  half stored.
!&gt;          = 'Z':  A is a band matrix with lower bandwidth KL and upper
!&gt;                  bandwidth KU. See ZGBTRF for storage details.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;          The lower bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;          The upper bandwidth of A.  Referenced only if TYPE = 'B',
!&gt;          'Q' or 'Z'.
!&gt; </pre>
<p><i>CFROM</i></p>

<pre>!&gt;          CFROM is DOUBLE PRECISION
!&gt; </pre>
<p><i>CTO</i></p>

<pre>!&gt;          CTO is DOUBLE PRECISION
!&gt;
!&gt;          The matrix A is multiplied by CTO/CFROM. A(I,J) is computed
!&gt;          without over/underflow if the final result CTO*A(I,J)/CFROM
!&gt;          can be represented without over/underflow.  CFROM must be
!&gt;          nonzero.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The matrix to be multiplied by CTO/CFROM.  See TYPE for the
!&gt;          storage type.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.
!&gt;          If TYPE = 'G', 'L', 'U', 'H', LDA &gt;= max(1,M);
!&gt;             TYPE = 'B', LDA &gt;= KL+1;
!&gt;             TYPE = 'Q', LDA &gt;= KU+1;
!&gt;             TYPE = 'Z', LDA &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          0  - successful exit
!&gt;          &lt;0 - if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
