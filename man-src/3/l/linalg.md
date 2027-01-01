---
title: "linalg(3)"
name: "linalg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linalg/"
description: "math::linearalgebra – Linear Algebra"
---

<p>math::linearalgebra – Linear Algebra</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require math::linearalgebra ?1.1.7?</p><p>::math::linearalgebra::mkVector ndim value</p><p>::math::linearalgebra::mkUnitVector ndim ndir</p><p>::math::linearalgebra::mkMatrix nrows ncols value</p><p>::math::linearalgebra::getrow matrix row ?imin? ?imax?</p><p>::math::linearalgebra::setrow matrix row newvalues ?imin? ?imax?</p><p>::math::linearalgebra::getcol matrix col ?imin? ?imax?</p><p>::math::linearalgebra::setcol matrix col newvalues ?imin? ?imax?</p><p>::math::linearalgebra::getelem matrix row col</p><p>::math::linearalgebra::setelem matrix row ?col? newvalue</p><p>::math::linearalgebra::swaprows matrix irow1 irow2 ?imin? ?imax?</p><p>::math::linearalgebra::swapcols matrix icol1 icol2 ?imin? ?imax?</p><p>::math::linearalgebra::show obj ?format? ?rowsep? ?colsep?</p><p>::math::linearalgebra::dim obj</p><p>::math::linearalgebra::shape obj</p><p>::math::linearalgebra::conforming type obj1 obj2</p><p>::math::linearalgebra::symmetric matrix ?eps?</p><p>::math::linearalgebra::norm vector type</p><p>::math::linearalgebra::norm_one vector</p><p>::math::linearalgebra::norm_two vector</p><p>::math::linearalgebra::norm_max vector ?index?</p><p>::math::linearalgebra::normMatrix matrix type</p><p>::math::linearalgebra::dotproduct vect1 vect2</p><p>::math::linearalgebra::unitLengthVector vector</p><p>::math::linearalgebra::normalizeStat mv</p><p>::math::linearalgebra::axpy scale mv1 mv2</p><p>::math::linearalgebra::add mv1 mv2</p><p>::math::linearalgebra::sub mv1 mv2</p><p>::math::linearalgebra::scale scale mv</p><p>::math::linearalgebra::rotate c s vect1 vect2</p><p>::math::linearalgebra::transpose matrix</p><p>::math::linearalgebra::matmul mv1 mv2</p><p>::math::linearalgebra::angle vect1 vect2</p><p>::math::linearalgebra::crossproduct vect1 vect2</p><p>::math::linearalgebra::matmul mv1 mv2</p><p>::math::linearalgebra::mkIdentity size</p><p>::math::linearalgebra::mkDiagonal diag</p><p>::math::linearalgebra::mkRandom size</p><p>::math::linearalgebra::mkTriangular size ?uplo? ?value?</p><p>::math::linearalgebra::mkHilbert size</p><p>::math::linearalgebra::mkDingdong size</p><p>::math::linearalgebra::mkOnes size</p><p>::math::linearalgebra::mkMoler size</p><p>::math::linearalgebra::mkFrank size</p><p>::math::linearalgebra::mkBorder size</p><p>::math::linearalgebra::mkWilkinsonW+ size</p><p>::math::linearalgebra::mkWilkinsonW- size</p><p>::math::linearalgebra::solveGauss matrix bvect</p><p>::math::linearalgebra::solvePGauss matrix bvect</p><p>::math::linearalgebra::solveTriangular matrix bvect ?uplo?</p><p>::math::linearalgebra::solveGaussBand matrix bvect</p><p>::math::linearalgebra::solveTriangularBand matrix bvect</p><p>::math::linearalgebra::determineSVD A eps</p><p>::math::linearalgebra::eigenvectorsSVD A eps</p><p>::math::linearalgebra::leastSquaresSVD A y qmin eps</p><p>::math::linearalgebra::choleski matrix</p><p>::math::linearalgebra::orthonormalizeColumns matrix</p><p>::math::linearalgebra::orthonormalizeRows matrix</p><p>::math::linearalgebra::dger matrix alpha x y ?scope?</p><p>::math::linearalgebra::dgetrf matrix</p><p>::math::linearalgebra::det matrix</p><p>::math::linearalgebra::largesteigen matrix tolerance maxiter</p><p>::math::linearalgebra::to_LA mv</p><p>::math::linearalgebra::from_LA mv</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package offers both low-level procedures and high-level algorithms to deal with linear algebra problems:</p>
<ul> <li>robust solution of linear equations or least squares problems</li> <li>determining eigenvectors and eigenvalues of symmetric matrices</li> <li>various decompositions of general matrices or matrices of a specific form</li> <li>(limited) support for matrices in band storage, a common type of sparse matrices</li>
</ul>
<p>It arose as a re-implementation of Hume's LA package and the desire to offer low-level procedures as found in the well-known BLAS library. Matrices are implemented as lists of lists rather linear lists with reserved elements, as in the original LA package, as it was found that such an implementation is actually faster.</p>
<p>It is advisable, however, to use the procedures that are offered, such as <i>setrow</i> and <i>getrow</i>, rather than rely on this representation explicitly: that way it is to switch to a possibly even faster compiled implementation that supports the same API.</p>
<p><i>Note:</i> When using this package in combination with Tk, there may be a naming conflict, as both this package and Tk define a command <i>scale</i>. See the <b>NAMING CONFLICT</b> section below.</p> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures (several exist as specialised procedures, see below):</p>
<p><i>Constructing matrices and vectors</i></p>
<dl> 
<dt><b>::math::linearalgebra::mkVector</b> <i>ndim</i> <i>value</i></dt> 
<dd>Create a vector with ndim elements, each with the value <i>value</i>.</dd>
</dl> <dl> 
<dt>integer <i>ndim</i></dt> 
<dd>Dimension of the vector (number of components)</dd> 
<dt>double <i>value</i></dt> 
<dd>Uniform value to be used (default: 0.0)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkUnitVector</b> <i>ndim</i> <i>ndir</i></dt> 
<dd>Create a unit vector in <i>ndim</i>-dimensional space, along the <i>ndir</i>-th direction.</dd>
</dl> <dl> 
<dt>integer <i>ndim</i></dt> 
<dd>Dimension of the vector (number of components)</dd> 
<dt>integer <i>ndir</i></dt> 
<dd>Direction (0, ..., ndim-1)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkMatrix</b> <i>nrows</i> <i>ncols</i> <i>value</i></dt> 
<dd>Create a matrix with <i>nrows</i> rows and <i>ncols</i> columns. All elements have the value <i>value</i>.</dd>
</dl> <dl> 
<dt>integer <i>nrows</i></dt> 
<dd>Number of rows</dd> 
<dt>integer <i>ncols</i></dt> 
<dd>Number of columns</dd> 
<dt>double <i>value</i></dt> 
<dd>Uniform value to be used (default: 0.0)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::getrow</b> <i>matrix</i> <i>row</i> ?imin? ?imax?</dt> 
<dd>Returns a single row of a matrix as a list</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix in question</dd> 
<dt>integer <i>row</i></dt> 
<dd>Index of the row to return</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Minimum index of the column (default: 0)</dd> 
<dt>integer <i>imax</i></dt> 
<dd>Maximum index of the column (default: ncols-1)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::setrow</b> <i>matrix</i> <i>row</i> <i>newvalues</i> ?imin? ?imax?</dt> 
<dd>Set a single row of a matrix to new values (this list must have the same number of elements as the number of <i>columns</i> in the matrix)</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd><i>name</i> of the matrix in question</dd> 
<dt>integer <i>row</i></dt> 
<dd>Index of the row to update</dd> 
<dt>list <i>newvalues</i></dt> 
<dd>List of new values for the row</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Minimum index of the column (default: 0)</dd> 
<dt>integer <i>imax</i></dt> 
<dd>Maximum index of the column (default: ncols-1)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::getcol</b> <i>matrix</i> <i>col</i> ?imin? ?imax?</dt> 
<dd>Returns a single column of a matrix as a list</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix in question</dd> 
<dt>integer <i>col</i></dt> 
<dd>Index of the column to return</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Minimum index of the row (default: 0)</dd> 
<dt>integer <i>imax</i></dt> 
<dd>Maximum index of the row (default: nrows-1)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::setcol</b> <i>matrix</i> <i>col</i> <i>newvalues</i> ?imin? ?imax?</dt> 
<dd>Set a single column of a matrix to new values (this list must have the same number of elements as the number of <i>rows</i> in the matrix)</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd><i>name</i> of the matrix in question</dd> 
<dt>integer <i>col</i></dt> 
<dd>Index of the column to update</dd> 
<dt>list <i>newvalues</i></dt> 
<dd>List of new values for the column</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Minimum index of the row (default: 0)</dd> 
<dt>integer <i>imax</i></dt> 
<dd>Maximum index of the row (default: nrows-1)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::getelem</b> <i>matrix</i> <i>row</i> <i>col</i></dt> 
<dd>Returns a single element of a matrix/vector</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix or vector in question</dd> 
<dt>integer <i>row</i></dt> 
<dd>Row of the element</dd> 
<dt>integer <i>col</i></dt> 
<dd>Column of the element (not present for vectors)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::setelem</b> <i>matrix</i> <i>row</i> ?col? <i>newvalue</i></dt> 
<dd>Set a single element of a matrix (or vector) to a new value</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd><i>name</i> of the matrix in question</dd> 
<dt>integer <i>row</i></dt> 
<dd>Row of the element</dd> 
<dt>integer <i>col</i></dt> 
<dd>Column of the element (not present for vectors)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::swaprows</b> <i>matrix</i> <i>irow1</i> <i>irow2</i> ?imin? ?imax?</dt> 
<dd>Swap two rows in a matrix completely or only a selected part</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd><i>name</i> of the matrix in question</dd> 
<dt>integer <i>irow1</i></dt> 
<dd>Index of first row</dd> 
<dt>integer <i>irow2</i></dt> 
<dd>Index of second row</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Minimum column index (default: 0)</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Maximum column index (default: ncols-1)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::swapcols</b> <i>matrix</i> <i>icol1</i> <i>icol2</i> ?imin? ?imax?</dt> 
<dd>Swap two columns in a matrix completely or only a selected part</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd><i>name</i> of the matrix in question</dd> 
<dt>integer <i>irow1</i></dt> 
<dd>Index of first column</dd> 
<dt>integer <i>irow2</i></dt> 
<dd>Index of second column</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Minimum row index (default: 0)</dd> 
<dt>integer <i>imin</i></dt> 
<dd>Maximum row index (default: nrows-1)</dd>
</dl> <p><i>Querying matrices and vectors</i></p>
<dl> 
<dt><b>::math::linearalgebra::show</b> <i>obj</i> ?format? ?rowsep? ?colsep?</dt> 
<dd>Return a string representing the vector or matrix, for easy printing. (There is currently no way to print fixed sets of columns)</dd>
</dl> <dl> 
<dt>list <i>obj</i></dt> 
<dd>Matrix or vector in question</dd> 
<dt>string <i>format</i></dt> 
<dd>Format for printing the numbers (default: %6.4f)</dd> 
<dt>string <i>rowsep</i></dt> 
<dd>String to use for separating rows (default: newline)</dd> 
<dt>string <i>colsep</i></dt> 
<dd>String to use for separating columns (default: space)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::dim</b> <i>obj</i></dt> 
<dd>Returns the number of dimensions for the object (either 0 for a scalar, 1 for a vector and 2 for a matrix)</dd>
</dl> <dl> 
<dt>any <i>obj</i></dt> 
<dd>Scalar, vector, or matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::shape</b> <i>obj</i></dt> 
<dd>Returns the number of elements in each dimension for the object (either an empty list for a scalar, a single number for a vector and a list of the number of rows and columns for a matrix)</dd>
</dl> <dl> 
<dt>any <i>obj</i></dt> 
<dd>Scalar, vector, or matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::conforming</b> <i>type</i> <i>obj1</i> <i>obj2</i></dt> 
<dd>Checks if two objects (vector or matrix) have conforming shapes, that is if they can be applied in an operation like addition or matrix multiplication.</dd>
</dl> <dl> 
<dt>string <i>type</i></dt> 
<dd>Type of check:</dd>
</dl> <ul> <li>&quot;shape&quot; - the two objects have the same shape (for all element-wise operations)</li> <li>&quot;rows&quot; - the two objects have the same number of rows (for use as A and b in a system of linear equations <i>Ax = b</i></li> <li>&quot;matmul&quot; - the first object has the same number of columns as the number of rows of the second object. Useful for matrix-matrix or matrix-vector multiplication.</li>
</ul> <dl> 
<dt>list <i>obj1</i></dt> 
<dd>First vector or matrix (left operand)</dd> 
<dt>list <i>obj2</i></dt> 
<dd>Second vector or matrix (right operand)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::symmetric</b> <i>matrix</i> ?eps?</dt> 
<dd>Checks if the given (square) matrix is symmetric. The argument eps is the tolerance.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix to be inspected</dd> 
<dt>float <i>eps</i></dt> 
<dd>Tolerance for determining approximate equality (defaults to 1.0e-8)</dd>
</dl> <p><i>Basic operations</i></p>
<dl> 
<dt><b>::math::linearalgebra::norm</b> <i>vector</i> <i>type</i></dt> 
<dd>Returns the norm of the given vector. The type argument can be: 1, 2, inf or max, respectively the sum of absolute values, the ordinary Euclidean norm or the max norm.</dd>
</dl> <dl> 
<dt>list <i>vector</i></dt> 
<dd>Vector, list of coefficients</dd> 
<dt>string <i>type</i></dt> 
<dd>Type of norm (default: 2, the Euclidean norm)</dd>
</dl> <dl> 
<dt><b>::math::linearalgebra::norm_one</b> <i>vector</i></dt> 
<dd>Returns the L1 norm of the given vector, the sum of absolute values</dd>
</dl> <dl> 
<dt>list <i>vector</i></dt> 
<dd>Vector, list of coefficients</dd>
</dl> <dl> 
<dt><b>::math::linearalgebra::norm_two</b> <i>vector</i></dt> 
<dd>Returns the L2 norm of the given vector, the ordinary Euclidean norm</dd>
</dl> <dl> 
<dt>list <i>vector</i></dt> 
<dd>Vector, list of coefficients</dd>
</dl> <dl> 
<dt><b>::math::linearalgebra::norm_max</b> <i>vector</i> ?index?</dt> 
<dd>Returns the Linf norm of the given vector, the maximum absolute coefficient</dd>
</dl> <dl> 
<dt>list <i>vector</i></dt> 
<dd>Vector, list of coefficients</dd> 
<dt>integer <i>index</i></dt> 
<dd>(optional) if non zero, returns a list made of the maximum value and the index where that maximum was found. if zero, returns the maximum value.</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::normMatrix</b> <i>matrix</i> <i>type</i></dt> 
<dd>Returns the norm of the given matrix. The type argument can be: 1, 2, inf or max, respectively the sum of absolute values, the ordinary Euclidean norm or the max norm.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix, list of row vectors</dd> 
<dt>string <i>type</i></dt> 
<dd>Type of norm (default: 2, the Euclidean norm)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::dotproduct</b> <i>vect1</i> <i>vect2</i></dt> 
<dd>Determine the inproduct or dot product of two vectors. These must have the same shape (number of dimensions)</dd>
</dl> <dl> 
<dt>list <i>vect1</i></dt> 
<dd>First vector, list of coefficients</dd> 
<dt>list <i>vect2</i></dt> 
<dd>Second vector, list of coefficients</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::unitLengthVector</b> <i>vector</i></dt> 
<dd>Return a vector in the same direction with length 1.</dd>
</dl> <dl> 
<dt>list <i>vector</i></dt> 
<dd>Vector to be normalized</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::normalizeStat</b> <i>mv</i></dt> 
<dd>Normalize the matrix or vector in a statistical sense: the mean of the elements of the columns of the result is zero and the standard deviation is 1.</dd>
</dl> <dl> 
<dt>list <i>mv</i></dt> 
<dd>Vector or matrix to be normalized in the above sense</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::axpy</b> <i>scale</i> <i>mv1</i> <i>mv2</i></dt> 
<dd>Return a vector or matrix that results from a &quot;daxpy&quot; operation, that is: compute a*x+y (a a scalar and x and y both vectors or matrices of the same shape) and return the result. <p>Specialised variants are: axpy_vect and axpy_mat (slightly faster, but no check on the arguments)</p> </dd>
</dl> <dl> 
<dt>double <i>scale</i></dt> 
<dd>The scale factor for the first vector/matrix (a)</dd> 
<dt>list <i>mv1</i></dt> 
<dd>First vector or matrix (x)</dd> 
<dt>list <i>mv2</i></dt> 
<dd>Second vector or matrix (y)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::add</b> <i>mv1</i> <i>mv2</i></dt> 
<dd>Return a vector or matrix that is the sum of the two arguments (x+y) <p>Specialised variants are: add_vect and add_mat (slightly faster, but no check on the arguments)</p> </dd>
</dl> <dl> 
<dt>list <i>mv1</i></dt> 
<dd>First vector or matrix (x)</dd> 
<dt>list <i>mv2</i></dt> 
<dd>Second vector or matrix (y)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::sub</b> <i>mv1</i> <i>mv2</i></dt> 
<dd>Return a vector or matrix that is the difference of the two arguments (x-y) <p>Specialised variants are: sub_vect and sub_mat (slightly faster, but no check on the arguments)</p> </dd>
</dl> <dl> 
<dt>list <i>mv1</i></dt> 
<dd>First vector or matrix (x)</dd> 
<dt>list <i>mv2</i></dt> 
<dd>Second vector or matrix (y)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::scale</b> <i>scale</i> <i>mv</i></dt> 
<dd>Scale a vector or matrix and return the result, that is: compute a*x. <p>Specialised variants are: scale_vect and scale_mat (slightly faster, but no check on the arguments)</p> </dd>
</dl> <dl> 
<dt>double <i>scale</i></dt> 
<dd>The scale factor for the vector/matrix (a)</dd> 
<dt>list <i>mv</i></dt> 
<dd>Vector or matrix (x)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::rotate</b> <i>c</i> <i>s</i> <i>vect1</i> <i>vect2</i></dt> 
<dd>Apply a planar rotation to two vectors and return the result as a list of two vectors: c*x-s*y and s*x+c*y. In algorithms you can often easily determine the cosine and sine of the angle, so it is more efficient to pass that information directly.</dd>
</dl> <dl> 
<dt>double <i>c</i></dt> 
<dd>The cosine of the angle</dd> 
<dt>double <i>s</i></dt> 
<dd>The sine of the angle</dd> 
<dt>list <i>vect1</i></dt> 
<dd>First vector (x)</dd> 
<dt>list <i>vect2</i></dt> 
<dd>Seocnd vector (x)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::transpose</b> <i>matrix</i></dt> 
<dd>Transpose a matrix</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix to be transposed</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::matmul</b> <i>mv1</i> <i>mv2</i></dt> 
<dd>Multiply a vector/matrix with another vector/matrix. The result is a matrix, if both x and y are matrices or both are vectors, in which case the &quot;outer product&quot; is computed. If one is a vector and the other is a matrix, then the result is a vector.</dd>
</dl> <dl> 
<dt>list <i>mv1</i></dt> 
<dd>First vector/matrix (x)</dd> 
<dt>list <i>mv2</i></dt> 
<dd>Second vector/matrix (y)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::angle</b> <i>vect1</i> <i>vect2</i></dt> 
<dd>Compute the angle between two vectors (in radians)</dd>
</dl> <dl> 
<dt>list <i>vect1</i></dt> 
<dd>First vector</dd> 
<dt>list <i>vect2</i></dt> 
<dd>Second vector</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::crossproduct</b> <i>vect1</i> <i>vect2</i></dt> 
<dd>Compute the cross product of two (three-dimensional) vectors</dd>
</dl> <dl> 
<dt>list <i>vect1</i></dt> 
<dd>First vector</dd> 
<dt>list <i>vect2</i></dt> 
<dd>Second vector</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::matmul</b> <i>mv1</i> <i>mv2</i></dt> 
<dd>Multiply a vector/matrix with another vector/matrix. The result is a matrix, if both x and y are matrices or both are vectors, in which case the &quot;outer product&quot; is computed. If one is a vector and the other is a matrix, then the result is a vector.</dd>
</dl> <dl> 
<dt>list <i>mv1</i></dt> 
<dd>First vector/matrix (x)</dd> 
<dt>list <i>mv2</i></dt> 
<dd>Second vector/matrix (y)</dd>
</dl> <p><i>Common matrices and test matrices</i></p>
<dl> 
<dt><b>::math::linearalgebra::mkIdentity</b> <i>size</i></dt> 
<dd>Create an identity matrix of dimension <i>size</i>.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkDiagonal</b> <i>diag</i></dt> 
<dd>Create a diagonal matrix whose diagonal elements are the elements of the vector <i>diag</i>.</dd>
</dl> <dl> 
<dt>list <i>diag</i></dt> 
<dd>Vector whose elements are used for the diagonal</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkRandom</b> <i>size</i></dt> 
<dd>Create a square matrix whose elements are uniformly distributed random numbers between 0 and 1 of dimension <i>size</i>.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkTriangular</b> <i>size</i> ?uplo? ?value?</dt> 
<dd>Create a triangular matrix with non-zero elements in the upper or lower part, depending on argument <i>uplo</i>.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd> 
<dt>string <i>uplo</i></dt> 
<dd>Fill the upper (U) or lower part (L)</dd> 
<dt>double <i>value</i></dt> 
<dd>Value to fill the matrix with</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkHilbert</b> <i>size</i></dt> 
<dd>Create a Hilbert matrix of dimension <i>size</i>. Hilbert matrices are very ill-conditioned with respect to eigenvalue/eigenvector problems. Therefore they are good candidates for testing the accuracy of algorithms and implementations.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkDingdong</b> <i>size</i></dt> 
<dd>Create a &quot;dingdong&quot; matrix of dimension <i>size</i>. Dingdong matrices are imprecisely represented, but have the property of being very stable in such algorithms as Gauss elimination.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkOnes</b> <i>size</i></dt> 
<dd>Create a square matrix of dimension <i>size</i> whose entries are all 1.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkMoler</b> <i>size</i></dt> 
<dd>Create a Moler matrix of size <i>size</i>. (Moler matrices have a very simple Choleski decomposition. It has one small eigenvalue and it can easily upset elimination methods for systems of linear equations.)</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkFrank</b> <i>size</i></dt> 
<dd>Create a Frank matrix of size <i>size</i>. (Frank matrices are fairly well-behaved matrices)</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkBorder</b> <i>size</i></dt> 
<dd>Create a bordered matrix of size <i>size</i>. (Bordered matrices have a very low rank and can upset certain specialised algorithms.)</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkWilkinsonW+</b> <i>size</i></dt> 
<dd>Create a Wilkinson W+ of size <i>size</i>. This kind of matrix has pairs of eigenvalues that are very close together. Usually the order (size) is odd.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::mkWilkinsonW-</b> <i>size</i></dt> 
<dd>Create a Wilkinson W- of size <i>size</i>. This kind of matrix has pairs of eigenvalues with opposite signs, when the order (size) is odd.</dd>
</dl> <dl> 
<dt>integer <i>size</i></dt> 
<dd>Dimension of the matrix</dd>
</dl> <p><i>Common algorithms</i></p>
<dl> 
<dt><b>::math::linearalgebra::solveGauss</b> <i>matrix</i> <i>bvect</i></dt> 
<dd>Solve a system of linear equations (Ax=b) using Gauss elimination. Returns the solution (x) as a vector or matrix of the same shape as bvect.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Square matrix (matrix A)</dd> 
<dt>list <i>bvect</i></dt> 
<dd>Vector or matrix whose columns are the individual b-vectors</dd>
</dl> <dl> 
<dt><b>::math::linearalgebra::solvePGauss</b> <i>matrix</i> <i>bvect</i></dt> 
<dd>Solve a system of linear equations (Ax=b) using Gauss elimination with partial pivoting. Returns the solution (x) as a vector or matrix of the same shape as bvect.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Square matrix (matrix A)</dd> 
<dt>list <i>bvect</i></dt> 
<dd>Vector or matrix whose columns are the individual b-vectors</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::solveTriangular</b> <i>matrix</i> <i>bvect</i> ?uplo?</dt> 
<dd>Solve a system of linear equations (Ax=b) by backward substitution. The matrix is supposed to be upper-triangular.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Lower or upper-triangular matrix (matrix A)</dd> 
<dt>list <i>bvect</i></dt> 
<dd>Vector or matrix whose columns are the individual b-vectors</dd> 
<dt>string <i>uplo</i></dt> 
<dd>Indicates whether the matrix is lower-triangular (L) or upper-triangular (U). Defaults to &quot;U&quot;.</dd>
</dl> <dl> 
<dt><b>::math::linearalgebra::solveGaussBand</b> <i>matrix</i> <i>bvect</i></dt> 
<dd>Solve a system of linear equations (Ax=b) using Gauss elimination, where the matrix is stored as a band matrix (<i>cf.</i> <b>STORAGE</b>). Returns the solution (x) as a vector or matrix of the same shape as bvect.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Square matrix (matrix A; in band form)</dd> 
<dt>list <i>bvect</i></dt> 
<dd>Vector or matrix whose columns are the individual b-vectors</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::solveTriangularBand</b> <i>matrix</i> <i>bvect</i></dt> 
<dd>Solve a system of linear equations (Ax=b) by backward substitution. The matrix is supposed to be upper-triangular and stored in band form.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Upper-triangular matrix (matrix A)</dd> 
<dt>list <i>bvect</i></dt> 
<dd>Vector or matrix whose columns are the individual b-vectors</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::determineSVD</b> <i>A</i> <i>eps</i></dt> 
<dd>Determines the Singular Value Decomposition of a matrix: A = U S Vtrans. Returns a list with the matrix U, the vector of singular values S and the matrix V.</dd>
</dl> <dl> 
<dt>list <i>A</i></dt> 
<dd>Matrix to be decomposed</dd> 
<dt>float <i>eps</i></dt> 
<dd>Tolerance (defaults to 2.3e-16)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::eigenvectorsSVD</b> <i>A</i> <i>eps</i></dt> 
<dd>Determines the eigenvectors and eigenvalues of a real <i>symmetric</i> matrix, using SVD. Returns a list with the matrix of normalized eigenvectors and their eigenvalues.</dd>
</dl> <dl> 
<dt>list <i>A</i></dt> 
<dd>Matrix whose eigenvalues must be determined</dd> 
<dt>float <i>eps</i></dt> 
<dd>Tolerance (defaults to 2.3e-16)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::leastSquaresSVD</b> <i>A</i> <i>y</i> <i>qmin</i> <i>eps</i></dt> 
<dd>Determines the solution to a least-sqaures problem Ax ~ y via singular value decomposition. The result is the vector x. <p>Note that if you add a column of 1s to the matrix, then this column will represent a constant like in: y = a*x1 + b*x2 + c. To force the intercept to be zero, simply leave it out.</p> </dd>
</dl> <dl> 
<dt>list <i>A</i></dt> 
<dd>Matrix of independent variables</dd> 
<dt>list <i>y</i></dt> 
<dd>List of observed values</dd> 
<dt>float <i>qmin</i></dt> 
<dd>Minimum singular value to be considered (defaults to 0.0)</dd> 
<dt>float <i>eps</i></dt> 
<dd>Tolerance (defaults to 2.3e-16)</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::choleski</b> <i>matrix</i></dt> 
<dd>Determine the Choleski decomposition of a symmetric positive semidefinite matrix (this condition is not checked!). The result is the lower-triangular matrix L such that L Lt = matrix.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix to be decomposed</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::orthonormalizeColumns</b> <i>matrix</i></dt> 
<dd>Use the modified Gram-Schmidt method to orthogonalize and normalize the <i>columns</i> of the given matrix and return the result.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix whose columns must be orthonormalized</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::orthonormalizeRows</b> <i>matrix</i></dt> 
<dd>Use the modified Gram-Schmidt method to orthogonalize and normalize the <i>rows</i> of the given matrix and return the result.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix whose rows must be orthonormalized</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::dger</b> <i>matrix</i> <i>alpha</i> <i>x</i> <i>y</i> ?scope?</dt> 
<dd>Perform the rank 1 operation A + alpha*x*y' inline (that is: the matrix A is adjusted). For convenience the new matrix is also returned as the result.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Matrix whose rows must be adjusted</dd> 
<dt>double <i>alpha</i></dt> 
<dd>Scale factor</dd> 
<dt>list <i>x</i></dt> 
<dd>A column vector</dd> 
<dt>list <i>y</i></dt> 
<dd>A column vector</dd> 
<dt>list <i>scope</i></dt> 
<dd>If not provided, the operation is performed on all rows/columns of A if provided, it is expected to be the list {imin imax jmin jmax} where:</dd>
</dl> <ul> <li><i>imin</i> Minimum row index</li> <li><i>imax</i> Maximum row index</li> <li><i>jmin</i> Minimum column index</li> <li><i>jmax</i> Maximum column index</li>
</ul> 
<dl> 
<dt><b>::math::linearalgebra::dgetrf</b> <i>matrix</i></dt> 
<dd>Computes an LU factorization of a general matrix, using partial, pivoting with row interchanges. Returns the permutation vector. <p>The factorization has the form</p> </dd>
</dl> <pre>   P * A = L * U
</pre> <dl> 
 
<dd>where P is a permutation matrix, L is lower triangular with unit diagonal elements, and U is upper triangular. Returns the permutation vector, as a list of length n-1. The last entry of the permutation is not stored, since it is implicitely known, with value n (the last row is not swapped with any other row). At index #i of the permutation is stored the index of the row #j which is swapped with row #i at step #i. That means that each index of the permutation gives the permutation at each step, not the cumulated permutation matrix, which is the product of permutations.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>On entry, the matrix to be factored. On exit, the factors L and U from the factorization P*A = L*U; the unit diagonal elements of L are not stored.</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::det</b> <i>matrix</i></dt> 
<dd>Returns the determinant of the given matrix, based on PA=LU decomposition, i.e. Gauss partial pivotal.</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Square matrix (matrix A)</dd> 
<dt>list <i>ipiv</i></dt> 
<dd>The pivots (optionnal). If the pivots are not provided, a PA=LU decomposition is performed. If the pivots are provided, we assume that it contains the pivots and that the matrix A contains the L and U factors, as provided by dgterf. b-vectors</dd>
</dl> 
<dl> 
<dt><b>::math::linearalgebra::largesteigen</b> <i>matrix</i> <i>tolerance</i> <i>maxiter</i></dt> 
<dd>Returns a list made of the largest eigenvalue (in magnitude) and associated eigenvector. Uses iterative Power Method as provided as algorithm #7.3.3 of Golub &amp; Van Loan. This algorithm is used here for a dense matrix (but is usually used for sparse matrices).</dd>
</dl> <dl> 
<dt>list <i>matrix</i></dt> 
<dd>Square matrix (matrix A)</dd> 
<dt>double <i>tolerance</i></dt> 
<dd>The relative tolerance of the eigenvalue (default:1.e-8).</dd> 
<dt>integer <i>maxiter</i></dt> 
<dd>The maximum number of iterations (default:10).</dd>
</dl> <p><i>Compability with the LA package</i> Two procedures are provided for compatibility with Hume's LA package:</p>
<dl> 
<dt><b>::math::linearalgebra::to_LA</b> <i>mv</i></dt> 
<dd>Transforms a vector or matrix into the format used by the original LA package.</dd>
</dl> <dl> 
<dt>list <i>mv</i></dt> 
<dd>Matrix or vector</dd>
</dl> <dl> 
<dt><b>::math::linearalgebra::from_LA</b> <i>mv</i></dt> 
<dd>Transforms a vector or matrix from the format used by the original LA package into the format used by the present implementation.</dd>
</dl> <dl> 
<dt>list <i>mv</i></dt> 
<dd>Matrix or vector as used by the LA package</dd>
</dl> <h2>STORAGE</h2>
<p>While most procedures assume that the matrices are given in full form, the procedures <i>solveGaussBand</i> and <i>solveTriangularBand</i> assume that the matrices are stored as <i>band matrices</i>. This common type of &quot;sparse&quot; matrices is related to ordinary matrices as follows:</p>
<ul> <li>&quot;A&quot; is a full-size matrix with N rows and M columns.</li> <li>&quot;B&quot; is a band matrix, with m upper and lower diagonals and n rows.</li> <li>&quot;B&quot; can be stored in an ordinary matrix of (2m+1) columns (one for each off-diagonal and the main diagonal) and n rows.</li> <li>Element i,j (i = -m,...,m; j =1,...,n) of &quot;B&quot; corresponds to element k,j of &quot;A&quot; where k = M+i-1 and M is at least (!) n, the number of rows in &quot;B&quot;.</li> <li>To set element (i,j) of matrix &quot;B&quot; use:</li>
</ul> <pre>    setelem B $j [expr {$N+$i-1}] $value
</pre> <p>(There is no convenience procedure for this yet)</p> <h2>REMARKS ON THE IMPLEMENTATION</h2>
<p>There is a difference between the original LA package by Hume and the current implementation. Whereas the LA package uses a linear list, the current package uses lists of lists to represent matrices. It turns out that with this representation, the algorithms are faster and easier to implement.</p>
<p>The LA package was used as a model and in fact the implementation of, for instance, the SVD algorithm was taken from that package. The set of procedures was expanded using ideas from the well-known BLAS library and some algorithms were updated from the second edition of J.C. Nash's book, Compact Numerical Methods for Computers, (Adam Hilger, 1990) that inspired the LA package.</p>
<p>Two procedures are provided to make the transition between the two implementations easier: <i>to_LA</i> and <i>from_LA</i>. They are described above.</p> <h2>TODO</h2>
<p>Odds and ends: the following algorithms have not been implemented yet:</p>
<ul> <li>determineQR</li> <li>certainlyPositive, diagonallyDominant</li>
</ul> <h2>NAMING CONFLICT</h2>
<p>If you load this package in a Tk-enabled shell like wish, then the command</p> <pre>namespace import ::math::linearalgebra</pre><p>results in an error message about &quot;scale&quot;. This is due to the fact that Tk defines all its commands in the global namespace. The solution is to import the linear algebra commands in a namespace that is not the global one:</p><pre>package require math::linearalgebra
namespace eval compute {
    namespace import ::math::linearalgebra::*
    ... use the linear algebra version of scale ...
}
</pre><p>To use Tk's scale command in that same namespace you can rename it:</p><pre>namespace eval compute {
    rename ::scale scaleTk
    scaleTk .scale ...
}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: linearalgebra</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>least squares, linear algebra, linear equations, math, matrices, matrix, vectors</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2008 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
Copyright (c) 2004 Ed Hume &lt;http://www.hume.com/contact.us.htm&gt;
Copyright (c) 2008 Michael Buadin &lt;relaxkmike@users.sourceforge.net&gt;
</pre>
