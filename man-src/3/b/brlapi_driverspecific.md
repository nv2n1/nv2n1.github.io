---

title: "brlapi_driverspecific(3)"
name: "brlapi_driverspecific"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_driverspecific/"
description: "brlapi_driverspecific – Driver-Specific modes"
---

<p>brlapi_driverspecific – Driver-Specific modes</p>
<p> <br/> - Raw and Suspend Modes mechanism.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int BRLAPI_STDCALL brlapi_enterRawMode (const char *driver)
int BRLAPI_STDCALL brlapi__enterRawMode (brlapi_handle_t *handle, const char *driver)
int BRLAPI_STDCALL brlapi_leaveRawMode (void)
int BRLAPI_STDCALL brlapi__leaveRawMode (brlapi_handle_t *handle)
ssize_t BRLAPI_STDCALL brlapi_sendRaw (const void *buffer, size_t size)
ssize_t BRLAPI_STDCALL brlapi__sendRaw (brlapi_handle_t *handle, const void *buffer, size_t size)
ssize_t BRLAPI_STDCALL brlapi_recvRaw (void *buffer, size_t size)
ssize_t BRLAPI_STDCALL brlapi__recvRaw (brlapi_handle_t *handle, void *buffer, size_t size)
int BRLAPI_STDCALL brlapi_suspendDriver (const char *driver)
int BRLAPI_STDCALL brlapi__suspendDriver (brlapi_handle_t *handle, const char *driver)
int BRLAPI_STDCALL brlapi_resumeDriver (void)
int BRLAPI_STDCALL brlapi__resumeDriver (brlapi_handle_t *handle)</code></pre><h2>Detailed Description</h2>
<p>If the application wants to directly talk to the braille terminal, it should use Raw Mode. In this special mode, the driver gives the whole control of the terminal to it: <i>brltty</i> doesn't work any more.</p>

<p>For this, it simply has to call <b>brlapi_enterRawMode()</b>, then <b>brlapi_sendRaw()</b> and <b>brlapi_recvRaw()</b>, and finally give control back thanks to <b>brlapi_leaveRawMode()</b>.</p>

<p>Special care of the terminal should be taken, since one might completely trash the terminal's data, or even lock it! The application should always check for terminal's type thanks to <b>brlapi_getDriverName()</b>.</p>

<p>The client can also make brltty close the driver by using <b>brlapi_suspendDriver()</b>, and resume it again with <b>brlapi_resumeDriver()</b>. This should not be used if possible: raw mode should be sufficient for any use. If not, please ask for features :)</p> <h2>Function Documentation</h2> <h3>int <b>BRLAPI_STDCALL</b> brlapi__enterRawMode (<b>brlapi_handle_t</b> * handle, const char * driver)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__leaveRawMode (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>ssize_t <b>BRLAPI_STDCALL</b> brlapi__recvRaw (<b>brlapi_handle_t</b> * handle, void * buffer, size_t size)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__resumeDriver (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>ssize_t <b>BRLAPI_STDCALL</b> brlapi__sendRaw (<b>brlapi_handle_t</b> * handle, const void * buffer, size_t size)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__suspendDriver (<b>brlapi_handle_t</b> * handle, const char * driver)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_enterRawMode (const char * driver)</h3>
<p>Switch to Raw mode</p>

<p>TODO: document which functions work in raw mode.</p>

<p><b>Parameters</b></p>
<p><i>driver</i> Specifies the name of the driver for which the raw communication will be established.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_leaveRawMode (void )</h3>
<p>Leave Raw mode</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>ssize_t <b>BRLAPI_STDCALL</b> brlapi_recvRaw (void * buffer, size_t size)</h3>
<p>Get Raw data</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> points on a buffer where the function will store the received data;
<br/>
<i>size</i> holds the buffer size.</p>
<p><b>Returns</b></p>
<p>its size, -1 on error, or on interruption by a signal or a parameter change notification, in which case brlapi_errno will be BRLAPI_ERROR_LIBCERR and errno will be EINTR.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_resumeDriver (void )</h3>
<p>Resume braille driver</p>
<p><b>Returns</b></p>
<p>-1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>ssize_t <b>BRLAPI_STDCALL</b> brlapi_sendRaw (const void * buffer, size_t size)</h3>
<p>Send Raw data</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> points on the data;
<br/>
<i>size</i> holds the packet size.</p>
<p><b>Returns</b></p>
<p>size on success, -1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_suspendDriver (const char * driver)</h3>
<p>Suspend braille driver</p>
<p><b>Parameters</b></p>
<p><i>driver</i> Specifies the name of the driver which will be suspended.</p>
<p><b>Returns</b></p>
<p>-1 on error</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
