---
title: "TIFFWarning(3)"
name: "tiffwarning"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffwarning/"
description: "TIFFWarning – library warning interface"
---

<p>TIFFWarning – library warning interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;
#include &lt;stdarg.h&gt;</code></pre><dl> 
<dt><b>void TIFFWarning(const char *module, const char *fmt, ...)</b></dt> 

</dl><dl> 
<dt><b>void TIFFWarningExt(thandle_t fd, const char *module, const char *fmt, ...)</b></dt> 

</dl><dl> 
<dt><b>void TIFFWarningExtR(TIFF *tif, const char *module, const char *fmt, ...)</b></dt> 

</dl><dl> 
<dt><b>typedef void (*TIFFWarningHandler)(const char *module, const char *fmt, va_list ap)</b></dt> 

</dl><dl> 
<dt><b>typedef void (*TIFFWarningHandlerExt)(thandle_t fd, const char *module, const char *fmt, va_list ap)</b></dt> 

</dl><dl> 
<dt><b>typedef int (*TIFFWarningHandlerExtR)(TIFF *tif, void *user_data, const char *module, const char *fmt, va_list ap)</b></dt> 

</dl><dl> 
<dt><b>TIFFWarningHandler TIFFSetWarningHandler(TIFFWarningHandler handler)</b></dt> 

</dl><dl> 
<dt><b>TIFFWarningHandlerExt TIFFSetWarningHandlerExt(TIFFWarningHandlerExt handler)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>TIFFWarning()</b> invokes the library-wide warning handler function to (normally) write a warning message to the <b>stderr</b>. The <i>fmt</i> parameter is a <b>printf()</b> format string, and any number arguments can be supplied. The <i>module</i> parameter is interpreted as a string that, if non-zero, should be printed before the message; it typically is used to identify the software module in which a warning is detected.</p>
<p>Applications that desire to capture control in the event of a warning should use <b>TIFFSetWarningHandler()</b> to override the default warning handler. A <b>NULL</b> (0) warning handler function may be installed to suppress warning messages.</p>
<p>Two more application-specific warning handler callbacks are available, each with different call parameters and passing parameters to the handler. Each handler is also linked with a warning message function, i.e. <b>TIFFWarningExt()</b> and <b>TIFFWarningExtR()</b> if the application intends to call the handler with those extended parameters.</p>
<p><b>TIFFWarningExt()</b> provides a file handle as parameter. Within <b>libtiff</b> <b>TIFFWarningExt()</b> is called passing <b>tif-&gt;tif_clientdata</b> as <i>fd</i>, which represents the TIFF file handle (file descriptor). The application-specific and library-wide handler for <b>TIFFWarningExt()</b> is setup with <b>TIFFSetWarningHandlerExt()</b>.</p>
<p><b>TIFFWarningExtR()</b> (introduced with libtiff 4.5) is called with its TIFF handle and thus provides access to a per-TIFF handle (re-entrant) warning handler. That means for different TIFF handles, different warning handlers can be setup. This application-specific handler can be setup when a TIFF file is opened with one of the following functions: <b>TIFFOpenExt()</b>, <b>TIFFOpenWExt()</b>, <b>TIFFFdOpenExt()</b> or <b>TIFFClientOpenExt()</b>. Furthermore, a <b>custom defined data structure</b> <i>user_data</i> for the warning handler can be given along.</p>
<p>Please refer to TIFFOpenOptions for how to setup the application-specific handler introduced with <b>libtiff</b> 4.5.</p> <h2>NOTE</h2>
<p>Both functions <b>TIFFWarning()</b> and <b>TIFFWarningExt()</b> each attempt to call both handler functions if they are defined. First <b>TIFFWarningHandler()</b> is called and then <b>TIFFWarningHandlerExt()</b>. However, <b>TIFFWarning()</b> passes a &quot;0&quot; as a file handle to <b>TIFFWarningHandlerExt()</b>.</p>
<p><b>TIFFWarningExtR()</b> tries first to call the per-TIFF handle defined warning handler. If <b>TIFFWarningHandlerExtR()</b> is not defined or returns 0, <b>TIFFWarningHandler()</b> and then <b>TIFFWarningHandlerExt()</b> are called. From libtiff 4.5 onwards <b>TIFFWarningExtR()</b> is used within the <b>libtiff</b> library.</p> <h2>RETURN VALUES</h2>
<p><b>TIFFSetWarningHandler()</b> and <b>TIFFSetWarningHandlerExt()</b> returns a reference to the previous warning handler function.</p>
<p><b>TIFFWarningHandlerExtR()</b> returns an integer as &quot;stop&quot; to control the call of further warning handler functions within <b>TIFFWarningExtR()</b>:</p> <ul> <li>0: both functions <b>TIFFWarningHandler()</b> and <b>TIFFWarningHandlerExt()</b> are called.</li> <li>non-zero: no further warning message function is called.</li>
</ul>
<h2>SEE ALSO</h2>
<p>TIFFError (3tiff), TIFFOpen (3tiff), TIFFOpenOptions, libtiff (3tiff), printf (3)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
