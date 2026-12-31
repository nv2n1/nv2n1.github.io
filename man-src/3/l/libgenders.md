---

title: "libgenders(3)"
name: "libgenders"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libgenders/"
description: "Libgenders – Perl extension for libgenders"
---

<p>Libgenders – Perl extension for libgenders</p> <h2>SYNOPSIS</h2>
<pre><code> use Libgenders;
 Libgenders::GENDERS_ERR_SUCCESS
 Libgenders::GENDERS_ERR_NULLHANDLE
 Libgenders::GENDERS_ERR_OPEN
 Libgenders::GENDERS_ERR_READ
 Libgenders::GENDERS_ERR_PARSE
 Libgenders::GENDERS_ERR_NOTLOADED
 Libgenders::GENDERS_ERR_ISLOADED
 Libgenders::GENDERS_ERR_OVERFLOW
 Libgenders::GENDERS_ERR_PARAMETERS
 Libgenders::GENDERS_ERR_NULLPTR
 Libgenders::GENDERS_ERR_NOTFOUND
 Libgenders::GENDERS_ERR_SYNTAX
 Libgenders::GENDERS_ERR_QUERYINPUT
 Libgenders::GENDERS_ERR_OUTMEM
 Libgenders::GENDERS_ERR_MAGIC
 Libgenders::GENDERS_ERR_INTERNAL
 Libgenders::GENDERS_ERR_ERRNUMRANGE
 Libgenders::GENDERS_DEFAULT_FILE
 $handle = Libgenders-&gt;genders_handle_create();
 $handle-&gt;genders_load_data([$filename]);
 $handle-&gt;genders_errnum()
 $handle-&gt;genders_strerror($errnum)
 $handle-&gt;genders_errormsg()
 $handle-&gt;genders_perror($msg)
 $handle-&gt;genders_getnumnodes()
 $handle-&gt;genders_getnumattrs()
 $handle-&gt;genders_getnodename()
 $handle-&gt;genders_getnodes([$attr, [$val]])
 $handle-&gt;genders_getattr([$node])
 $handle-&gt;genders_getattr_all()
 $handle-&gt;genders_getattrval($attr, [$node])
 $handle-&gt;genders_testattr($attr, [$node])
 $handle-&gt;genders_testattrval($attr, $val, [$node])
 $handle-&gt;genders_isnode([$node])
 $handle-&gt;genders_isattr($attr)
 $handle-&gt;genders_isattrval($attr, $val)
 $handle-&gt;genders_index_attrvals($attr)
 $handle-&gt;genders_query([$query])
 $handle-&gt;genders_testquery($query, [$node])
 
 $handle-&gt;genders_parse([$filename]);</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a perl interface to the genders C API (see <b><a href="/docs/linux/man/3-libgenders/">libgenders</a></b>(3)). The perl interface is simliar to the genders C API, with some necessary changes due to the inherent differences between C and perl. Some of the functions from the C API cannot be accessed via this perl interface, some new functions were created, the behavior of some functions was modified, and the parameters passed into some functions have been changed. Please read the instructions below so to understand how to use the Libgenders package.</p> <h3>Initialization</h3>
