---

title: "funcolumnselect(3)"
name: "funcolumnselect"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funcolumnselect/"
description: "FunColumnSelect – select Funtools columns"
---

<p>FunColumnSelect – select Funtools columns</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  int FunColumnSelect(Fun fun, int size, char *plist, 
                      char *name1, char *type1, char *mode1, int offset1,
                      char *name2, char *type2, char *mode2, int offset2,
                      ...,
                      NULL)
  int FunColumnSelectArr(Fun fun, int size, char *plist, 
                         char **names, char **types, char **modes,
                         int *offsets, int nargs);</code></pre><h2>DESCRIPTION</h2>
<p>The <b></b><b><i>FunColumnSelect()</i></b><b></b> routine is used to select the columns from a Funtools binary table extension or raw event file for processing. This routine allows you to specify how columns in a file are to be read into a user record structure or written from a user record structure to an output FITS file.</p>
<p>The first argument is the Fun handle associated with this set of columns. The second argument specifies the size of the user record structure into which columns will be read. Typically, the <i>sizeof()</i> macro is used to specify the size of a record structure. The third argument allows you to specify keyword directives for the selection and is described in more detail below.</p>
<p>Following the first three required arguments is a variable length list of column specifications. Each column specification will consist of four arguments:</p>
<ul> <li><b>name</b>: the name of the column</li> <li><b>type</b>: the data type of the column as it will be stored in the user record struct (not the data type of the input file). The following basic data types are recognized:</li>
</ul> <ul> <li>A: ASCII characters</li> <li>B: unsigned 8-bit char</li> <li>I: signed 16-bit int</li> <li>U: unsigned 16-bit int (not standard FITS)</li> <li>J: signed 32-bit int</li> <li>V: unsigned 32-bit int (not standard FITS)</li> <li>E: 32-bit float</li> <li>D: 64-bit float</li>
</ul> <p>The syntax used is similar to that which defines the TFORM parameter in FITS binary tables. That is, a numeric repeat value can precede the type character, so that &quot;10I&quot; means a vector of 10 short ints, &quot;E&quot; means a single precision float, etc. Note that the column value from the input file will be converted to the specified data type as the data is read by <i>FunTableRowGet()</i>.</p>
<p>[ A short digression regarding bit-fields: Special attention is required when reading or writing the FITS bit-field type (&quot;X&quot;). Bit-fields almost always have a numeric repeat character preceding the 'X' specification. Usually this value is a multiple of 8 so that bit-fields fit into an integral number of bytes. For all cases, the byte size of the bit-field B is (N+7)/8, where N is the numeric repeat character.</p>
<p>A bit-field is most easily declared in the user struct as an array of type char of size B as defined above. In this case, bytes are simply moved from the file to the user space. If, instead, a short or int scalar or array is used, then the algorithm for reading the bit-field into the user space depends on the size of the data type used along with the value of the repeat character. That is, if the user data size is equal to the byte size of the bit-field, then the data is simply moved (possibly with endian-based byte-swapping) from one to the other. If, on the other hand, the data storage is larger than the bit-field size, then a data type cast conversion is performed to move parts of the bit-field into elements of the array. Examples will help make this clear:</p>
<ul> <li>If the file contains a 16X bit-field and user space specifies a 2B char array[2], then the bit-field is moved directly into the char array.</li> <li>If the file contains a 16X bit-field and user space specifies a 1I scalar short int, then the bit-field is moved directly into the short int.</li> <li>If the file contains a 16X bit-field and user space specifies a 1J scalar int, then the bit-field is type-cast to unsigned int before being moved (use of unsigned avoids possible sign extension).</li> <li>If the file contains a 16X bit-field and user space specifies a 2J int array[2], then the bit-field is handled as 2 chars, each of which are type-cast to unsigned int before being moved (use of unsigned avoids possible sign extension).</li> <li>If the file contains a 16X bit-field and user space specifies a 1B char, then the bit-field is treated as a char, i.e., truncation will occur.</li> <li>If the file contains a 16X bit-field and user space specifies a 4J int array[4], then the results are undetermined.</li>
</ul> <p>For all user data types larger than char, the bit-field is byte-swapped as necessary to convert to native format, so that bits in the resulting data in user space can be tested, masked, etc. in the same way regardless of platform.]</p>
<p>In addition to setting data type and size, the <b>type</b> specification allows a few ancillary parameters to be set, using the full syntax for <b>type</b>:</p>

