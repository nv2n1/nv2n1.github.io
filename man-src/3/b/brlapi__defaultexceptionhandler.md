---
title: "brlapi__defaultexceptionhandler(3)"
name: "brlapi__defaultexceptionhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__defaultexceptionhandler/"
description: "brlapi_error – Error handling"
---

<p>brlapi_error – Error handling</p>
<p> <br/> - How to handle errors.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct brlapi_error_t</p><h3>Macros</h3><pre><code>#define brlapi_error (*brlapi_error_location())
#define brlapi_errno (brlapi_error.brlerrno)
#define brlapi_libcerrno (brlapi_error.libcerrno)
#define brlapi_gaierrno (brlapi_error.gaierrno)
#define brlapi_errfun (brlapi_error.errfun)</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t brlapi_packetType_t
typedef void(BRLAPI_STDCALL * brlapi_exceptionHandler_t) (int error, brlapi_packetType_t type, const void *packet, size_t size)
typedef void(BRLAPI_STDCALL * brlapi__exceptionHandler_t) (brlapi_handle_t *handle, int error, brlapi_packetType_t type, const void *packet, size_t size)</code></pre><h3>Enumerations</h3><p>enum brlapi_error { BRLAPI_ERROR_SUCCESS = 0, BRLAPI_ERROR_SUCCESS = 0, BRLAPI_ERROR_NOMEM = 1, BRLAPI_ERROR_NOMEM = 1, BRLAPI_ERROR_TTYBUSY = 2, BRLAPI_ERROR_TTYBUSY = 2, BRLAPI_ERROR_DEVICEBUSY = 3, BRLAPI_ERROR_DEVICEBUSY = 3, BRLAPI_ERROR_UNKNOWN_INSTRUCTION = 4, BRLAPI_ERROR_UNKNOWN_INSTRUCTION = 4, BRLAPI_ERROR_ILLEGAL_INSTRUCTION = 5, BRLAPI_ERROR_ILLEGAL_INSTRUCTION = 5, BRLAPI_ERROR_INVALID_PARAMETER = 6, BRLAPI_ERROR_INVALID_PARAMETER = 6, BRLAPI_ERROR_INVALID_PACKET = 7, BRLAPI_ERROR_INVALID_PACKET = 7, BRLAPI_ERROR_CONNREFUSED = 8, BRLAPI_ERROR_CONNREFUSED = 8, BRLAPI_ERROR_OPNOTSUPP = 9, BRLAPI_ERROR_OPNOTSUPP = 9, BRLAPI_ERROR_GAIERR = 10, BRLAPI_ERROR_GAIERR = 10, BRLAPI_ERROR_LIBCERR = 11, BRLAPI_ERROR_LIBCERR = 11, BRLAPI_ERROR_UNKNOWNTTY = 12, BRLAPI_ERROR_UNKNOWNTTY = 12, BRLAPI_ERROR_PROTOCOL_VERSION = 13, BRLAPI_ERROR_PROTOCOL_VERSION = 13, BRLAPI_ERROR_EOF = 14, BRLAPI_ERROR_EOF = 14, BRLAPI_ERROR_EMPTYKEY = 15, BRLAPI_ERROR_EMPTYKEY = 15, BRLAPI_ERROR_DRIVERERROR = 16, BRLAPI_ERROR_DRIVERERROR = 16, BRLAPI_ERROR_AUTHENTICATION = 17, BRLAPI_ERROR_AUTHENTICATION = 17, BRLAPI_ERROR_READONLY_PARAMETER = 18, BRLAPI_ERROR_READONLY_PARAMETER = 18 }</p><h3>Functions</h3><pre><code>void BRLAPI_STDCALL brlapi_perror (const char *s)
brlapi_error_t *BRLAPI_STDCALL brlapi_error_location (void)
const char *BRLAPI_STDCALL brlapi_strerror (const brlapi_error_t *error)
size_t BRLAPI_STDCALL brlapi_strerror_r (const brlapi_error_t *error, char *buf, size_t buflen)
const char *BRLAPI_STDCALL brlapi_getPacketTypeName (brlapi_packetType_t type)
int BRLAPI_STDCALL brlapi_strexception (char *buffer, size_t bufferSize, int error, brlapi_packetType_t type, const void *packet, size_t packetSize)
int BRLAPI_STDCALL brlapi__strexception (brlapi_handle_t *handle, char *buffer, size_t bufferSize, int error, brlapi_packetType_t type, const void *packet, size_t packetSize)
brlapi_exceptionHandler_t BRLAPI_STDCALL brlapi_setExceptionHandler (brlapi_exceptionHandler_t handler)
brlapi__exceptionHandler_t BRLAPI_STDCALL brlapi__setExceptionHandler (brlapi_handle_t *handle, brlapi__exceptionHandler_t handler)
void BRLAPI_STDCALL brlapi_defaultExceptionHandler (int error, brlapi_packetType_t type, const void *packet, size_t size)
void BRLAPI_STDCALL brlapi__defaultExceptionHandler (brlapi_handle_t *handle, int error, brlapi_packetType_t type, const void *packet, size_t size)</code></pre><h3>Variables</h3><p>const char * brlapi_errlist [] const int brlapi_nerr brlapi_error_t brlapi_error enum brlapi_error brlapi_errno int brlapi_libcerrno int brlapi_gaierrno const char * brlapi_errfun</p><h2>Detailed Description</h2>
<p>When a function fails, <b>brlapi_errno</b> will hold an error code to explain why it failed. It should always be reported somehow.</p>

