---

title: "globus_xio_ordering_driver_errors(3)"
name: "globus_xio_ordering_driver_errors"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_ordering_driver_errors/"
description: "globus_xio_ordering_driver_errors – Error Types"
---

<p>globus_xio_ordering_driver_errors – Error Types</p>
<p> <br/> - Error Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_ordering_error_type_t { GLOBUS_XIO_ORDERING_ERROR_READ, GLOBUS_XIO_ORDERING_ERROR_CANCEL }</p><h2>Detailed Description</h2>
<p>Error Types.</p>
<p>The errors reported by ORDERING driver include GLOBUS_XIO_ERROR_COMMAND, GLOBUS_XIO_ERROR_MEMORY, GLOBUS_XIO_ERROR_STATE, GLOBUS_XIO_ERROR_CANCELED</p>

<p><b>See also</b></p>
<p>globus_xio_driver_error_match()</p>
<p>globus_error_errno_match()</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_ordering_error_type_t</b></h3>
<p>doxygen varargs filter stuff ORDERING driver specific error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_ORDERING_ERROR_READ </i></b></dt> 
<dd>Indicates that an error occurred in reading data</dd> 
<dt><b><i>GLOBUS_XIO_ORDERING_ERROR_CANCEL </i></b></dt> 
<dd>Indicates an error occurred in canceling an operation</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
