---

title: "funinfoput(3)"
name: "funinfoput"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funinfoput/"
description: "FunInfoPut – put information into a Funtools struct"
---

<p>FunInfoPut – put information into a Funtools struct</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  int FunInfoPut(Fun fun, int type, char *addr, ...)</code></pre><h2>DESCRIPTION</h2>
<p>The <b></b><b><i>FunInfoPut()</i></b><b></b> routine puts information into a Funtools structure. The first argument is the Fun handle from which information is to be retrieved. After this first required argument comes a variable length list of pairs of arguments. Each pair consists of an integer representing the type of information to store and the address of the new information to store in the struct. The variable list is terminated by a 0. The routine returns the number of put actions performed.</p>
<p>The full list of available information is described above with the <i>FunInfoPut()</i> routine. Although use of this routine is expected to be uncommon, there is one important situation in which it plays an essential part: writing multiple extensions to a single output file.</p>
<p>For input, multiple extensions are handled by calling <i>FunOpen()</i> for each extension to be processed. When opening multiple inputs, it sometimes is the case that you will want to process them and then write them (including their header parameters) to a single output file. To accomplish this, you open successive input extensions using <i>FunOpen()</i> and then call <b></b><b><i>FunInfoPut()</i></b><b></b> to set the Funtools reference handle of the output file to that of the newly opened input extension:</p>

<pre>  /* open a new input extension */
  ifun=FunOpen(tbuf, &quot;r&quot;, NULL)) )
  /* make the new extension the reference handle for the output file */
  FunInfoPut(ofun, FUN_IFUN, &amp;ifun, 0);
</pre>
<p>Resetting FUN_IFUN has same effect as when a funtools handle is passed as the final argument to <i>FunOpen()</i>. The state of the output file is reset so that a new extension is ready to be written. Thus, the next I/O call on the output extension will output the header, as expected.</p>
<p>For example, in a binary table, after resetting FUN_IFUN you can then call <i>FunColumnSelect()</i> to select the columns for output. When you then call <i>FunImagePut()</i> or &lt;A HREF=&quot;./library.html#funtablerowput&quot;&gt;<i>FunTableRowPut()</i>, a new extension will be written that contains the header parameters from the reference extension. Remember to call <i>FunFlush()</i> to complete output of a given extension.</p>
<p>A complete example of this capability is given in the evcol example code. The central algorithm is:</p>
<ul> <li>open the output file without a reference handle</li> <li>loop: open each input extension in turn</li>
</ul> <ul> <li>set the reference handle for output to the newly opened input extension</li> <li>read the input rows or image and perform processing</li> <li>write new rows or image to the output file</li> <li>flush the output</li> <li>close input extension</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>close output file</dd>
</dl>
<p>Note that <i>FunFlush()</i> is called after processing each input extension in order to ensure that the proper padding is written to the output file. A call to <i>FunFlush()</i> also ensures that the extension header is written to the output file in the case where there are no rows to output.</p>
<p>If you wish to output a new extension without using a Funtools reference handle, you can call <i>FunInfoPut()</i> to reset the FUN_OPS value directly. For a binary table, you would then call <i>FunColumnSelect()</i> to set up the columns for this new extension.</p>

<pre>  /* reset the operations performed on this handle */
  int ops=0;
  FunInfoPut(ofun, FUN_OPS, &amp;ops, 0);
  FunColumnSelect(fun, sizeof(EvRec), NULL,
                  &quot;MYCOL&quot;, &quot;J&quot;, &quot;w&quot;, FUN_OFFSET(Ev, mycol),
                  NULL);
</pre>
<p>Once the FUN_OPS variable has been reset, the next I/O call on the output extension will output the header, as expected.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
