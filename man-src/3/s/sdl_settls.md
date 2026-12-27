---
title: "SDL_SetTLS(3)"
name: "sdl_settls"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settls/"
description: "SDL_SetTLS – Set the current thread's value associated with a thread local storage ID."
---

<p>SDL_SetTLS – Set the current thread's value associated with a thread local storage ID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
bool SDL_SetTLS(SDL_TLSID *id, const void *value, SDL_TLSDestructorCallback destructor);</code></pre><h2>DESCRIPTION</h2>
<p>If the thread local storage ID is not initialized (the value is 0), a new ID will be created in a thread-safe way, so all calls using a pointer to the same ID will refer to the same local storage.</p>
<p>Note that replacing a value from a previous call to this function on the same thread does _not_ call the previous value's destructor!</p>
<p><b>destructor</b> can be NULL; it is assumed that <b>value</b> does not need to be cleaned up if so.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>a pointer to the thread local storage ID, may not be NULL.</dd> 
<dt><i>value</i></dt> 
<dd>the value to associate with the ID for the current thread.</dd> 
<dt><i>destructor</i></dt> 
<dd>a function called when the thread exits, to free the value, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTLS</b>(3)</p>
