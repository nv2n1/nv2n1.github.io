---
title: "brlapi__getModelIdentifier(3)"
name: "brlapi__getmodelidentifier"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__getmodelidentifier/"
description: "brlapi_info – Getting Terminal information"
---

<p>brlapi_info – Getting Terminal information</p>
<p> <br/> - How to get information about the connected Terminal.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define BRLAPI_MAXNAMELENGTH 31</code></pre><h3>Functions</h3><pre><code>int BRLAPI_STDCALL brlapi_getDriverName (char *buffer, size_t size)
int BRLAPI_STDCALL brlapi__getDriverName (brlapi_handle_t *handle, char *buffer, size_t size)
int BRLAPI_STDCALL brlapi_getModelIdentifier (char *buffer, size_t size)
int BRLAPI_STDCALL brlapi__getModelIdentifier (brlapi_handle_t *handle, char *buffer, size_t size)
int BRLAPI_STDCALL brlapi_getDisplaySize (unsigned int *x, unsigned int *y)
int BRLAPI_STDCALL brlapi__getDisplaySize (brlapi_handle_t *handle, unsigned int *x, unsigned int *y)</code></pre><h2>Detailed Description</h2>
<p>Before using Raw mode or key codes, the application should always check the type of the connected terminal, to be sure it is really the one it expects.</p>

<p>One should also check for display size, so as to adjust further displaying on it.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_MAXNAMELENGTH 31</h3>
<p>Maximum name length for driver names embedded in BrlAPI packets, not counting any termination \0 character</p> <h2>Function Documentation</h2> <h3>int <b>BRLAPI_STDCALL</b> brlapi__getDisplaySize (<b>brlapi_handle_t</b> * handle, unsigned int * x, unsigned int * y)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__getDriverName (<b>brlapi_handle_t</b> * handle, char * buffer, size_t size)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__getModelIdentifier (<b>brlapi_handle_t</b> * handle, char * buffer, size_t size)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_getDisplaySize (unsigned int * x, unsigned int * y)</h3>
<p>Return the size of the braille display</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_getDriverName (char * buffer, size_t size)</h3>
<p>Return the complete name of the driver used by <i>brltty</i></p>

<p>This function fills its argument with the whole name of the braille driver if available, terminated with a '\0'.</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> is the buffer provided by the application;
<br/>
<i>size</i> is the maximum size for the name buffer.</p>
<p><b>Returns</b></p>
<p>-1 on error, otherwise a positive value giving the size of the needed buffer (including '\0'). If that value is bigger than size, the value was truncated and the caller should retry with a bigger buffer accordingly.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_getModelIdentifier (char * buffer, size_t size)</h3>
<p>Return an identifier for the device model used by <i>brltty</i></p>

<p>This function fills its argument with the whole identifier of the braille device model if available, terminated with a '\0'.</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> is the buffer given by the application;
<br/>
<i>size</i> is the maximum size for the identifier buffer.</p>
<p><b>Returns</b></p>
<p>-1 on error, otherwise a positive value giving the size of the needed buffer (including '\0'). If that value is bigger than size, the value was truncated and the caller should retry with a bigger buffer accordingly.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
