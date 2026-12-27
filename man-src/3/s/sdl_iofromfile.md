---
title: "SDL_IOFromFile(3)"
name: "sdl_iofromfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iofromfile/"
description: "SDL_IOFromFile – Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file."
---

<p>SDL_IOFromFile – Use this function to create a new <b>SDL_IOStream</b> structure for reading from and/or writing to a named file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
SDL_IOStream * SDL_IOFromFile(const char *file, const char *mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mode</b> string is treated roughly the same as in a call to the C library's fopen(), even if SDL doesn't happen to use fopen() behind the scenes.</p>
<p>Available <b>mode</b> strings:</p>
<p>• &quot;r&quot;: Open a file for reading. The file must exist.</p>
<p>• &quot;w&quot;: Create an empty file for writing. If a file with the same name already exists its content is erased and the file is treated as a new empty file.</p>
<p>• &quot;wx&quot;: Create an empty file for writing. If a file with the same name already exists, the call fails.</p>
<p>• &quot;a&quot;: Append to a file. Writing operations append data at the end of the file. The file is created if it does not exist.</p>
<p>• &quot;r+&quot;: Open a file for update both reading and writing. The file must exist.</p>
<p>• &quot;w+&quot;: Create an empty file for both reading and writing. If a file with the same name already exists its content is erased and the file is treated as a new empty file.</p>
<p>• &quot;w+x&quot;: Create an empty file for both reading and writing. If a file with the same name already exists, the call fails.</p>
<p>• &quot;a+&quot;: Open a file for reading and appending. All writing operations are performed at the end of the file, protecting the previous content to be overwritten. You can reposition (fseek, rewind) the internal pointer to anywhere in the file for reading, but writing operations will move it back to the end of file. The file is created if it does not exist.</p>
<p><b>NOTE</b>: In order to open a file as a binary file, a &quot;b&quot; character has to be included in the <b>mode</b> string. This additional &quot;b&quot; character can either be appended at the end of the string (thus making the following compound modes: &quot;rb&quot;, &quot;wb&quot;, &quot;ab&quot;, &quot;r+b&quot;, &quot;w+b&quot;, &quot;a+b&quot;) or be inserted between the letter and the &quot;+&quot; sign for the mixed modes (&quot;rb+&quot;, &quot;wb+&quot;, &quot;ab+&quot;). Additional characters may follow the sequence, although they should have no effect. For example, &quot;t&quot; is sometimes appended to make explicit the file is a text file.</p>
<p>This function supports Unicode filenames, but they must be encoded in UTF-8 format, regardless of the underlying operating system.</p>
<p>In Android, <b>SDL_IOFromFile</b>() can be used to open content:// URIs. As a fallback, <b>SDL_IOFromFile</b>() will transparently open a matching filename in the app's <b>assets</b>.</p>
<p>Closing the <b>SDL_IOStream</b> will close SDL's internal file handle.</p>
<p>The following properties may be set at creation time by SDL:</p>
<p>• <b>SDL_PROP_IOSTREAM_WINDOWS_HANDLE_POINTER</b>: a pointer, that can be cast to a win32 <b>HANDLE</b>, that this <b>SDL_IOStream</b> is using to access the filesystem. If the program isn't running on Windows, or SDL used some other method to access the filesystem, this property will not be set.</p>
<p>• <b>SDL_PROP_IOSTREAM_STDIO_FILE_POINTER</b>: a pointer, that can be cast to a stdio <b>FILE *</b>, that this <b>SDL_IOStream</b> is using to access the filesystem. If SDL used some other method to access the filesystem, this property will not be set. PLEASE NOTE that if SDL is using a different C runtime than your app, trying to use this pointer will almost certainly result in a crash! This is mostly a problem on Windows; make sure you build SDL and your app with the same compiler and settings to avoid it.</p>
<p>• <b>SDL_PROP_IOSTREAM_FILE_DESCRIPTOR_NUMBER</b>: a file descriptor that this <b>SDL_IOStream</b> is using to access the filesystem.</p>
<p>• <b>SDL_PROP_IOSTREAM_ANDROID_AASSET_POINTER</b>: a pointer, that can be cast to an Android NDK <b>AAsset *</b>, that this <b>SDL_IOStream</b> is using to access the filesystem. If SDL used some other method to access the filesystem, this property will not be set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>a UTF-8 string representing the filename to open.</dd> 
<dt><i>mode</i></dt> 
<dd>an ASCII string representing the mode to be used for opening the file.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the <b>SDL_IOStream</b> structure that is created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseIO</b>(3), <b>SDL_FlushIO</b>(3), <b>SDL_ReadIO</b>(3), <b>SDL_SeekIO</b>(3), <b>SDL_TellIO</b>(3), <b>SDL_WriteIO</b>(3)</p>
