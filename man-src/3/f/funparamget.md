---

title: "funparamget(3)"
name: "funparamget"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funparamget/"
description: "FunParamGet – get a Funtools param value"
---

<p>FunParamGet – get a Funtools param value</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  int FunParamGetb(Fun fun, char *name, int n, int defval, int *got)
  int FunParamGeti(Fun fun, char *name, int n, int defval, int *got)
  double FunParamGetd(Fun fun, char *name, int n, double defval, int *got)
  char *FunParamGets(Fun fun, char *name, int n, char *defval, int *got)</code></pre><h2>DESCRIPTION</h2>
<p>The four routines <b></b><b><i>FunParamGetb()</i></b><b></b>, <b></b><b><i>FunParamGeti()</i></b><b></b>, <b></b><b><i>FunParamGetd()</i></b><b></b>, and <b></b><b><i>FunParamGets()</i></b><b></b>, return the value of a FITS header parameter as a boolean, int, double, and string, respectively. The string returned by <b></b><b><i>FunParamGets()</i></b><b></b> is a malloc'ed copy of the header value and should be freed when no longer needed.</p>
<p>The first argument is the Fun handle associated with the FITS header being accessed. Normally, the header is associated with the FITS extension that you opened with <b></b><b><i>FunOpen()</i></b><b></b>. However, you can use <i>FunInfoPut()</i> to specify access of the primary header. In particular, if you set the FUN_PRIMARYHEADER parameter to 1, then the primary header is used for all parameter access until the value is reset to 0. For example:</p>

<pre>  int val;
  FunParamGeti(fun, &quot;NAXIS&quot;, 1, 0, &amp;got);              # current header
  val=1;
  FunInfoPut(fun, FUN_PRIMARYHEADER, &amp;val, 0);         # switch to ...
  FunParamGeti(fun, &quot;NAXIS&quot;, 1, 0, &amp;got);              # ... primary header
  FunParamGeti(fun, &quot;NAXIS&quot;, 2, 0, &amp;got);              # ... primary header
  val=0;
  FunInfoPut(fun, FUN_PRIMARYHEADER, &amp;val, 0);         # switch back to ...
  FunParamGeti(fun, &quot;NAXIS&quot;, 2, 0, &amp;got);              # current header
</pre>
<p>Alternatively, you can use the FUN_PRIMARY macro to access parameters from the primary header on a per-parameter basis:</p>

<pre>  FunParamGeti(fun, &quot;NAXIS1&quot;, 0, 0, &amp;got);              # current header
  FunParamGeti(FUN_PRIMARY(fun), &quot;NAXIS1&quot;, 0, 0, &amp;got); # primary header
</pre>
<p>NB - FUN_PRIMARY is deprecated. It makes use of a global parameter and therefore will not not appropriate for threaded applications, when we make funtools thread-safe. We recommend use of <i>FunInfoPut()</i> to switch between the extension header and the primary header.</p>
<p>For output data, access to the primary header is only possible until the header is written out, which usually takes place when the first data are written.</p>
<p>The second argument is the name of the parameter to access. The third <b>n</b> argument, if non-zero, is an integer that will be added as a suffix to the parameter name. This makes it easy to use a simple loop to process parameters having the same root name. For example, to gather up all values of TLMIN and TLMAX for each column in a binary table, you can use:</p>

<pre>  for(i=0, got=1; got; i++){
    fun-&gt;cols[i]-&gt;tlmin = (int)FunParamGeti(fun, &quot;TLMIN&quot;, i+1, 0.0, &amp;got);
    fun-&gt;cols[i]-&gt;tlmax = (int)FunParamGeti(fun, &quot;TLMAX&quot;, i+1, 0.0, &amp;got);
  }
</pre>
<p>The fourth <b>defval</b> argument is the default value to return if the parameter does not exist. Note that the data type of this parameter is different for each specific <i>FunParamGet()</i> call. The final <b>got</b> argument will be 0 if no param was found. Otherwise the data type of the parameter is returned as follows: FUN_PAR_UNKNOWN ('u'), FUN_PAR_COMMENT ('c'), FUN_PAR_LOGICAL ('l'), FUN_PAR_INTEGER ('i'), FUN_PAR_STRING ('s'), FUN_PAR_REAL ('r'), FUN_PAR_COMPLEX ('x').</p>
<p>These routines return the value of the header parameter, or the specified default value if the header parameter does not exist. The returned value is a malloc'ed string and should be freed when no longer needed.</p>
<p>By default, <b></b><b><i>FunParamGets()</i></b><b></b> returns the string value of the named parameter. However, you can use <i>FunInfoPut()</i> to retrieve the raw 80-character FITS card instead. In particular, if you set the FUN_RAWPARAM parameter to 1, then card images will be returned by <i>FunParamGets()</i> until the value is reset to 0.</p>
<p>Alternatively, if the FUN_RAW macro is applied to the name, then the 80-character raw FITS card is returned instead. NB - FUN_RAW is deprecated. It makes use of a global parameter and therefore will not not appropriate for threaded applications, when we make funtools thread-safe. We recommend use of <i>FunInfoPut()</i> to switch between the extension header and the primary header.</p>
<p>Note that in addition to the behaviors described above, the routine <b></b><b><i>FunParamGets()</i></b><b></b> will return the 80 raw characters of the <b>nth</b> FITS card (including the comment) if <b>name</b> is specified as NULL and <b>n</b> is positive. For example, to loop through all FITS header cards in a given extension and print out the raw card, use:</p>

<pre>  for(i=1; ;i++){
    if( (s = FunParamGets(fun, NULL, i, NULL, &amp;got)) ){
      fprintf(stdout, &quot;%.80s\n&quot;, s);
      free(s);
    }
    else{
      break;
    }
  }
</pre> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
