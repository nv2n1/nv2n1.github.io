---

title: "globus_xio_mode_e_driver_errors(3)"
name: "globus_xio_mode_e_driver_errors"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_xio_mode_e_driver_errors/"
description: "globus_xio_mode_e_driver_errors – Error Types"
---

<p>globus_xio_mode_e_driver_errors – Error Types</p>
<p> <br/> - Error Types.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_xio_mode_e_error_type_t { GLOBUS_XIO_MODE_E_HEADER_ERROR }</p><h2>Detailed Description</h2>
<p>Error Types.</p>
<p>The errors reported by MODE_E driver include GLOBUS_XIO_ERROR_COMMAND, GLOBUS_XIO_ERROR_MEMORY, GLOBUS_XIO_ERROR_STATE, GLOBUS_XIO_ERROR_PARAMETER, GLOBUS_XIO_ERROR_EOF, GLOBUS_XIO_ERROR_CANCELED, <b>GLOBUS_XIO_MODE_E_HEADER_ERROR</b></p>

<p><b>See also</b></p>
<p>globus_xio_driver_error_match()</p>
<p>globus_error_errno_match()</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_xio_mode_e_error_type_t</b></h3>
<p>MODE_E driver specific error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_XIO_MODE_E_HEADER_ERROR </i></b></dt> 
<dd>Indicates that the mode_e header is erroneous</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_xio from the source code.</p>
