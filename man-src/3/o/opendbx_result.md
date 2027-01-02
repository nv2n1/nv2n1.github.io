---
title: "OpenDBX_Result(3)"
name: "opendbx_result"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opendbx_result/"
description: "OpenDBX::Result – Provides result sets from the database."
---

<p>OpenDBX::Result – Provides result sets from the database.</p>
 <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><p>unsigned long columnCount () throw ( std::exception ) Returns the number of columns available in this result set. const string columnName (unsigned long pos) throw ( std::exception ) Returns the name of the column in the current result set. unsigned long columnPos (const string &amp;name) throw ( std::exception ) Maps the column name to the column number required by other methods. odbxtype columnType (unsigned long pos) throw ( std::exception ) Returns the type of the column in the current result set. unsigned long fieldLength (unsigned long pos) throw ( std::exception ) Returns the size of the content in the current row at the specified postion. const char * fieldValue (unsigned long pos) throw ( std::exception ) Returns a pointer to the content in the current row at the specified postion. void finish () throw ( std::exception ) Retrieves unfetched rows and cleans up the available result sets. Lob getLob (const char *value) throw ( std::exception ) Creates a large object instance if supported by the database. odbxres getResult (struct timeval *timeout=NULL, unsigned long chunk=0) throw ( std::exception ) Fetches one result set from the database server. odbxrow getRow () throw ( std::exception ) Makes data of next row available. Result &amp; operator= (const Result &amp;ref) throw () Assigns a Result instance to another one. Result (const Result &amp;ref) throw () Copy constructor. uint64_t rowsAffected () throw ( std::exception ) Returns the number of rows affected by DELETE, INSERT of UPDATE statements. ~Result () throw () Destroys a Result instance if no other references exist.</p><h3>Protected Member Functions</h3><p>Result () throw () Default constructor. Result (Result_Iface *impl) throw ( std::exception ) Creates a Result instance.</p><h2>Detailed Description</h2>
<p>Provides result sets from the database.</p>

<p><b>Author</b></p>
<p>Norbert Sendetzky norbert@linuxnetworks.de</p>
<p><b>Version</b></p>
<p>1.0</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>OpenDBX::Result::Result () [inline], [protected]</h3>
<p>Default constructor. The default constructor isn't part of the public interface as the object must not be created manually. Instead, the <b>Stmt::execute()</b> method is a factory for instances of the <b>Result</b> class.</p>

<p><b>Returns</b></p>
<p><b>Result</b> instance</p> <h3>OpenDBX::Result::Result (Result_Iface * impl)std::exception [protected]</h3>
<p>Creates a <b>Result</b> instance. The constructor isn't part of the public interface as the object must not be created manually. Instead, the <b>Stmt::execute()</b> method is a factory for instances of the <b>Result</b> class.</p>

<p><b>Parameters</b></p>
<p><i>impl</i> Pointer to private implementation</p>
<p><b>Exceptions</b></p>
<p><i>std::exception</i> If an error occures</p>
<p><b>Returns</b></p>
<p><b>Result</b> instance</p> <h3>OpenDBX::Result::~Result ()</h3>
<p>Destroys a <b>Result</b> instance if no other references exist. Each result object uses a reference counter to remember if the internal variables are shared with other objects. If this isn't the case or if this object is the last one referencing the variables, the object is cleanup up and the allocated memory freed.</p> <h3>OpenDBX::Result::Result (const Result &amp; ref)</h3>
<p>Copy constructor. Enables the transfer of the internal state of an object <i>ref</i> of the same type to this object. Both objects share the same variables and the reference counter afterwards. The reference counter is incremented each time an object is copied and will be decremented if it is destroyed.</p>

<p><b>Parameters</b></p>
<p><i>ref</i> Original result object instance</p> <h2>Member Function Documentation</h2> <h3>unsigned long OpenDBX::Result::columnCount ()std::exception</h3>
<p>Returns the number of columns available in this result set. The number of columns will never change within a result set with one notable exception: MySQL returns all outstanding rows of a previous result set first if they were not fetched completely by <b>getRow()</b> before. Therefore, the column count might change in this special situation.</p>

<p><b>Returns</b></p>
<p>Number of columns</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3>const string OpenDBX::Result::columnName (unsigned long pos)std::exception</h3>
<p>Returns the name of the column in the current result set. Gets the name of the column specified by <i>pos</i> in the current result set. The column names will not change within the result set with the exception of MySQL when the first result set wasn't retrieved completely before <b>getResult()</b> was called again.</p>

