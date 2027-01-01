---
title: "TIFFError(3)"
name: "tifferror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tifferror/"
description: "TIFFError – library error handling interface"
---

<p>TIFFError – library error handling interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;
#include &lt;stdarg.h&gt;</code></pre><dl> 
<dt><b>void TIFFError(const char *module, const char *fmt, ...)</b></dt> 

</dl><dl> 
<dt><b>void TIFFErrorExt(thandle_t fd, const char *module, const char *fmt, ...)</b></dt> 

</dl><dl> 
<dt><b>void TIFFErrorExtR(TIFF *tif, const char *module, const char *fmt, ...)</b></dt> 

</dl><dl> 
<dt><b>typedef void (*TIFFErrorHandler)(const char *module, const char *fmt, va_list ap)</b></dt> 

</dl><dl> 
<dt><b>typedef void (*TIFFErrorHandlerExt)(thandle_t fd, const char *module, const char *fmt, va_list ap)</b></dt> 

</dl><dl> 
<dt><b>typedef int (*TIFFErrorHandlerExtR)(TIFF *tif, void *user_data, const char *module, const char *fmt, va_list ap)</b></dt> 

</dl><dl> 
<dt><b>TIFFErrorHandler TIFFSetErrorHandler(TIFFErrorHandler handler)</b></dt> 

</dl><dl> 
<dt><b>TIFFErrorHandlerExt TIFFSetErrorHandlerExt(TIFFErrorHandlerExt handler)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFError()</b> invokes the library-wide error handler function to (normally) write an error message to <b>stderr</b>. The <i>fmt</i> parameter is a <b>printf()</b> format string, and any number arguments can be supplied. The <i>module</i> parameter is interpreted as a string that, if non-zero, should be printed before the message; it typically is used to identify the software module in which an error is detected.</p>
<p>Applications that desire to capture control in the event of an error should use <b>TIFFSetErrorHandler()</b> to override the default error handler. A <b>NULL</b> (0) error handler function may be installed to suppress error messages.</p>
<p>Two more application-specific error handler callbacks are available, each with different call parameters and passing parameters to the handler. Each handler is also linked with an error message function, i.e. <b>TIFFErrorExt()</b> and <b>TIFFErrorExtR()</b> if the application intends to call the handler with those extended parameters.</p>
<p><b>TIFFErrorExt()</b> provides a file handle as parameter. Within <b>libtiff</b> <b>TIFFErrorExt()</b> is called passing <b>tif-&gt;tif_clientdata</b> as <i>fd</i>, which represents the TIFF file handle (file descriptor). The application-specific and library-wide handler for <b>TIFFErrorExt()</b> is setup with <b>TIFFSetErrorHandlerExt()</b>.</p>
<p><b>TIFFErrorExtR()</b> (introduced with libtiff 4.5) is called with its TIFF handle and thus provides access to a per-TIFF handle (re-entrant) error handler. That means for different TIFF handles, different error handlers can be setup. This application-specific handler can be setup when a TIFF file is opened with one of the following functions: <b>TIFFOpenExt()</b>, <b>TIFFOpenWExt()</b>, <b>TIFFFdOpenExt()</b> or <b>TIFFClientOpenExt()</b>. Furthermore, a <b>custom defined data structure</b> <i>user_data</i> for the error handler can be given along.</p>
<p>Please refer to TIFFOpenOptions for how to setup the application-specific handler introduced with <b>libtiff</b> 4.5.</p> <h2>NOTE</h2>
<p>Both functions <b>TIFFError()</b> and <b>TIFFErrorExt()</b> each attempt to call both handler functions if they are defined. First <b>TIFFErrorHandler()</b> is called and then <b>TIFFErrorHandlerExt()</b>. However, <b>TIFFError()</b> passes a &quot;0&quot; as a file handle to <b>TIFFErrorHandlerExt()</b>.</p>
<p><b>TIFFErrorExtR()</b> tries first to call the per-TIFF handle defined error handler. If <b>TIFFErrorHandlerExtR()</b> is not defined or returns 0, <b>TIFFErrorHandler()</b> and then <b>TIFFErrorHandlerExt()</b> are called. From libtiff 4.5 onwards <b>TIFFErrorExtR()</b> is used within the <b>libtiff</b> library where the TIFF handle is available. Otherwise, <b>TIFFErrorExt()</b> is used!</p> <h2>RETURN VALUES</h2>
<p><b>TIFFSetErrorHandler()</b> and <b>TIFFSetErrorHandlerExt()</b> returns a reference to the previous error handler function.</p>
<p><b>TIFFErrorHandlerExtR()</b> returns an integer as &quot;stop&quot; to control the call of further error handler functions within <b>TIFFErrorExtR()</b>:</p> <ul> <li>0: both functions <b>TIFFErrorHandler()</b> and <b>TIFFErrorHandlerExt()</b> are called.</li> <li>non-zero: no further error message function is called.</li>
</ul>
<h2>SEE ALSO</h2>
<p>TIFFWarning (3tiff), TIFFOpen (3tiff), TIFFOpenOptions, libtiff (3tiff), printf (3)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
