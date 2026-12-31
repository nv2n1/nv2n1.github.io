---

title: "funparamput(3)"
name: "funparamput"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funparamput/"
description: "FunParamPut – put a Funtools param value"
---

<p>FunParamPut – put a Funtools param value</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  int FunParamPutb(Fun fun, char *name, int n, int value, char *comm,
                   int append)
  int FunParamPuti(Fun fun, char *name, int n, int value, char *comm,
                   int append)
  int FunParamPutd(Fun fun, char *name, int n, double value, int prec,
                   char *comm, int append)
  int FunParamPuts(Fun fun, char *name, int n, char *value, char *comm,
                   int append)</code></pre><h2>DESCRIPTION</h2>
<p>The four routines <b></b><b><i>FunParamPutb()</i></b><b></b>, <b></b><b><i>FunParamPuti()</i></b><b></b>, <b></b><b><i>FunParamPutd()</i></b><b></b>, and <b></b><b><i>FunParamPuts()</i></b><b></b>, will set the value of a FITS header parameter as a boolean, int, double, and string, respectively.</p>
<p>The first argument is the Fun handle associated with the FITS header being accessed. Normally, the header is associated with the FITS extension that you opened with <b></b><b><i>FunOpen()</i></b><b></b>. However, you can use <i>FunInfoPut()</i> to specify that use of the primary header. In particular, if you set the FUN_PRIMARYHEADER parameter to 1, then the primary header is used for all parameter access until the value is reset to 0. For example:</p>

<pre>  int val;
  FunParamPuti(fun, &quot;NAXIS1&quot;, 0, 10, NULL, 1);       # current header
  val=1;
  FunInfoPut(fun, FUN_PRIMARYHEADER, &amp;val, 0);       # switch to ...
  FunParamPuti(fun, &quot;NAXIS1&quot;, 0, 10, NULL, 1);       # primary header
</pre>
<p>(You also can use the deprecated FUN_PRIMARY macro, to access parameters from the primary header.)</p>
<p>The second argument is the <b>name</b> of the parameter. ( In accordance with FITS standards, the special names <b>COMMENT</b> and <b>HISTORY</b>, as well as blank names, are output without the &quot;= &quot; value indicator in columns 9 and 10.</p>
<p>The third <b>n</b> argument, if non-zero, is an integer that will be added as a suffix to the parameter name. This makes it easy to use a simple loop to process parameters having the same root name. For example, to set the values of TLMIN and TLMAX for each column in a binary table, you can use:</p>

<pre>  for(i=0; i&lt;got; i++){
    FunParamPutd(fun, &quot;TLMIN&quot;, i+1, tlmin[i], 7, &quot;min column val&quot;, 1);
    FunParamPutd(fun, &quot;TLMAX&quot;, i+1, tlmax[i], 7, &quot;max column val&quot;, 1);
  }
</pre>
<p>The fourth <b>defval</b> argument is the value to set. Note that the data type of this argument is different for each specific <i>FunParamPut()</i> call. The <b>comm</b> argument is the comment string to add to this header parameter. Its value can be NULL. The final <b>append</b> argument determines whether the parameter is added to the header if it does not exist. If set to a non-zero value, the header parameter will be appended to the header if it does not exist. If set to 0, the value will only be used to change an existing parameter.</p>
<p>Note that the double precision routine <i>FunParamPutd()</i> supports an extra <b>prec</b> argument after the <b>value</b> argument, in order to specify the precision when converting the double value to ASCII. In general a 20.[prec] format is used (since 20 characters are alloted to a floating point number in FITS) as follows: if the double value being put to the header is less than 0.1 or greater than or equal to 10**(20-2-[prec]), then %20.[prec]e format is used (i.e., scientific notation); otherwise %20.[prec]f format is used (i.e., numeric notation).</p>
<p>As a rule, parameters should be set before writing the table or image. It is, however, possible to update the value of an <b>existing</b> parameter after writing an image or table (but not to add a new one). Such updating only works if the parameter already exists and if the output file is seekable, i.e. if it is a disk file or is stdout being redirected to a disk file.</p>
<p>It is possible to add a new parameter to a header after the data has been written, but only if space has previously been reserved. To reserve space, add a blank parameter whose value is the name of the parameter you eventually will update. Then, when writing the new parameter, specify a value of 2 for the append flag. The parameter writing routine will first look to update an existing parameter, as usual. If an existing parameter is not found, an appropriately-valued blank parameter will be searched for and replaced. For example:</p>

<pre>  /* add blank card to be used as a place holder for IPAR1 update */
  FunParamPuts(fun, NULL, 0, &quot;IPAR1&quot;, &quot;INTEGER Param&quot;, 0);
  ...
  /* write header and data */
  FunTableRowPut(fun, events, got, 0, NULL);
  ...
  /* update param in file after writing data -- note append = 2 here */
  FunParamPuti(fun, &quot;IPAR&quot;, 1, 400, &quot;INTEGER Param&quot;, 2);
</pre>
<p>The parameter routines return a 1 if the routine was successful and a 0 on failure. In general, the major reason for failure is that you did not set the append argument to a non-zero value and the parameter did not already exist in the file.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
