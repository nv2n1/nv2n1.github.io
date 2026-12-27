---
title: "brlapi__setClientData(3)"
name: "brlapi__setclientdata"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__setclientdata/"
description: "brlapi_clientData – Setting and getting client data"
---

<p>brlapi_clientData – Setting and getting client data</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void BRLAPI_STDCALL brlapi_setClientData (void *data)
void BRLAPI_STDCALL brlapi__setClientData (brlapi_handle_t *handle, void *data)
void *BRLAPI_STDCALL brlapi_getClientData (void)
void *BRLAPI_STDCALL brlapi__getClientData (brlapi_handle_t *handle)</code></pre><h2>Detailed Description</h2>
<p>Clients can register a pointer to data that can then be used e.g. in exception handlers.</p> <h2>Function Documentation</h2> <h3>void *<b>BRLAPI_STDCALL</b> brlapi__getClientData (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void <b>BRLAPI_STDCALL</b> brlapi__setClientData (<b>brlapi_handle_t</b> * handle, void * data)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void *<b>BRLAPI_STDCALL</b> brlapi_getClientData (void )</h3>
<p>Retrieves the pointer to the private client data</p>

<p><b>Returns</b></p>
<p>the pointer to the private client data</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void <b>BRLAPI_STDCALL</b> brlapi_setClientData (void * data)</h3>
<p>Register a pointer to client data</p>

<p><b>Parameters</b></p>
<p><i>data</i> The pointer to the private client data</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
