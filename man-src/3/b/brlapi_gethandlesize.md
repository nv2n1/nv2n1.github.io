---
title: "brlapi_gethandlesize(3)"
name: "brlapi_gethandlesize"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_gethandlesize/"
description: "brlapi_handles – BrlAPI handles"
---

<p>brlapi_handles – BrlAPI handles</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct brlapi_handle_t brlapi_handle_t</code></pre><h3>Functions</h3><pre><code>size_t BRLAPI_STDCALL brlapi_getHandleSize (void)</code></pre><h2>Detailed Description</h2>
<p>Each function provided by BrlAPI comes in two versions.</p>

<dl> 
<dt>1.</dt> 
<dd>A version whose name is prefixed by brlapi_ for clients opening only one simultaneous connection with BrlAPI (most frequen case)</dd> 
<dt>2.</dt> 
<dd>A version whose name is prefixed by brlapi__ for use by clients wishing to open more than one connection to BrlAPI.</dd>
</dl>
<p>A function called brlapi__foo is used in exactly the same way as its brlapi_foo counterpart, except that it takes an additional argument (the first one), which is a handle letting the client refer to a given connection in a similar manner to what file descriptors do.</p>

<p>In case you want to check that your code is not erroneously using brlapi_foo functions, define BRLAPI_NO_SINGLE_SESSION before including &lt;<b>brlapi.h</b>&gt;: that will disable the declaration of all single session functions.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>brlapi_handle_t</b> <b>brlapi_handle_t</b></h3>
<p>Type for BrlAPI handles</p> <h2>Function Documentation</h2> <h3>size_t <b>BRLAPI_STDCALL</b> brlapi_getHandleSize (void )</h3>
<p>Returns the size of an object of type <b>brlapi_handle_t</b> in bytes</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
