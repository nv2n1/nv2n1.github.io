---

title: "funcolumnactivate(3)"
name: "funcolumnactivate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funcolumnactivate/"
description: "FunColumnActivate – activate Funtools columns"
---

<p>FunColumnActivate – activate Funtools columns</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  void FunColumnActivate(Fun fun, char *s, char *plist)</code></pre><h2>DESCRIPTION</h2>
<p>The <b></b><b><i>FunColumnActivate()</i></b><b></b> routine determines which columns (set up by <i>FunColumnSelect()</i>) ultimately will be read and/or written. By default, all columns that are selected using <i>FunColumnSelect()</i> are activated. The <i>FunColumnActivate()</i> routine can be used to turn off/off activation of specific columns.</p>
<p>The first argument is the Fun handle associated with this set of columns. The second argument is a space-delimited list of columns to activate or de-activate. Columns preceded by &quot;+&quot; are activated and columns preceded by a &quot;-&quot; are de-activated. If a column is named without &quot;+&quot; or &quot;-&quot;, it is activated. The reserved strings &quot;$region&quot; and '$n' are used to activate a special columns containing the filter region value and row value, respectively, associated with this row. For example, if a filter containing two circular regions is specified as part of the Funtools file name, this column will contain a value of 1 or 2, depending on which region that row was in. The reserved strings &quot;$x&quot; and &quot;$y&quot; are used to activate the current binning columns. Thus, if the columns DX and DY are specified as binning columns:</p>

<pre>  [sh $] fundisp foo.fits[bincols=(DX,DY)]
</pre>
<p>then &quot;$x&quot; and &quot;$y&quot; will refer to these columns in a call to <i>FunColumnActivate()</i>.</p>
<p>In addition, if the activation string contains only columns to be activated, then the routine will de-activate all other columns. Similarly, if the activation string contains only columns to de-activate, then the routine will activate all other columns before activating the list. This makes it simple to change the activation state of all columns without having to know all of the column names. For example:</p>
<ul> <li><b>&quot;pi pha time&quot;</b> # only these three columns will be active</li> <li><b>&quot;-pi -pha -time&quot;</b> # all but these columns will be active</li> <li><b>&quot;pi -pha&quot;</b> # only pi is active, pha is not, others are not</li> <li><b>&quot;+pi -pha&quot;</b> # same as above</li> <li><b>&quot;pi -pha -time&quot;</b> # only pi is active, all others are not</li> <li><b>&quot;pi pha&quot;</b> # pha and pi are active, all others are not</li> <li><b>&quot;pi pha -x -y&quot;</b> # pha and pi are active, all others are not</li>
</ul>
<p>You can use the column activation list to reorder columns, since columns are output in the order specified. For example:</p>

<pre>  # default output order
  fundisp snr.ev'[cir 512 512 .1]' 
         X        Y      PHA       PI                  TIME       DX       DY
  -------- -------- -------- -------- --------------------- -------- --------
       512      512        6        7     79493997.45854475      578      574
       512      512        8        9     79494575.58943175      579      573
       512      512        5        6     79493631.03866175      578      575
       512      512        5        5     79493290.86521725      578      575
       512      512        8        9     79493432.00990875      579      573
</pre>

<pre>  # re-order the output by specifying explicit order
  fundisp snr.ev'[cir 512 512 .1]' &quot;time x y dy dx pi pha&quot;
                   TIME        X        Y       DY       DX       PI      PHA
  --------------------- -------- -------- -------- -------- -------- --------
      79493997.45854475      512      512      574      578        7        6
      79494575.58943175      512      512      573      579        9        8
      79493631.03866175      512      512      575      578        6        5
      79493290.86521725      512      512      575      578        5        5
      79493432.00990875      512      512      573      579        9        8
</pre>
<p>A &quot;+&quot; sign by itself means to activate all columns, so that you can reorder just a few columns without specifying all of them:</p>

<pre>  # reorder 3 columns and then output the rest
  fundisp snr.ev'[cir 512 512 .1]' &quot;time pi pha +&quot;
                   TIME       PI      PHA        Y        X       DX       DY
  --------------------- -------- -------- -------- -------- -------- --------
      79493997.45854475        7        6      512      512      578      574
      79494575.58943175        9        8      512      512      579      573
      79493631.03866175        6        5      512      512      578      575
      79493290.86521725        5        5      512      512      578      575
      79493432.00990875        9        8      512      512      579      573
</pre>
<p>The column activation/deactivation is performed in the order of the specified column arguments. This means you can mix &quot;+&quot;, &quot;-&quot; (which de-activates all columns) and specific column names to reorder and select columns in one command. For example, consider the following:</p>

<pre>  # reorder and de-activate
  fundisp snr.ev'[cir 512 512 .1]' &quot;time pi pha + -x -y&quot;
                   TIME       PI      PHA       DX       DY
  --------------------- -------- -------- -------- --------
      79493997.45854475        7        6      578      574
      79494575.58943175        9        8      579      573
      79493631.03866175        6        5      578      575
      79493290.86521725        5        5      578      575
      79493432.00990875        9        8      579      573
</pre>
<p>We first activate &quot;time&quot;, &quot;pi&quot;, and &quot;pha&quot; so that they are output first. We then activate all of the other columns, and then de-activate &quot;x&quot; and &quot;y&quot;. Note that this is different from:</p>

<pre>  # probably not what you want ...
  fundisp snr.ev'[cir 512 512 .1]' &quot;time pi pha -x -y +&quot;
                   TIME       PI      PHA        Y        X       DX       DY
  --------------------- -------- -------- -------- -------- -------- --------
      79493997.45854475        7        6      512      512      578      574
      79494575.58943175        9        8      512      512      579      573
      79493631.03866175        6        5      512      512      578      575
      79493290.86521725        5        5      512      512      578      575
      79493432.00990875        9        8      512      512      579      573
</pre>
<p>Here, &quot;x&quot; and &quot;y&quot; are de-activated, but then all columns including &quot;x&quot; and &quot;y&quot; are again re-activated.</p>
<p>Typically, <i>FunColumnActivate()</i> uses a list of columns that are passed into the program from the command line. For example, the code for funtable contains the following:</p>

<pre>  char *cols=NULL;
</pre>

<pre>  /* open the input FITS file */
  if( !(fun = FunOpen(argv[1], &quot;rc&quot;, NULL)) )
    gerror(stderr, &quot;could not FunOpen input file: %s\n&quot;, argv[1]);
</pre>

<pre>  /* set active flag for specified columns */
  if( argc &gt;= 4 ) cols = argv[3];
  FunColumnActivate(fun, cols, NULL);
</pre>
<p>The <i>FunOpen()</i> call sets the default columns to be all columns in the input file. The <i>FunColumnActivate()</i> call then allows the user to control which columns ultimately will be activated (i.e., in this case, written to the new file). For example:</p>

<pre>  funtable test.ev foo.ev &quot;pi pha time&quot;
</pre>
<p>will process only the three columns mentioned, while:</p>

<pre>  funtable test.ev foo.ev &quot;-time&quot;
</pre>
<p>will process all columns except &quot;time&quot;.</p>
<p>If <i>FunColumnActivate()</i> is called with a null string, then the environment variable <b>FUN_COLUMNS</b> will be used to provide a global value, if present. This is the reason why we call the routine even if no columns are specified on the command line (see example above), instead of calling it this way:</p>

<pre>  /* set active flag for specified columns */
  if( argc &gt;= 4 ){
    FunColumnActivate(fun, argv[3], NULL);
  }
</pre> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
