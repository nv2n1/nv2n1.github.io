---

title: "funlib(3)"
name: "funlib"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funlib/"
description: "FunLib – the Funtools Programming Interface"
---

<p>FunLib – the Funtools Programming Interface</p> <h2>SYNOPSIS</h2>
<pre><code>A description of the Funtools library.</code></pre><h2>DESCRIPTION</h2>
<p><b>Introduction to the Funtools Programming Interface</b></p>
<p>To create a Funtools application, you need to include the funtools.h definitions file in your code:</p>

<pre>  #include &lt;funtools.h&gt;
</pre>
<p>You then call Funtools subroutines and functions to access Funtools data. The most important routines are:</p>
<ul> <li>FunOpen: open a Funtools file</li> <li>FunInfoGet: get info about an image or table</li> <li>FunImageGet: retrieve image data</li> <li>FunImageRowGet: retrieve image data by row</li> <li>FunImagePut: output image data</li> <li>FunImageRowPut: output image data by row</li> <li>FunColumnSelect: select columns in a table for access</li> <li>FunTableRowGet: retrieve rows from a table</li> <li>FunTableRowPut: output rows to a table</li> <li>FunClose: close a Funtools file</li>
</ul>
<p>Your program must be linked against the libfuntools.a library, along with the math library. The following libraries also might be required on your system:</p>
<ul> <li>-lsocket -lnsl for socket support</li> <li>-ldl for dynamic loading</li>
</ul>
<p>For example, on a Solaris system using gcc, use the following link line:</p>

<pre>  gcc -o foo foo.c -lfuntools -lsocket -lnsl -ldl -lm
</pre>
<p>On a Solaris system using Solaris cc, use the following link line:</p>

<pre>  gcc -o foo foo.c -lfuntools -lsocket -lnsl -lm
</pre>
<p>On a Linux system using gcc, use the following link line:</p>

<pre>  gcc -o foo foo.c -lfuntools -ldl -lm
</pre>
<p>Once configure has built a Makefile on your platform, the required &quot;extra&quot; libraries (aside from -lm, which always is required) are specified in that file's EXTRA_LIBS variable. For example, under Linux you will find:</p>

<pre>  grep EXTRA_LIBS Makefile
  EXTRA_LIBS      =  -ldl
  ...
