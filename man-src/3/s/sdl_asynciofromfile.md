---
title: "SDL_AsyncIOFromFile(3)"
name: "sdl_asynciofromfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_asynciofromfile/"
description: "SDL_AsyncIOFromFile – Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file."
---

<p>SDL_AsyncIOFromFile – Use this function to create a new <b>SDL_AsyncIO</b> object for reading from and/or writing to a named file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
SDL_AsyncIO * SDL_AsyncIOFromFile(const char *file, const char *mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mode</b> string understands the following values:</p>
<p>• &quot;r&quot;: Open a file for reading only. It must exist.</p>
<p>• &quot;w&quot;: Open a file for writing only. It will create missing files or truncate existing ones.</p>
<p>• &quot;r+&quot;: Open a file for update both reading and writing. The file must exist.</p>
<p>• &quot;w+&quot;: Create an empty file for both reading and writing. If a file with the same name already exists its content is erased and the file is treated as a new empty file.</p>
<p>There is no &quot;b&quot; mode, as there is only &quot;binary&quot; style I/O, and no &quot;a&quot; mode for appending, since you specify the position when starting a task.</p>
<p>This function supports Unicode filenames, but they must be encoded in UTF-8 format, regardless of the underlying operating system.</p>
<p>This call is _not_ asynchronous; it will open the file before returning, under the assumption that doing so is generally a fast operation. Future reads and writes to the opened file will be async, however.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>a UTF-8 string representing the filename to open.</dd> 
<dt><i>mode</i></dt> 
<dd>an ASCII string representing the mode to be used for opening the file.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the <b>SDL_AsyncIO</b> structure that is created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseAsyncIO</b>(3), <b>SDL_ReadAsyncIO</b>(3), <b>SDL_WriteAsyncIO</b>(3)</p>
