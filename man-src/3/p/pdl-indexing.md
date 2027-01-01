---
title: "PDL::Indexing(3)"
name: "pdl-indexing"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-indexing/"
description: "PDL::Indexing – Introduction to indexing and slicing ndarrays."
---

<p>PDL::Indexing – Introduction to indexing and slicing ndarrays.</p> <h2>OVERVIEW</h2>
<p>This man page should serve as a first tutorial on the indexing and broadcasting features of <i>PDL</i>.</p>
<p>Like all vectorized languages, PDL automates looping over multi-dimensional data structures (&quot;ndarrays&quot;) using a variant of mathematical vector notation. The automatic looping is called &quot;broadcasting&quot;, similar to NumPy and Julia. PDL also automatically runs broadcasting computation in parallel - see PDL::ParallelCPU.</p>
<p>A lot of the flexibility and power of PDL relies on the indexing and broadcasting features of the Perl extension. Indexing allows access to the data of an ndarray in a very flexible way. Broadcasting provides efficient vectorization of simple operations.</p>
<p>The values of an ndarray are stored compactly as typed values in a single block of memory, not (as in a normal Perl list-of-lists) as individual Perl scalars.</p>
<p>In the sections that follow, many &quot;methods&quot; are called out -- these are Perl operators that apply to ndarrays. From the perldl shell, you can find out more about each method by typing &quot;?&quot; followed by the method name.</p> <h3>Memory layout and indexing order</h3>
<p>PDL follows a C-like memory layout; the fastest-moving index is generally thought of as a column-index into a row. This is due to PDL's roots in image-processing; when a 2D ndarray is printed out, the 0-th dim is printed as rows:</p>

<pre>  # perldl with &quot;do_print&quot; set to true
  pdl&gt; sequence(3,2)
  [
   [0 1 2]
   [3 4 5]
  ]
  # in memory, the values are: 0 1 2 3 4 5
  pdl&gt; sequence(3,2)-&gt;at(0,1)
  3
</pre>
<p>This uses &quot;column-major&quot; indexing, though the layout is &quot;row-major&quot;. This is different from the mathematical convention for matrices, where &quot;0,1&quot; would be (row,column), and give a value of &quot;1&quot;. That also ignores the zero-based indexing in C-like languages, versus the 1-based indexing in Fortran and maths.</p>
<p>For interoperability between PDL and Fortran (and also OpenGL), an ndarray would need to be transposed with the &quot;transpose&quot; operation. Alternatively, functions in either of those often have a &quot;transpose&quot; flag for smooth interoperation.</p> <h3>Dimension lists</h3>
<p>A ndarray (PDL variable), in general, is an N-dimensional array where N can be 0 (for a scalar), 1 (e.g. for a sound sample), or higher values for images and more complex structures. Each dimension of the ndarray has a positive integer size. The &quot;perl&quot; interpreter treats each ndarray as a special type of Perl scalar (a blessed Perl object, actually -- but you don't have to know that to use them) that can be used anywhere you can put a normal scalar.</p>
<p>You can access the dimensions of an ndarray as a Perl list and otherwise determine the size of an ndarray with several methods. The important ones are:</p>
<dl> 
<dt>nelem - the total number of elements in an ndarray</dt> 
 
<dt>ndims - returns the number of dimensions in an ndarray</dt> 
 
<dt>dims - returns the dimension list of an ndarray as a Perl list</dt> 
 
<dt>dim - returns the size of a particular dimension of an ndarray</dt> 

</dl> <h3>Indexing and Dataflow</h3>
<p>PDL maintains a notion of &quot;dataflow&quot; between an ndarray and indexed subfields of that ndarray. When you produce an indexed subfield or single element of a parent ndarray, the child and parent remain attached until you manually disconnect them. This lets you represent the same data different ways within your code -- for example, you can consider an RGB image simultaneously as a collection of (R,G,B) values in a 3 x 1000 x 1000 image, and as three separate 1000 x 1000 color planes stored in different variables. Modifying any of the variables changes the underlying memory, and the changes are reflected in all representations of the data.</p>
<p>There are two important methods that let you control dataflow connections between a child and parent ndarray:</p>
<dl> 
<dt>copy - forces an explicit copy of an ndarray</dt> 
 
<dt>sever - breaks the dataflow connection between an ndarray and its parents (if any)</dt> 

</dl> <h3>Broadcasting and Dimension Order</h3>
<p>Most PDL operations act on the first few dimensions of their ndarray arguments. For example, &quot;sumover&quot; sums all elements along the first dimension in the list (dimension 0). If you feed in a three-dimensional ndarray, then the first dimension is considered the &quot;active&quot; dimension and the later dimensions are &quot;broadcast&quot; dimensions because they are simply looped over. There are several ways to transpose or re-order the dimension list of an ndarray. Those techniques are very fast since they don't touch the underlying data, only change the way that PDL accesses the data. The main dimension ordering functions are:</p>
<dl> 
<dt>mv - moves a particular dimension somewhere else in the dimension list</dt> 
 
<dt>xchg - exchanges two dimensions in the dimension list, leaving the rest alone</dt> 
 
<dt>reorder - allows wholesale mixing of the dimensions</dt> 
 
<dt>clump - clumps together two or more small dimensions into one larger one</dt> 
 
<dt>squeeze - eliminates any dimensions of size 1</dt> 

</dl> <h3>Physical and Dummy Dimensions</h3>
<ul> <li>document Perl level broadcasting (see &quot;broadcast_define&quot; in PDL::Core)</li> <li>broadcastids (see &quot;Explicit broadcasting&quot;)</li> <li>&quot;slice&quot; in PDL::Slices is crucial, useful in niches are &quot;lags&quot; in PDL::Slices and &quot;splitdim&quot; in PDL::Slices</li>
</ul> <h2>Indexing and broadcasting with PDL</h2>
<p>A lot of the flexibility and power of PDL relies on the indexing and looping features of the Perl extension. Indexing allows access to the data of an ndarray in a very flexible way. Broadcasting provides efficient implicit looping functionality (since the loops are implemented as optimized C code).</p>
<p>ndarrays are Perl objects that represent multidimensional arrays and operations on those. In contrast to simple Perl @x style lists the array data is compactly stored in a single block of memory thus taking up a lot less memory and enabling use of fast C code to implement operations (e.g. addition, etc) on ndarrays.</p> <h3>ndarrays can have children</h3>
<p>Central to many of the indexing capabilities of PDL are the relation of &quot;parent&quot; and &quot;child&quot; between ndarrays. Many of the indexing commands create a new ndarray from an existing ndarray. The new ndarray is the &quot;child&quot; and the old one is the &quot;parent&quot;. The data of the new ndarray is defined by a transformation that specifies how to generate (compute) its data from the parent's data.</p>
<p>Another way to interpret the ndarrays created by our indexing commands is to view them as a kind of intelligent pointer that points back to some portion or all of its parent's data. Therefore, it is not surprising that the parent's data (or a portion of it) changes when manipulated through this &quot;pointer&quot;. We will further illustrate the pointer/dataflow analogies in the context of some of the examples later on.</p>
<p>There are two different implementations of this &quot;smart pointer&quot; relationship: the first one, which is a little slower but works for any transformation is simply to do the transformation forwards and backwards as necessary. The other is to consider the child ndarray a &quot;virtual&quot; ndarray, which only stores a pointer to the parent and access information so that routines which use the child ndarray actually directly access the data in the parent. If the virtual ndarray is given to a routine which cannot use it, PDL transparently physicalizes the virtual ndarray before letting the routine use it.</p>
<p>Currently (still true as of 2.086) all transformations which are &quot;affine&quot;, i.e. the indices of the data item in the parent ndarray are determined by a linear transformation (+ constant) from the indices of the child ndarray result in virtual affine, or &quot;vaffine&quot; ndarrays. All other indexing routines (e.g. &quot;-&gt;index(...)&quot;) result in physical ndarrays. All routines compiled by PP can accept affine ndarrays, except those routines that pass pointers to external library functions, and those will simply be &quot;physicalised&quot; (memory allocated, data copied in). There will then be dataflow back and forth, in a lazy-evaluation way. See PDL::Dataflow for more.</p>
<p>Note that whether something is affine or not does not affect the semantics of what you do in any way: both</p>

<pre> $x-&gt;index(...) .= 5;
 $x-&gt;slice(...) .= 5;
</pre>
<p>change the data in $x. The affinity does, however, have a significant impact on memory usage and performance.</p> <h3>Slicing ndarrays</h3>
<p>Probably the most important application of the concept of parent/child ndarrays is the representation of rectangular slices of a physical ndarray by a virtual ndarray. Having talked long enough about concepts let's get more specific. Suppose we are working with a 2D ndarray representing a 5x5 image (it's unusually small so that we can print it without filling several screens full of digits).</p>

