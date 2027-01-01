---
title: "PDL::Core(3)"
name: "pdl-core"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-core/"
description: "PDL::Core – fundamental PDL functionality and vectorization/broadcasting"
---

<p>PDL::Core – fundamental PDL functionality and vectorization/broadcasting</p> <h2>DESCRIPTION</h2>
<p>Methods and functions for type conversions, PDL creation, type conversion, broadcasting etc.</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Core;             # Normal routines
 use PDL::Core ':Internal'; # Hairy routines</code></pre><h2>VECTORIZATION/BROADCASTING: METHOD AND NOMENCLATURE</h2>
<p>PDL provides vectorized operations via a built-in engine. Vectorization in PDL is called &quot;broadcasting&quot; (formerly, up to 2.074, &quot;threading&quot;). The broadcasting engine implements simple rules for each operation.</p>
<p>Each PDL object has a &quot;shape&quot; that is a generalized N-dimensional rectangle defined by a &quot;dim list&quot; of sizes in an arbitrary set of dimensions. A PDL with shape 2x3 has 6 elements and is said to be two-dimensional, or may be referred to as a 2x3-PDL. The dimensions are indexed numerically starting at 0, so a 2x3-PDL has a dimension 0 (or &quot;dim 0&quot;) with size 2 and a 1 dimension (or &quot;dim 1&quot;) with size 3.</p>
<p>PDL generalizes *all* mathematical operations with the notion of &quot;active dims&quot;: each operator has zero or more active dims that are used in carrying out the operation. Simple scalar operations like scalar multiplication ('*') have 0 active dims. More complicated operators can have more active dims. For example, matrix multiplication ('x') has 2 active dims. Additional dims are automatically vectorized across -- e.g. multiplying a 2x5-PDL with a 2x5-PDL requires 10 simple multiplication operations, and yields a 2x5-PDL result.</p> <h3>Broadcasting rules</h3>
<p>In any PDL expression, the active dims appropriate for each operator are used starting at the 0 dim and working forward through the dim list of each object. All additional dims after the active dims are &quot;broadcast dims&quot;. The broadcast dims do not have to agree exactly: they are coerced to agree according to simple rules:</p>
<ul> <li>Null PDLs match any dim list (see below).</li> <li>Dims with sizes other than 1 must all agree in size.</li> <li>Dims of size 1 are silently repeated as necessary except for &quot;[phys]&quot; PDLs.</li> <li>Missing dims are expanded appropriately.</li>
</ul>
<p>A size-1 dim for &quot;[phys]&quot; PDLs causes an exception if the dim is used in another parameter and has a size greater than 1.</p>
<p>The &quot;size 1&quot; rule implements &quot;generalized scalar&quot; operation, by analogy to scalar multiplication. The &quot;missing dims&quot; rule acknowledges the ambiguity between a missing dim and a dim of size 1.</p> <h3>Null PDLs</h3>
<p>PDLs on the left-hand side of assignment can have the special value &quot;Null&quot;. A null PDL has no dim list and no set size; its shape is determined by the computed shape of the expression being assigned to it. Null PDLs contain no values and can only be assigned to. When assigned to (e.g. via the &quot;.=&quot; operator), they cease to be null PDLs.</p>
<p>To create a null PDL, use &quot;PDL-&gt;null()&quot;.</p> <h3>Empty PDLs</h3>
<p>PDLs can represent the empty set using &quot;structured Empty&quot; variables. An empty PDL is not a null PDL.</p>
<p>Any dim of a PDL can be set explicitly to size 0. If so, the PDL contains zero values (because the total number of values is the product of all the sizes in the PDL's shape or dimlist).</p>
<p>Scalar PDLs are zero-dimensional and have no entries in the dim list, so they cannot be empty. 1-D and higher PDLs can be empty. Empty PDLs are useful for set operations, and are most commonly encountered in the output from selection operators such as which and whichND. Not all empty PDLs have the same broadcasting properties -- e.g. a 2x0-PDL represents a collection of 2-vectors that happens to contain no elements, while a simple 0-PDL represents a collection of scalar values (that also happens to contain no elements).</p>
<p>Note that 0 dims are not adjustable via the broadcasting rules -- a dim with size 0 can only match a corresponding dim of size 0 or 1.</p> <h3>Broadcast rules and assignments</h3>
<p>Versions of PDL through 2.4.10 have some irregularity with broadcasting and assignments. Currently the broadcasting engine performs a full expansion of both sides of the computed assignment operator &quot;.=&quot; (which assigns values to a pre-existing PDL). This leads to counter-intuitive behavior in some cases:</p>
<dl> 
<dt>•</dt> 
<dd>Empty PDLs and generalized scalars <p>Generalized scalars (PDLs with a dim of size 1) can match any size in the corresponding dim, including 0. Thus,</p>  <pre>    $x = ones(2,0);
    $y = sequence(2,1);
    $c = $x * $y;
    print $c;
    </pre> <p>prints &quot;Empty[2,0]&quot;.</p> <p>This behavior is counterintuitive but desirable, and will be preserved in future versions of PDL.</p> </dd>
</dl> <h2>VARIABLES</h2>
<p>These are important variables of <b>global</b> scope and are placed in the PDL namespace.</p>
<p><i>$PDL::debug</i><i></i></p>

<p>When true, PDL debugging information is printed.</p>
<p><i>$PDL::verbose</i><i></i></p>

<p>When true, PDL functions provide chatty information.</p>
<p><i>$PDL::use_commas</i><i></i></p>

<p>Whether to insert commas when printing pdls</p>
<p><i>$PDL::floatformat</i><i>, </i><i>$PDL::doubleformat</i><i>, </i><i>$PDL::indxformat</i><i></i></p>

<p>The default print format for floats, doubles, and indx values, respectively. The default default values are:</p>
<pre>  $PDL::floatformat  = &quot;%7g&quot;;
  $PDL::doubleformat = &quot;%10.8g&quot;;
  $PDL::indxformat   = &quot;%12d&quot;;
</pre> <p><i>$PDL::infoformat</i><i></i></p>

<p>The default format for &quot;info&quot;. The default value is:</p>
<pre>  $PDL::infoformat = &quot;%C: %T %D&quot;;
</pre> <p><i>$PDL::undefval</i><i></i></p>

<p>The value to use instead of &quot;undef&quot; when creating pdls. If is &quot;undef&quot;, 0 will be used.</p>
<p><i>$PDL::toolongtoprint</i><i></i></p>

<p>The maximal size pdls to print (defaults to 10000 elements)</p> <h2>FUNCTIONS</h2> <h3>barf</h3>
<p>Standard error reporting routine for PDL.</p>
<p>barf() is the routine PDL modules should call to report errors. This is because barf() will report the error as coming from the correct line in the module user's script rather than in the PDL module.</p>
<p>For now, barf just calls <b>Carp::confess()</b></p>
<p>Remember barf() is your friend. *Use* it!</p>
<p>At the perl level:</p>

<pre> barf(&quot;User has too low an IQ!&quot;);
</pre>
<p>In C or XS code:</p>

<pre> barf(&quot;You have made %d errors&quot;, count);
</pre>
<p>Note: this is one of the few functions ALWAYS exported by PDL::Core</p> <h3>pdl</h3>
<p>PDL constructor - creates new ndarray from perl scalars/arrays, ndarrays, and strings</p>

<pre> $double_pdl = pdl(SCALAR|ARRAY REFERENCE|ARRAY|STRING);  # default type
 $type_pdl   = pdl(PDL::Type,SCALAR|ARRAY REFERENCE|ARRAY|STRING);
</pre>

<pre> $x = pdl [1..10];                    # 1D array of doubles
 $x = pdl ([1..10]);                  # 1D array
 $x = pdl (1,2,3,4);                  # Ditto
 $y = pdl [[1,2,3],[4,5,6]];          # 2D 3x2 array
 $y = pdl &quot;[[1,2,3],[4,5,6]]&quot;;        # Ditto (slower)
 $y = pdl &quot;[1 2 3; 4 5 6]&quot;;           # Ditto
 $y = pdl q[1 2 3; 4 5 6];            # Ditto, using the q quote operator
 $y = pdl &quot;1 2 3; 4 5 6&quot;;             # Ditto, less obvious, but still works
 $y = pdl 42                          # 0-dimensional scalar
 $c = pdl $x;                         # Make a new copy
 $u = pdl ushort(), 42                # 0-dimensional ushort scalar
 $y = pdl(byte(),[[1,2,3],[4,5,6]]);  # 2D byte ndarray
 $n = pdl indx(), [1..5];             # 1D array of indx values
 $n = pdl indx, [1..5];               # ... can leave off parens
 $n = indx( [1..5] );                 # ... still the same!
 $n = pdl cdouble, 2, 3;              # native complex numbers, zero imaginary
 use Math::Complex qw(cplx);
 $n = pdl cdouble, 2, cplx(2, 1));    # explicit type
 $n = pdl 2, cplx(2, 1);              # default cdouble if Math::Complex obj
 $x = pdl([[1,2,3],[4,5,6]]);         # 2D
 $x = pdl([1,2,3],[4,5,6]);           # 2D
</pre>
<p>Note the last two are equivalent - a list is automatically converted to a list reference for syntactic convenience. i.e. you can omit the outer &quot;[]&quot;</p>
<p>You can mix and match arrays, array refs, and PDLs in your argument list, and &quot;pdl&quot; will sort them out. You get back a PDL whose last (slowest running) dim runs across the top level of the list you hand in, and whose first (fastest running) dim runs across the deepest level that you supply.</p>
<p>At the moment, you cannot mix and match those arguments with string arguments, though we can't imagine a situation in which you would really want to do that.</p>
<p>The string version of pdl also allows you to use the strings &quot;bad&quot;, &quot;inf&quot;, and &quot;nan&quot;, and it will insert the values that you mean (and set the bad flag if you use &quot;bad&quot;). You can mix and match case, though you shouldn't. Here are some examples:</p>

