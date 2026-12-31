---

title: "funimagerowput(3)"
name: "funimagerowput"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funimagerowput/"
description: "FunImageRowPut – put row(s) of an image"
---

<p>FunImageRowPut – put row(s) of an image</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  void *FunImageRowPut(Fun fun, void *buf, int rstart, int rstop,
                       int dim1, int dim2, int bitpix, char *plist)</code></pre><h2>DESCRIPTION</h2>
<p>The <b></b><b><i>FunImageRowPut()</i></b><b></b> routine writes one or more image rows to the specified FITS image file. The first argument is the Funtools handle returned by <i>FunOpen()</i>. The second <b>buf</b> argument is a pointer to the row data buffer, while the third and fourth arguments specify the starting and ending rows to write. Valid rows values range from 1 to dim2, i.e., row is one-valued.</p>
<p>The <b>dim1</b>and <b>dim2</b> arguments that follow specify the dimensions, where dim1 corresponds to naxis1 and dim2 corresponds to naxis2. The <b>bitpix</b> argument data type of the image and can have the following FITS-standard values:</p>
<ul> <li>8 unsigned char</li> <li>16 short</li> <li>32 int</li> <li>-32 float</li> <li>-64 double</li>
</ul>
<p>For example:</p>

<pre>  double *drow;
  Fun fun, fun2;
  ... open files ...
  /* get section dimensions */
  FunInfoGet(fun, FUN_SECT_DIM1, &amp;dim1, FUN_SECT_DIM2, &amp;dim2, 0);
  /* allocate one line's worth */
  drow = malloc(dim1*sizeof(double));
  /* retrieve and process each input row (starting at 1) */
  for(i=1; i &lt;= dim2; i++){
    if( !FunImageRowGet(fun, drow, i, i, &quot;bitpix=-64&quot;) )
      gerror(stderr, &quot;can't FunImageRowGet: %d %s\n&quot;, i, iname);
    ... process drow ...
    if( !FunImageRowPut(fun2, drow, i, i, 64, NULL) )
      gerror(stderr, &quot;can't FunImageRowPut: %d %s\n&quot;, i, oname);
  }
  ...
</pre>
<p>The data are assumed to be in the native machine format and will automatically be swapped to big-endian FITS format if necessary. This behavior can be over-ridden with the <b>convert=[true⎪false]</b> keyword in the <b>plist</b> param list string.</p>
<p>When you are finished writing the image, you should call <i>FunFlush()</i> to write out the FITS image padding. However, this is not necessary if you subsequently call <i>FunClose()</i> without doing any other I/O to the FITS file.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