</pre>
<p>The Funtools library contains both the zlib library (http://www.gzip.org/zlib/) and Doug Mink's WCS library (http://tdc-www.harvard.edu/software/wcstools/). It is not necessary to put these libraries on a Funtools link line. Include files necessary for using these libraries are installed in the Funtools include directory.</p>
<p><b>Funtools Programming Tutorial</b></p>
<p>The <i>FunOpen()</i> function is used to open a FITS file, an array, or a raw event file:</p>

<pre>  /* open the input FITS file for reading */
  ifun = FunOpen(iname, &quot;r&quot;, NULL);
  /* open the output FITS file for writing, and connect it to the input file */
  ofun = FunOpen(iname, &quot;w&quot;, ifun);
</pre>
<p>A new output file can inherit header parameters automatically from existing input file by passing the input Funtools handle as the last argument to the new file's <i>FunOpen()</i> call as shown above.</p>
<p>For image data, you then can call <i>FunImageGet()</i> to read an image into memory.</p>

<pre>  float buf=NULL;
  /* extract and bin the data section into an image buffer */
  buf = FunImageGet(fun, NULL, &quot;bitpix=-32&quot;);
</pre>
<p>If the (second) buf argument to this call is NULL, buffer space is allocated automatically. The (third) plist argument can be used to specify the return data type of the array. If NULL is specified, the data type of the input file is used.</p>
<p>To process an image buffer, you would generally make a call to <i>FunInfoGet()</i> to determine the dimensions of the image (which may have been changed from the original file dimensions due to Funtools image sectioning on the command line). In a FITS image, the index along the dim1 axis varies most rapidly, followed by the dim2 axis, etc. Thus, to access each pixel in an 2D image, use a double loop such as:</p>

<pre>  buf = FunImageGet(fun, NULL, &quot;bitpix=-32&quot;);
  FunInfoGet(fun, FUN_SECT_DIM1, &amp;dim1, FUN_SECT_DIM2, &amp;dim2, 0);
  for(i=1; i&lt;=dim2; i++){
    for(j=1; j&lt;=dim1; j++){
      ... process buf[((i-1)*dim1)+(j-1)] ...
    }
  }
</pre>
<p>or:</p>

<pre>  buf = FunImageGet(fun, NULL, &quot;bitpix=-32&quot;);
  FunInfoGet(fun, FUN_SECT_DIM1, &amp;dim1, FUN_SECT_DIM2, &amp;dim2, 0);
  for(i=0; i&lt;(dim1*dim2); i++){
    ... process buf[i] ...
  }
</pre>
<p>Finally, you can write the resulting image to disk using <i>FunImagePut()</i>:</p>

<pre>  FunImagePut(fun2, buf, dim1, dim2, -32, NULL);
</pre>
<p>Note that Funtools automatically takes care of book-keeping tasks such as reading and writing FITS headers (although you can, of course, write your own header or add your own parameters to a header).</p>
<p>For binary tables and raw event files, a call to <i>FunOpen()</i> will be followed by a call to the <i>FunColumnSelect()</i> routine to select columns to be read from the input file and/or written to the output file:</p>

<pre>  typedef struct evstruct{
    double time;
    int time2;
  } *Ev, EvRec;
  FunColumnSelect(fun, sizeof(EvRec), NULL,
                  &quot;time&quot;,      &quot;D&quot;,     &quot;rw&quot;,  FUN_OFFSET(Ev, time),
                  &quot;time2&quot;,     &quot;J&quot;,     &quot;w&quot;,   FUN_OFFSET(Ev, time2),
                  NULL);
</pre>
<p>Columns whose (third) mode argument contains an &quot;r&quot; are &quot;readable&quot;, i.e., columns will be read from the input file and converted into the data type specified in the call's second argument. These columns values then are stored in the specified offset of the user record structure. Columns whose mode argument contains a &quot;w&quot; are &quot;writable&quot;, i.e., these values will be written to the output file. The <i>FunColumnSelect()</i> routine also offers the option of automatically merging user columns with the original input columns when writing the output rows.</p>
<p>Once a set of columns has been specified, you can retrieve rows using <i>FunTableRowGet()</i>, and write the rows using <i>FunTableRowPut()</i>:</p>

<pre>  Ev ebuf, ev;
  /* get rows -- let routine allocate the array */
  while( (ebuf = (Ev)FunTableRowGet(fun, NULL, MAXROW, NULL, &amp;got)) ){
    /* process all rows */
    for(i=0; i&lt;got; i++){
      /* point to the i'th row */
      ev = ebuf+i;
      /* time2 is generated here */
      ev-&gt;time2 = (int)(ev-&gt;time+.5);
      /* change the input time as well */
      ev-&gt;time = -(ev-&gt;time/10.0);
    }
    /* write out this batch of rows with the new column */
    FunTableRowPut(fun2, (char *)ebuf, got, 0, NULL);
    /* free row data */
    if( ebuf ) free(ebuf);
  }
</pre>
<p>The input rows are retrieved into an array of user structs, which can be accessed serially as shown above. Once again, Funtools automatically takes care of book-keeping tasks such as reading and writing FITS headers (although you can, of course, write your own header or add your own parameters to a header).</p>
<p>When all processing is done, you can call <i>FunClose()</i> to close the file(s):</p>

<pre>  FunClose(fun2);
  FunClose(fun);
</pre>
<p>These are the basics of processing FITS files (and arrays or raw event data) using Funtools. The routines in these examples are described in more detail below, along with a few other routines that support parameter access, data flushing, etc.</p>
<p><b>Compiling and Linking</b></p>
<p>To create a Funtools application, a software developer will include the funtools.h definitions file in Funtools code:</p>

<pre>  #include &lt;funtools.h&gt;
</pre>
<p>The program is linked against the libfuntools.a library, along with the math library (and the dynamic load library, if the latter is available on your system):</p>

<pre>  gcc -o foo foo.c -lfuntools -ldl -lm
</pre>
<p>If gcc is used, Funtools filtering can be performed using dynamically loaded shared objects that are built at run-time. Otherwise, filtering is performed using a slave process.</p>
<p>Funtools has been built on the following systems:</p>
<ul> <li>Sun/Solaris 5.X</li> <li>Linux/RedHat Linux 5.X,6.X,7.X</li> <li>Dec Alpha/OSF1 V4.X</li> <li>WindowsNT/Cygwin 1.0</li> <li>SGI/IRIX64 6.5</li>
</ul>
<p><b>A Short Digression on Subroutine Order</b></p>
<p>There is a natural order for all I/O access libraries. You would not think of reading a file without first opening it, or writing a file after closing it. A large part of the experiment in funtools is to use the idea of &quot;natural order&quot; as a means of making programming easier. We do this by maintaining the state of processing for a given funtools file, so that we can do things like write headers and flush extension padding at the right time, without you having to do it.</p>
<p>For example, if you open a new funtools file for writing using <i>FunOpen()</i>, then generate an array of image data and call <i>FunImagePut()</i>, funtools knows to write the image header automatically. There is no need to think about writing a standard header. Of course, you can add parameters to the file first by calling one of the <i>FunParamPut()</i> routines, and these parameters will automatically be added to the header when it is written out. There still is no need to write the header explicitly.</p>
<p>Maintaining state in this way means that there are certain rules of order which should be maintained in any funtools program. In particular, we strongly recommend the following ordering rules be adhered to:</p>
<ul> <li>When specifying that input extensions be copied to an output file via a reference handle, open the output file <b>before</b> reading the input file. (Otherwise the initial copy will not occur).</li> <li>Always write parameters to an output file using one of the <i>FunParamPut()</i> calls <b>before</b> writing any data. (This is a good idea for all FITS libraries, to avoid having to recopy data is the FITS header needs to be extended by adding a single parameter.)</li> <li>If you retrieve an image, and need to know the data type, use the FUN_SECT_BITPIX option of <i>FunInfoGet()</i>, <b>after</b> calling <i>FunImageGet()</i>, since it is possible to change the value of BITPIX from the latter.</li> <li>When specifying that input extensions be copied to an output file via a reference handle, close the output file <b>before</b> closing input file, or else use <i>FunFlush()</i> explicitly on the output file <b>before</b> closing the input file. (Otherwise the final copy will not occur).</li>
</ul>
<p>We believe that these are the natural rules that are implied in most FITS programming tasks. However, we recognize that making explicit use of &quot;natural order&quot; to decide what automatic action to take on behalf of the programmer is experimental. Therefore, if you find that your needs are not compatible with our preferred order, please let us know -- it will be most illuminating for us as we evaluate this experiment.</p>
<p><b>Funtools Programming Examples</b></p>
<p>The following complete coding examples are provided to illustrate the simplicity of Funtools applications. They can be found in the funtest subdirectory of the Funtools distribution. In many cases, you should be able to modify one of these programs to generate your own Funtools program:</p>
<ul> <li>evread.c: read and write binary tables</li> <li>evcols.c: add column and rows to binary tables</li> <li>evmerge.c: merge new columns with existing columns</li> <li>evnext.c: manipulate raw data pointers</li> <li>imblank.c: blank out image values below a threshold</li> <li>asc2fits.c: convert a specific ASCII table to FITS binary table</li>
</ul>
<p><b>The Funtools Programming Reference Manual</b></p>
<p>#include &lt;funtools.h&gt;</p>
<p>Fun FunOpen(char *name, char *mode, Fun ref)</p>
<p>void *FunImageGet(Fun fun, void *buf, char *plist)</p>
<p>int FunImagePut(Fun fun, void *buf, int dim1, int dim2, int bitpix, char *plist)</p>
<p>void * FunImageRowGet(Fun fun, void *buf, int rstart, int rstop, char *plist)</p>
<p>void * FunImageRowPut(Fun fun, void *buf, int rstart, int rstop, int dim1, int dim2, int bitpix, char *plist)</p>
<p>int FunColumnSelect(Fun fun, int size, char *plist, ...)</p>
<p>void FunColumnActivate(Fun fun, char *s, char *plist)</p>
<p>int FunColumnLookup(Fun fun, char *s, int which, char **name, int *type, int *mode, int *offset, int *n, int *width)</p>
<p>void *FunTableRowGet(Fun fun, void *rows, int maxrow, char *plist, int *nrow)</p>
<p>int FunTableRowPut(Fun fun, void *rows, int nev, int idx, char *plist)</p>
<p>int FunParamGetb(Fun fun, char *name, int n, int defval, int *got)</p>
<p>int FunParamGeti(Fun fun, char *name, int n, int defval, int *got)</p>
<p>double FunParamGetd(Fun fun, char *name, int n, double defval, int *got)</p>
<p>char *FunParamGets(Fun fun, char *name, int n, char *defval, int *got)</p>
<p>int FunParamPutb(Fun fun, char *name, int n, int value, char *comm, int append)</p>
<p>int FunParamPuti(Fun fun, char *name, int n, int value, char *comm, int append)</p>
<p>int FunParamPutd(Fun fun, char *name, int n, double value, int prec, char *comm, int append)</p>
<p>int FunParamPuts(Fun fun, char *name, int n, char *value, char *comm, int append)</p>
<p>int FunInfoGet(Fun fun, int type, ...)</p>
<p>int FunInfoPut(Fun fun, int type, ...)</p>
<p>void FunFlush(Fun fun, char *plist)</p>
<p>void FunClose(Fun fun)</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
