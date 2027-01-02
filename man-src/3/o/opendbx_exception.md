---
title: "OpenDBX_Exception(3)"
name: "opendbx_exception"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opendbx_exception/"
description: "OpenDBX::Exception – Exceptions thrown by the OpenDBX classes."
---

<p>OpenDBX::Exception – Exceptions thrown by the <b>OpenDBX</b> classes.</p>
 <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><p>Exception (const string &amp;msg, int err, int type) throw () Initializes the exception object. int getCode () const throw () Returns the OpenDBX error code related to the error. int getType () const throw () Returns severity indicator.</p><h2>Detailed Description</h2>
<p>Exceptions thrown by the <b>OpenDBX</b> classes.</p>
<p>Most calls to methods of <b>OpenDBX</b> objects does throw an exception in case an error occurs in the underlying database library. Additionally to other exceptions which inherit from the STL exception class it will not only contain a translated error message depending on the user settings but also a machine readable error code and an indicator for the severity of the eror.</p>

<p><b>Author</b></p>
<p>Norbert Sendetzky norbert@linuxnetworks.de</p>
<p><b>Version</b></p>
<p>1.0</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>OpenDBX::Exception::Exception (const string &amp; msg, int err, int type)</h3>
<p>Initializes the exception object. The first parameter, the error message, should be the human readable description of what has gone wrong. It should also be already translated to the language of the user which depends on his environment settings when e.g GNU gettext is used. Errors thrown by the <b>OpenDBX</b> C++ library are already translated.</p>

<p>The <b>OpenDBX</b> error code is the machine readable code for the error which has been occured.</p>

<p>The last parameter must be a value indicating the severity of the thrown error. If the value is smaller than zero, the error is fatal and the connection to the database can't be recovered and has to be closed and reopened before the application can try to continue. In case it's greater than zero, the operation failed but the database connection is still usable. Zero represents a successful operation and shouldn't be used because an exception should only be thrown in error conditions.</p>

<p><b>Parameters</b></p>
<p><i>msg</i> Human readable error message
<br/>
<i>err</i> <b>OpenDBX</b> error code
<br/>
<i>type</i> Severity of error (negative: fatal, zero: success, positive: warning)</p>
<p><b>Returns</b></p>
<p><b>Exception</b></p> <h2>Member Function Documentation</h2> <h3>int OpenDBX::Exception::getCode () const</h3>
<p>Returns the <b>OpenDBX</b> error code related to the error. The machine readable code describing the error which occured can be used by the application to act differently depending on the specific error. Currently defined codes are:</p>

<ul> <li>ODBX_ERR_SUCCESS <br/> The operation was successfully completed.</li> <li>ODBX_ERR_BACKEND <br/> An error occured in the native database library or in the database server.</li> <li>ODBX_ERR_NOCAP <br/> The capability isn't available in the currently selected backend.</li> <li>ODBX_ERR_PARAM <br/> One of the given parameters is invalid and doesn't match the expectations.</li> <li>ODBX_ERR_NOMEM <br/> An out of memory condition occured.</li> <li>ODBX_ERR_SIZE <br/> The internally allocated memory is unable to store the value.</li> <li>ODBX_ERR_NOTEXIST <br/> The backend library wasn't found or loading the library failed.</li> <li>ODBX_ERR_NOOP <br/> The required function isn't available or the operation isn't possible in this backend.</li> <li>ODBX_ERR_OPTION <br/> The given option is unknown an therefore invalid.</li> <li>ODBX_ERR_OPTRO <br/> The requested option is read-only and its value can't be changed.</li> <li>ODBX_ERR_OPTWR <br/> Setting the given option to the new value failed.</li> <li>ODBX_ERR_RESULT <br/> Waiting for the result set after sending a statement to the database server failed.</li> <li>ODBX_ERR_NOTSUP <br/> The requested functionality isn't supported by the backend.</li> <li>ODBX_ERR_HANDLE <br/> The internal data structure which should store the details for accessing the database are invalid.</li>
</ul>
<p><b>Returns</b></p>
<p>Error code</p> <h3>int OpenDBX::Exception::getType () const</h3>
<p>Returns severity indicator. The returned value classifies the error thrown. In case it is negative, the error is fatal (e.g. the connection to the database is lost) and the application can't continue without closing and reopening the connection.</p>

<p>If the value is positive, the database wasn't able to perform the requested action but the connection is still OK and can be used to send more requests to the database. On zero, everything was successfull and no error occured. This shouldn't happen when catching one of these exceptions.</p>

<p><b>Returns</b></p>
<p>Severity of error (negative: fatal, zero: success, positive: warning)</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for opendbx from the source code.</p>