<pre> [@][n]&lt;type&gt;[[['B']poff]][:[tlmin[:tlmax[:binsiz]]]]
</pre>
<p>The special character &quot;@&quot; can be prepended to this specification to indicated that the data element is a pointer in the user record, rather than an array stored within the record.</p>
<p>The [n] value is an integer that specifies the number of elements that are in this column (default is 1). TLMIN, TLMAX, and BINSIZ values also can be specified for this column after the type, separated by colons. If only one such number is specified, it is assumed to be TLMAX, and TLMIN and BINSIZ are set to 1.</p>
<p>The [poff] value can be used to specify the offset into an array. By default, this offset value is set to zero and the data specified starts at the beginning of the array. The offset usually is specified in terms of the data type of the column. Thus an offset specification of [5] means a 20-byte offset if the data type is a 32-bit integer, and a 40-byte offset for a double. If you want to specify a byte offset instead of an offset tied to the column data type, precede the offset value with 'B', e.g. [B6] means a 6-bye offset, regardless of the column data type.</p>
<p>The [poff] is especially useful in conjunction with the pointer @ specification, since it allows the data element to anywhere stored anywhere in the allocated array. For example, a specification such as &quot;@I[2]&quot; specifies the third (i.e., starting from 0) element in the array pointed to by the pointer value. A value of &quot;@2I[4]&quot; specifies the fifth and sixth values in the array. For example, consider the following specification:</p>

<pre>  typedef struct EvStruct{
    short x[4], *atp;
  } *Event, EventRec;
  /* set up the (hardwired) columns */
  FunColumnSelect( fun, sizeof(EventRec), NULL,
                   &quot;2i&quot;,    &quot;2I  &quot;,    &quot;w&quot;, FUN_OFFSET(Event, x),
                   &quot;2i2&quot;,   &quot;2I[2]&quot;,   &quot;w&quot;, FUN_OFFSET(Event, x),
                   &quot;at2p&quot;,  &quot;@2I&quot;,     &quot;w&quot;, FUN_OFFSET(Event, atp),
                   &quot;at2p4&quot;, &quot;@2I[4]&quot;,  &quot;w&quot;, FUN_OFFSET(Event, atp),
                   &quot;atp9&quot;,  &quot;@I[9]&quot;,   &quot;w&quot;, FUN_OFFSET(Event, atp),
                   &quot;atb20&quot;, &quot;@I[B20]&quot;, &quot;w&quot;, FUN_OFFSET(Event, atb),
                   NULL);
</pre>
<p>Here we have specified the following columns:</p>
<ul> <li>2i: two short ints in an array which is stored as part the record</li> <li>2i2: the 3rd and 4th elements of an array which is stored as part of the record</li> <li>an array of at least 10 elements, not stored in the record but allocated elsewhere, and used by three different columns:</li>
</ul> <ul> <li>at2p: 2 short ints which are the first 2 elements of the allocated array</li> <li>at2p4: 2 short ints which are the 5th and 6th elements of the allocated array</li> <li>atp9: a short int which is the 10th element of the allocated array</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>atb20: a short int which is at byte offset 20 of another allocated array</dd>
</dl> <p>In this way, several columns can be specified, all of which are in a single array. <b>NB</b>: it is the programmer's responsibility to ensure that specification of a positive value for poff does not point past the end of valid data.</p> <ul> <li><b>read/write mode</b>: &quot;r&quot; means that the column is read from an input file into user space by <i>FunTableRowGet()</i>, &quot;w&quot; means that the column is written to an output file. Both can specified at the same time.</li> <li><b>offset</b>: the offset into the user data to store this column. Typically, the macro FUN_OFFSET(recname, colname) is used to define the offset into a record structure.</li>
</ul>
<p>When all column arguments have been specified, a final NULL argument must added to signal the column selection list.</p>
<p>As an alternative to the varargs <i>FunColumnSelect()</i> routine, a non-varargs routine called <i>FunColumnSelectArr()</i> also is available. The first three arguments (fun, size, plist) of this routine are the same as in <i>FunColumnSelect()</i>. Instead of a variable argument list, however, <i>FunColumnSelectArr()</i> takes 5 additional arguments. The first 4 arrays arguments contain the names, types, modes, and offsets, respectively, of the columns being selected. The final argument is the number of columns that are contained in these arrays. It is the user's responsibility to free string space allocated in these arrays.</p>
<p>Consider the following example:</p>