<pre> $bad = pdl q[1 2 3 bad 5 6];  # Set fourth element to the bad value
 $bad = pdl q[1 2 3 BAD 5 6];  # ditto
 $bad = pdl q[1 2 inf bad 5];  # now third element is IEEE infinite value
 $bad = pdl q[nan 2 inf -inf]; # first value is IEEE nan value
</pre>
<p>The default constructor uses IEEE double-precision floating point numbers. You can use other types, but you will get a warning if you try to use &quot;nan&quot; with integer types (it will be replaced with the &quot;bad&quot; value) and you will get a fatal error if you try to use &quot;inf&quot;.</p>
<p>Throwing a PDL into the mix has the same effect as throwing in a list ref:</p>

<pre>  pdl(pdl(1,2),[3,4])
</pre>
<p>is the same as</p>

<pre>  pdl([1,2],[3,4]).
</pre>
<p>All of the dimensions in the list are &quot;padded-out&quot; with undefval to meet the widest dim in the list, so (e.g.)</p>

<pre>  $x = pdl([[1,2,3],[2]])
</pre>
<p>gives you the same answer as</p>

<pre>  $x = pdl([[1,2,3],[2,undef,undef]]);
</pre>
<p>If your PDL module has bad values compiled into it (see PDL::Bad), you can pass BAD values into the constructor within pre-existing PDLs. The BAD values are automatically kept BAD and propagated correctly.</p>
<p>pdl() is a functional synonym for the 'new' constructor, e.g.:</p>

<pre> $x = PDL-&gt;new([1..10]);
</pre>
<p>In order to control how undefs are handled in converting from perl lists to PDLs, one can set the variable $PDL::undefval. For example:</p>

<pre> $foo = [[1,2,undef],[undef,3,4]];
 $PDL::undefval = -999;
 $f = pdl $foo;
 print $f
 [
  [   1    2 -999]
  [-999    3    4]
 ]
</pre>
<p>$PDL::undefval defaults to zero.</p>
<p>As a final note, if you include an Empty PDL in the list of objects to construct into a PDL, it is kept as a placeholder pane -- so if you feed in (say) 7 objects, you get a size of 7 in the 0th dim of the output PDL. The placeholder panes are completely padded out. But if you feed in only a single Empty PDL, you get back the Empty PDL (no padding).</p> <h3>empty</h3>
<p>Returns an empty ndarray, with a single zero-length dimension. Only available as a function, not a method.</p>

<pre> $x = empty; # defaults to lowest type so it can always be promoted up
 $x = empty(float);
</pre> <h3>null</h3>
<p>Returns a 'null' ndarray. It is an error to pass one of these as an input to a function.</p>

<pre> $x = null;
</pre>
<p>null() has a special meaning to PDL::PP. It is used to flag a special kind of empty ndarray, which can grow to appropriate dimensions to store a result (as opposed to storing a result in an existing ndarray).</p>

<pre> pdl&gt; sumover sequence(10,10), $ans=null;p $ans
 [45 145 245 345 445 545 645 745 845 945]
</pre> <h3>nullcreate</h3>
<p>Returns a 'null' ndarray.</p>

<pre> $x = PDL-&gt;nullcreate($arg)
</pre>
<p>This is an routine used by many of the broadcasting primitives (i.e. sumover, minimum, etc.) to generate a null ndarray for the function's output that will behave properly for derived (or subclassed) PDL objects.</p>
<p>For the above usage: If $arg is a PDL, or a derived PDL, then &quot;$arg-&gt;null&quot; is returned. If $arg is a scalar (i.e. a zero-dimensional PDL) then &quot;PDL-&gt;null&quot; is returned.</p>

<pre> PDL::Derived-&gt;nullcreate(10)
   returns PDL::Derived-&gt;null.
 PDL-&gt;nullcreate($pdlderived)
   returns $pdlderived-&gt;null.
</pre> <h3>nelem</h3>
<p>Return the number of elements in an ndarray</p>

<pre> $n = nelem($ndarray); $n = $ndarray-&gt;nelem;
</pre>

<pre> $mean = sum($data)/nelem($data);
</pre> <h3>dims</h3>
<p>Return ndarray dimensions as a perl list</p>

<pre> @dims = $ndarray-&gt;dims;  @dims = dims($ndarray);
</pre>

<pre> pdl&gt; p @tmp = dims zeroes 10,3,22
 10 3 22
</pre>
<p>See also &quot;shape&quot; which returns an ndarray instead.</p> <h3>dimincs</h3>
<p>Return ndarray &quot;dimincs&quot; as a perl list, reflecting any vaffine transformations of which this is a child.</p>

<pre> @dimincs = $ndarray-&gt;dimincs
</pre>

<pre> pdl&gt; p zeroes(10,3,22)-&gt;dimincs
 1 10 30
 pdl&gt; p zeroes(10,3,22)-&gt;t-&gt;dimincs
 10 1 30
</pre> <h3>shape</h3>
<p>Return ndarray dimensions as an ndarray</p>

<pre> $shape = $ndarray-&gt;shape;  $shape = shape($ndarray);
</pre>

<pre> pdl&gt; p $shape = shape zeroes 10,3,22
 [10 3 22]
</pre>
<p>See also &quot;dims&quot; which returns a perl list.</p> <h3>ndims</h3>
<p>Returns the number of dimensions in an ndarray. Alias for getndims.</p> <h3>getndims</h3>
<p>Returns the number of dimensions in an ndarray</p>

<pre> $ndims = $ndarray-&gt;getndims;
</pre>

<pre> pdl&gt; p zeroes(10,3,22)-&gt;getndims
 3
</pre> <h3>dim</h3>
<p>Returns the size of the given dimension of an ndarray. Alias for getdim.</p> <h3>getdim</h3>
<p>Returns the size of the given dimension.</p>

<pre> $dim0 = $ndarray-&gt;getdim(0);
</pre>

<pre> pdl&gt; p zeroes(10,3,22)-&gt;getdim(1)
 3
</pre>
<p>Negative indices count from the end of the dims array. Indices beyond the end will return a size of 1. This reflects the idea that any pdl is equivalent to an infinitely dimensional array in which only a finite number of dimensions have a size different from one. For example, in that sense a 3D ndarray of shape [3,5,2] is equivalent to a [3,5,2,1,1,1,1,1,....] ndarray. Accordingly,</p>

<pre>  print $x-&gt;getdim(10000);
</pre>
<p>will print 1 for most practically encountered ndarrays.</p> <h3>topdl</h3>
<p>alternate ndarray constructor - ensures arg is an ndarray</p>

<pre> $x = topdl(SCALAR|ARRAY REFERENCE|ARRAY);
</pre>
<p>The difference between <b>pdl()</b> and topdl() is that the latter will just 'fall through' if the argument is already an ndarray. It will return a reference and <i>NOT</i> a new copy.</p>
<p>This is particularly useful if you are writing a function which is doing some fiddling with internals and assumes an ndarray argument (e.g. for method calls). Using topdl() will ensure nothing breaks if passed with '2'.</p>
<p>Note that topdl() is not exported by default (see example below for usage).</p>

<pre> use PDL::Core ':Internal'; # use the internal routines of
                            # the Core module
 $x = topdl 43;             # $x is ndarray with value '43'
 $y = topdl $ndarray;       # fall through
 $x = topdl (1,2,3,4);      # Convert 1D array
</pre> <h3>tocomplex</h3>
<p>Return a complex-typed ndarray, either as a no-op or a conversion.</p>

<pre>  $cplx = $pdl-&gt;tocomplex;
</pre>
<p>Not exported. Added in 2.099.</p> <h3>setdims</h3>
<p>Sets the ndarray's dimension list. A very low-level routine which does not do any checks, so use with caution.</p>

<pre> $ndarray-&gt;setdims(\@dimlist);
</pre> <h3>set_datatype</h3>
<p>Sets the ndarray's data type to the given value (the integer identifier for the type, see &quot;enum&quot; in PDL::Types). See &quot;get_datatype&quot;. Internal function. Errors if ndarray has child transforms. Severs if has a parent.</p> <h3>get_datatype</h3>
<p>Internal: Return the numeric value identifying the ndarray datatype</p>

<pre> $x = $ndarray-&gt;get_datatype;
</pre>
<p>Mainly used for internal routines.</p>
<p>NOTE: get_datatype returns 'just a number' not any special type object, unlike &quot;type&quot;.</p> <h3>howbig</h3>
<p>Returns the sizeof an ndarray datatype in bytes.</p>
<p>Note that howbig() is not exported by default (see example below for usage).</p>

<pre> use PDL::Core ':Internal'; # use the internal routines of
                            # the Core module
 $size = howbig($ndarray-&gt;get_datatype);
</pre>
<p>Mainly used for internal routines.</p>
<p>NOTE: NOT a method! This is because get_datatype returns 'just a number' not any special object.</p>

<pre> pdl&gt; p howbig(ushort([1..10])-&gt;get_datatype)
 2
</pre> <h3>update_data_from</h3>
<p>Update an ndarray's internal data for from packed data.</p>

<pre>  $data = read_from_datasource();
  $pdl-&gt;update_data_from($data);
</pre>
<p>Throws an exception if the argument is the wrong size for that ndarray.</p> <h3>get_dataref</h3>
<p>Return the internal data for an ndarray, as a perl SCALAR ref.</p>
<p>If you are using this in order to manipulate the SV, then call &quot;upd_data&quot;, then as of 2.099 you are recommended instead to just use &quot;update_data_from&quot; to streamline the process.</p>
<p>Most ndarrays hold their internal data in a packed perl string, to take advantage of perl's memory management. This gives you direct access to the string, which is handy when you need to manipulate the binary data directly (e.g. for file I/O). If you modify the string, you'll need to call &quot;upd_data&quot; afterward, to make sure that the ndarray points to the new location of the underlying perl variable.</p>
<p>Calling &quot;get_dataref&quot; automatically physicalizes your ndarray (see &quot;make_physical&quot;). You definitely don't want to do anything to the SV to truncate or deallocate the string, unless you correspondingly call &quot;reshape&quot; to make the PDL match its new data dimension.</p>
<p>You definitely don't want to use get_dataref unless you know what you are doing (or are trying to find out): you can end up scrozzling memory if you shrink or eliminate the string representation of the variable. Here be dragons.</p> <h3>upd_data</h3>
<p>Update the data pointer in an ndarray to match its perl SV.</p>
<p>This is useful if you've been monkeying with the packed string representation of the PDL, which you probably shouldn't be doing anyway. (see &quot;get_dataref&quot;.)</p>
<p>As of 2.099 you are recommended instead to just use &quot;update_data_from&quot; to streamline the process.</p> <h3>broadcastids</h3>
<p>Returns the ndarray broadcast IDs as a perl list</p>
<p>Note that broadcastids() is not exported by default (see example below for usage).</p>