<p>Although most errors are reported that way, some (called exceptions) are reported asynchronously for efficiency reasons, because they always just report a programming error. The affected functions are: brlapi_setFocus, brlapi_write* and brlapi_sendRaw. When they happen, the next call to brlapi_something will close the connection and call the <i>exception</i> handler. If the exception handler returns, the brlapi_something function will return an end-of-file error.</p>

<p>The default exception handler (<b>brlapi_defaultExceptionHandler()</b>) dumps the guilty packet before abort()ing. It can be replaced by calling <b>brlapi_setExceptionHandler()</b>. For instance, the Java and Python bindings use this for raising a Java or Python exception that may be caught.</p> <h2>Macro Definition Documentation</h2> <h3>#define brlapi_errfun (brlapi_error.errfun)</h3>
<p>Cheat about the brlapi_errfun C token</p>
<p>Referenced by <b>brlapi_error_location()</b>.</p> <h3>#define brlapi_errno (brlapi_error.brlerrno)</h3>
<p>Cheat about the brlapi_errno C token</p>
<p>Referenced by <b>brlapi_error_location()</b>.</p> <h3>#define <b>brlapi_error</b> (*<b>brlapi_error_location</b>())</h3>
<p>Cheat about the brlapi_error C token</p>
<p>Referenced by <b>brlapi_error_location()</b>.</p> <h3>#define brlapi_gaierrno (brlapi_error.gaierrno)</h3>
<p>Cheat about the brlapi_gaierrno C token</p>
<p>Referenced by <b>brlapi_error_location()</b>.</p> <h3>#define brlapi_libcerrno (brlapi_error.libcerrno)</h3>
<p>Cheat about the brlapi_libcerrno C token</p>
<p>Referenced by <b>brlapi_error_location()</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef void(<b>BRLAPI_STDCALL</b> * brlapi__exceptionHandler_t) (<b>brlapi_handle_t</b> *handle, int error, <b>brlapi_packetType_t</b> type, const void *packet, size_t size)</h3> <h3>typedef void(<b>BRLAPI_STDCALL</b> * brlapi_exceptionHandler_t) (int error, <b>brlapi_packetType_t</b> type, const void *packet, size_t size)</h3>
<p>Types for exception handlers</p>

<p>Types of exception handlers which are to be given to <b>brlapi_setExceptionHandler()</b> and <b>brlapi__setExceptionHandler()</b>.</p>