<pre>  typedef struct evstruct{
    int status;
    float pi, pha, *phas;
    double energy;
  } *Ev, EvRec;
</pre>

<pre>  FunColumnSelect(fun, sizeof(EvRec), NULL,
    &quot;status&quot;,  &quot;J&quot;,     &quot;r&quot;,   FUN_OFFSET(Ev, status),
    &quot;pi&quot;,      &quot;E&quot;,     &quot;r&quot;,  FUN_OFFSET(Ev, pi),
    &quot;pha&quot;,     &quot;E&quot;,     &quot;r&quot;,  FUN_OFFSET(Ev, pha),
    &quot;phas&quot;,    &quot;@9E&quot;,   &quot;r&quot;,  FUN_OFFSET(Ev, phas),
    NULL);
</pre>
<p>Each time a row is read into the Ev struct, the &quot;status&quot; column is converted to an int data type (regardless of its data type in the file) and stored in the status value of the struct. Similarly, &quot;pi&quot; and &quot;pha&quot;, and the phas vector are all stored as floats. Note that the &quot;@&quot; sign indicates that the &quot;phas&quot; vector is a pointer to a 9 element array, rather than an array allocated in the struct itself. The row record can then be processed as required:</p>

<pre>  /* get rows -- let routine allocate the row array */
  while( (ebuf = (Ev)FunTableRowGet(fun, NULL, MAXROW, NULL, &amp;got)) ){
    /* process all rows */
    for(i=0; i&lt;got; i++){
      /* point to the i'th row */
      ev = ebuf+i;
      ev-&gt;pi = (ev-&gt;pi+.5);
      ev-&gt;pha = (ev-&gt;pi-.5);
    }
</pre>
<p><i>FunColumnSelect()</i> can also be called to define &quot;writable&quot; columns in order to generate a FITS Binary Table, without reference to any input columns. For example, the following will generate a 4-column FITS binary table when <i>FunTableRowPut()</i> is used to write Ev records:</p>

<pre>  typedef struct evstruct{
    int status;
    float pi, pha
    double energy;
  } *Ev, EvRec;
</pre>

<pre>  FunColumnSelect(fun, sizeof(EvRec), NULL,
    &quot;status&quot;,  &quot;J&quot;,     &quot;w&quot;,   FUN_OFFSET(Ev, status),
    &quot;pi&quot;,      &quot;E&quot;,     &quot;w&quot;,   FUN_OFFSET(Ev, pi),
    &quot;pha&quot;,     &quot;E&quot;,     &quot;w&quot;,   FUN_OFFSET(Ev, pha),
    &quot;energy&quot;,  &quot;D&quot;,       &quot;w&quot;,   FUN_OFFSET(Ev, energy),
    NULL);
</pre>
<p>All columns are declared to be write-only, so presumably the column data is being generated or read from some other source.</p>
<p>In addition, <i>FunColumnSelect()</i> can be called to define <b>both</b> &quot;readable&quot; and &quot;writable&quot; columns. In this case, the &quot;read&quot; columns are associated with an input file, while the &quot;write&quot; columns are associated with the output file. Of course, columns can be specified as both &quot;readable&quot; and &quot;writable&quot;, in which case they are read from input and (possibly modified data values are) written to the output. The <i>FunColumnSelect()</i> call itself is made by passing the input Funtools handle, and it is assumed that the output file has been opened using this input handle as its Funtools reference handle.</p>
<p>Consider the following example:</p>

<pre>  typedef struct evstruct{
    int status;
    float pi, pha, *phas;
    double energy;
  } *Ev, EvRec;
</pre>

<pre>  FunColumnSelect(fun, sizeof(EvRec), NULL,
    &quot;status&quot;,  &quot;J&quot;,     &quot;r&quot;,   FUN_OFFSET(Ev, status),
    &quot;pi&quot;,      &quot;E&quot;,     &quot;rw&quot;,  FUN_OFFSET(Ev, pi),
    &quot;pha&quot;,     &quot;E&quot;,     &quot;rw&quot;,  FUN_OFFSET(Ev, pha),
    &quot;phas&quot;,    &quot;@9E&quot;,   &quot;rw&quot;,  FUN_OFFSET(Ev, phas),
    &quot;energy&quot;,  &quot;D&quot;,     &quot;w&quot;,   FUN_OFFSET(Ev, energy),
    NULL);
</pre>
<p>As in the &quot;read&quot; example above, each time an row is read into the Ev struct, the &quot;status&quot; column is converted to an int data type (regardless of its data type in the file) and stored in the status value of the struct. Similarly, &quot;pi&quot; and &quot;pha&quot;, and the phas vector are all stored as floats. Since the &quot;pi&quot;, &quot;pha&quot;, and &quot;phas&quot; variables are declared as &quot;writable&quot; as well as &quot;readable&quot;, they also will be written to the output file. Note, however, that the &quot;status&quot; variable is declared as &quot;readable&quot; only, and hence it will not be written to an output file. Finally, the &quot;energy&quot; column is declared as &quot;writable&quot; only, meaning it will not be read from the input file. In this case, it can be assumed that &quot;energy&quot; will be calculated in the program before being output along with the other values.</p>
<p>In these simple cases, only the columns specified as &quot;writable&quot; will be output using <i>FunTableRowPut()</i>. However, it often is the case that you want to merge the user columns back in with the input columns, even in cases where not all of the input column names are explicitly read or even known. For this important case, the <b>merge=[type]</b> keyword is provided in the plist string.</p>
<p>The <b>merge=[type]</b> keyword tells Funtools to merge the columns from the input file with user columns on output. It is normally used when an input and output file are opened and the input file provides the Funtools reference handle for the output file. In this case, each time <i>FunTableRowGet()</i> is called, the raw input rows are saved in a special buffer. If <i>FunTableRowPut()</i> then is called (before another call to <i>FunTableRowGet()</i>), the contents of the raw input rows are merged with the user rows according to the value of <b>type</b> as follows:</p>
<ul> <li><b>update</b>: add new user columns, and update value of existing ones (maintaining the input data type)</li> <li><b>replace</b>: add new user columns, and replace the data type and value of existing ones. (Note that if tlmin/tlmax values are not specified in the replacing column, but are specified in the original column being replaced, then the original tlmin/tlmax values are used in the replacing column.)</li> <li><b>append</b>: only add new columns, do not &quot;replace&quot; or &quot;update&quot; existing ones</li>
</ul>
<p>Consider the example above. If <b>merge=update</b> is specified in the plist string, then &quot;energy&quot; will be added to the input columns, and the values of &quot;pi&quot;, &quot;pha&quot;, and &quot;phas&quot; will be taken from the user space (i.e., the values will be updated from the original values, if they were changed by the program). The data type for &quot;pi&quot;, &quot;pha&quot;, and &quot;phas&quot; will be the same as in the original file. If <b>merge=replace</b> is specified, both the data type and value of these three input columns will be changed to the data type and value in the user structure. If <b>merge=append</b> is specified, none of these three columns will be updated, and only the &quot;energy&quot; column will be added. Note that in all cases, &quot;status&quot; will be written from the input data, not from the user record, since it was specified as read-only.</p>
<p>Standard applications will call <i>FunColumnSelect()</i> to define user columns. However, if this routine is not called, the default behavior is to transfer all input columns into user space. For this purpose a default record structure is defined such that each data element is properly aligned on a valid data type boundary. This mechanism is used by programs such as fundisp and funtable to process columns without needing to know the specific names of those columns. It is not anticipated that users will need such capabilities (contact us if you do!)</p>
<p>By default, <i>FunColumnSelect()</i> reads/writes rows to/from an &quot;array of structs&quot;, where each struct contains the column values for a single row of the table. This means that the returned values for a given column are not contiguous. You can set up the IO to return a &quot;struct of arrays&quot; so that each of the returned columns are contiguous by specifying <b>org=structofarrays</b> (abbreviation: <b>org=soa</b>) in the plist. (The default case is <b>org=arrayofstructs</b> or <b>org=aos</b>.)</p>
<p>For example, the default setup to retrieve rows from a table would be to define a record structure for a single event and then call <br/> <i>FunColumnSelect()</i> as follows:</p>

<pre>  typedef struct evstruct{
    short region;
    double x, y;
    int pi, pha;
    double time;
  } *Ev, EvRec;
</pre>

<pre>  got = FunColumnSelect(fun, sizeof(EvRec), NULL,
                        &quot;x&quot;,       &quot;D:10:10&quot;, mode, FUN_OFFSET(Ev, x),
                        &quot;y&quot;,       &quot;D:10:10&quot;, mode, FUN_OFFSET(Ev, y),
                        &quot;pi&quot;,      &quot;J&quot;,       mode, FUN_OFFSET(Ev, pi),
                        &quot;pha&quot;,     &quot;J&quot;,       mode, FUN_OFFSET(Ev, pha),
                        &quot;time&quot;,    &quot;1D&quot;,      mode, FUN_OFFSET(Ev, time),
                        NULL);
</pre>
<p>Subsequently, each call to <i>FunTableRowGet()</i> will return an array of structs, one for each returned row. If instead you wanted to read columns into contiguous arrays, you specify <b>org=soa</b>:</p>

<pre>  typedef struct aevstruct{
    short region[MAXROW];
    double x[MAXROW], y[MAXROW];
    int pi[MAXROW], pha[MAXROW];
    double time[MAXROW];
  } *AEv, AEvRec;
</pre>

<pre>  got = FunColumnSelect(fun, sizeof(AEvRec), &quot;org=soa&quot;,
                      &quot;x&quot;,       &quot;D:10:10&quot;, mode, FUN_OFFSET(AEv, x),
                      &quot;y&quot;,       &quot;D:10:10&quot;, mode, FUN_OFFSET(AEv, y),
                      &quot;pi&quot;,      &quot;J&quot;,       mode, FUN_OFFSET(AEv, pi),
                      &quot;pha&quot;,     &quot;J&quot;,       mode, FUN_OFFSET(AEv, pha),
                      &quot;time&quot;,    &quot;1D&quot;,      mode, FUN_OFFSET(AEv, time),
                      NULL);
</pre>
<p>Note that the only modification to the call is in the plist string.</p>
<p>Of course, instead of using statically allocated arrays, you also can specify dynamically allocated pointers:</p>

<pre>  /* pointers to arrays of columns (used in struct of arrays) */
  typedef struct pevstruct{
    short *region;
    double *x, *y;
    int *pi, *pha;
    double *time;
  } *PEv, PEvRec;
</pre>

<pre>  got = FunColumnSelect(fun, sizeof(PEvRec), &quot;org=structofarrays&quot;,
                      &quot;$region&quot;, &quot;@I&quot;,       mode, FUN_OFFSET(PEv, region),
                      &quot;x&quot;,       &quot;@D:10:10&quot;, mode, FUN_OFFSET(PEv, x),
                      &quot;y&quot;,       &quot;@D:10:10&quot;, mode, FUN_OFFSET(PEv, y),
                      &quot;pi&quot;,      &quot;@J&quot;,       mode, FUN_OFFSET(PEv, pi),
                      &quot;pha&quot;,     &quot;@J&quot;,       mode, FUN_OFFSET(PEv, pha),
                      &quot;time&quot;,    &quot;@1D&quot;,      mode, FUN_OFFSET(PEv, time),
                      NULL);
</pre>
<p>Here, the actual storage space is either allocated by the user or by the <i>FunColumnSelect()</i> call).</p>
<p>In all of the above cases, the same call is made to retrieve rows, e.g.:</p>