<pre> use PDL::Core ':Internal'; # use the internal routines of
                            # the Core module
 @ids = broadcastids $ndarray;
</pre> <h3>readonly</h3>
<p>Make an ndarray read-only, returning the ndarray argument. This means any future transformation (a.k.a. PDL operation) applied to this ndarray <i>as an output</i> will cause an exception:</p>

<pre>  $x = sequence(3)-&gt;readonly; # also works: $x = sequence(3); $x-&gt;readonly;
  $y = $x + 1; # fine
  $x .= 5; # error
  $x += 5; # also error
</pre>
<p>Not exported.</p>

<pre> $x-&gt;readonly;
</pre> <h3>is_readonly</h3>
<p>Test whether an ndarray is read-only.</p>

<pre>  $bool = $x-&gt;is_readonly;
</pre>
<p>Not exported.</p>

<pre> $x-&gt;is_readonly;
</pre> <h3>flowing</h3>
<p>Turn on dataflow, forward only, only for the next operation (cf &quot;inplace&quot;), returning the ndarray argument. This means the next transformation (a.k.a. PDL operation) applied to this ndarray will have forward dataflow:</p>

<pre>  $x = sequence 3;
  $y = $x-&gt;flowing + 1; # could instead do $x-&gt;flowing; $y = $x + 1
  $x += 3; # this does not flow, but that would be an infinite loop anyway
  print &quot;$y\n&quot;; # [4 5 6]
</pre>
<p>This replaced &quot;doflow&quot; as of 2.090. See PDL::Dataflow for more.</p>

<pre> $x-&gt;flowing; flowing($x);
</pre> <h3>fflows</h3>
<p>Returns whether the ndarray's &quot;PDL_DATAFLOW_F&quot; flag is set.</p> <h3>new</h3>
<p>new ndarray constructor method</p>

<pre> $x = PDL-&gt;new(SCALAR|ARRAY|ARRAY REF|STRING);
</pre>

<pre> $x = PDL-&gt;new(42);             # new from a Perl scalar
 $y = PDL-&gt;new(@list_of_vals);  # new from Perl list
 $z = PDL-&gt;new(\@list_of_vals); # new from Perl list reference
 $w = PDL-&gt;new(&quot;[1 2 3]&quot;);      # new from Perl string, using
                                # Matlab constructor syntax
</pre>
<p>Constructs ndarray from perl numbers and lists and strings with Matlab/Octave style constructor syntax.</p>
<p>The string input is fairly versatile though not performance optimized. The goal is to make it easy to copy and paste code from PDL output and to offer a familiar Matlab syntax for ndarray construction. As of May, 2010, it is a new feature, so feel free to report bugs or suggest new features. See documentation for pdl for more examples of usage.</p> <h3>copy</h3>
<p>Make a physical copy of an ndarray</p>

<pre> $new = $old-&gt;copy;
</pre>
<p>Since &quot;$new = $old&quot; just makes a new reference, the &quot;copy&quot; method is provided to allow real independent copies to be made.</p> <h3>hdr_copy</h3>
<p>Return an explicit copy of the header of a PDL.</p>
<p>hdr_copy is just a wrapper for the internal routine _hdr_copy, which takes the hash ref itself. That is the routine which is used to make copies of the header during normal operations if the <b>hdrcpy()</b> flag of a PDL is set.</p>
<p>General-purpose deep copies are expensive in perl, so some simple optimization happens:</p>
<p>If the header is a tied array or a blessed hash ref with an associated method called &quot;copy&quot;, then that -&gt;copy method is called. Otherwise, all elements of the hash are explicitly copied. References are recursively deep copied.</p>
<p>This routine seems to leak memory.</p> <h3>unwind</h3>
<p>Return an ndarray which is the same as the argument except that all broadcastids have been removed.</p>

<pre> $y = $x-&gt;unwind;
</pre> <h3>make_physical</h3>
<p>Make sure the data portion of an ndarray can be accessed from XS code.</p>

<pre> $x-&gt;make_physical;
 $x-&gt;call_my_xs_method;
</pre>
<p>Ensures that an ndarray gets its own allocated copy of data. This obviously implies that there are certain ndarrays which do not have their own data. These are so called <i>virtual</i> ndarrays that make use of the <i>vaffine</i> optimisation (see PDL::Indexing). They do not have their own copy of data but instead store only access information to some (or all) of another ndarray's data.</p>
<p>Note: this function should not be used unless absolutely necessary since otherwise memory requirements might be severely increased. Instead of writing your own XS code with the need to call &quot;make_physical&quot; you might want to consider using the PDL preprocessor (see PDL::PP) which can be used to transparently access virtual ndarrays without the need to physicalise them (though there are exceptions).</p> <h3>make_physvaffine</h3>
<p>A more &quot;careful&quot; function than &quot;make_physical&quot;. For ndarrays without a vaffine transformation as parent, it will just call &quot;make_physical&quot;. Otherwise, it will update the vaffine transformation bookkeeping.</p> <h3>make_physdims</h3>
<p>Ensures the ndarray's dimensions are up to date including changes in parent's dimensions, and calling &quot;redodims&quot;.</p> <h3>trans_parent</h3>
<p>Returns a PDL::Trans object representing the transformation (PDL operation) that is the &quot;parent&quot; of this ndarray, or &quot;undef&quot; if none.</p>
<p>Such objects have these methods:</p>
<dl> 
<dt>parents</dt> 
<dd>Returns a list of ndarrays that are inputs to this trans.</dd> 
<dt>children</dt> 
<dd>Returns a list of ndarrays that are outputs to this trans (specified as &quot;[o]&quot;, &quot;[oca]&quot;, &quot;[io]&quot;, or &quot;[t]&quot; in &quot;Pars&quot;).</dd> 
<dt>address</dt> 
<dd>The memory address of the struct.</dd> 
<dt>flags</dt> 
<dd>List of strings of flags set for this trans.</dd> 
<dt>affine</dt> 
<dd>Whether the trans is affine.</dd> 
<dt>offs</dt> 
<dd>Affine-only: the offset into the parent's data.</dd> 
<dt>incs</dt> 
<dd>Affine-only: the dimincs for each of the child's dims.</dd> 
<dt>ind_sizes</dt> 
<dd>The size of each named dim.</dd> 
<dt>inc_sizes</dt> 
<dd>The size of the inc for each use of a named dim.</dd> 
<dt>vtable</dt> 
<dd>This trans's vtable.</dd> 
<dt>&quot;$vtable-&gt;name&quot;</dt> 
<dd>The function name from this vtable.</dd> 
<dt>&quot;$vtable-&gt;flags&quot;</dt> 
<dd>List of strings of flags set for this vtable.</dd> 
<dt>&quot;$vtable-&gt;par_names&quot;</dt> 
<dd>List of 2 array-refs of strings of names of input pars, then output pars, for this vtable.</dd>
</dl> <h3>trans_children</h3>
<p>Returns a list of PDL::Trans objects (see &quot;trans_parent&quot;) representing each transformation that has this ndarray as an input.</p> <h3>address</h3>
<p>Returns the memory address of the ndarray's &quot;struct&quot;.</p> <h3>address_data</h3>
<p>Returns the value of the ndarray &quot;struct&quot;'s &quot;data&quot; member.</p> <h3>set_donttouchdata</h3>
<p>Sets the &quot;PDL_DONTTOUCHDATA&quot; flag and the &quot;nbytes&quot; to the given value. Useful in memory-mapping functionality. The &quot;nbytes&quot; can be omitted, in which case only the flag is set.</p> <h3>nbytes</h3>
<p>Returns the ndarray's &quot;nbytes&quot;.</p> <h3>seed</h3>
<p>Returns the random seed being used by PDL's RNG.</p> <h3>set_debugging</h3>
<p>Sets whether PDL operations print lots of debugging info to standard output. Returns the old value.</p>

<pre>  PDL::Core::set_debugging(1);
  # ... these operations will have debugging info printed to stdout
  PDL::Core::set_debugging(0); # turn it off again
</pre> <h3>dummy</h3>
<p>Insert a 'dummy dimension' of given length (defaults to 1)</p>
<p>No relation to the 'Dungeon Dimensions' in Discworld!</p>
<p>Negative positions specify relative to last dimension, i.e. dummy(-1) appends one dimension at end, dummy(-2) inserts a dummy dimension in front of the last dim, etc.</p>
<p>If you specify a dimension position larger than the existing dimension list of your PDL, the PDL gets automagically padded with extra dummy dimensions so that you get the dim you asked for, in the slot you asked for. This could cause you trouble if, for example, you ask for $x-&gt;dummy(5000,1) because $x will get 5,000 dimensions, each of rank 1.</p>
<p>Because padding at the beginning of the dimension list moves existing dimensions from slot to slot, it's considered unsafe, so automagic padding doesn't work for large negative indices -- only for large positive indices.</p>

<pre> $y = $x-&gt;dummy($position[,$dimsize]);
</pre>

<pre> pdl&gt; p sequence(3)-&gt;dummy(0,3)
 [
  [0 0 0]
  [1 1 1]
  [2 2 2]
 ]
 pdl&gt; p sequence(3)-&gt;dummy(3,2)
 [
  [
   [0 1 2]
  ]
  [
   [0 1 2]
  ]
 ]
 pdl&gt; p sequence(3)-&gt;dummy(-3,2)
 Runtime error: PDL: For safety, &lt;pos&gt; &lt; -(dims+1) forbidden in dummy.  min=-2, pos=-3