<p><b>Parameters</b></p>
<p><i>pos</i> Position of column in result set</p>
<p><b>Returns</b></p>
<p>Column name</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3>unsigned long OpenDBX::Result::columnPos (const string &amp; name)std::exception</h3>
<p>Maps the column name to the column number required by other methods. This method returns the index of the column which is named like the content of the string given via the parameter <i>name</i>. The column index will not change within the result set.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the column in the result set</p>
<p><b>Returns</b></p>
<p>Position of column in result set</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3>odbxtype OpenDBX::Result::columnType (unsigned long pos)std::exception</h3>
<p>Returns the type of the column in the current result set. The column type applies to all fields at the same position of the rows fetched via <b>getRow()</b>. The definitions are based on the SQL2003 standard and the data types of the database server have to comply to the specification of the standard. These are:</p>

<p>Exact numeric values:</p>
<ul> <li>ODBX_TYPE_BOOLEAN: True/false values</li> <li>ODBX_TYPE_SMALLINT: Signed 16 bit integer</li> <li>ODBX_TYPE_INTEGER: Signed 32 bit integer</li> <li>ODBX_TYPE_BIGINT: Signed 64 bit integer</li> <li>ODBX_TYPE_DECIMAL: Exact signed numeric values with user defined precision</li>
</ul>
<p>Approximate numeric values:</p>
<ul> <li>ODBX_TYPE_REAL: Approximate numeric values (signed) with 32 bit precision</li> <li>ODBX_TYPE_DOUBLE: Approximate numeric values (signed) with 64 bit precision</li> <li>ODBX_TYPE_FLOAT: Approximate numeric values (signed) with user defined precision</li>
</ul>
<p>String values:</p>
<ul> <li>ODBX_TYPE_CHAR: Fixed number of characters</li> <li>ODBX_TYPE_NCHAR: Fixed number of characters using a national character set</li> <li>ODBX_TYPE_VARCHAR: Variable number of characters</li> <li>ODBX_TYPE_NVARCHAR: Variable number of characters using a national character set</li>
</ul>
<p>Large objects:</p>
<ul> <li>ODBX_TYPE_CLOB: Large text object</li> <li>ODBX_TYPE_NCLOB: Large text object using a national character set</li> <li>ODBX_TYPE_XML: XML tree in text format</li> <li>ODBX_TYPE_BLOB: Large binary object</li>
</ul>
<p>Date and time values:</p>
<ul> <li>ODBX_TYPE_TIME: Time including hours, minutes and seconds</li> <li>ODBX_TYPE_TIME_TZ: Time with timezone information</li> <li>ODBX_TYPE_TIMESTAMP: Date and time</li> <li>ODBX_TYPE_TIMESTAMP_TZ: Date and time with timezone information</li> <li>ODBX_TYPE_DATE: Date including year, month and day</li> <li>ODBX_TYPE_INTERVAL: Date interval</li>
</ul>
<p>Arrays and sets:</p>
<ul> <li>ODBX_TYPE_ARRAY: Array of values</li> <li>ODBX_TYPE_MULTISET: Associative arrays</li>
</ul>
<p>External links:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_DATALINK: URI locators like URL links</dd>
</dl>
<p>Data types provided by database implementations which are not covered by the SQL2003 standard are subsumed as ODBX_TYPE_UNKNOWN.</p>

<p><b>Parameters</b></p>
<p><i>pos</i> Position of column in result set</p>
<p><b>Returns</b></p>
<p>Column type</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p>
<p><b>See also</b></p>
<p>odbxtype</p> <h3>unsigned long OpenDBX::Result::fieldLength (unsigned long pos)std::exception</h3>
<p>Returns the size of the content in the current row at the specified postion. The field is part of the current row which was retrieved by the latest call to <b>getRow()</b> and is specified by the column index given by <i>pos</i>.</p>

<p><b>Parameters</b></p>
<p><i>pos</i> Position of column in result set</p>
<p><b>Returns</b></p>
<p>Size of the data in bytes</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3>const char * OpenDBX::Result::fieldValue (unsigned long pos)std::exception</h3>
<p>Returns a pointer to the content in the current row at the specified postion. This function returns a pointer to the field data specified by the column index <i>pos</i>. The field is part of the current row which was retrieved by the latest call to <b>getRow()</b>. All values except binary objects are handed back as strings terminated by the zero character. This does also apply to numeric values, dates, etc. They have to be converted to their binary machine dependent representation before arithmetic operations can be done. If a value is undefined, i.e. &quot;NULL&quot; is attached to the field in the database, an equivalent NULL pointer is returned.</p>

<p><b>Parameters</b></p>
<p><i>pos</i> Position of column in result set</p>
<p><b>Returns</b></p>
<p>Pointer to the data</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3>void OpenDBX::Result::finish ()std::exception</h3>
<p>Retrieves unfetched rows and cleans up the available result sets. After executing a statement, at least one result set is returned by the database server. In case of data manipulation statements, there are no rows returned but you have to clean up the result set nevertheless. This is usually done by calling and <b>getResult()</b> in a loop until it returns &quot;done&quot;. In order to simplify application development, the <b>finish()</b> method does this for you.</p>

