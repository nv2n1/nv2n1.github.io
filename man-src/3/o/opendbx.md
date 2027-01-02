---
title: "OpenDBX(3)"
name: "opendbx"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opendbx/"
description: "OpenDBX – OpenDBX C++ API."
---

<p>OpenDBX – <b>OpenDBX</b> C++ API.</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class Conn Encapsulates a connection to a database. class Exception Exceptions thrown by the OpenDBX classes. class Lob Handling large objects if supported by the database. class Result Provides result sets from the database. class Stmt Statement object.</p><h2>Detailed Description</h2>
<p><b>OpenDBX</b> C++ API.</p>
<p>The <b>OpenDBX</b> C++ API is an object-oriented database abstraction layer based on the procedural C API of the <b>OpenDBX</b> library. The C++ API provides objects encapsulating connections, statements, result sets and large objects.</p>

<p>Using the API starts with establishing a connection to the database server by creating an instance of the <b>Conn</b> class with the parameters backend, host and port. <b>Conn::getCapability()</b> tests the implemented capabilites of the underlying database library while <b>Conn::getOption()</b> and <b>Conn::setOption()</b> has be used to test for and change a number of options. The options must be changed before authenticating the connection with the <b>Conn::bind()</b> method to have any effect. It's also possible to rebind a connection using different credentials after <b>Conn::unbind()</b> had been called. Additionally, the <b>Conn</b> class is able to escape potentially dangerous character sequences with <b>Conn::escape()</b> if e.g. user input should be part of a statement as value.</p>

<p>The <b>Conn::create()</b> method creates and initializes a new statement instance from a SQL string. Currently, there are only simple statement objects implemented, which needs to be complete statements which can be sent to the database with <b>Stmt::execute()</b>. This method returns a <b>Result</b> object encapsulating one or more result sets returned by the database depending on the statement sent.</p>

<p>Each result set must be retrieved using <b>Result::getResult()</b>, while Result::getRows() fetches a row from the current result set if the statement was a SELECT like statement. Otherwise, <b>Result::rowsAffected()</b> can be used to get the number of rows that were touched by the statement. If the statement may return rows, the <b>Result::columnName()</b> and <b>Result::columnType()</b> methods are able to provide some informations about the columns indexed from 0 to n. It's also possible to map the column name with the <b>Result::columnPos()</b> method to the column index which is required be the other column methods. To get the actual value and length of the content in the current row at the given position, the <b>Result::fieldValue()</b> and <b>Result::fieldLength()</b> must be called.</p>

<p>In case the unterlying database library requires special handling of large objects (binary or text LOBs), the value of <b>Result::fieldValue()</b> has to be feed into the <b>Result::getLob()</b> method. It returns a <b>Lob</b> object which enables the application to read from and write to a large object using <b>Lob::read()</b> respectively <b>Lob::write()</b>. This is only necessary if the <b>Conn::getCapability()</b> method returns true when asking for ODBX_CAP_LO.</p>

<p>If an error occurs in any of the object methods, the objects will throw an instance of the <b>Exception</b> class with extends the runtime_error exception of the STL. The instance contains an error message, the <b>OpenDBX</b> error code and an error type indicating the severity of the error. This information can be retrieved by the methods Exception::what(), <b>Exception::getCode()</b> and <b>Exception::getType()</b>.</p>

<p><b>Author</b></p>
<p>Norbert Sendetzky norbert@linuxnetworks.de</p>
<p><b>Version</b></p>
<p>1.0</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for opendbx from the source code.</p>