<dl> 
<dt><b>Libgenders-&gt;genders_handle_create</b></dt> 
<dd>Returns a genders object on success, undef on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_load_data([$filename])</b></dt> 
<dd>Opens, reads, and parses the genders file specified by $filename. If $filename is not specified, the default genders file is parsed. Returns 0 on success, -1 on error.</dd>
</dl> <h3>Error Messages</h3>
<p>Similarly to the C API, an error code is stored in the genders object after an error has occurred. The following can be used to retrieve the error code and output information about the error.</p>
<dl> 
<dt><b>$handle</b><b>-&gt;genders_errnum()</b></dt> 
<dd>Returns the error code most recently set.</dd> 
<dt><b>$handle</b><b>-&gt;genders_strerror($errnum)</b></dt> 
<dd>Returns a string describing the error code $errnum.</dd> 
<dt><b>$handle</b><b>-&gt;genders_errormsg()</b></dt> 
<dd>Returns a string describing the most recent error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_perror([$msg])</b></dt> 
<dd>Outputs $msg and a string describing the most recent error to standard error. If $msg is not specified, only a description of the most recent error will be output to standard error.</dd>
</dl> <h3>Utility Functions</h3>
<dl> 
<dt><b>$handle</b><b>-&gt;genders_getnumnodes()</b></dt> 
<dd>Returns the number of nodes listed in the genders file. Returns -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_getnumattrs()</b></dt> 
<dd>Returns the number of attributes listed in the genders file. Returns -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_getnodename()</b></dt> 
<dd>Returns the shortened hostname of the current node. Returns undef on error.</dd>
</dl> <h3>Parsing Functions</h3>
<dl> 
<dt><b>$handle</b><b>-&gt;genders_getnodes([$attr, [$val]])</b></dt> 
<dd>Returns a reference to a list of nodes that have the specified attribute and value. If $val is not specified, only $attr is considered. If both $attr and $val are not specified, all nodes listed in the genders file are returned. Returns undef on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_getattr([$node])</b></dt> 
<dd>Returns a reference to an array that holds references to two lists. The first list is a reference to an array of attributes for the specified node. The second list is a reference to an array of values for the specified node. If $node is not specified, the local node is used. Returns undef on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_getattr_all()</b></dt> 
<dd>Returns a reference to a list of all the attributes listed in the genders file. Returns undef on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_getattrval($attr, [$node])</b></dt> 
<dd>Returns the value of an attribute listed in a node. Returns the empty string if the attribute has no value. If $node is not specified, local node is used. Returns undef on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_testattr($attr, [$node])</b></dt> 
<dd>Tests if a node has a specified attribute. If $node is not specified, local node is used. Returns 1 if the node contains the attribute, 0 if not, -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_testattrval($attr, </b><b>$val</b><b>, [$node])</b></dt> 
<dd>Tests if a node has a specified attribute=value pair. If $node is not specified, local node is used. Returns 1 if the node contains the attribute=value pair, 0 if not, -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_isnode([$node])</b></dt> 
<dd>Tests if a node is listed in the genders file. If $node is not specified, local node is used. Returns 1 if the node is listed, 0 if it is not, -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_isattr($attr)</b></dt> 
<dd>Tests if the attribute $attr is listed in the genders file. Returns 1 if the attribute is listed, 0 if it is not, -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_isattrval($attr, </b><b>$val</b><b>)</b></dt> 
<dd>Tests if the attribute=value pair is listed in the genders file. Returns 1 if the pair is listed, 0 if it is not, -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_index_attrvals($attr)</b></dt> 
<dd>Internally adds indexing to decrease search times for genders attribute value combinations. Will specifically aid performance of the genders_getnodes and genders_isattrval functions. Only one attribute can be indexed at a time. Subsequent calls to this function with a different attribute will overwrite earlier indexes.</dd> 
<dt><b>$handle</b><b>-&gt;genders_query([$query])</b></dt> 
<dd>Returns a reference to a list of nodes specified by a genders query. A genders query is based on the union, intersection, set difference, or complement between genders attributes and values. Union is represented by two pipe symbols ('||'), intersection by two ampersand symbols ('&amp;&amp;'), difference by two minus symbols ('--'), and complement by a tilde ('~') Operations are performed from left to right. Parentheses may be used to change the order of operations. For example, the following query would retrieve all nodes other than management or login nodes: &quot;~(mgmt||login)&quot;. If $query is not specified, all nodes listed in the genders file are returned. Returns undef on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_testquery($query, [$node])</b></dt> 
<dd>Tests if a node meets the conditions specified in the query. If $node is not specified, local node is used. Returns 1 if the node is contained within the query, 0 if not, -1 on error.</dd> 
<dt><b>$handle</b><b>-&gt;genders_parse([$filename])</b></dt> 
<dd>Parse a genders file and output parse errors to standard error. If $filename is not specified, the default genders file is parsed. Returns the number of errors (0 if no parse errors were found) on success, -1 on error.</dd>
</dl> <h3>Error Codes/Constants</h3>
<p>The same error codes and constants listed in /usr/include/genders.h can be accessed through the following functions:</p>

<pre> Libgenders::GENDERS_ERR_SUCCESS
 Libgenders::GENDERS_ERR_NULLHANDLE
 Libgenders::GENDERS_ERR_OPEN
 Libgenders::GENDERS_ERR_READ
 Libgenders::GENDERS_ERR_PARSE
 Libgenders::GENDERS_ERR_NOTLOADED
 Libgenders::GENDERS_ERR_ISLOADED
 Libgenders::GENDERS_ERR_OVERFLOW
 Libgenders::GENDERS_ERR_PARAMETERS
 Libgenders::GENDERS_ERR_NULLPTR
 Libgenders::GENDERS_ERR_NOTFOUND
 Libgenders::GENDERS_ERR_OUTMEM
 Libgenders::GENDERS_ERR_SYNTAX
 Libgenders::GENDERS_ERR_QUERYINPUT
 Libgenders::GENDERS_ERR_MAGIC
 Libgenders::GENDERS_ERR_INTERNAL
 Libgenders::GENDERS_ERR_ERRNUMRANGE
 Libgenders::GENDERS_DEFAULT_FILE
</pre> <h2>AUTHOR</h2>
<p>Albert Chu &lt;chu11@llnl.gov&gt;</p> <h2>SEE ALSO</h2>
<p>libgenders</p>