</pre> <h3>dup</h3>
<p>Duplicates an ndarray along a dimension</p>

<pre> $x = sequence(3);
 $y = $x-&gt;dup(0, 2); # doubles along first dimension
 # $y now [0 1 2 0 1 2]
</pre> <h3>dupN</h3>
<p>Duplicates an ndarray along several dimensions</p>

<pre> $x = sequence(3,2);
 $y = $x-&gt;dupN(2, 3); # doubles along first dimension, triples along second
 # [
 #  [0 1 2 0 1 2]
 #  [3 4 5 3 4 5]
 #  [0 1 2 0 1 2]
 #  [3 4 5 3 4 5]
 #  [0 1 2 0 1 2]
 #  [3 4 5 3 4 5]
 # ]
</pre> <h3>inflateN</h3>
<p>Inflates an ndarray along several dimensions, useful for e.g. Kronecker products</p>
<p>cf &quot;dupN&quot;</p>

<pre> $x = sequence(3,2);
 $y = $x-&gt;inflateN(2, 2); # doubles along first two dimensions
 # [
 #  [0 0 1 1 2 2]
 #  [0 0 1 1 2 2]
 #  [3 3 4 4 5 5]
 #  [3 3 4 4 5 5]
 # ]
</pre> <h3>clump</h3>
<p>&quot;clumps&quot; several dimensions into one large dimension</p>
<p>If called with one argument $n clumps the first $n dimensions into one. For example, if $x has dimensions &quot;(5,3,4)&quot; then after</p>

<pre> $y = $x-&gt;clump(2);   # Clump 2 first dimensions
</pre>
<p>the variable $y will have dimensions &quot;(15,4)&quot; and the element &quot;$y-&gt;at(7,3)&quot; refers to the element &quot;$x-&gt;at(1,2,3)&quot;.</p>
<p>Use clump(-1) to flatten an ndarray. The method flat is provided as a convenient alias.</p>
<p>Clumping with a negative dimension in general leaves that many dimensions behind -- e.g. clump(-2) clumps all of the first few dimensions into a single one, leaving a 2-D ndarray.</p>
<p>If &quot;clump&quot; is called with an index list with more than one element it is treated as a list of dimensions that should be clumped together into one. The resulting clumped dim is placed at the position of the lowest index in the list. This convention ensures that &quot;clump&quot; does the expected thing in the usual cases. The following examples demonstrate usage:</p>

<pre>  zeroes(2,3,5,7)-&gt;clump(-1)-&gt;info  # PDL: Double D [210]
  zeroes(2,3,5,7)-&gt;clump(-2)-&gt;info  # PDL: Double D [30,7]
  zeroes(2,3,5,7)-&gt;clump(2)-&gt;info   # PDL: Double D [6,5,7]
  zeroes(2,3,5,7)-&gt;clump(3)-&gt;info   # PDL: Double D [30,7]
  zeroes(2,3,5,7)-&gt;clump(1,2)-&gt;info # PDL: Double D [2,15,7]
  zeroes(2,3,5,7)-&gt;clump(1,3)-&gt;info # PDL: Double D [2,21,5]
</pre>
<p>Data flows back and forth as usual with slicing routines.</p> <h3>broadcast_define</h3>
<p>define functions that support broadcasting at the perl level</p>

<pre> broadcast_define 'tline(a(n);b(n))', over {
  line $_[0], $_[1]; # make line compliant with broadcasting
 };
</pre>
<p>&quot;broadcast_define&quot; provides some support for broadcasting (see PDL::Indexing) at the perl level. It allows you to do things for which you normally would have resorted to PDL::PP (see PDL::PP); however, it is most useful to wrap existing perl functions so that the new routine supports PDL broadcasting.</p>
<p>&quot;broadcast_define&quot; is used to define new <i>broadcasting aware</i> functions. Its first argument is a symbolic repesentation of the new function to be defined. The string is composed of the name of the new function followed by its signature (see PDL::Indexing and PDL::PP) in parentheses. The second argument is a subroutine that will be called with the slices of the actual runtime arguments as specified by its signature. Correct dimension sizes and minimal number of dimensions for all arguments will be checked (assuming the rules of PDL broadcasting, see PDL::Indexing).</p>
<p>The actual work is done by the &quot;signature&quot; class which parses the signature string, does runtime dimension checks and the routine &quot;broadcastover&quot; that generates the loop over all appropriate slices of pdl arguments and creates pdls as needed.</p>
<p>Similar to &quot;pp_def&quot; and its &quot;OtherPars&quot; option it is possible to define the new function so that it accepts normal perl args as well as ndarrays. You do this by using the &quot;NOtherPars&quot; parameter in the signature. The number of &quot;NOtherPars&quot; specified will be passed unaltered into the subroutine given as the second argument of &quot;broadcast_define&quot;. Let's illustrate this with an example:</p>

<pre> PDL::broadcast_define 'triangles(inda();indb();indc()), NOtherPars =&gt; 2',
  PDL::over {
    ${$_[3]} .= $_[4].join(',',map {$_-&gt;at} @_[0..2]).&quot;,-1,\n&quot;;
  };
</pre>
<p>This defines a function &quot;triangles&quot; that takes 3 ndarrays as input plus 2 arguments which are passed into the routine unaltered. This routine is used to collect lists of indices into a perl scalar that is passed by reference. Each line is preceded by a prefix passed as $_[4]. Here is typical usage:</p>

<pre> $txt = '';
 triangles(pdl(1,2,3),pdl(1),pdl(0),\$txt,&quot; &quot;x10);
 print $txt;
</pre>
<p>resulting in the following output</p>

<pre> 1,1,0,-1,
 2,1,0,-1,
 3,1,0,-1,
</pre>
<p>which is used in PDL::Graphics::TriD::VRML to generate VRML output.</p>
<p>Currently, this is probably not much more than a POP (proof of principle) but is hoped to be useful enough for some real life work.</p>
<p>Check PDL::PP for the format of the signature. Currently, the &quot;[t]&quot; qualifier and all type qualifiers are ignored.</p> <h3>broadcast</h3>
<p>Use explicit broadcasting over specified dimensions (see also PDL::Indexing)</p>

<pre> $y = $x-&gt;broadcast($dim,[$dim1,...])
</pre>

<pre> $x = zeroes 3,4,5;
 $y = $x-&gt;broadcast(2,0);
 print $y-&gt;info; # PDL: Double D [4] T1 [5,3]
 $pb = zeroes(3,3);
 print $pb-&gt;broadcast(0,1)-&gt;info; # PDL: Double D [] T1 [3,3]
 print $pb-&gt;broadcast(0)-&gt;info; #  'PDL: Double D [3] T1 [3]
 print zeroes(4,7,2,8)-&gt;broadcast(2)-&gt;info; # PDL: Double D [4,7,8] T1 [2]
 print zeroes(4,7,2,8)-&gt;broadcast(2,1)-&gt;info; # PDL: Double D [4,8] T1 [2,7]
 print zeroes(4,7,2,8,5,6)-&gt;broadcast(2,4)-&gt;info; # PDL: Double D [4,7,8,6] T1 [2,5]
 print zeroes(4,7,2,8,5,6)-&gt;broadcast1(2)-&gt;broadcast2(3)-&gt;info; # PDL: Double D [4,7,8,6] T1 [2] T2 [5]
</pre>
<p>Same as &quot;broadcast1&quot;, i.e. uses broadcast id 1. To use broadcast id 2, use &quot;broadcast2&quot;, or &quot;broadcastI&quot; in PDL::Slices directly.</p> <h3>broadcast1</h3>
<p>Explicit broadcasting over specified dims using broadcast id 1.</p>

<pre> $xx = $x-&gt;broadcast1(3,1)
</pre>
<p>Convenience function interfacing to PDL::Slices::broadcastI.</p> <h3>broadcast2</h3>
<p>Explicit broadcasting over specified dims using broadcast id 2.</p>

<pre> $xx = $x-&gt;broadcast2(3,1)
</pre>
<p>Convenience function interfacing to PDL::Slices::broadcastI.</p> <h3>broadcast3</h3>
<p>Explicit broadcasting over specified dims using broadcast id 3.</p>

<pre> $xx = $x-&gt;broadcast3(3,1)
</pre>
<p>Convenience function interfacing to PDL::Slices::broadcastI.</p> <h3>sever</h3>
<p>sever any links of this ndarray to parent ndarrays</p>
<p>In PDL it is possible for an ndarray to be just another view into another ndarray's data. In that case we call this ndarray a <i>virtual ndarray</i> and the original ndarray owning the data its parent. In other languages these alternate views sometimes run by names such as <i>alias</i> or <i>smart reference</i>.</p>
<p>Typical functions that return such ndarrays are &quot;slice&quot;, &quot;xchg&quot;, &quot;index&quot;, etc. Sometimes, however, you would like to separate the <i>virtual ndarray</i> from its parent's data and just give it a life of its own (so that manipulation of its data doesn't change the parent). This is simply achieved by using &quot;sever&quot;. For example,</p>

<pre>   $x = $pdl-&gt;index(pdl(0,3,7))-&gt;sever;
   $x++;       # important: $pdl is not modified!
</pre>
<p>In many (but not all) circumstances it acts therefore similar to copy. However, in general performance is better with &quot;sever&quot; and secondly, &quot;sever&quot; doesn't lead to futile copying when used on ndarrays that already have their own data. On the other hand, if you really want to make sure to work on a copy of an ndarray use copy.</p>

<pre>   $x = zeroes(20);
   $x-&gt;sever;   # NOOP since $x is already its own boss!
</pre>
<p>Again note: &quot;sever&quot; <i>is not</i> the same as copy! For example,</p>

<pre>   $x = zeroes(1); # $x does not have a parent, i.e. it is not a slice etc
   $y = $x-&gt;sever; # $y is now pointing to the same ndarray as $x
   $y++;
   print $x;
 [1]
</pre>
<p>but</p>

<pre>   $x = zeroes(1);
   $y = $x-&gt;copy; # $y is now pointing to a new ndarray
   $y++;
   print $x;
 [0]
</pre> <h3>info</h3>
<p>Return formatted information about an ndarray.</p>

