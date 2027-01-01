---
title: "LinAlgebra(3)"
name: "linalgebra"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linalgebra/"
description: "vpIdentity3, vpIdentity4, vpNormalize3, vpMatrixVectorMult4, vpMatrixMult4, vpCrossProduct, vpSolveSystem4, vpSetVector3, vpSetVector4 – linear algebra routines"
---

<p>vpIdentity3, vpIdentity4, vpNormalize3, vpMatrixVectorMult4, vpMatrixMult4, vpCrossProduct, vpSolveSystem4, vpSetVector3, vpSetVector4 – linear algebra routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>void</p><pre><code>vpIdentity3(m_dst)</code></pre><dl> 
 
<dd>vpMatrix3 <i>m_dst;</i>  </dd>
</dl><p>void</p><pre><code>vpIdentity4(m_dst)</code></pre><dl> 
 
<dd>vpMatrix4 <i>m_dst;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpNormalize3(v_src1)</code></pre><dl> 
 
<dd>vpVector3 <i>v_src1;</i>  </dd>
</dl><p>void</p><pre><code>vpMatrixVectorMult4(v_dst, m_src1, v_src1)</code></pre><dl> 
 
<dd>vpVector4 <i>v_dst;</i></dd> 
 
<dd>vpMatrix4 <i>m_src1;</i></dd> 
 
<dd>vpVector4 <i>v_src1;</i>  </dd>
</dl><p>void</p><pre><code>vpMatrixMult4(m_dst, m_src1, m_src2)</code></pre><dl> 
 
<dd>vpVector4 <i>m_dst, m_src1, m_src2;</i>  </dd>
</dl><p>void</p><pre><code>vpCrossProduct(v_dst, v_src1, v_src2)</code></pre><dl> 
 
<dd>vpVector3 <i>v_dst, v_src1, v_src2;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpSolveSystem4(m_src1, b, count)</code></pre><dl> 
 
<dd>vpMatrix4 <i>m_src1;</i></dd> 
 
<dd>vpVector4 <i>b[];</i></dd> 
 
<dd>int <i>count;</i>  </dd>
</dl><p>void</p><pre><code>vpSetVector3(v_dst, x, y, z)</code></pre><dl> 
 
<dd>vpVector3 <i>v_dst;</i></dd> 
 
<dd>double <i>x, y, z;</i>  </dd>
</dl><p>void</p><pre><code>vpSetVector4(v_dst, x, y, z, w)</code></pre><dl> 
 
<dd>vpVector4 <i>v_dst;</i></dd> 
 
<dd>double <i>x, y, z, w;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>m_src1, m_src2, m_dst</i></dt> 
<dd>Source and destination matrices.</dd> 
<dt><i>v_src1, v_src2, v_dst</i></dt> 
<dd>Source and destination vectors.</dd> 
<dt><i>b</i></dt> 
<dd>Array of right-hand-side vectors.</dd> 
<dt><i>count</i></dt> 
<dd>Number of right-hand-side vectors.</dd> 
<dt><i>x, y, z, w</i></dt> 
<dd>Vector components.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These routines form a simple linear algebra package used internally by VolPack. The routines are also available as utility routines for use by the application.</p>
<p><b>vpIdentity3</b> assigns the identity matrix to a 3-by-3 matrix.</p>
<p><b>vpIdentity4</b> assigns the identity matrix to a 4-by-4 matrix.</p>
<p><b>vpNormalize3</b> normalizes a 3-element vector (so the magnitude is 1.0). The result overwrites the source vector.</p>
<p><b>vpMatrixVectorMult4</b> multiplies a 4-by-4 matrix by a 4-element column vector and stores the result in the destination vector <i>(v_dst = m . v_src)</i>.</p>
<p><b>vpMatrixMult4</b> multiplies two 4-by-4 matrices and stores the result in the destination matrix <i>(m_dst = m_src1 . m_src2)</i>.</p>
<p><b>vpCrossProduct</b> computes the cross product of two 3-element vectors and stores the result in the destination vector <i>(v_dst =</i> <i>v_src1 x v_src2)</i>.</p>
<p><b>vpSolveSystem4</b> solves the linear system <i>m . x = b</i> for each right-hand-side vector in the <i>b</i> array. The solution vectors overwrite the vectors in the <i>b</i> array. The solution is computed using Gauss-Jordan elimination with partial pivoting and implicit scaling.</p>
<p><b>vpSetVector3</b> initializes the components of a 3-element vector <i>(v_dst = [x, y, z]).</i> It is a macro.</p>
<p><b>vpSetVector4</b> initializes the components of a 4-element vector <i>(v_dst = [x, y, z, w]).</i> It is a macro.</p> <h2>ERRORS</h2>
<p><b>vpNormalize3</b> and <b>vpSolveSystem4</b> normally return VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_SINGULAR</dt> 
<dd>The vector is a 0 vector (<b>vpNormalize3</b> only), or the matrix is singular (<b>vpSolveSystem4</b> only).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3)</p>
