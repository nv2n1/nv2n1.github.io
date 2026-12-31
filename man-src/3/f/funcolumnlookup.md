---

title: "funcolumnlookup(3)"
name: "funcolumnlookup"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funcolumnlookup/"
description: "FunColumnLookup – lookup a Funtools column"
---

<p>FunColumnLookup – lookup a Funtools column</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;funtools.h&gt;
  int FunColumnLookup(Fun fun, char *s, int which,
                      char **name, int *type, int *mode,
                      int *offset, int *n, int *width)</code></pre><h2>DESCRIPTION</h2>
<p>The <b></b><b><i>FunColumnLookup()</i></b><b></b> routine returns information about a named (or indexed) column. The first argument is the Fun handle associated with this set of columns. The second argument is the name of the column to look up. If the name argument is NULL, the argument that follows is the zero-based index into the column array of the column for which information should be returned. The next argument is a pointer to a char *, which will contain the name of the column. The arguments that follow are the addresses of int values into which the following information will be returned:</p>
<dl> 
<dt>•</dt> 
<dd><b>type</b>: data type of column:</dd>
</dl> <ul> <li>A: ASCII characters</li> <li>B: unsigned 8-bit char</li> <li>I: signed 16-bit int</li> <li>U: unsigned 16-bit int (not standard FITS)</li> <li>J: signed 32-bit int</li> <li>V: unsigned 32-bit int (not standard FITS)</li> <li>E: 32-bit float</li> <li>D: 64-bit float</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>mode</b>: bit flag status of column, including:</dd>
</dl> <ul> <li>COL_ACTIVE 1 is column activated?</li> <li>COL_IBUF 2 is column in the raw input data?</li> <li>COL_PTR 4 is column a pointer to an array?</li> <li>COL_READ 010 is read mode selected?</li> <li>COL_WRITE 020 is write mode selected?</li> <li>COL_REPLACEME 040 is this column being replaced by user data?</li>
</ul> 
<ul> <li><b>offset</b>: byte offset in struct</li> <li><b>n</b>: number of elements (i.e. size of vector) in this column</li> <li><b>width</b>: size in bytes of this column</li>
</ul>
<p>If the named column exists, the routine returns a positive integer, otherwise zero is returned. (The positive integer is the index+1 into the column array where this column was located.)</p>
<p>If NULL is passed as the return address of one (or more) of these values, no data is passed back for that information. For example:</p>

<pre>  if( !FunColumnLookup(fun, &quot;phas&quot;, 0, NULL NULL, NULL, NULL, &amp;npha, NULL) )
    gerror(stderr, &quot;can't find phas column\n&quot;);
</pre>
<p>only returns information about the size of the phas vector.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