<p><b>Parameters</b></p>
<p><i>error</i> is a BRLAPI_ERROR_ error code;
<br/>
<i>type</i> is the type of the guilty packet;
<br/>
<i>packet</i> points to the content of the guilty packet (might be a little bit truncated);
<br/>
<i>size</i> gives the guilty packet's size.</p> <h3>typedef uint32_t <b>brlapi_packetType_t</b></h3>
<p>Type for packet type. Only unsigned can cross networks, 32bits</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>brlapi_error</b></h3>
<p>BrlAPI Error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>BRLAPI_ERROR_SUCCESS </i></b></dt> 
<dd>Success</dd> 
<dt><b><i>BRLAPI_ERROR_SUCCESS </i></b></dt> 
<dd>Success</dd> 
<dt><b><i>BRLAPI_ERROR_NOMEM </i></b></dt> 
<dd>Not enough memory</dd> 
<dt><b><i>BRLAPI_ERROR_NOMEM </i></b></dt> 
<dd>Not enough memory</dd> 
<dt><b><i>BRLAPI_ERROR_TTYBUSY </i></b></dt> 
<dd>A connection is already running in this tty</dd> 
<dt><b><i>BRLAPI_ERROR_TTYBUSY </i></b></dt> 
<dd>A connection is already running in this tty</dd> 
<dt><b><i>BRLAPI_ERROR_DEVICEBUSY </i></b></dt> 
<dd>A connection is already using RAW or suspend mode</dd> 
<dt><b><i>BRLAPI_ERROR_DEVICEBUSY </i></b></dt> 
<dd>A connection is already using RAW or suspend mode</dd> 
<dt><b><i>BRLAPI_ERROR_UNKNOWN_INSTRUCTION </i></b></dt> 
<dd>Not implemented in protocol</dd> 
<dt><b><i>BRLAPI_ERROR_UNKNOWN_INSTRUCTION </i></b></dt> 
<dd>Not implemented in protocol</dd> 
<dt><b><i>BRLAPI_ERROR_ILLEGAL_INSTRUCTION </i></b></dt> 
<dd>Forbiden in current mode</dd> 
<dt><b><i>BRLAPI_ERROR_ILLEGAL_INSTRUCTION </i></b></dt> 
<dd>Forbiden in current mode</dd> 
<dt><b><i>BRLAPI_ERROR_INVALID_PARAMETER </i></b></dt> 
<dd>Out of range or have no sense</dd> 
<dt><b><i>BRLAPI_ERROR_INVALID_PARAMETER </i></b></dt> 
<dd>Out of range or have no sense</dd> 
<dt><b><i>BRLAPI_ERROR_INVALID_PACKET </i></b></dt> 
<dd>Invalid size</dd> 
<dt><b><i>BRLAPI_ERROR_INVALID_PACKET </i></b></dt> 
<dd>Invalid size</dd> 
<dt><b><i>BRLAPI_ERROR_CONNREFUSED </i></b></dt> 
<dd>Connection refused</dd> 
<dt><b><i>BRLAPI_ERROR_CONNREFUSED </i></b></dt> 
<dd>Connection refused</dd> 
<dt><b><i>BRLAPI_ERROR_OPNOTSUPP </i></b></dt> 
<dd>Operation not supported</dd> 
<dt><b><i>BRLAPI_ERROR_OPNOTSUPP </i></b></dt> 
<dd>Operation not supported</dd> 
<dt><b><i>BRLAPI_ERROR_GAIERR </i></b></dt> 
<dd>Getaddrinfo error</dd> 
<dt><b><i>BRLAPI_ERROR_GAIERR </i></b></dt> 
<dd>Getaddrinfo error</dd> 
<dt><b><i>BRLAPI_ERROR_LIBCERR </i></b></dt> 
<dd>Libc error</dd> 
<dt><b><i>BRLAPI_ERROR_LIBCERR </i></b></dt> 
<dd>Libc error</dd> 
<dt><b><i>BRLAPI_ERROR_UNKNOWNTTY </i></b></dt> 
<dd>Couldn't find out the tty number</dd> 
<dt><b><i>BRLAPI_ERROR_UNKNOWNTTY </i></b></dt> 
<dd>Couldn't find out the tty number</dd> 
<dt><b><i>BRLAPI_ERROR_PROTOCOL_VERSION </i></b></dt> 
<dd>Bad protocol version</dd> 
<dt><b><i>BRLAPI_ERROR_PROTOCOL_VERSION </i></b></dt> 
<dd>Bad protocol version</dd> 
<dt><b><i>BRLAPI_ERROR_EOF </i></b></dt> 
<dd>Unexpected end of file</dd> 
<dt><b><i>BRLAPI_ERROR_EOF </i></b></dt> 
<dd>Unexpected end of file</dd> 
<dt><b><i>BRLAPI_ERROR_EMPTYKEY </i></b></dt> 
<dd>Key file empty</dd> 
<dt><b><i>BRLAPI_ERROR_EMPTYKEY </i></b></dt> 
<dd>Key file empty</dd> 
<dt><b><i>BRLAPI_ERROR_DRIVERERROR </i></b></dt> 
<dd>Packet returned by driver too large</dd> 
<dt><b><i>BRLAPI_ERROR_DRIVERERROR </i></b></dt> 
<dd>Packet returned by driver too large</dd> 
<dt><b><i>BRLAPI_ERROR_AUTHENTICATION </i></b></dt> 
<dd>Authentication failed</dd> 
<dt><b><i>BRLAPI_ERROR_AUTHENTICATION </i></b></dt> 
<dd>Authentication failed</dd> 
<dt><b><i>BRLAPI_ERROR_READONLY_PARAMETER </i></b></dt> 
<dd>Parameter can not be changed</dd> 
<dt><b><i>BRLAPI_ERROR_READONLY_PARAMETER </i></b></dt> 
<dd>Parameter can not be changed</dd>
</dl> <h2>Function Documentation</h2> <h3>void <b>BRLAPI_STDCALL</b> brlapi__defaultExceptionHandler (<b>brlapi_handle_t</b> * handle, int error, <b>brlapi_packetType_t</b> type, const void * packet, size_t size)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi__exceptionHandler_t</b> <b>BRLAPI_STDCALL</b> brlapi__setExceptionHandler (<b>brlapi_handle_t</b> * handle, <b>brlapi__exceptionHandler_t</b> handler)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__strexception (<b>brlapi_handle_t</b> * handle, char * buffer, size_t bufferSize, int error, <b>brlapi_packetType_t</b> type, const void * packet, size_t packetSize)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void <b>BRLAPI_STDCALL</b> brlapi_defaultExceptionHandler (int error, <b>brlapi_packetType_t</b> type, const void * packet, size_t size)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_error_t</b> *<b>BRLAPI_STDCALL</b> brlapi_error_location (void )</h3>
<p>Get per-thread error location</p>