<pre>    buf = (void *)FunTableRowGet(fun, NULL, MAXROW, NULL, &amp;got);
</pre>
<p>However, the individual data elements are accessed differently. For the default case of an &quot;array of structs&quot;, the individual row records are accessed using:</p>

<pre>  for(i=0; i&lt;got; i++){
    ev = (Ev)buf+i;
    fprintf(stdout, &quot;%.2f\t%.2f\t%d\t%d\t%.4f\t%.4f\t%21.8f\n&quot;,
            ev-&gt;x, ev-&gt;y, ev-&gt;pi, ev-&gt;pha, ev-&gt;dx, ev-&gt;dy, ev-&gt;time);
  }
</pre>
<p>For a struct of arrays or a struct of array pointers, we have a single struct through which we access individual columns and rows using:</p>

<pre>  aev = (AEv)buf;
  for(i=0; i&lt;got; i++){
    fprintf(stdout, &quot;%.2f\t%.2f\t%d\t%d\t%.4f\t%.4f\t%21.8f\n&quot;,
            aev-&gt;x[i], aev-&gt;y[i], aev-&gt;pi[i], aev-&gt;pha[i], 
            aev-&gt;dx[i], aev-&gt;dy[i], aev-&gt;time[i]);
  }
</pre>
<p>Support for struct of arrays in the <i>FunTableRowPut()</i> call is handled analogously.</p>
<p>See the evread example code and evmerge example code for working examples of how <i>FunColumnSelect()</i> is used.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
