---
title: "SDL_CreateProcessWithProperties(3)"
name: "sdl_createprocesswithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createprocesswithproperties/"
description: "SDL_CreateProcessWithProperties – Create a new process with the specified properties."
---

<p>SDL_CreateProcessWithProperties – Create a new process with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
SDL_Process * SDL_CreateProcessWithProperties(SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_ARGS_POINTER</b>: an array of strings containing the program to run, any arguments, and a NULL pointer, e.g. const char *args[] = { &quot;myprogram&quot;, &quot;argument&quot;, NULL }. This is a required property.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_ENVIRONMENT_POINTER</b>: an <b>SDL_Environment</b> pointer. If this property is set, it will be the entire environment for the process, otherwise the current environment is used.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_WORKING_DIRECTORY_STRING</b>: a UTF-8 encoded string representing the working directory for the process, defaults to the current working directory.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDIN_NUMBER</b>: an <b>SDL_ProcessIO</b> value describing where standard input for the process comes from, defaults to <b>SDL_PROCESS_STDIO_NULL</b>.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDIN_POINTER</b>: an <b>SDL_IOStream</b> pointer used for standard input when <b>SDL_PROP_PROCESS_CREATE_STDIN_NUMBER</b> is set to <b>SDL_PROCESS_STDIO_REDIRECT</b>.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER</b>: an <b>SDL_ProcessIO</b> value describing where standard output for the process goes to, defaults to <b>SDL_PROCESS_STDIO_INHERITED</b>.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDOUT_POINTER</b>: an <b>SDL_IOStream</b> pointer used for standard output when <b>SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER</b> is set to <b>SDL_PROCESS_STDIO_REDIRECT</b>.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDERR_NUMBER</b>: an <b>SDL_ProcessIO</b> value describing where standard error for the process goes to, defaults to <b>SDL_PROCESS_STDIO_INHERITED</b>.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDERR_POINTER</b>: an <b>SDL_IOStream</b> pointer used for standard error when <b>SDL_PROP_PROCESS_CREATE_STDERR_NUMBER</b> is set to <b>SDL_PROCESS_STDIO_REDIRECT</b>.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_STDERR_TO_STDOUT_BOOLEAN</b>: true if the error output of the process should be redirected into the standard output of the process. This property has no effect if <b>SDL_PROP_PROCESS_CREATE_STDERR_NUMBER</b> is set.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_BACKGROUND_BOOLEAN</b>: true if the process should run in the background. In this case the default input and output is <b>SDL_PROCESS_STDIO_NULL</b> and the exitcode of the process is not available, and will always be 0.</p>
<p>• <b>SDL_PROP_PROCESS_CREATE_CMDLINE_STRING</b>: a string containing the program to run and any parameters. This string is passed directly to <b>CreateProcess</b> on Windows, and does nothing on other platforms. This property is only important if you want to start programs that does non-standard command-line processing, and in most cases using <b>SDL_PROP_PROCESS_CREATE_ARGS_POINTER</b> is sufficient.</p>
<p>On POSIX platforms, wait() and waitpid(-1, ...) should not be called, and SIGCHLD should not be ignored or handled because those would prevent SDL from properly tracking the lifetime of the underlying process. You should use <b>SDL_WaitProcess</b>() instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the newly created and running process, or NULL if the process couldn't be created.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_GetProcessProperties</b>(3), <b>SDL_ReadProcess</b>(3), <b>SDL_GetProcessInput</b>(3), <b>SDL_GetProcessOutput</b>(3), <b>SDL_KillProcess</b>(3), <b>SDL_WaitProcess</b>(3), <b>SDL_DestroyProcess</b>(3)</p>
