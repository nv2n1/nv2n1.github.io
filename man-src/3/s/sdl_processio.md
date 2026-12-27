---
title: "SDL_ProcessIO(3)"
name: "sdl_processio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_processio/"
description: "SDL_ProcessIO – Description of where standard I/O should be directed when creating a process."
---

<p>SDL_ProcessIO – Description of where standard I/O should be directed when creating a process.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
typedef enum SDL_ProcessIO
{
    SDL_PROCESS_STDIO_INHERITED,    /**&lt; The I/O stream is inherited from the application. */
    SDL_PROCESS_STDIO_NULL,         /**&lt; The I/O stream is ignored. */
    SDL_PROCESS_STDIO_APP,          /**&lt; The I/O stream is connected to a new SDL_IOStream that the application can read or write */
    SDL_PROCESS_STDIO_REDIRECT      /**&lt; The I/O stream is redirected to an existing SDL_IOStream. */
} SDL_ProcessIO;</code></pre><h2>DESCRIPTION</h2>
<p>If a standard I/O stream is set to <b>SDL_PROCESS_STDIO_INHERITED</b>, it will go to the same place as the application's I/O stream. This is the default for standard output and standard error.</p>
<p>If a standard I/O stream is set to <b>SDL_PROCESS_STDIO_NULL</b>, it is connected to <b>NUL:</b> on Windows and <b>/dev/null</b> on POSIX systems. This is the default for standard input.</p>
<p>If a standard I/O stream is set to <b>SDL_PROCESS_STDIO_APP</b>, it is connected to a new <b>SDL_IOStream</b> that is available to the application. Standard input will be available as <b>SDL_PROP_PROCESS_STDIN_POINTER</b> and allows <b>SDL_GetProcessInput</b>(), standard output will be available as <b>SDL_PROP_PROCESS_STDOUT_POINTER</b> and allows <b>SDL_ReadProcess</b>() and <b>SDL_GetProcessOutput</b>(), and standard error will be available as <b>SDL_PROP_PROCESS_STDERR_POINTER</b> in the properties for the created process.</p>
<p>If a standard I/O stream is set to <b>SDL_PROCESS_STDIO_REDIRECT</b>, it is connected to an existing <b>SDL_IOStream</b> provided by the application. Standard input is provided using <b>SDL_PROP_PROCESS_CREATE_STDIN_POINTER</b>, standard output is provided using <b>SDL_PROP_PROCESS_CREATE_STDOUT_POINTER</b>, and standard error is provided using <b>SDL_PROP_PROCESS_CREATE_STDERR_POINTER</b> in the creation properties. These existing streams should be closed by the application once the new process is created.</p>
<p>In order to use an <b>SDL_IOStream</b> with <b>SDL_PROCESS_STDIO_REDIRECT</b>, it must have <b>SDL_PROP_IOSTREAM_WINDOWS_HANDLE_POINTER</b> or <b>SDL_PROP_IOSTREAM_FILE_DESCRIPTOR_NUMBER</b> set. This is true for streams representing files and process I/O.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_GetProcessProperties</b>(3), <b>SDL_ReadProcess</b>(3), <b>SDL_GetProcessInput</b>(3), <b>SDL_GetProcessOutput</b>(3)</p>