<pre> pdl&gt; $im = sequence(5,5)
 pdl&gt; p $im
 [
  [ 0  1  2  3  4]
  [ 5  6  7  8  9]
  [10 11 12 13 14]
  [15 16 17 18 19]
  [20 21 22 23 24]
 ]
 pdl&gt; help vars
 PDL variables in package main::
 Name         Type   Dimension       Flow  State          Mem
 ----------------------------------------------------------------
 $im          Double D [5,5]                P            0.20Kb
</pre>
<p>The interactive &quot;perldl&quot; shells that come with PDL have a &quot;help vars&quot; command that provides information about ndarrays. Use &quot;help help&quot; for more.</p>
<p>Now suppose we want to create a 1-D ndarray that just references one line of the image, say line 2; or an ndarray that represents all even lines of the image (imagine we have to deal with even and odd frames of an interlaced image due to some peculiar behaviour of our frame grabber). As another frequent application of slices we might want to create an ndarray that represents a rectangular region of the image with top and bottom reversed. All these effects (and many more) can be easily achieved with the powerful &quot;slice&quot; function:</p>

<pre> pdl&gt; $line = $im-&gt;slice(':,(2)')
 pdl&gt; $even = $im-&gt;slice(':,1:-1:2')
 pdl&gt; $area = $im-&gt;slice('3:4,3:1')
 pdl&gt; help vars  # or just PDL-&gt;vars
 PDL variables in package main::
 Name         Type   Dimension       Flow  State          Mem
 ----------------------------------------------------------------
 $even        Double D [5,2]                -C           0.00Kb
 $im          Double D [5,5]                P            0.20Kb
 $line        Double D [5]                  -C           0.00Kb
 $area        Double D [2,3]                -C           0.00Kb
</pre>
<p>All three &quot;child&quot; ndarrays are children of $im or in the other (largely equivalent) interpretation pointers to data of $im. Operations on those virtual ndarrays access only those portions of the data as specified by the argument to slice. So we can just print line 2:</p>

<pre> pdl&gt; p $line
 [10 11 12 13 14]
</pre>
<p>Also note the difference in the &quot;Flow State&quot; of $area above and below:</p>

<pre> pdl&gt; p $area
 pdl&gt; help $area
 This variable is Double D [2,3]                VC           0.00Kb