<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3><b>Lob</b> OpenDBX::Result::getLob (const char * value)std::exception</h3>
<p>Creates a large object instance if supported by the database. Returns a <b>Lob</b> class instance representing a large object stored in the database. It references the large object and provided methods for accessing and modifying its content.</p>

<p>The parameter required by this method must be the value returned by the <b>fieldValue()</b> method of a large object column.</p>

<p>This method must only be used if the underlying driver states that it supports large objects via the Conn::getCapabilities(). Otherwise, the content can be retrieved directly by the <b>fieldValue()</b> method.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Pointer to the content of a field returned by <b>fieldValue()</b></p>
<p><b>Returns</b></p>
<p>Large object instance</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p>
<p><b>See also</b></p>
<p><b>Lob</b></p> <h3>odbxres OpenDBX::Result::getResult (struct timeval * timeout = NULL, unsigned long chunk = 0)std::exception</h3>
<p>Fetches one result set from the database server. Retrieves the result of a query statement from the database server. If the statement was an INSERT, UPDATE, DELETE or a similar statement, the number of affected rows is available via <b>rowsAffected()</b>.</p>

<p>The <i>timeout</i> parameter restricts the time the function is waiting for a result form the server. It may be NULL to wait until a result arrives. Otherwise, it can contain any number of seconds and microseconds in a timeval structure to wait for. The timeval structure must be set each time before calling <b>getResult()</b> because its content may get changed by the function. If the server doesn't respond within the timeout, the query isn't canceled! Instead, the next call to this function will wait for the same result set. Waiting the specified time may be implemented in the backends if it is possible, but there is no guarantee. If not, <b>getResult()</b> will return not before a responds arrives.</p>

<p>Dependent on the native database library, it may be possible to retrieve all rows at once (if chunk is zero), one by one or more than one row at once. All positive values including zero are allowed as values for <i>chunk</i> If paging (more than one row at once) is not supported by the backend, it will use &quot;one by one&quot; or &quot;all at once&quot; if this is the only option provided.</p>

<p><b>getResult()</b> returns ODBX_RES_ROWS if a result set is available and ODBX_RES_DONE if no more results will be returned by the last successful query. ODBX_RES_NOROWS is returned if the statement was executed successfully but will not return a results set (like for INSERT, UPDATE and DELETE statements) and ODBX_RES_TIMEOUT indicates a timeout.</p>

<p><b>Parameters</b></p>
<p><i>timeout</i> Pointer to a timeval struct specifying how long to wait for a result set from the database server
<br/>
<i>chunk</i> Number of rows to fetch at once from the database server (zero means all rows at once)</p>
<p><b>Returns</b></p>
<p>Status or error code</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p>
<p><b>See also</b></p>
<p>odbxres</p> <h3>odbxrow OpenDBX::Result::getRow ()std::exception</h3>
<p>Makes data of next row available. Retrieves the values of a row from the current result set returned by <b>getResult()</b>. Until this function is invoked, no row and field data is available via <b>fieldLength()</b> or <b>fieldValue()</b> and these functions will throw an exception.</p>

<p><b>getRow()</b> will return ODBX_ROW_NEXT as long as rows are available from the result set. After the last row has been made available, further calls to this function will return ODBX_ROW_DONE indicating that the result set doesn't contain more rows.</p>

<p><b>Returns</b></p>
<p>Status of the attempt to fetch one more row</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3><b>Result</b> &amp; OpenDBX::Result::operator= (const <b>Result</b> &amp; ref)</h3>
<p>Assigns a <b>Result</b> instance to another one. Assigns the internal state of an object <i>ref</i> of the same type to this object. Both objects share the same variables and the reference counter afterwards. The reference counter is incremented each time an object is copied and will be decremented if it is destroyed.</p>

<p><b>Parameters</b></p>
<p><i>ref</i> <b>Result</b> instance</p>
<p><b>Returns</b></p>
<p><b>Result</b> reference of this instance</p> <h3>uint64_t OpenDBX::Result::rowsAffected ()std::exception</h3>
<p>Returns the number of rows affected by DELETE, INSERT of UPDATE statements. Returns the number of rows that have been changed by the current statement whose result set was retrieved by <b>getResult()</b> and zero if the database server didn't alter any rows. Affected rows are only returned for DELETE, INSERT or UPDATE statements and their concrete number depends on the database implementation. Some database server like MySQL may return a lower number than expected because they doesn't modify records whose values wouldn't change.</p>

<p><b>Returns</b></p>
<p>Number of rows touched</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for opendbx from the source code.</p>