<pre> $x-&gt;info($format_string);
</pre>

<pre> print $x-&gt;info(&quot;Type: %T Dim: %-15D State: %S&quot;);
</pre>
<p>Returns a string with info about an ndarray. Takes an optional argument to specify the format of information a la sprintf. Format specifiers are in the form &quot;%&lt;width&gt;&lt;letter&gt;&quot; where the width is optional and the letter is one of</p>
<dl> 
<dt>T</dt> 
<dd>Type</dd> 
<dt>D</dt> 
<dd>Formatted Dimensions</dd> 
<dt>F</dt> 
<dd>Dataflow status</dd> 
<dt>S</dt> 
<dd>Some internal flags (P=physical,V=Vaffine,C=changed,B=may contain bad data)</dd> 
<dt>C</dt> 
<dd>Class of this ndarray, i.e. &quot;ref $pdl&quot;</dd> 
<dt>A</dt> 
<dd>Address of the ndarray struct as a unique identifier</dd> 
<dt>M</dt> 
<dd>Calculated memory consumption of this ndarray's data area</dd>
</dl>
<p>The default format is &quot;%C: %T %D&quot;. This can be modified by assigning to $PDL::infoformat.</p> <h3>pdump</h3>
<p>Returns a close analogue of the output of &quot;$pdl-&gt;dump&quot; as a string. Like that C function, it will not cause any physicalisation of the ndarray.</p>
<p>Not exported, and not inserted into the &quot;PDL&quot; namespace.</p>

<pre>  print PDL::Core::pdump($pdl);
</pre> <h3>pdump_trans</h3>
<p>Returns a string representation of a &quot;PDL::Trans&quot; object, a close analogue of part of the output of &quot;$pdl-&gt;dump&quot;.</p>
<p>Not exported, and not inserted into the &quot;PDL&quot; namespace.</p>

<pre>  print PDL::Core::pdump_trans($pdl_trans);
</pre> <h3>pdumphash</h3>
<p>Returns a hash-ref representing the information about a given object (&quot;PDL::Trans&quot; or ndarray) and all the objects of either type it is connected to. Includes similar information to that shown by &quot;pdump&quot; and &quot;pdump_trans&quot;.</p>
<p>Not exported, and not inserted into the &quot;PDL&quot; namespace.</p>

<pre>  $hashref = PDL::Core::pdumphash($pdl_trans); # or
  $hashref = PDL::Core::pdumphash($pdl);
</pre> <h3>pdumpgraph</h3>
<p>Given a hash-ref returned by &quot;pdumphash&quot;, returns a Graph object representing the same information.</p>
<p>Not exported, and not inserted into the &quot;PDL&quot; namespace.</p>

<pre>  $g = PDL::Core::pdumphash($hashref);
</pre> <h3>pdumpgraphvizify</h3>
<p>Given a Graph object returned by &quot;pdumpgraph&quot;, modifies it suitable for input to &quot;from_graph&quot; in GraphViz2, then returns it. See example for how to use.</p>
<p>Not exported, and not inserted into the &quot;PDL&quot; namespace.</p>

<pre>  $g = PDL::Core::pdumpgraphvizify($g);
  # full example:
  $count = 1; $format = 'png'; sub output {
    $g = PDL::Core::pdumpgraph(PDL::Core::pdumphash($_[0]));
    require GraphViz2;
    $gv = GraphViz2-&gt;from_graph(PDL::Core::pdumpgraphvizify($g));
    $gv-&gt;run(format =&gt; $format, output_file =&gt; 'output'.$count++.&quot;.$format&quot;);
  }
  # keep changing ndarray, then calling this to show each state:
  output($pdl);
  # run the above script, then show the ndarray evolve over time, in a
  # left-to-right montage using ImageMagick tools:
  perl myscript.pl
  montage output* -tile &quot;$(echo output*|wc -w)&quot;x1 -geometry '1x1&lt;' final.png
  display final.png
</pre> <h3>approx</h3>
<p>test for approximately equal values (relaxed &quot;==&quot;)</p>

<pre>  # ok if all corresponding values in
  # ndarrays are within 1e-8 of each other
  print &quot;ok\n&quot; if all approx $x, $y, 1e-8;
</pre>
<p>&quot;approx&quot; is a relaxed form of the &quot;==&quot; operator and often more appropriate for floating point types (&quot;float&quot; &quot;double&quot; and &quot;ldouble&quot;).</p>
<p>Usage:</p>

<pre>  $res = approx $x, $y [, $eps]
</pre>
<p>The optional parameter $eps is remembered across invocations and initially set to 1e-6, e.g.</p>

<pre>  approx $x, $y;         # last $eps used (1e-6 initially)
  approx $x, $y, 1e-10;  # 1e-10
  approx $x, $y;         # also 1e-10
</pre> <h3>mslice</h3>
<p>Alias to &quot;slice&quot; in PDL::Slices.</p> <h3>nslice_if_pdl</h3>
<p>If $self is a PDL, then calls &quot;slice&quot; with all but the last argument, otherwise $self-&gt;($_[-1]) is called where $_[-1] is the original argument string found during PDL::NiceSlice filtering.</p>
<p>DEVELOPER'S NOTE: this routine is found in Core.pm but would be better placed in Slices/slices.pd. It is likely to be moved there and/or changed to &quot;slice_if_pdl&quot; for PDL 3.0.</p>

<pre> $w = $x-&gt;nslice_if_pdl(...,'(args)');
</pre> <h3>donttouch</h3>
<p>Returns whether the ndarray's &quot;PDL_DONTTOUCHDATA&quot; flag is set.</p> <h3>allocated</h3>
<p>Returns whether the ndarray's &quot;PDL_ALLOCATED&quot; flag is set.</p> <h3>vaffine</h3>
<p>Returns whether the ndarray's &quot;PDL_OPT_VAFFTRANSOK&quot; flag is set.</p> <h3>anychgd</h3>
<p>Returns whether the ndarray's &quot;PDL_ANYCHANGED&quot; flag is set.</p> <h3>dimschgd</h3>
<p>Returns whether the ndarray's &quot;PDL_PARENTDIMSCHANGED&quot; flag is set.</p> <h3>inplace</h3>
<p>Flag an ndarray so that the next operation is done 'in place', returning the ndarray.</p>

<pre> somefunc($x-&gt;inplace); somefunc(inplace $x);
</pre>
<p>In most cases one likes to use the syntax &quot;$y = f($x)&quot;, however in many case the operation f() can be done correctly 'in place', i.e. without making a new copy of the data for output. To make it easy to use this, we write f() in such a way that it operates in-place, and use &quot;inplace&quot; to hint that a new copy should be disabled. This also makes for clear syntax.</p>
<p>Obviously this will not work for all functions, and if in doubt see the function's documentation. However one can assume this is true for all elemental functions (i.e. those which just operate array element by array element like &quot;log10&quot;).</p>

<pre> pdl&gt; $x = xvals zeroes 10;
 pdl&gt; log10(inplace $x)
 pdl&gt; p $x
 [-inf 0    0.30103 0.47712125 0.60205999    0.69897 0.77815125 0.84509804 0.90308999 0.95424251]
</pre> <h3>is_inplace</h3>
<p>Sets whether an ndarray will operate &quot;in-place&quot; for the next operation if a (Boolean) value is given. Returns the old value.</p>

<pre>  $out = ($in-&gt;is_inplace) ? $in : zeroes($in);
  $in-&gt;set_inplace(0)
</pre>
<p>Provides access to the &quot;inplace&quot; hint flag, within the perl milieu. That way functions you write can be inplace aware... If given an argument the inplace flag will be set or unset depending on the value at the same time. Can be used for shortcut tests that delete the inplace flag while testing:</p>

<pre>  $out = ($in-&gt;is_inplace(0)) ? $in : zeroes($in); # test &amp; unset!
</pre> <h3>set_inplace</h3>
<p>Set the in-place flag on an ndarray</p>

<pre>  $out = ($in-&gt;is_inplace) ? $in : zeroes($in);
  $in-&gt;set_inplace(0);
</pre>
<p>Provides access to the &quot;inplace&quot; hint flag, within the perl milieu. Useful mainly for turning it OFF, as &quot;inplace&quot; turns it ON more conveniently.</p> <h3>new_or_inplace</h3>
<pre>    $w = new_or_inplace(shift());
    $w = new_or_inplace(shift(),$preferred_type);
</pre>
<p>Return back either the argument pdl or a copy of it depending on whether it be flagged in-place or no. Handy for building inplace-aware functions.</p>
<p>If you specify a preferred type (must be one of the usual PDL type strings, a list ref containing several of them, or a comma-separated string containing several of them), then the copy is coerced into the first preferred type listed if it is not already one of the preferred types.</p>
<p>Note that if the inplace flag is set, no coercion happens even if you specify a preferred type.</p> <h3>new_from_specification</h3>
<p>Internal method: create ndarray by specification</p>
<p>This is the argument processing method called by &quot;zeroes&quot; and some other functions which constructs ndarrays from argument lists of the form:</p>

<pre> [type], $nx, $ny, $nz,...
</pre>
<p>For $nx, $ny, etc. 0 and 1D ndarrays are allowed. Giving those has the same effect as if saying &quot;$arg-&gt;list&quot;, e.g.</p>

<pre>   1, pdl(5,2), 4
</pre>
<p>is equivalent to</p>

<pre>   1, 5, 2, 4
</pre>
<p>Note, however, that in all functions using &quot;new_from_specification&quot; calling &quot;func $ndarray&quot; will probably not do what you want. So to play safe use (e.g. with zeroes)</p>

<pre>  $pdl = zeroes $dimpdl-&gt;list;
</pre>
<p>Calling</p>

<pre>  $pdl = zeroes $dimpdl;
</pre>
<p>will rather be equivalent to</p>

<pre>  $pdl = zeroes $dimpdl-&gt;dims;
</pre>
<p>However,</p>

<pre>  $pdl = zeroes ushort, $dimpdl;
</pre>
<p>will again do what you intended since it is interpreted as if you had said</p>