</pre>
<p>The following demonstrates that $im and $line really behave as you would expect from a pointer-like object (or in the dataflow picture: the changes in $line's data are propagated back to $im):</p>

<pre> pdl&gt; $im++
 pdl&gt; p $line
 [11 12 13 14 15]
 pdl&gt; $line += 2
 pdl&gt; p $im
 [
  [ 1  2  3  4  5]
  [ 6  7  8  9 10]
  [13 14 15 16 17]
  [16 17 18 19 20]
  [21 22 23 24 25]
 ]
</pre>
<p>Note how assignment operations on the child virtual ndarrays change the parent physical ndarray and vice versa (however, the basic &quot;=&quot; assignment doesn't, use &quot;.=&quot; to obtain that effect. See below for the reasons). The virtual child ndarrays are something like &quot;live links&quot; to the &quot;original&quot; parent ndarray. As previously said, they can be thought of to work similar to a C-pointer. But in contrast to a C-pointer they carry a lot more information. Firstly, they specify the structure of the data they represent (the dimensionality of the new ndarray) and secondly, specify how to create this structure from its parent's data (the way this works is buried in the internals of PDL and not important for you to know anyway (unless you want to hack the core in the future or would like to become a PDL guru in general - for a definition of this strange creature see PDL::Internals).</p>
<p>The previous examples have demonstrated typical usage of the slice function. Since the slicing functionality is so important here is an explanation of the syntax for the string argument to slice:</p>

<pre> $vpdl = $x-&gt;slice('ind0,ind1...')
</pre>
<p>where &quot;ind0&quot; specifies what to do with index No 0 of the ndarray $x, etc. Each element of the comma separated list can have one of the following forms:</p>
<dl> 
<dt>':'</dt> 
<dd>Use the whole dimension</dd> 
<dt>'n'</dt> 
<dd>Use only index &quot;n&quot;. The dimension of this index in the resulting virtual ndarray is 1. An example involving those first two index formats:  <pre> pdl&gt; $column = $im-&gt;slice('2,:')
 pdl&gt; $row = $im-&gt;slice(':,0')
 pdl&gt; p $column
 [
  [ 3]
  [ 8]
  [15]
  [18]
  [23]
 ]
 pdl&gt; p $row
 [
  [1 2 3 4 5]
 ]
 pdl&gt; help $column
 This variable is Double D [1,5]                VC           0.00Kb
 pdl&gt; help $row
 This variable is Double D [5,1]                VC           0.00Kb
    </pre> </dd> 
<dt>'(n)'</dt> 
<dd>Use only index &quot;n&quot;. This dimension is removed from the resulting ndarray (relying on the fact that a dimension of size 1 can always be removed). The distinction between this case and the previous one becomes important in assignments where left and right hand side have to have appropriate dimensions.  <pre> pdl&gt; $line = $im-&gt;slice(':,(0)')
 pdl&gt; help $line
 This variable is Double D [5]                  -C           0.00Kb
 pdl&gt; p $line
 [1 2 3 4 5]
    </pre> <p>Spot the difference to the previous example?</p> </dd> 
<dt>'n1:n2' or 'n1:n2:n3'</dt> 
<dd>Take the range of indices from &quot;n1&quot; to &quot;n2&quot; or (second form) take the range of indices from &quot;n1&quot; to &quot;n2&quot; with step &quot;n3&quot;. An example for the use of this format is the previous definition of the sub-image composed of even lines.  <pre> pdl&gt; $even = $im-&gt;slice(':,1:-1:2')
    </pre> <p>This example also demonstrates that negative indices work like they do for normal Perl style arrays by counting backwards from the end of the dimension. If &quot;n2&quot; is smaller than &quot;n1&quot; (in the example -1 is equivalent to index 4) the elements in the virtual ndarray are effectively reverted with respect to its parent.</p> </dd> 
<dt>'*[n]'</dt> 
<dd>Add a dummy dimension. The size of this dimension will be 1 by default or equal to &quot;n&quot; if the optional numerical argument is given. <p>Now, this is really something a bit strange on first sight. What is a dummy dimension? A dummy dimension inserts a dimension where there wasn't one before. How is that done ? Well, in the case of the new dimension having size 1 it can be easily explained by the way in which you can identify a vector (with &quot;m&quot; elements) with an &quot;(1,m)&quot; or &quot;(m,1)&quot; matrix. The same holds obviously for higher dimensional objects. More interesting is the case of a dummy dimensions of size greater than one (e.g. &quot;slice('*5,:')&quot;). This works in the same way as a call to the dummy function creates a new dummy dimension. So read on and check its explanation below.</p> </dd>
</dl>
<p><i>Generalised diagonals</i></p>
<p>With &quot;diagonal&quot; in PDL::Slices you can make <i>generalised diagonals</i>. The best way to explain it is probably to give an example, here we make an ndarray that refers to the elements along the space diagonal of its parent ndarray (a cube):</p>

<pre> $cube = zeroes(5,5,5);
 $sdiag = $cube-&gt;diagonal(1..3);
</pre>
<p>The above command creates a virtual ndarray that represents the diagonal along the parents' dimension no. 0, 1 and 2 and makes its dimension 0 (the only dimension) of it. You use the extended syntax if the dimension sizes of the parent dimensions you want to build the diagonal from have different sizes or you want to reverse the sequence of elements in the diagonal, e.g.</p>

<pre> $rect = zeroes(12,3,5,6,2);
 $vpdl = $rect-&gt;slice('2:7,0:1,(4),5:4'); # now 6,2,2,2
 $vpdl = $vpdl-&gt;diagonal(1..3); # now 6,2
</pre>
<p>So the elements of $vpdl will then be related to those of its parent in way we can express as:</p>

<pre>  vpdl(i,j) = rect(i+2,j,4,5-j,j)       0&lt;=i&lt;6, 0&lt;=j&lt;2
</pre> <h3>There are different kinds of assignments in PDL</h3>
<p>The previous examples have already shown that virtual ndarrays can be used to operate on or access portions of data of a parent ndarray. They can also be used as lvalues in assignments (as the use of &quot;++&quot; in some of the examples above has already demonstrated). For explicit assignments to the data represented by a virtual ndarray you have to use the overloaded &quot;.=&quot; operator (which in this context we call <i>propagated</i> <i>assignment</i>). Why can't you use the normal assignment operator &quot;=&quot; ?</p>
<p>Well, you definitely still can use the '=' operator but it wouldn't do what you want. In recent Perls, the '=' operator can be overloaded in the same way as other assignment operators, but for back-compatibility reasons PDL uses '=' for a reference copy, so the variable representing the virtual ndarray (a reference to a blessed thingy) would, after the assignment, just contain the reference to another blessed thingy which would behave to future assignments as a &quot;physical&quot; copy of the original rvalue.</p>
<p>E.g.</p>

<pre> pdl&gt; $line = $im-&gt;slice(':,(2)')
 pdl&gt; $line = zeroes(5);
 pdl&gt; $line++;
 pdl&gt; p $im
 [
  [ 1  2  3  4  5]
  [ 6  7  8  9 10]
  [13 14 15 16 17]
  [16 17 18 19 20]
  [21 22 23 24 25]
 ]
 pdl&gt; p $line
 [1 1 1 1 1]
</pre>
<p>But using &quot;.=&quot;</p>

<pre> pdl&gt; $line = $im-&gt;slice(':,(2)')
 pdl&gt; $line .= zeroes(5)
 pdl&gt; $line++
 pdl&gt; p $im
 [
  [ 1  2  3  4  5]
  [ 6  7  8  9 10]
  [ 1  1  1  1  1]
  [16 17 18 19 20]
  [21 22 23 24 25]
 ]
 pdl&gt; print $line
 [1 1 1 1 1]
</pre>
<p>Also, you can substitute</p>

<pre> pdl&gt; $line .= 0;
</pre>
<p>for the assignment above (the zero is converted to a scalar ndarray, with no dimensions so it can be assigned to any ndarray).</p>
<p>A nice feature in recent perl versions is lvalue subroutines (i.e., versions 5.6.x and higher including all perls currently supported by PDL). That allows one to use the slicing syntax on both sides of the assignment:</p>

<pre> pdl&gt; $im-&gt;slice(':,(2)') .= xvals(float, 5)
</pre>
<p>Note that there can be a problem with assignments like this when lvalue and rvalue ndarrays refer to overlapping portions of data in the parent ndarray:</p>

<pre> # revert the elements of the first line of $x
 $x-&gt;slice(':,(1)') .= $x-&gt;slice('-1:0,(1)');
</pre>
<p>Currently, the parent data on the right side of the assignments is not copied before the (internal) assignment loop proceeds. Therefore, the outcome of this assignment will depend on the sequence in which elements are assigned and almost certainly <i>not</i> do what you wanted. So the semantics are currently <b>undefined</b> for now and liable to change anytime. To obtain the desired behaviour, use</p>

<pre> $x-&gt;slice(':,(1)') .= $x-&gt;slice('-1:0,(1)')-&gt;copy;
</pre>
<p>which makes a physical copy of the slice or</p>

<pre> $x-&gt;slice(':,(1)') .= $x-&gt;slice('-1:0,(1)')-&gt;sever;
</pre>
<p>which returns the same slice but first severs the connection of the slice to its parent.</p> <h3>Other functions that manipulate dimensions</h3>
<p>Having talked extensively about the slice function it should be noted that this is not the only PDL indexing function. There are additional indexing functions which are also useful (especially in the context of broadcasting which we will talk about later). Here are a list and some examples how to use them.</p>
<dl> 
<dt>&quot;dummy&quot;</dt> 
<dd>inserts a dummy dimension of the size you specify (default 1) at the chosen location. You can't wait to hear how that is achieved? Well, all elements with index &quot;(X,x,Y)&quot; (&quot;0&lt;=x&lt;size_of_dummy_dim&quot;) just map to the element with index &quot;(X,Y)&quot; of the parent ndarray (where &quot;X&quot; and &quot;Y&quot; refer to the group of indices before and after the location where the dummy dimension was inserted.) <p>This example calculates the x coordinate of the centroid of an image (later we will learn that we didn't actually need the dummy dimension thanks to the magic of implicit broadcasting; but using dummy dimensions the code would also work in a broadcast-less world; though once you have worked with PDL broadcasting you wouldn't want to live without them again).</p>  <pre> # centroid
 ($xd,$yd) = $im-&gt;dims;
 $xc = sum($im*xvals($xd)-&gt;dummy(1,$yd))/sum($im);
    </pre> <p>Let's explain how that works in a little more detail. First, the product:</p>  <pre> $xvs = xvals($xd);
 print $xvs-&gt;dummy(1,$yd);      # repeat the line $yd times
 $prod = $im*xvs-&gt;dummy(1,$yd); # form the pixel-wise product with
                                # the repeated line of x-values
    </pre> <p>The rest is then summing the results of the pixel-wise product together and normalizing with the sum of all pixel values in the original image thereby calculating the x-coordinate of the &quot;center of mass&quot; of the image (interpreting pixel values as local mass) which is known as the centroid of an image.</p> <p>Next is a (from the point of view of memory consumption) very cheap conversion from grey-scale to RGB, i.e. every pixel holds now a triple of values instead of a scalar. The three values in the triple are, fortunately, all the same for a grey image, so that our trick works well in that it maps all the three members of the triple to the same source element:</p>  <pre> # a cheap grey-scale to RGB conversion
 $rgb = $grey-&gt;dummy(0,3)
    </pre> <p>Unfortunately this trick cannot be used to convert your old B/W photos to color ones in the way you'd like. :(</p> <p>Note that the memory usage of ndarrays with dummy dimensions is especially sensitive to the internal representation. If the ndarray can be represented as a virtual affine (&quot;vaffine&quot;) ndarray, only the control structures are stored. But if $y in</p>  <pre> $x = zeroes(10000);
 $y = $x-&gt;dummy(1,10000);
    </pre> <p>is made physical by some routine, you will find that the memory usage of your program has suddenly grown by 100Mb.</p> </dd> 
<dt>&quot;diagonal&quot;</dt> 
<dd>replaces two dimensions (which have to be of equal size) by one dimension that references all the elements along the &quot;diagonal&quot; along those two dimensions. Here, we have two examples which should appear familiar to anyone who has ever done some linear algebra. Firstly, make a unity matrix:  <pre> # unity matrix
 $e = zeroes(float, 3, 3); # make everything zero
 $e-&gt;diagonal(0,1) .= 1; # set the elements along the diagonal to 1
 print $e;
    </pre> <p>Or the other diagonal:</p>  <pre> $e-&gt;slice(':-1:0')-&gt;diagonal(0,1) .= 2;
 print $e;
    </pre> <p>(Did you notice how we used the slice function to reverse the sequence of lines before setting the diagonal of the new child, thereby setting the cross diagonal of the parent ?) Or a mapping from the space of diagonal matrices to the field over which the matrices are defined, the trace of a matrix:</p>  <pre> # trace of a matrix
 $trace = sum($mat-&gt;diagonal(0,1));  # sum all the diagonal elements
    </pre> </dd> 
<dt>&quot;xchg&quot; and &quot;mv&quot;</dt> 
<dd>xchg exchanges or &quot;transposes&quot; the two specified dimensions. A straightforward example:  <pre> # transpose a matrix (without explicitly reshuffling data and
 # making a copy)
 $prod = $x x $x-&gt;xchg(0,1);
    </pre> <p>$prod should now be pretty close to the unity matrix if $x is an orthogonal matrix. Often &quot;xchg&quot; will be used in the context of broadcasting but more about that later.</p> <p>mv works in a similar fashion. It moves a dimension (specified by its number in the parent) to a new position in the new child ndarray:</p>  <pre> $y = $x-&gt;mv(4,0);  # make the 5th dimension of $x the first in the
                    # new child $y
    </pre> <p>The difference between &quot;xchg&quot; and &quot;mv&quot; is that &quot;xchg&quot; only changes the position of two dimensions with each other, whereas &quot;mv&quot; inserts the first dimension to the place of second, moving the other dimensions around accordingly.</p> </dd> 
<dt>&quot;clump&quot;</dt> 
<dd>collapses several dimensions into one. Its only argument specifies how many dimensions of the source ndarray should be collapsed (starting from the first). An (admittedly unrealistic) example is a 3D ndarray which holds data from a stack of image files that you have just read in. However, the data from each image really represents a 1D time series and has only been arranged that way because it was digitized with a frame grabber. So to have it again as an array of time sequences you say  <pre> pdl&gt; $seqs = $stack-&gt;clump(2)
 pdl&gt; help vars
 PDL variables in package main::
 Name         Type   Dimension       Flow  State          Mem
 ----------------------------------------------------------------
 $seqs        Double D [8000,50]            -C           0.00Kb
 $stack       Double D [100,80,50]          P            3.05Mb
    </pre> <p>Unrealistic as it may seem, our confocal microscope software writes data (sometimes) this way. But more often you use clump to achieve a certain effect when using implicit or explicit broadcasting.</p> </dd>
</dl> <h3>Calls to indexing functions can be chained</h3>
<p>As you might have noticed in some of the examples above calls to the indexing functions can be nicely chained since all of these functions return a newly created child object. However, when doing extensive index manipulations in a chain be sure to keep track of what you are doing, e.g.</p>

<pre> $x-&gt;xchg(0,1)-&gt;mv(0,4)
</pre>
<p>moves the dimension 1 of $x to position 4 since when the second command is executed the original dimension 1 has been moved to position 0 of the new child that calls the &quot;mv&quot; function. I think you get the idea (in spite of my convoluted explanations).</p> <h3>Propagated assignments ('.=') and dummy dimensions</h3>
<p>A subtlety related to indexing is the assignment to ndarrays containing dummy dimensions of size greater than 1. These assignments (using &quot;.=&quot;) are forbidden since several elements of the lvalue ndarray point to the same element of the parent. As a consequence the value of those parent elements are potentially ambiguous and would depend on the sequence in which the implementation makes the assignments to elements. Therefore, an assignment like this:</p>

<pre> $x = pdl [1,2,3];
 $y = $x-&gt;dummy(1,4);
 $y .= yvals(3,4);
</pre>
<p>can produce unexpected results and the results are explicitly <b>undefined</b>, and will (as of 2.086) throw an error.</p>
<p>From the point of view of dataflow the introduction of greater-size-than-one dummy dimensions is regarded as an irreversible transformation (similar to the terminology in thermodynamics) which precludes backward propagation of assignment to a parent (which you had explicitly requested using the &quot;.=&quot; assignment). A similar problem to watch out for occurs in the context of broadcasting where sometimes dummy dimensions are created implicitly during the broadcast loop (see below).</p> <h3>Reasons for the parent/child (or &quot;pointer&quot;) concept</h3>
<p>It is very memory efficient, with only metadata existing in the child. It provides a very flexible and powerful way of accessing portions of ndarray data.</p> <h3>How to make things physical again</h3>
<p>A &quot;virtual affine&quot; (or &quot;vaffine&quot;) ndarray will be automatically &quot;physicalised&quot; (have memory allocated and its data copied in) if that is requested with the &quot;make_physical&quot; in PDL::Core method, if it is severed, or if it is passed to an operation as a parameter that is marked as &quot;[phys]&quot;. See PDL::PP for more. It will still have dataflow except in the &quot;sever&quot; case.</p> <h2>Broadcasting</h2>
<p>In the previous paragraph on indexing we have already mentioned the term occasionally but now its really time to talk explicitly about &quot;broadcasting&quot; with ndarrays: within the framework of PDL it could probably be loosely defined as an implicit looping facility. It is implicit because you don't specify anything like enclosing for-loops but rather the loops are automatically (or 'magically') generated by PDL based on the dimensions of the ndarrays involved. This should give you a first idea why the index/dimension manipulating functions you have met in the previous paragraphs are especially important and useful in the context of broadcasting. The other ingredient for broadcasting (apart from the ndarrays involved) is a function that is broadcasting aware (generally, these are PDL::PP compiled functions) and that the ndarrays are &quot;broadcast&quot; over. So much about the terminology and now let's try to shed some light on what it all means.</p> <h3>Implicit broadcasting - a first example</h3>
<p>There are two slightly different variants of broadcasting. We start with what we call &quot;implicit broadcasting&quot;. Let's pick a practical example that involves looping of a function over many elements of a ndarray. Suppose we have an RGB image that we want to convert to grey-scale. The RGB image is represented by a 3-dim ndarray &quot;im(3,x,y)&quot; where the first dimension contains the three color components of each pixel and &quot;x&quot; and &quot;y&quot; are width and height of the image, respectively. Next we need to specify how to convert a color-triple at a given pixel into a grey-value (to be a realistic example it should represent the relative intensity with which our color insensitive eye cells would detect that color to achieve what we would call a natural conversion from color to grey-scale). An approximation that works quite well is to compute the grey intensity from each RGB triplet (r,g,b) as a weighted sum</p>

<pre> grey-value = 77/256*r + 150/256*g + 29/256*b =
     inner([77,150,29]/256, [r,g,b])
</pre>
<p>where the last form indicates that we can write this as an inner product of the 3-vector comprising the weights for red, green and blue components with the 3-vector containing the color components. Traditionally, we might have written a function like the following to process the whole image:</p>

<pre> my @dims = $im-&gt;dims;
 # here normally check that first dim has correct size (3), etc
 $grey = zeroes(@dims[1,2]); # make the ndarray for the resulting grey image
 $w = pdl [77,150,29] / 256; # the vector of weights
 for ($j=0; $j&lt;dims[2]; $j++) {
    for ($i=0; $i&lt;dims[1]; $i++) {
        # compute the pixel value
        $tmp = inner($w,$im-&gt;slice(':,(i),(j)'));
        set($grey,$i,$j,$tmp); # and set it in the grey-scale image
    }
 }
</pre>
<p>Now we write the same using broadcasting (noting that &quot;inner&quot; is a broadcasting aware function defined in the PDL::Primitive package)</p>

<pre> $grey = inner($im, pdl([77,150,29]/256));
</pre>
<p>We have ended up with a one-liner that automatically creates the ndarray $grey with the right number and size of dimensions and performs the loops automatically (these loops are implemented as fast C code in the internals of PDL). Well, we still owe you an explanation how this 'magic' is achieved.</p> <h3>How does the example work?</h3>
<p>The first thing to note is that every function that is broadcasting aware (these are without exception functions compiled from concise descriptions by PDL::PP, later just called PP-functions) expects a defined (minimum) number of dimensions (we call them core dimensions) from each of its ndarray arguments. The inner function expects two one-dimensional (input) parameters from which it calculates a zero-dimensional (output) parameter. We write that symbolically as &quot;inner((n),(n),[o]())&quot; and call it &quot;inner&quot;'s <i>signature</i>, where n represents the size of that dimension. n being equal in the first and second parameter means that those dimensions have to be of equal size in any call. As a different example take the outer product which takes two 1D vectors to generate a 2D matrix, symbolically written as &quot;outer((n),(m),[o](n,m))&quot;. The &quot;[o]&quot; in both examples indicates that this (here third) argument is an output argument. In the latter example the dimensions of first and second argument don't have to agree but you see how they determine the size of the two dimensions of the output ndarray.</p>
<p>Here is the point when broadcasting finally enters the game. If you call PP-functions with ndarrays that have <i>more</i> than the required core dimensions the first dimensions of the ndarray arguments are used as the core dimensions and the additional extra dimensions are broadcast over. Let us demonstrate this first with our example above</p>

<pre> $grey = inner($im,$w); # w is the weight vector from above
</pre>
<p>In this case $w is 1D and so supplied just the core dimension, $im is 3D, more specifically &quot;(3,x,y)&quot;. The first dimension (of size 3) is the required core dimension that matches (as required by inner) the first (and only) dimension of $w. The second dimension is the first broadcast dimension (of size &quot;x&quot;) and the third is here the second broadcast dimension (of size &quot;y&quot;). The output ndarray is automatically created (as requested by setting $grey to &quot;null&quot; prior to invocation). The output dimensions are obtained by appending the <i>loop dimensions</i> (here &quot;(x,y)&quot;) to the core output dimensions (here 0D) to yield the final dimensions of the auto-created ndarray (here &quot;0D+2D=2D&quot; to yield a 2D output of size &quot;(x,y)&quot;).</p>
<p>So the above command calls the core functionality that computes the inner product of two 1D vectors &quot;x*y&quot; times with $w and all 1D slices of the form &quot;(':,(i),(j)')&quot; of $im and sets the respective elements of the output ndarray &quot;$grey(i,j)&quot; to the result of each computation. We could write that symbolically as</p>

<pre> $grey(0,0) = f($w,$im(:,(0),(0)))
 $grey(1,0) = f($w,$im(:,(1),(0)))
     .
     .
     .
 $grey(x-2,y-1) = f($w,$im(:,(x-2),(y-1)))
 $grey(x-1,y-1) = f($w,$im(:,(x-1),(y-1)))
</pre>
<p>But this is done automatically by PDL without writing any explicit Perl loops. We see that the command really creates an output ndarray with the right dimensions and sets the elements indeed to the result of the computation for each pixel of the input image.</p>
<p>When even more ndarrays and extra dimensions are involved things get a bit more complicated. We will first give the general rules how the broadcast dimensions depend on the dimensions of input ndarrays enabling you to figure out the dimensionality of an auto-created output ndarray (for any given set of input ndarrays and core dimensions of the PP-function in question). The general rules will most likely appear a bit confusing on first sight so that we'll set out to illustrate the usage with a set of further examples (which will hopefully also demonstrate that there are indeed many practical situations where broadcasting comes in extremely handy).</p> <h3>A call for coding discipline</h3>
<p>Before we point out the other technical details of broadcasting, please note this call for programming discipline when using broadcasting:</p>
<p>In order to preserve human readability, <i>PLEASE</i> comment any nontrivial expression in your code involving broadcasting. Most importantly, for any subroutine, include information at the beginning about what you expect the dimensions to represent (or ranges of dimensions).</p>
<p>As a warning, look at this undocumented function and try to guess what might be going on:</p>

<pre> sub lookup {
   my ($im,$palette) = @_;
   $palette-&gt;xchg(0,1)-&gt;index($im-&gt;indx-&gt;dummy(0,$palette-&gt;dim(0)));
 }
</pre>
<p>Would you agree that it might be difficult to figure out expected dimensions, purpose of the routine, etc ? (If you want to find out what this piece of code does, see below)</p> <h3>How to figure out the loop dimensions</h3>
<p>There are a couple of rules that allow you to figure out number and size of loop dimensions (and if the size of your input ndarrays comply with the broadcasting rules). Dimensions of any ndarray argument are broken down into two groups in the following: Core dimensions (as defined by the PP-function, see <b>Appendix A</b> for a list of PDL primitives) and extra dimensions which comprises all remaining dimensions of that ndarray. For example calling a function &quot;func&quot; with the signature &quot;func((n,m),[o](n))&quot; with an ndarray &quot;$x(2,4,7,1,3)&quot; as &quot;f($x,($o = null))&quot; results in the semantic splitting of x's dimensions into: core dimensions &quot;(2,4)&quot; and extra dimensions &quot;(7,1,3)&quot;.</p>
<dl> 
<dt>R0</dt> 
<dd>Core, or &quot;active&quot;, dimensions are identified with the first N dimensions of the respective ndarray argument (and are required). Any further dimensions are extra dimensions and used to determine the loop dimensions.</dd> 
<dt>R1</dt> 
<dd>The number of (implicit) loop dimensions is equal to the maximal number of extra dimensions taken over the set of ndarray arguments.</dd> 
<dt>R2</dt> 
<dd>The size of each of the loop dimensions is derived from the size of the respective dimensions of the ndarray arguments. The size of a loop dimension is given by the maximal size found in any of the ndarrays having this extra dimension.</dd> 
<dt>R3</dt> 
<dd>If an ndarray doesn't have a loop dimension, in the broadcast loop this ndarray is &quot;promoted&quot; as if having a dummy dimension of size equal to the size of that loop dimension.</dd> 
<dt>R4</dt> 
<dd>For all ndarrays that have a given extra dimension the size must be equal to the size of the loop dimension (as determined by the previous rule) or 1; otherwise you raise a runtime exception. If the size of the extra dimension in an ndarray is 1 it is implicitly treated as a dummy dimension of size equal to (&quot;inflated&quot; to) that loop dim size when performing the broadcast loop.</dd> 
<dt>R5</dt> 
<dd>If output auto-creation is used (by setting the relevant ndarray to &quot;PDL-&gt;null&quot; before invocation) the number of dimensions of the created ndarray is equal to the sum of the number of core output dimensions + number of loop dimensions. The size of the core output dimensions is derived from the relevant dimension of input ndarrays (as specified in the function definition) and the sizes of the other dimensions are equal to the size of the loop dimension it is derived from. The automatically created ndarray will be physical (unless dataflow is in operation).</dd>
</dl>
<p>In this context, note that you can run into the problem with assignment to ndarrays containing greater-than-one dummy dimensions (see above). Although your output ndarray(s) didn't contain any dummy dimensions in the first place they may end up with implicitly created dummy dimensions according to <i>R3</i>.</p>
<p>As an example, suppose we have a (here unspecified) PP-function with the signature:</p>

<pre> func((m,n),(m,n,o),(m),[o](m,o))
</pre>
<p>and you call it with 3 ndarrays &quot;$x(5,3,10,11)&quot;, &quot;$y(5,3,2,10,1,12)&quot;, and &quot;$z(5,1,11,12)&quot; as</p>

<pre> func($x,$y,$z,($d=null))
</pre>
<p>then the number of loop dimensions is 3 (by &quot;R0+R1&quot; from $y and $z) with sizes &quot;(10,11,12)&quot; (by R2); the two output core dimensions are &quot;(5,2)&quot; (from the signature of func) resulting in a 5-dimensional output ndarray $c of size &quot;(5,2,10,11,12)&quot; (see R5) and (the automatically created) $d is derived from &quot;($x,$y,$z)&quot; in a way that can be expressed in pdl pseudo-code as</p>

<pre> $d(:,:,i,j,k) .= func($x(:,:,i,j),$y(:,:,:,i,0,k),$z(:,0,j,k))
    with 0&lt;=i&lt;10, 0&lt;=j&lt;=11, 0&lt;=k&lt;12
</pre>
<p>If we analyze the color to grey-scale conversion again with these rules in mind we note another great advantage of implicit broadcasting. We can call the conversion with an ndarray representing a pixel (im(3)), a line of rgb pixels (&quot;im(3,x)&quot;), a proper color image (&quot;im(3,x,y)&quot;) or a whole stack of RGB images (&quot;im(3,x,y,z)&quot;). As long as $im is of the form &quot;(3,...)&quot; the automatically created output ndarray will contain the right number of dimensions and contain the intensity data as we expect it since the loops have been implicitly performed thanks to <i>implicit</i> <i>broadcasting</i>. You can easily convince yourself that calling with a color pixel $grey is 0D, with a line it turns out 1D grey(x), with an image we get &quot;grey(x,y)&quot; and finally we get a converted image stack &quot;grey(x,y,z)&quot;.</p>
<p>Let's fill these general rules with some more life by going through a couple of further examples. The reader may try to figure out equivalent formulations with explicit for-looping and compare the flexibility of those routines using implicit broadcasting to the explicit formulation. Furthermore, especially when using several broadcast dimensions it is a useful exercise to check the relative speed by doing some benchmark tests (which we still have to do).</p>
<p>First in the row is a slightly reworked centroid example, now coded with broadcasting in mind.</p>

<pre> # broadcast mult to calculate centroid coords, works for stacks as well
 $xc = sumover(($im*xvals($im-&gt;dim(0))-&gt;clump(2)) /
       sumover($im-&gt;clump(2));
</pre>
<p>Let's analyze what's going on step by step. First the product:</p>

<pre> $prod = $im*xvals($im-&gt;dim(0))
</pre>
<p>This will actually work for $im being one, two, three, and higher dimensional. If $im is one-dimensional it's just an ordinary product (in the sense that every element of $im is multiplied with the respective element of xvals(...)), if $im has more dimensions further broadcasting is done by adding appropriate dummy dimensions to xvals(...) according to R3. More importantly, the two sumover operations show a first example of how to make use of the dimension manipulating commands. A quick look at sumover's signature will remind you that it will only &quot;gobble up&quot; the first dimension of a given input ndarray. But what if we want to really compute the sum over all elements of the first two dimensions? Well, nothing keeps us from passing a virtual ndarray into sumover which in this case is formed by clumping the first two dimensions of the &quot;parent ndarray&quot; into one. From the point of view of the parent ndarray the sum is now computed over the first two dimensions, just as we wanted, though sumover has just done the job as specified by its signature. Got it?</p>
<p>Another little finesse of writing the code like that: we intentionally used &quot;sumover($pdl-&gt;clump(2))&quot; instead of sum($pdl) so that we can either pass just an image &quot;(x,y)&quot; or a stack of images &quot;(x,y,t)&quot; into this routine and get either just one x-coordinate or a vector of x-coordinates (of size t) in return.</p>
<p>Another set of common operations are what one could call &quot;projection operations&quot;. These operations take a N-D ndarray as input and return a (N-1)-D &quot;projected&quot; ndarray. These operations are often performed with functions like sumover, prodover, minimum and maximum. Using again images as examples we might want to calculate the maximum pixel value for each line of an image or image stack. We know how to do that</p>

<pre> # maxima of lines (as function of line number and time)
 maximum($stack,($ret=null));
</pre>
<p>But what if you want to calculate maxima per column when implicit broadcasting always applies the core functionality to the first dimension and broadcasts over all others? How can we achieve that instead the core functionality is applied to the second dimension and broadcasting is done over the others. Can you guess it? Yes, we make a virtual ndarray that has the second dimension of the &quot;parent ndarray&quot; as its first dimension using the &quot;mv&quot; command.</p>

<pre> # maxima of columns (as function of column number and time)
 maximum($stack-&gt;mv(1,0),($ret=null));
</pre>
<p>and calculating all the sums of sub-slices over the third dimension is now almost too easy</p>

<pre> # sums of pixels in time (assuming time is the third dim)
 sumover($stack-&gt;mv(2,0),($ret=null));
</pre>
<p>Finally, if you want to apply the operation to all elements (like max over all elements or sum over all elements) regardless of the dimensions of the ndarray in question &quot;clump&quot; comes in handy. As an example look at a definition of &quot;sum&quot; (summarised from <i>Basic/Ufunc/ufunc.pd</i>):</p>

<pre> sub sum {
   PDL::Ufunc::sumover($name-&gt;clump(-1),($tmp=null));
   return $tmp; # return a 0D ndarray
 }
</pre>
<p>We have already mentioned that all basic operations support broadcasting and assignment is no exception. So here are a couple of broadcasted assignments</p>

<pre> pdl&gt; $im = zeroes(byte, 10,20)
 pdl&gt; $line = exp(-rvals(10)**2/9)
 # broadcasted assignment
 pdl&gt; $im .= $line      # set every line of $im to $line
 pdl&gt; $im2 .= 5         # set every element of $im2 to 5
</pre>
<p>By now you probably see how it works and what it does, don't you?</p>
<p>To finish the examples in this paragraph here is a function to create an RGB image from what is called a palette image. The palette image consists of two parts: an image of indices into a color lookup table and the color lookup table itself. [ describe how it works ] We are going to use a PP-function we haven't encoutered yet in the previous examples. It is the aptly named index function, signature &quot;((n),(),[o]())&quot; (see <b>Appendix A</b>) with the core functionality that &quot;index(pdl (0,2,4,5),2,($ret=null))&quot; will return the element with index 2 of the first input ndarray. In this case, $ret will contain the value 4. So here is the example:</p>

<pre> # a broadcasted index lookup to generate an RGB, or RGBA or YMCK image
 # from a palette image (represented by a lookup table $palette and
 # an color-index image $im)
 # you can say just dummy(0) since the rules of broadcasting make it fit
 pdl&gt; index($palette-&gt;xchg(0,1),
               $im-&gt;indx-&gt;dummy(0,$palette-&gt;dim(0)),
               $res=null);
</pre>
<p>Let's go through it and explain the steps involved. Assuming we are dealing with an RGB lookup-table $palette is of size &quot;(3,x)&quot;. First we exchange the dimensions of the palette so that looping is done over the first dimension of $palette (of size 3 that represent r, g, and b components). Now looking at $im, we add a dummy dimension of size equal to the length of the number of components (in the case we are discussing here we could have just used the number 3 since we have 3 color components). We can use a dummy dimension since for red, green and blue color components we use the same index from the original image, e.g. assuming a certain pixel of $im had the value 4 then the lookup should produce the triple</p>

<pre> [palette(0,4),palette(1,4),palette(2,4)]
</pre>
<p>for the new red, green and blue components of the output image. Hopefully by now you have some sort of idea what the above piece of code is supposed to do (it is often actually quite complicated to describe in detail how a piece of broadcasting code works; just go ahead and experiment a bit to get a better feeling for it).</p>
<p>If you have read the broadcasting rules carefully, then you might have noticed that we didn't have to explicitly state the size of the dummy dimension that we created for $im; when we create it with size 1 (the default) the rules of broadcasting make it automatically fit to the desired size (by rule R4, in our example the size would be 3 assuming a palette of size &quot;(3,x)&quot;). Since situations like this do occur often in practice this is actually why rule R4 has been introduced (the part that makes dimensions of size 1 fit to the broadcast loop dim size). So we can just say</p>

<pre> pdl&gt; index($palette-&gt;xchg(0,1),$im-&gt;indx-&gt;dummy(0),($res=null));
</pre>
<p>Again, you can convince yourself that this routine will create the right output if called with a pixel ($im is 0D), a line ($im is 1D), an image ($im is 2D), ..., an RGB lookup table (palette is &quot;(3,x)&quot;) and RGBA lookup table (palette is &quot;(4,x)&quot;, see e.g. OpenGL). This flexibility is achieved by the rules of broadcasting which are made to do the right thing in most situations.</p>
<p>To wrap it all up once again, the general idea is as follows. If you want to achieve looping over certain dimensions and have the <i>core functionality</i> applied to another specified set of dimensions you use the dimension manipulating commands to create a (or several) <i>virtual</i> ndarray(s) so that from the point of view of the <i>parent</i> ndarray(s) you get what you want (always having the signature of the function in question and R1-R5 in mind!). Easy, isn't it?</p>
<p>See &quot;dice&quot; in PDL::Slices, and &quot;dice_axis&quot; in PDL::Slices for more indexed lookups, and &quot;indexND&quot; in PDL::Slices, &quot;whereND&quot; in PDL::Slices, &quot;whichND&quot; in PDL::Slices for even more powerful constructs.</p> <h3>Output auto-creation and PP-function calling conventions</h3>
<p>At this point we have to divert to some technical detail that has to do with the general calling conventions of PP-functions and the automatic creation of output arguments. Basically, there are two ways of invoking PDL routines, namely</p>

<pre> $result = func($x,$y);
</pre>
<p>and</p>

<pre> func($x,$y,$result);
</pre>
<p>If you are only using implicit broadcasting then the output variable can be automatically created by PDL. You flag that to the PP-function by setting the output argument to a special kind of ndarray that is returned from a call to the function &quot;PDL-&gt;null&quot; that returns an essentially &quot;empty&quot; ndarray (for those interested in details there is a flag in the C pdl structure for this). The dimensions of the created ndarray are determined by the rules of implicit broadcasting: the first dimensions are the core output dimensions to which the broadcasting dimensions are appended (which are in turn determined by the dimensions of the input ndarrays as described above). So you can say</p>

<pre> func($x,$y,($result=PDL-&gt;null));
</pre>
<p>or</p>

<pre> $result = func($x,$y)
</pre>
<p>which are <b>exactly</b> equivalent.</p>
<p>Be warned that you can <i>not</i> use output auto-creation when using explicit broadcasting (for reasons explained in the following section on <b>explicit broadcasting</b>, the second variant of broadcasting).</p>
<p>In &quot;tight&quot; loops you probably want to avoid the implicit creation of a temporary ndarray in each step of the loop that comes along with the &quot;functional&quot; style but rather say</p>

<pre> # create output ndarray of appropriate size only at first invocation
 $result = null;
 for (0...$n) {
      func($x,$y,$result); # in all but the first invocation $result
      func2($y);           # is defined and has the right size to
                           # take the output provided $y's dims don't change
      twiddle($result,$x); # do something from $result to $x for iteration
 }
</pre>
<p>The take-home message of this section once more: be aware of the limitation on output creation when using <b>explicit broadcasting</b>.</p> <h3>Explicit broadcasting</h3>
<p>Having so far only talked about the first flavour of broadcasting it is now about time to introduce the second variant. Instead of shuffling around dimensions all the time and relying on the rules of implicit broadcasting to get it all right you sometimes might want to specify in a more explicit way how to perform the broadcast loop. It is probably not too surprising that this variant of the game is called <i>explicit broadcasting</i>. Now, before we create the wrong impression: it is not either <i>implicit</i> or <i>explicit</i>; the two flavours do mix. But more about that later.</p>
<p>The two most used functions with explicit broadcasting are broadcast and unbroadcast. We start with an example that illustrates typical usage of the former:</p>

<pre> # code to show that $mat += $line is different from
 #                   $mat-&gt;broadcast(0) += $line
 # explicit broadcasting to add a vector to each column of a matrix
 pdl&gt; $mat  = zeroes(4,3)
 pdl&gt; $line = pdl (3.1416,2,-2)
 pdl&gt; $mat-&gt;broadcast(0) += $line
</pre>
<p>In this example, &quot;$mat-&gt;broadcast(0)&quot; tells PDL that you want the second dimension of this ndarray to be broadcast over first leading to a broadcast loop that can be expressed as</p>

<pre> for (j=0; j&lt;3; j++) {
    for (i=0; i&lt;4; i++) {
        mat(i,j) += src(j);
    }
 }
</pre>
<p>&quot;broadcast&quot; takes a list of numbers as arguments which explicitly specify which dimensions to broadcast over first. With the introduction of explicit broadcasting the dimensions of an ndarray are conceptually split into three different groups the latter two of which we have already encountered: broadcast dimensions, core dimensions and extra dimensions.</p>
<p>Conceptually, it is best to think of those dimensions of an ndarray that have been specified in a call to &quot;broadcast&quot; as being taken away from the set of normal dimensions and put on a separate stack. So assuming we have an ndarray &quot;x(4,7,2,8)&quot; saying</p>

<pre> $y = $x-&gt;broadcast(2,1)
</pre>
<p>creates a new virtual ndarray of dimension &quot;y(4,8)&quot; (which we call the remaining dims) that also has 2 broadcast dimensions of size &quot;(2,7)&quot;. For the purposes of this document we write that symbolically as &quot;y(4,8){2,7}&quot;. An important difference to the previous examples where only implicit broadcasting was used is the fact that the core dimensions are matched against the <i>remaining dimensions</i> which are not necessarily the first dimensions of the ndarray. We will now specify how the presence of broadcast dimensions changes the rules R1-R5 for broadcast loops (which apply to the special case where none of the ndarray arguments has any broadcast dimensions).</p>
<dl> 
<dt>B0</dt> 
<dd>Core dimensions are matched against the first n <i>remaining dimensions</i> of the ndarray argument (note the difference to R1). Any further <i>remaining dimensions</i> are <i>extra dimensions</i> and are used to determine the <i>implicit loop dimensions</i>.</dd> 
<dt>B1a</dt> 
<dd>The number of <i>implicit loop dimensions</i> is equal to the maximal number of extra dimensions taken over the set of ndarray arguments.</dd> 
<dt>B1b</dt> 
<dd>The number of <i>explicit loop dimensions</i> is equal to the maximal number of broadcast dimensions taken over the set of ndarray arguments.</dd> 
<dt>B1c</dt> 
<dd>The total number of <i>loop dimensions</i> is equal to the sum of <i>explicit loop dimensions</i> and <i>implicit loop dimensions</i>. In the broadcast loop, <i>explicit loop dimensions</i> are broadcasted over first followed by <i>implicit loop dimensions</i>.</dd> 
<dt>B2</dt> 
<dd>The size of each of the <i>loop dimensions</i> is derived from the size of the respective dimensions of the ndarray arguments. It is given by the maximal size found in any ndarrays having this broadcast dimension (for <i>explicit loop dimensions</i>) or extra dimension (for <i>implicit loop dimensions</i>).</dd> 
<dt>B3</dt> 
<dd>This rule applies to any <i>explicit loop dimension</i> as well as any <i>implicit loop dimension</i>. For all ndarrays that have a given <i>broadcast/extra dimension</i> the size must be equal to the size of the respective <i>explicit/implicit loop dimension</i> or 1; otherwise you raise a runtime exception. If the size of a <i>broadcast/extra dimension</i> of an ndarray is one it is implicitly treated as a dummy dimension of size equal to the <i>explicit/implicit loop dimension</i>.</dd> 
<dt>B4</dt> 
<dd>If an ndarray doesn't have a <i>broadcast/extra dimension</i> that corresponds to an <i>explicit/implicit loop dimension</i>, in the broadcast loop this ndarray is treated as if having a dummy dimension of size equal to the size of that loop dimension.</dd> 
<dt>B4a</dt> 
<dd>All ndarrays that do have <i>broadcast dimensions</i> must have the same number of broadcast dimensions.</dd> 
<dt>B5</dt> 
<dd>Output auto-creation cannot be used if any of the ndarray arguments has any <i>broadcast dimensions</i>. Otherwise R5 applies.</dd>
</dl>
<p>The same restrictions apply with regard to implicit dummy dimensions (created by application of B4) as already mentioned in the section on implicit broadcasting: if any of the output ndarrays has an (explicit or implicitly created) greater-than-one dummy dimension a runtime exception will be raised.</p>
<p>Let us demonstrate these rules at work in a generic case. Suppose we have a (here unspecified) PP-function with the signature:</p>

<pre> func((m,n),(m),(),[o](m))
</pre>
<p>and you call it with 3 ndarrays &quot;a(5,3,10,11)&quot;, &quot;b(3,5,10,1,12)&quot;, c(10) and an output ndarray &quot;d(3,11,5,10,12)&quot; (which can here <i>not</i> be automatically created) as</p>

<pre> func($x-&gt;broadcast(1,3),$y-&gt;broadcast(0,3),$c,$d-&gt;broadcast(0,1))
</pre>
<p>From the signature of func and the above call the ndarrays split into the following groups of core, extra and broadcast dimensions (written in the form &quot;pdl(core dims){broadcast dims}[extra dims]&quot;):</p>

<pre> a(5,10){3,11}[] b(5){3,1}[10,12] c(){}[10] d(5){3,11}[10,12]
</pre>
<p>With this to help us along (it is in general helpful to write the arguments down like this when you start playing with broadcasting and want to keep track of what is going on) we further deduce that the number of explicit loop dimensions is 2 (by B1b from $a and $b) with sizes &quot;(3,11)&quot; (by B2); 2 implicit loop dimensions (by B1a from $b and $d) of size &quot;(10,12)&quot; (by B2) and the elements of are computed from the input ndarrays in a way that can be expressed in pdl pseudo-code as</p>

<pre> for (l=0; l&lt;12; l++)
  for (k=0; k&lt;10; k++)
   for (j=0; j&lt;11; j++)         effect of treating it as dummy dim (index j)
    for (i=0; i&lt;3; i++)                       |
       d(i,j,:,k,l) = func(a(:,i,:,j),b(i,:,k,0,l),c(k))
</pre>
<p>Ugh, this example was really not easy in terms of bookkeeping. It serves mostly as an example how to figure out what's going on when you encounter a complicated looking expression. But now it is really time to show that broadcasting is useful by giving some more of our so called &quot;practical&quot; examples.</p>
<p>[ The following examples will need some additional explanations in the future. For the moment please try to live with the comments in the code fragments. ]</p>
<p>Example 1:</p>

<pre> *** inverse of matrix represented by eigvecs and eigvals
 ** given a symmetrical matrix M = A^T x diag(lambda_i) x A
 **    =&gt;  inverse M^-1 = A^T x diag(1/lambda_i) x A
 ** first $tmp = diag(1/lambda_i)*A
 ** then  A^T * $tmp by broadcasted inner product
 # index handling so that matrices print correct under pdl
 $inv .= $evecs*0;  # just copy to get appropriately sized output
 $tmp .= $evecs;    # initialise, no back-propagation
 $tmp-&gt;broadcast(0) /= $evals;    #  broadcasted division
 # and now a matrix multiplication in disguise
 PDL::Primitive::inner($evecs-&gt;xchg(0,1)-&gt;broadcast(-1,1),
                       $tmp-&gt;broadcast(0,-1),
                       $inv-&gt;broadcast(0,1));
 # alternative for matrix mult using implicit broadcasting,
 # first xchg only for transpose
 PDL::Primitive::inner($evecs-&gt;xchg(0,1)-&gt;dummy(1),
                       $tmp-&gt;xchg(0,1)-&gt;dummy(2),
                       ($inv=null));
</pre>
<p>Example 2:</p>

<pre> # outer product by broadcasted multiplication
 # stress that we need to do it with explicit call to my_biop1
 # when using explicit broadcasting
 $res = zeroes($x-&gt;dim(0), $y-&gt;dim(0));
 my_biop1($x-&gt;broadcast(0,-1),$y-&gt;broadcast(-1,0),$res-&gt;(0,1),&quot;*&quot;);
 # similar thing by implicit broadcasting with auto-created ndarray
 $res = $x-&gt;dummy(1) * $y-&gt;dummy(0);
</pre>
<p>Example 3:</p>

<pre> # different use of broadcast and unbroadcast to shuffle a number of
 # dimensions in one go without lots of calls to -&gt;xchg and -&gt;mv
 # use broadcast/unbroadcast to shuffle dimensions around
 # just try it out and compare the child ndarray with its parent
 $trans = $x-&gt;broadcast(4,1,0,3,2)-&gt;unbroadcast;
</pre>
<p>Example 4:</p>

<pre> # calculate a couple of bounding boxes
 # $bb will hold BB as [xmin,xmax],[ymin,ymax],[zmin,zmax]
 # we use again broadcast and unbroadcast to shuffle dimensions around
 pdl&gt; $bb = zeroes(double, 2, 3);
 pdl&gt; minimum($vertices-&gt;broadcast(0)-&gt;clump-&gt;unbroadcast(1), $bb-&gt;slice('(0),:'));
 pdl&gt; maximum($vertices-&gt;broadcast(0)-&gt;clump-&gt;unbroadcast(1), $bb-&gt;slice('(1),:'));
</pre>
<p>Example 5:</p>

<pre> # calculate a self-rationed (i.e. self normalized) sequence of images
 # uses explicit broadcasting and an implicitly broadcasted division
 $stack = read_image_stack();
 # calculate the average (per pixel average) of the first $n+1 images
 $aver = zeroes([stack-&gt;dims]-&gt;[0,1]);  # make the output ndarray
 sumover($stack-&gt;slice(&quot;:,:,0:$n&quot;)-&gt;broadcast(0,1),$aver);
 $aver /= ($n+1);
 $stack /= $aver;  # normalize the stack by doing a broadcasted division
 # implicit versus explicit
 # alternatively calculate $aver with implicit broadcasting and auto-creation
 sumover($stack-&gt;slice(&quot;:,:,0:$n&quot;)-&gt;mv(2,0),($aver=null));
 $aver /= ($n+1);
 #
</pre> <h3>Implicit versus explicit broadcasting</h3>
<p>In this paragraph we are going to illustrate when explicit broadcasting is preferable over implicit broadcasting and vice versa. But then again, this is probably not the best way of putting the case since you already know: the two flavours do mix. So, it's more about how to get the best of both worlds and, anyway, in the best of Perl traditions: TIMTOWTDI !</p>
<p>[ Sorry, this still has to be filled in in a later release; either refer to above examples or choose some new ones ]</p>
<p>Finally, this may be a good place to justify all the technical detail we have been going on about for a couple of pages: why broadcasting?</p>
<p>Well, code that uses broadcasting should be (considerably) faster than code that uses explicit for-loops (or similar Perl constructs) to achieve the same functionality. Especially on supercomputers (with vector computing facilities/parallel processing) PDL broadcasting is implemented in a way that takes advantage of the additional facilities of these machines. Furthermore, it is a conceptually simple construct (though technical details might get involved at times) and can <i>greatly</i> reduce the syntactical complexity of PDL code (but keep the admonition for documentation in mind). Once you are comfortable with the <i>broadcasting</i> way of thinking (and coding) it shouldn't be too difficult to understand code that somebody else has written (provided they gave you an idea what expected input dimensions are, etc.). As a general tip to increase the performance of your code: if you have to introduce a loop into your code try to reformulate the problem so that you can use broadcasting to perform the loop (as with anything there are exceptions to this rule of thumb; but the authors of this document tend to think that these are rare cases ;).</p> <h2>PDL::PP</h2> <h3>An easy way to define functions that are aware of indexing and broadcasting (and the universe and everything)</h3>
<p>PDL::PP is part of the PDL distribution. It is used to generate functions that are aware of indexing and broadcasting rules from very concise descriptions. It can be useful for you if you want to write your own functions or if you want to interface functions from an external library so that they support indexing and broadcasting (and maybe dataflow as well, see PDL::Dataflow). For further details check PDL::PP.</p> <h2>Appendix A</h2> <h3>signatures of standard PDL::PP compiled functions</h3>
<p>A selection of signatures of PDL primitives to show how many dimensions PP compiled functions gobble up (and therefore you can figure out what will be broadcasted over). Most of those functions are the basic ones defined in &quot;Primitive.pd&quot;</p>

<pre> # functions in Primitive.pd
 #
 axisvalues     ([o](n))
 inner      ((n),(n),[o]())
 outer      ((n),(m),[o](n,m))
 innerwt    ((n),(n),(n),[o]())
 inner2         ((m),(m,n),(n),[o]())
 inner2d      ((n,m),(n,m),[o]())
 inner2t    ((j,n),(n,m),(m,k),[o](j,k))
 wtstat     ((n),(n),(),[o],())
 # functions in Ufunc.pd
 #
 sumover    ((n),[o]())
 prodover   ((n),[o]())
 minimum    (1D,[o])
 maximum    (1D,[o])
 index      (1D,0D,[o])    in Slices.pd
 assgn      ((),())        in Ops.pd
 # basic operations
 binary operations ((),(),[o]())
 unary operations  ((),[o]())
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (C) 1997 Christian Soeller (c.soeller@auckland.ac.nz) &amp; Tuomas J. Lukka (lukka@fas.harvard.edu).</p>