<p>In multithreaded software, <b>brlapi_error</b> is thread-specific, so api.h cheats about the brlapi_error token and actually calls <b>brlapi_error_location()</b>.</p>

<p>This gets the thread specific location of global variable <b>brlapi_error</b></p>
<p>References <b>brlapi_errfun</b>, <b>brlapi_errno</b>, <b>brlapi_error</b>, <b>brlapi_gaierrno</b>, <b>brlapi_libcerrno</b>, and <b>BRLAPI_STDCALL</b>.</p> <h3>const char *<b>BRLAPI_STDCALL</b> brlapi_getPacketTypeName (<b>brlapi_packetType_t</b> type)</h3>
<p>Get plain packet type</p>

<p><b>brlapi_getPacketTypeName()</b> returns the plain packet type name corresponding to its argument.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void <b>BRLAPI_STDCALL</b> brlapi_perror (const char * s)</h3>
<p>Print a BrlAPI error message</p>

<p><b>brlapi_perror()</b> reads <b>brlapi_error</b>, and acts just like perror().</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_exceptionHandler_t</b> <b>BRLAPI_STDCALL</b> brlapi_setExceptionHandler (<b>brlapi_exceptionHandler_t</b> handler)</h3>
<p>Set a new exception handler</p>

<p><b>brlapi_setExceptionHandler()</b> replaces the previous exception handler with the handler parameter. The previous exception handler is returned to make chaining error handlers possible.</p>

<p>The default handler just prints the exception and abort()s.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>const char *<b>BRLAPI_STDCALL</b> brlapi_strerror (const <b>brlapi_error_t</b> * error)</h3>
<p>Get plain error message</p>

<p><b>brlapi_strerror()</b> returns the plain error message corresponding to its argument. Since the message is a constant string, the application must not free it. Also, this makes it unsafe in threaded environments, <b>brlapi_strerror_r()</b> should be used instead in that case.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>size_t <b>BRLAPI_STDCALL</b> brlapi_strerror_r (const <b>brlapi_error_t</b> * error, char * buf, size_t buflen)</h3>
<p>Store plain error message</p>

<p><b>brlapi_strerror_r()</b> stores the plain error message corresponding to its error argument. buflen has to be set to the size of buf, and <b>brlapi_strerror_r()</b> will store at most buflen bytes in buf. If buflen is not large enough for the whole error message, it will be truncated, but a trailing \0 character will still be set at buf[buflen-1].</p>

<p><b>Returns</b></p>
<p>the number of characters that should have been stored in buf (without the trailing \0 character). A value greater or equal to buflen thus means that the output was truncated.</p>
<p>If buflen is set to 0, buf can be set to NULL, and brlapi_strerror_r will thus only return the number of characters that would have been stored (without the trailing \0 character).</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_strexception (char * buffer, size_t bufferSize, int error, <b>brlapi_packetType_t</b> type, const void * packet, size_t packetSize)</h3>
<p>Describes an exception</p>

<p><b>brlapi_strexception()</b> puts a text describing the given exception in buffer.</p>

<p>The beginning of the guilty packet is dumped as a sequence of hex bytes.</p>

<p><b>Returns</b></p>
<p>the size of the text describing the exception, following snprintf()'s semantics.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Variable Documentation</h2> <h3>const char* brlapi_errfun [extern]</h3>
<p>Shorthand for brlapi_error.errfun</p> <h3>const char* brlapi_errlist[] [extern]</h3>
<p>Error message list</p>

<p>These are the string constants used by <b>brlapi_perror()</b>.</p> <h3>enum <b>brlapi_error</b> brlapi_errno [extern]</h3>
<p>Shorthand for brlapi_error.errno</p> <h3><b>brlapi_error_t</b> <b>brlapi_error</b> [extern]</h3>
<p>Global variable brlapi_error</p>

<p><b>brlapi_error</b> is a global left-value containing the last error information. Its errno field is not reset to BRLAPI_ERROR_SUCCESS on success.</p>

<p>This information may be copied in <b>brlapi_error_t</b> variables for later use with the brlapi_strerror function.</p> <h3>int brlapi_gaierrno [extern]</h3>
<p>Shorthand for brlapi_error.gaierrno</p> <h3>int brlapi_libcerrno [extern]</h3>
<p>Shorthand for brlapi_error.libcerrno</p> <h3>const int brlapi_nerr [extern]</h3>
<p>Number of error messages</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