<pre>  $pdl = zeroes ushort, $dimpdl-&gt;list;
</pre>
<p>This is unfortunate and confusing but no good solution seems obvious that would not break existing scripts.</p> <h3>isnull</h3>
<p>Test whether an ndarray is null</p>

<pre> croak(&quot;Input ndarray mustn't be null!&quot;)
     if $input_ndarray-&gt;isnull;
</pre>
<p>This function returns 1 if the ndarray is null, zero if it is not. The purpose of null ndarrays is to &quot;tell&quot; any PDL::PP methods to allocate new memory for an output ndarray, but only when that PDL::PP method is called in full-arg form. Of course, there's no reason you couldn't commandeer the special value for your own purposes, for which this test function would prove most helpful. But in general, you shouldn't need to test for an ndarray's nullness.</p>
<p>See &quot;Null PDLs&quot; for more information.</p> <h3>isempty</h3>
<p>Test whether an ndarray is empty</p>

<pre> print &quot;The ndarray has zero dimension\n&quot; if $pdl-&gt;isempty;
</pre>
<p>This function returns 1 if the ndarray has zero elements. This is useful in particular when using the indexing function which. In the case of no match to a specified criterion, the returned ndarray has zero dimension.</p>

<pre> pdl&gt; $w=sequence(10)
 pdl&gt; $i=which($w &lt; -1)
 pdl&gt; print &quot;I found no matches!\n&quot; if ($i-&gt;isempty);
 I found no matches!
</pre>
<p>Note that having zero elements is rather different from the concept of being a null ndarray, see the PDL::FAQ and PDL::Indexing manpages for discussions of this.</p> <h3>zeroes</h3>
<p>construct a zero filled ndarray from dimension list or template ndarray. If called with no arguments, returns a zero-dimension ndarray (a scalar).</p>
<p>Various forms of usage,</p>
<p>(i) by specification or (ii) by template ndarray:</p>

<pre> # usage type (i):
 $w = zeroes([type], $nx, $ny, $nz,...);
 $w = PDL-&gt;zeroes([type], $nx, $ny, $nz,...);
 $w = $pdl-&gt;zeroes([type], $nx, $ny, $nz,...); # all info about $pdl ignored
 # usage type (ii):
 $w = zeroes $y;
 $w = $y-&gt;zeroes
 zeroes inplace $w;     # Equivalent to   $w .= 0;
 $w-&gt;inplace-&gt;zeroes;   #  &quot;&quot;
</pre>

<pre> pdl&gt; $z = zeroes 4,3
 pdl&gt; p $z
 [
  [0 0 0 0]
  [0 0 0 0]
  [0 0 0 0]
 ]
 pdl&gt; $z = zeroes ushort, 3,2 # Create ushort array
 [ushort() etc. with no arg returns a PDL::Types token]
</pre>
<p>See also &quot;new_from_specification&quot; for details on using ndarrays in the dimensions list.</p> <h3>zeros</h3>
<p>construct a zero filled ndarray (see zeroes for usage)</p> <h3>ones</h3>
<p>construct a one filled ndarray. If called with no arguments, returns a zero-dimension ndarray (a scalar).</p>

<pre> $w = ones([type], $nx, $ny, $nz,...);
 etc. (see 'zeroes')
</pre>

<pre> see zeroes() and add one
</pre>
<p>See also &quot;new_from_specification&quot; for details on using ndarrays in the dimensions list.</p> <h3>nan</h3>
<p>construct a &quot;NaN&quot; filled ndarray. If called with no arguments, returns a zero-dimension ndarray (a scalar).</p>

<pre> $w = nan([type], $nx, $ny, $nz,...);
 etc. (see 'zeroes')
</pre>

<pre> see zeroes() and add NaN
</pre>
<p>See also &quot;new_from_specification&quot; for details on using ndarrays in the dimensions list.</p> <h3>inf</h3>
<p>construct an &quot;Inf&quot; filled ndarray. If called with no arguments, returns a zero-dimension ndarray (a scalar).</p>

<pre> $w = inf([type], $nx, $ny, $nz,...);
 etc. (see 'zeroes')
</pre>

<pre> see zeroes() and add Inf
</pre>
<p>See also &quot;new_from_specification&quot; for details on using ndarrays in the dimensions list.</p> <h3>i</h3>
<p>construct an ndarray filled with a native complex value equal to the imaginary number &quot;i&quot;, the square root of -1. If called with no arguments, returns a zero-dimension ndarray (a scalar).</p>

<pre> $w = i([type], $nx, $ny, $nz,...);
 etc. (see 'zeroes')
</pre>

<pre> see zeroes() and add &quot;i&quot;
</pre>
<p>See also &quot;new_from_specification&quot; for details on using ndarrays in the dimensions list.</p> <h3>reshape</h3>
<p>Change the shape (i.e. dimensions) of an ndarray, preserving contents.</p>

<pre> $x-&gt;reshape(NEWDIMS); reshape($x, NEWDIMS);
</pre>
<p>The data elements are preserved, obviously they will wrap differently and get truncated if the new array is shorter. If the new array is longer it will be zero-padded.</p>
<p>***Potential incompatibility with earlier versions of PDL**** If the list of &quot;NEWDIMS&quot; is empty &quot;reshape&quot; will just drop all dimensions of size 1 (preserving the number of elements):</p>

<pre>  $w = sequence(3,4,5);
  $y = $w(1,3);
  $y-&gt;reshape();
  print $y-&gt;info;
 PDL: Double D [5]
</pre>
<p>Dimensions of size 1 will also be dropped if &quot;reshape&quot; is invoked with the argument -1:</p>

<pre>  $y = $w-&gt;reshape(-1);
</pre>
<p>As opposed to &quot;reshape&quot; without arguments, reshape(-1) preserves dataflow:</p>

<pre>  $w = ones(2,1,2);
  $y = $w(0)-&gt;reshape(-1);
  $y++;
  print $w;
 [
  [
   [2 1]
  ]
  [
   [2 1]
  ]
 ]
</pre>
<p>Important: ndarrays are changed inplace!</p>
<p>Note: If $x is connected to any other PDL (e.g. if it is a slice) then the connection is first severed.</p>

<pre> pdl&gt; $x = sequence(10)
 pdl&gt; reshape $x,3,4; p $x
 [
  [0 1 2]
  [3 4 5]
  [6 7 8]
  [9 0 0]
 ]
 pdl&gt; reshape $x,5; p $x
 [0 1 2 3 4]
</pre> <h3>squeeze</h3>
<p>eliminate all singleton dimensions (dims of size 1)</p>

<pre> $y = $w(0,0)-&gt;squeeze;
</pre>
<p>Alias for reshape(-1). Removes all singleton dimensions and preserves dataflow. A more concise interface is provided by PDL::NiceSlice via modifiers:</p>

<pre> use PDL::NiceSlice;
 $y = $w(0,0;-); # same as $w(0,0)-&gt;squeeze
</pre> <h3>flat</h3>
<p>flatten an ndarray (alias for &quot;$pdl-&gt;clump(-1)&quot;)</p>

<pre>  $srt = $pdl-&gt;flat-&gt;qsort;
</pre>
<p>Useful method to make a 1D ndarray from an arbitrarily sized input ndarray. Data flows back and forth as usual with slicing routines. Falls through if argument already == 1D.</p> <h3>convert</h3>
<p>Generic datatype conversion function</p>
<p>Works on ndarrays and normal numbers. Returns input if already that type.</p>

<pre> $y = convert($x, $newtype);
 $y = $x-&gt;convert($newtype);
 $x-&gt;inplace-&gt;convert($newtype);
</pre>
<p>$newtype is a type number or PDL::Type object, for convenience they are returned by long() etc when called without arguments. Can work in-place, though will &quot;sever&quot; if so.</p>

<pre> $y = convert $x, long;
 $y = $x-&gt;convert(ushort);
 $x-&gt;inplace-&gt;convert(double);
</pre> <h3>convert_flowing</h3>
<p>Generic datatype data-flowing conversion function</p>

<pre> $y = convert_flowing($x, $newtype);
 $y = $x-&gt;convert_flowing($newtype);
</pre>
<p>$newtype is a type number or PDL::Type object, for convenience they are returned by long() etc when called without arguments. Only works on ndarrays, not normal numbers. Returns input if already that type. Establishes two-way dataflow between the two ndarrays.</p> <h3>Datatype_conversions</h3>
<p>sbyte|byte|short|ushort|long|ulong|indx|longlong|ulonglong|float|double|ldouble|cfloat|cdouble|cldouble (shorthands to convert datatypes)</p>

<pre> $y = double $x; $y = ushort [1..10];
 # all of the above listed shorthands behave similarly
</pre>
<p>When called with an ndarray argument, they convert to the specific datatype.</p>
<p>When called with a numeric, list, listref, or string argument they construct a new ndarray. This is a convenience to avoid having to be long-winded and say &quot;$x = long(pdl(42))&quot;</p>
<p>Thus one can say:</p>

<pre> $w = float(1,2,3,4);           # 1D
 $w = float q[1 2 3; 4 5 6];    # 2D
 $w = float([1,2,3],[4,5,6]);   # 2D
 $w = float([[1,2,3],[4,5,6]]); # 2D
</pre>
<p>Note the last three give identical results, and the last two are exactly equivalent - a list is automatically converted to a list reference for syntactic convenience. i.e. you can omit the outer &quot;[]&quot;</p>
<p>When called with no arguments, these functions return a special type token. This allows syntactical sugar like:</p>

<pre> $x = ones byte, 1000,1000;
</pre>
<p>This example creates a large ndarray directly as byte datatype in order to save memory.</p>
<p>In order to control how undefs are handled in converting from perl lists to PDLs, one can set the variable $PDL::undefval; see the function <b>pdl()</b> for more details.</p>

<pre> pdl&gt; p $x=sqrt float [1..10]
 [1 1.41421 1.73205 2 2.23607 2.44949 2.64575 2.82843 3 3.16228]
 pdl&gt; p byte $x
 [1 1 1 2 2 2 2 2 3 3]
</pre> <h3>byte</h3>
<p>Convert to byte datatype</p> <h3>short</h3>
<p>Convert to short datatype</p> <h3>ushort</h3>
<p>Convert to ushort datatype</p> <h3>long</h3>
<p>Convert to long datatype</p> <h3>indx</h3>
<p>Convert to indx datatype</p> <h3>longlong</h3>
<p>Convert to longlong datatype</p> <h3>float</h3>
<p>Convert to float datatype</p> <h3>double</h3>
<p>Convert to double datatype</p> <h3>ldouble</h3>
<p>Convert to long double datatype</p> <h3>cfloat</h3>
<p>Convert to complex float datatype</p> <h3>cdouble</h3>
<p>Convert to complex double datatype</p> <h3>cldouble</h3>
<p>Convert to complex long double datatype</p> <h3>type</h3>
<p>return the type of an ndarray as a blessed type object</p>
<p>A convenience function for use with the ndarray constructors, e.g.</p>

<pre> $y = PDL-&gt;zeroes($x-&gt;type,$x-&gt;dims,3);
 die &quot;must be float&quot; unless $x-&gt;type == float;
</pre>
<p>See also the discussion of the &quot;PDL::Type&quot; class in PDL::Types. Note that the &quot;PDL::Type&quot; objects have overloaded comparison and stringify operators so that you can compare and print types:</p>

<pre> $x = $x-&gt;float if $x-&gt;type &lt; float;
 $t = $x-&gt;type; print &quot;Type is $t\n&quot;;
</pre> <h3>string</h3>
<p>Convert ndarray to string, optionally using a &quot;sprintf&quot; format. If such a format is provided, it is used. If not, then the formatting variables in &quot;VARIABLES&quot; provide a default, though heuristics are attempted to make a nice-looking output.</p>

<pre> print $x; # overloaded
 print $x-&gt;string; # explicit method call
 print $x-&gt;string(&quot;%5d&quot;); # providing sprintf format
</pre> <h3>list</h3>
<p>Convert ndarray to perl list</p>

<pre> @tmp = list $x;
</pre>
<p>Obviously this is grossly inefficient for the large datasets PDL is designed to handle. This was provided as a get out while PDL matured. It should now be mostly superseded by superior constructs, such as PP/broadcasting. However it is still occasionally useful and is provided for backwards compatibility.</p>

<pre> for (list $x) {
   # Do something on each value...
 }
</pre>
<p>list converts any bad values into the string 'BAD'.</p> <h3>unpdl</h3>
<p>Convert ndarray to nested Perl array references</p>

<pre> $arrayref = unpdl $x;
</pre>
<p>This function returns a reference to a Perl list-of-lists structure equivalent to the input ndarray (within the limitation that while values of elements should be preserved, the detailed datatypes will not as perl itself basically has &quot;number&quot; data rather than byte, short, int... E.g., &quot;sum($x - pdl( $x-&gt;unpdl ))&quot; should equal 0.</p>
<p>Obviously this is grossly inefficient in memory and processing for the large datasets PDL is designed to handle. Sometimes, however, you really want to move your data back to Perl, and with proper dimensionality, unlike &quot;list&quot;.</p>
<p>If you want to round-trip data including the use of &quot;PDL::undefval&quot;, &quot;unpdl&quot; does not support this. However, it is suggested you would generate an index-set with &quot;$pdl-&gt;whereND($pdl == $PDL::undefval)&quot;, then loop over the Perl data, setting those locations to &quot;undef&quot;.</p>
<p>Another round-trip caveat: a zero-dimensional ndarray (a scalar) will be returned as a single-element array-ref. This is conceptually incorrect, but cannot now be changed due to backward compatibility.</p>

<pre> use JSON;
 my $json = encode_json unpdl $pdl;
</pre>
<p>unpdl converts any bad values into the string 'BAD'.</p> <h3>listindices</h3>
<p>Convert ndarray indices to perl list</p>

<pre> @tmp = listindices $x;
</pre>
<p>@tmp now contains the values &quot;0..nelem($x)-1&quot;.</p>
<p>Obviously this is grossly inefficient for the large datasets PDL is designed to handle. This was provided as a get out while PDL matured. It should now be mostly superseded by superior constructs, such as PP/broadcasting. However it is still occasionally useful and is provied for backwards compatibility.</p>

<pre> for $i (listindices $x) {
   # Do something on each value...
 }
</pre> <h3>set</h3>
<p>Set a single value inside an ndarray</p>

<pre> set $ndarray, @position, $value
</pre>
<p>@position is a coordinate list, of size equal to the number of dimensions in the ndarray. Occasionally useful, mainly provided for backwards compatibility as superseded by use of slice and assignment operator &quot;.=&quot;.</p>

<pre> pdl&gt; $x = sequence 3,4
 pdl&gt; set $x, 2,1,99
 pdl&gt; p $x
 [
  [ 0  1  2]
  [ 3  4 99]
  [ 6  7  8]
  [ 9 10 11]
 ]
</pre> <h3>at</h3>
<p>Returns a single value inside an ndarray as perl scalar. If the ndarray is a native complex value (cdouble, cfloat), it will be a PDL::Complex::Overloads object.</p>

<pre> $z = at($ndarray, @position); $z=$ndarray-&gt;at(@position);
</pre>
<p>@position is a coordinate list, of size equal to the number of dimensions in the ndarray. Occasionally useful in a general context, quite useful too inside PDL internals.</p>

<pre> pdl&gt; $x = sequence 3,4
 pdl&gt; p $x-&gt;at(1,2)
 7
</pre>
<p>at converts any bad values into the string 'BAD'.</p> <h3>sclr</h3>
<p>return a single value from an ndarray as a scalar, ignoring whether it is bad.</p>

<pre>  $val = $x(10)-&gt;sclr;
  $val = sclr inner($x,$y);
</pre>
<p>The &quot;sclr&quot; method is useful to turn a single-element ndarray into a normal Perl scalar. Its main advantage over using &quot;at&quot; for this purpose is the fact that you do not need to worry if the ndarray is 0D, 1D or higher dimensional. Using &quot;at&quot; you have to supply the correct number of zeroes, e.g.</p>

<pre>  $x = sequence(10);
  $y = $x-&gt;slice('4');
  print $y-&gt;sclr; # no problem
  print $y-&gt;at(); # error: needs at least one zero
</pre>
<p>&quot;sclr&quot; is generally used when a Perl scalar is required instead of a one-element ndarray. As of 2.064, if the input is a multielement ndarray it will throw an exception.</p> <h3>cat</h3>
<p>concatenate ndarrays to N+1 dimensional ndarray</p>
<p>Takes a list of N ndarrays of same shape as argument, returns a single ndarray of dimension N+1.</p>

<pre> pdl&gt; $x = cat ones(3,3),zeroes(3,3),rvals(3,3); p $x
 [
  [
   [1 1 1]
   [1 1 1]
   [1 1 1]
  ]
  [
   [0 0 0]
   [0 0 0]
   [0 0 0]
  ]
  [
   [1 1 1]
   [1 0 1]
   [1 1 1]
  ]
 ]
</pre>
<p>The output ndarray is set bad if any input ndarrays have their bad flag set.</p>
<p>Similar functions include append, which appends only two ndarrays along their first dimension, and glue, which can append more than two ndarrays along an arbitrary dimension.</p>
<p>Also consider the generic constructor &quot;pdl&quot;, which can handle ndarrays of different sizes (with zero-padding), and will return a ndarray of type 'double' by default, but may be considerably faster (up to 10x) than cat.</p> <h3>dog</h3>
<p>Opposite of 'cat' :). Split N dim ndarray to list of N-1 dim ndarrays</p>
<p>Takes a single N-dimensional ndarray and splits it into a list of N-1 dimensional ndarrays. The breakup is done along the last dimension. Note the dataflowed connection is still preserved by default, e.g.:</p>

<pre> pdl&gt; $p = ones 3,3,3
 pdl&gt; ($x,$y,$c) = dog $p
 pdl&gt; $y++; p $p
 [
  [
   [1 1 1]
   [1 1 1]
   [1 1 1]
  ]
  [
   [2 2 2]
   [2 2 2]
   [2 2 2]
  ]
  [
   [1 1 1]
   [1 1 1]
   [1 1 1]
  ]
 ]
</pre>

<pre> Break =&gt; 1   Break dataflow connection (new copy)
</pre>
<p>The output ndarrays are set bad if the original ndarray has its bad flag set.</p> <h3>gethdr</h3>
<p>Retrieve header information from an ndarray</p>

<pre> $pdl=rfits('file.fits');
 $h=$pdl-&gt;gethdr;
 print &quot;Number of pixels in the X-direction=$$h{NAXIS1}\n&quot;;
</pre>
<p>The &quot;gethdr&quot; function retrieves whatever header information is contained within an ndarray. The header can be set with &quot;sethdr&quot; and is always a hash reference or undef.</p>
<p>&quot;gethdr&quot; returns undef if the ndarray has not yet had a header defined; compare with &quot;hdr&quot; and &quot;fhdr&quot;, which are guaranteed to return a defined value.</p>
<p>Note that <b>gethdr()</b> works by <b>reference</b>: you can modify the header in-place once it has been retrieved:</p>

<pre>  $x  = rfits($filename);
  $xh = $x-&gt;gethdr();
  $xh-&gt;{FILENAME} = $filename;
</pre>
<p>It is also important to realise that in most cases the header is not automatically copied when you copy the ndarray. See &quot;hdrcpy&quot; to enable automatic header copying.</p>
<p>Here's another example: a wrapper around rcols that allows your ndarray to remember the file it was read from and the columns could be easily written (here assuming that no regexp is needed, extensions are left as an exercise for the reader)</p>

<pre> sub ext_rcols {
    my ($file, @columns)=@_;
    my $header={};
    $$header{File}=$file;
    $$header{Columns}=\@columns;
    @ndarrays=rcols $file, @columns;
    foreach (@ndarrays) { $_-&gt;sethdr($header); }
    return @ndarrays;
 }
</pre> <h3>hdr</h3>
<p>Retrieve or set header information from an ndarray</p>

<pre> $pdl-&gt;hdr-&gt;{CDELT1} = 1;
</pre>
<p>The &quot;hdr&quot; function allows convenient access to the header of a ndarray. Unlike &quot;gethdr&quot; it is guaranteed to return a defined value, so you can use it in a hash dereference as in the example. If the header does not yet exist, it gets autogenerated as an empty hash.</p>
<p>Note that this is usually -- but not always -- What You Want. If you want to use a tied Astro::FITS::Header hash, for example, you should either construct it yourself and use &quot;sethdr&quot; to put it into the ndarray, or use &quot;fhdr&quot; instead. (Note that you should be able to write out the FITS file successfully regardless of whether your PDL has a tied FITS header object or a vanilla hash).</p> <h3>fhdr</h3>
<p>Retrieve or set FITS header information from an ndarray</p>

<pre> $pdl-&gt;fhdr-&gt;{CDELT1} = 1;
</pre>
<p>The &quot;fhdr&quot; function allows convenient access to the header of a ndarray. Unlike &quot;gethdr&quot; it is guaranteed to return a defined value, so you can use it in a hash dereference as in the example. If the header does not yet exist, it gets autogenerated as a tied Astro::FITS::Header hash.</p>
<p>Astro::FITS::Header tied hashes are better at matching the behavior of FITS headers than are regular hashes. In particular, the hash keys are CAsE INsEnSItiVE, unlike normal hash keys. See Astro::FITS::Header for details.</p>
<p>If you do not have Astro::FITS::Header installed, you get back a normal hash instead of a tied object.</p> <h3>sethdr</h3>
<p>Set header information of an ndarray</p>

<pre> $pdl = zeroes(100,100);
 $h = {NAXIS=&gt;2, NAXIS1=&gt;100, NAXIS=&gt;100, COMMENT=&gt;&quot;Sample FITS-style header&quot;};
 # add a FILENAME field to the header
 $$h{FILENAME} = 'file.fits';
 $pdl-&gt;sethdr( $h );
</pre>
<p>The &quot;sethdr&quot; function sets the header information for an ndarray. You must feed in a hash ref or undef, and the header field of the PDL is set to be a new ref to the same hash (or undefined).</p>
<p>The hash ref requirement is a speed bump put in place since the normal use of headers is to store fits header information and the like. Of course, if you want you can hang whatever ugly old data structure you want off of the header, but that makes life more complex.</p>
<p>Remember that the hash is not copied -- the header is made into a ref that points to the same underlying data. To get a real copy without making any assumptions about the underlying data structure, you can use one of the following:</p>

<pre>  use PDL::IO::Dumper;
  $pdl-&gt;sethdr( deep_copy($h) );
</pre>
<p>(which is slow but general), or</p>

<pre>  $pdl-&gt;sethdr( PDL::_hdr_copy($h) )
</pre>
<p>(which uses the built-in sleazy deep copier), or (if you know that all the elements happen to be scalars):</p>

<pre>  { my %a = %$h;
    $pdl-&gt;sethdr(\%a);
  }
</pre>
<p>which is considerably faster but just copies the top level.</p>
<p>The &quot;sethdr&quot; function must be given a hash reference or undef. For further information on the header, see &quot;gethdr&quot;, &quot;hdr&quot;, &quot;fhdr&quot; and &quot;hdrcpy&quot;.</p> <h3>hdrcpy</h3>
<p>switch on/off/examine automatic header copying</p>

<pre> print &quot;hdrs will be copied&quot; if $x-&gt;hdrcpy;
 $x-&gt;hdrcpy(1);       # switch on automatic header copying
 $y = $x-&gt;sumover;    # and $y will inherit $x's hdr
 $x-&gt;hdrcpy(0);       # and now make $x non-infectious again
</pre>
<p>&quot;hdrcpy&quot; without an argument just returns the current setting of the flag. See also &quot;hcpy&quot; which returns its PDL argument (and so is useful in method-call pipelines).</p>
<p>Normally, the optional header of an ndarray is not copied automatically in pdl operations. Switching on the hdrcpy flag using the &quot;hdrcpy&quot; method will enable automatic hdr copying. Note that an actual deep copy gets made, which is rather processor-inefficient -- so avoid using header copying in tight loops!</p>
<p>Most PDLs have the &quot;hdrcpy&quot; flag cleared by default; however, some routines (notably rfits) set it by default where that makes more sense.</p>
<p>The &quot;hdrcpy&quot; flag is viral: if you set it for a PDL, then derived PDLs will get copies of the header and will also have their &quot;hdrcpy&quot; flags set. For example:</p>

<pre>  $x = xvals(50,50);
  $x-&gt;hdrcpy(1);
  $x-&gt;hdr-&gt;{FOO} = &quot;bar&quot;;
  $y = $x++;
  $c = $y++;
  print $y-&gt;hdr-&gt;{FOO}, &quot; - &quot;, $c-&gt;hdr-&gt;{FOO}, &quot;\n&quot;;
  $y-&gt;hdr-&gt;{FOO} = &quot;baz&quot;;
  print $x-&gt;hdr-&gt;{FOO}, &quot; - &quot;, $y-&gt;hdr-&gt;{FOO}, &quot; - &quot;, $c-&gt;hdr-&gt;{FOO}, &quot;\n&quot;;
</pre>
<p>will print:</p>

<pre>  bar - bar
  bar - baz - bar
</pre>
<p>Performing an operation in which more than one PDL has its hdrcpy flag causes the resulting PDL to take the header of the first PDL:</p>

<pre>  ($x,$y) = sequence(5,2)-&gt;dog;
  $x-&gt;hdrcpy(1); $y-&gt;hdrcpy(1);
  $x-&gt;hdr-&gt;{foo} = 'a';
  $y-&gt;hdr-&gt;{foo} = 'b';
  print (($x+$y)-&gt;hdr-&gt;{foo} , ($y+$x)-&gt;hdr-&gt;{foo});
</pre>
<p>will print:</p>

<pre>  a b
</pre> <h3>hcpy</h3>
<p>Switch on/off automatic header copying, with PDL pass-through</p>

<pre>  $x = rfits('foo.fits')-&gt;hcpy(0);
  $x = rfits('foo.fits')-&gt;hcpy(1);
</pre>
<p>&quot;hcpy&quot; sets or clears the hdrcpy flag of a PDL, and returns the PDL itself. That makes it convenient for inline use in expressions.</p> <h3>online_cpus</h3>
<p>Returns the number of available processors cores. Used to set the number of threads with &quot;set_autopthread_targ&quot; if $ENV{PDL_AUTOPTHREAD_TARG} is not set.</p> <h3>set_autopthread_targ</h3>
<p>Set the target number of processor threads (pthreads) for multi-threaded processing.</p>

<pre> set_autopthread_targ($num_pthreads);
</pre>
<p>$num_pthreads is the target number of pthreads the auto-pthread process will try to achieve.</p>
<p>See PDL::ParallelCPU for an overview of the auto-pthread process.</p>

<pre>  # Example turning on auto-pthreading for a target of 2 pthreads and for functions involving
  #   PDLs with greater than 1M elements
  set_autopthread_targ(2);
  set_autopthread_size(1);
  # Execute a pdl function, processing will split into two pthreads
  $x = minimum($y);
  # Get the actual number of pthreads that were run.
  $actual_pthread = get_autopthread_actual();
</pre> <h3>get_autopthread_targ</h3>
<p>Get the current target number of processor threads (pthreads) for multi-threaded processing.</p>

<pre> $num_pthreads = get_autopthread_targ();
</pre>
<p>$num_pthreads is the target number of pthreads the auto-pthread process will try to achieve.</p>
<p>See PDL::ParallelCPU for an overview of the auto-pthread process.</p> <h3>get_autopthread_actual</h3>
<p>Get the actual number of pthreads executed for the last pdl processing function.</p>

<pre> $autopthread_actual = get_autopthread_actual();
</pre>
<p>$autopthread_actual is the actual number of pthreads executed for the last pdl processing function.</p>
<p>See PDL::ParallelCPU for an overview of the auto-pthread process.</p> <h3>get_autopthread_dim</h3>
<p>Get the actual dimension on which pthreads were used for the last pdl processing function.</p>

<pre> $autopthread_dim = get_autopthread_dim();
</pre>
<p>$autopthread_dim is the actual dimension on which pthreads were used for the last pdl processing function.</p>
<p>See PDL::ParallelCPU for an overview of the auto-pthread process.</p> <h3>set_autopthread_size</h3>
<p>Set the minimum size (in M-elements or 2^20 elements) of the largest PDL involved in a function where auto-pthreading will be performed. For small PDLs, it probably isn't worth starting multiple pthreads, so this function is used to define a minimum threshold where auto-pthreading won't be attempted.</p>

<pre> set_autopthread_size($size);
</pre>
<p>$size is the mimumum size, in M-elements or 2^20 elements (approx 1e6 elements) for the largest PDL involved in a function.</p>
<p>See PDL::ParallelCPU for an overview of the auto-pthread process.</p>

<pre>  # Example turning on auto-pthreading for a target of 2 pthreads and for functions involving
  #   PDLs with greater than 1M elements
  set_autopthread_targ(2);
  set_autopthread_size(1);
  # Execute a pdl function, processing will split into two pthreads as long as
  #  one of the pdl-threaded dimensions is at least 2.
  $x = minimum($y);
  # Get the actual number of pthreads that were run.
  $actual_pthread = get_autopthread_actual();
</pre> <h3>get_autopthread_size</h3>
<p>Get the current autopthread_size setting.</p>

<pre> $autopthread_size = get_autopthread_size();
</pre>
<p>$autopthread_size is the mimumum size limit for auto_pthreading to occur, in M-elements or 2^20 elements (approx 1e6 elements) for the largest PDL involved in a function</p>
<p>See PDL::ParallelCPU for an overview of the auto-pthread process.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Karl Glazebrook (kgb@aaoepp.aao.gov.au), Tuomas J. Lukka, (lukka@husc.harvard.edu) and Christian Soeller (c.soeller@auckland.ac.nz) 1997. Modified, Craig DeForest (deforest@boulder.swri.edu) 2002. All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
