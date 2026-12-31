---

title: "funref(3)"
name: "funref"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funref/"
description: "FunRef – the Funtools Reference Handle"
---

<p>FunRef – the Funtools Reference Handle</p> <h2>SYNOPSIS</h2>
<pre><code>A description of how to use a Funtools reference handle to connect a Funtools input file to an output file.</code></pre><h2>DESCRIPTION</h2>
<p>The Funtools reference handle connects a Funtools input file to a Funtools output file so that parameters (or even whole extensions) can be copied from the one to the other. To make the connection, the Funtools handle of the input file is passed to the final argument of the <i>FunOpen()</i> call for the output file:</p>

<pre>  if( !(ifun = FunOpen(argv[1], &quot;r&quot;, NULL)) )
    gerror(stderr, &quot;could not FunOpen input file: %s\n&quot;, argv[1]);
  if( !(ofun = FunOpen(argv[2], &quot;w&quot;, ifun)) )
    gerror(stderr, &quot;could not FunOpen output file: %s\n&quot;, argv[2]);
</pre>
<p>It does not matter what type of input or output file (or extension) is opened, or whether they are the same type. When the output image or binary table is written using <i>FunImagePut()</i> or <i>FunTableRowPut()</i> an appropriate header will be written first, with parameters copied from the input extension. Of course, invalid parameters will be removed first, e.g., if the input is a binary table and the output is an image, then binary table parameters such as TFORM, TUNIT, etc. parameters will not be copied to the output.</p>
<p>Use of a reference handle also allows default values to be passed to <i>FunImagePut()</i> in order to write out an output image with the same dimensions and data type as the input image. To use the defaults from the input, a value of 0 is entered for dim1, dim2, and bitpix. For example:</p>

<pre>  fun = FunOpen(argv[1], &quot;r&quot;, NULL);
  fun2 = FunOpen(argv[2], &quot;w&quot;, fun);
  buf = FunImageGet(fun, NULL, NULL);
  ... process image data ...
  FunImagePut(fun2, buf, 0, 0, 0, NULL);
</pre>
<p>Of course, you often want to get information about the data type and dimensions of the image for processing. The above code is equivalent to the following:</p>

<pre>  fun = FunOpen(argv[1], &quot;r&quot;, NULL);
  fun2 = FunOpen(argv[2], &quot;w&quot;, fun);
  buf = FunImageGet(fun, NULL, NULL);
  FunInfoGet(fun, FUN_SECT_DIM1, &amp;dim1, FUN_SECT_DIM2, &amp;dim2, 
             FUN_SECT_BITPIX, &amp;bitpix, 0);
  ... process image data ...
  FunImagePut(fun2, buf, dim1, dim2, bitpix, NULL);
</pre>
<p>It is possible to change the reference handle for a given output Funtools handle using the <i>FunInfoPut()</i> routine:</p>

<pre>  /* make the new extension the reference handle for the output file */
  FunInfoPut(fun2, FUN_IFUN, &amp;fun, 0);
</pre>
<p>When this is done, Funtools specially resets the output file to start a new output extension, which is connected to the new input reference handle. You can use this mechanism to process multiple input extensions into a single output file, by successively opening the former and setting the reference handle for the latter. For example:</p>

<pre>  /* open a new output FITS file */
  if( !(fun2 = FunOpen(argv[2], &quot;w&quot;, NULL)) )
    gerror(stderr, &quot;could not FunOpen output file: %s\n&quot;, argv[2]);
  /* process each input extension in turn */
  for(ext=0; ;ext++){
    /* get new extension name */
    sprintf(tbuf, &quot;%s[%d]&quot;, argv[1], ext);
    /* open it -- if we cannot open it, we are done */
    if( !(fun=FunOpen(tbuf, &quot;r&quot;, NULL)) )
      break;
    /* make the new extension the reference handle for the output file */
    FunInfoPut(fun2, FUN_IFUN, &amp;fun, 0);
    ... process ...
    /* flush output extension (write padding, etc.) */
    FunFlush(fun2, NULL);
    /* close the input extension */
    FunClose(fun);
  }
</pre>
<p>In this example, the output file is opened first. Then each successive input extension is opened, and the output reference handle is set to the newly opened input handle. After data processing is performed, the output extension is flushed and the input extension is closed, in preparation for the next input extension.</p>
<p>Finally, a reference handle can be used to copy other extensions from the input file to the output file. Copy of other extensions is controlled by adding a &quot;C&quot; or &quot;c&quot; to the mode string of the <i>FunOpen()</i> call <b>of the input reference file</b>. If &quot;C&quot; is specified, then other extensions are <b>always</b> copied (i.e., copy is forced by the application). If &quot;c&quot; is used, then other extensions are copied if the user requests copying by adding a plus sign &quot;+&quot; to the extension name in the bracket specification. For example, the <b>funtable</b> program utilizes user-specified &quot;c&quot; mode so that the second example below will copy all extensions:</p>

<pre>  # copy only the EVENTS extension
  csh&gt; funtable &quot;test.ev[EVENTS,circle(512,512,10)]&quot; foo.ev
  # copy ALL extensions
  csh&gt; funtable &quot;test.ev[EVENTS+,circle(512,512,10)]&quot; foo.ev
</pre>
<p>When extension copy is specified in the input file, the call to <i>FunOpen()</i> on the input file delays the actual file open until the output file also is opened (or until I/O is performed on the input file, which ever happens first). Then, when the output file is opened, the input file is also opened and input extensions are copied to the output file, up to the specific extension being opened. Processing of input and output extensions then proceed.</p>
<p>When extension processing is complete, the remaining extensions need to be copied from input to output. This can be done explicitly, using the <i>FunFlush()</i> call with the &quot;copy=remaining&quot; plist:</p>

<pre>  FunFlush(fun, &quot;copy=remaining&quot;);
</pre>
<p>Alternatively, this will happen automatically, if the output file is closed <b>before</b> the input file:</p>

<pre>  /* we could explicitly flush remaining extensions that need copying */
  /* FunFlush(fun2, &quot;copy=remaining&quot;); */
  /* but if we close output before input, end flush is done automatically  */
  FunClose(fun2);
  FunClose(fun);
</pre> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
