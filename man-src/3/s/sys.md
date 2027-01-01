---
title: "Sys(3)"
name: "sys"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys/"
description: "Sys – System interface."
---

<p>Sys – System interface.</p> <h2>Module</h2>
<p>Module Sys</p> <h2>Documentation</h2>
<p>Module <b>Sys</b> <br/> : <b>sig end</b></p>

<p>System interface.</p>
<p>Every function in this module raises <b>Sys_error</b> with an informative message when the underlying system call signal an error.</p>

<p><i>val argv</i> : <b>string array</b></p>
<p>The command line arguments given to the process. The first element is the command name used to invoke the program. The following elements are the command-line arguments given to the program.</p>

<p><i>val executable_name</i> : <b>string</b></p>
<p>The name of the file containing the executable currently running. This name may be absolute or relative to the current directory, depending on the platform and whether the program was compiled to bytecode or a native executable.</p>

<p><i>val file_exists</i> : <b>string -&gt; bool</b></p>
<p>Test if a file with the given name exists.</p>

<p><i>val is_directory</i> : <b>string -&gt; bool</b></p>
<p>Returns <b>true</b> if the given name refers to a directory, <b>false</b> if it refers to another kind of file.</p>

<p><b>Since</b> 3.10</p>

<p><b>Raises Sys_error</b> if no file exists with the given name.</p>

<p><i>val is_regular_file</i> : <b>string -&gt; bool</b></p>
<p>Returns <b>true</b> if the given name refers to a regular file, <b>false</b> if it refers to another kind of file.</p>

<p><b>Since</b> 5.1</p>

<p><b>Raises Sys_error</b> if no file exists with the given name.</p>

<p><i>val remove</i> : <b>string -&gt; unit</b></p>
<p>Remove the given file name from the file system.</p>

<p><i>val rename</i> : <b>string -&gt; string -&gt; unit</b></p>
<p>Rename a file or directory. <b>rename oldpath newpath</b> renames the file or directory called <b>oldpath</b> , giving it <b>newpath</b> as its new name, moving it between (parent) directories if needed. If a file named <b>newpath</b> already exists, its contents will be replaced with those of <b>oldpath</b> . Depending on the operating system, the metadata (permissions, owner, etc) of <b>newpath</b> can either be preserved or be replaced by those of <b>oldpath</b> .</p>

<p><b>Since</b> 4.06 concerning the &quot;replace existing file&quot; behavior</p>

<p><i>val getenv</i> : <b>string -&gt; string</b></p>
<p>Return the value associated to a variable in the process environment.</p>

<p><b>Raises Not_found</b> if the variable is unbound.</p>

<p><i>val getenv_opt</i> : <b>string -&gt; string option</b></p>
<p>Return the value associated to a variable in the process environment or <b>None</b> if the variable is unbound.</p>

<p><b>Since</b> 4.05</p>

<p><i>val command</i> : <b>string -&gt; int</b></p>
<p>Execute the given shell command and return its exit code.</p>
<p>The argument of <b>Sys.command</b> is generally the name of a command followed by zero, one or several arguments, separated by whitespace. The given argument is interpreted by a shell: either the Windows shell <b>cmd.exe</b> for the Win32 ports of OCaml, or the POSIX shell <b>sh</b> for other ports. It can contain shell builtin commands such as <b>echo</b> , and also special characters such as file redirections <b>&gt;</b> and <b>&lt;</b> , which will be honored by the shell.</p>
<p>Conversely, whitespace or special shell characters occurring in command names or in their arguments must be quoted or escaped so that the shell does not interpret them. The quoting rules vary between the POSIX shell and the Windows shell. The <b>Filename.quote_command</b> performs the appropriate quoting given a command name, a list of arguments, and optional file redirections.</p>

<p><i>val time</i> : <b>unit -&gt; float</b></p>
<p>Return the processor time, in seconds, used by the program since the beginning of execution.</p>

<p><i>val chdir</i> : <b>string -&gt; unit</b></p>
<p>Change the current working directory of the process.</p>

<p><i>val mkdir</i> : <b>string -&gt; int -&gt; unit</b></p>
<p>Create a directory with the given permissions.</p>

<p><b>Since</b> 4.12</p>

<p><i>val rmdir</i> : <b>string -&gt; unit</b></p>
<p>Remove an empty directory.</p>

<p><b>Since</b> 4.12</p>

<p><i>val getcwd</i> : <b>unit -&gt; string</b></p>
<p>Return the current working directory of the process.</p>

<p><i>val readdir</i> : <b>string -&gt; string array</b></p>
<p>Return the names of all files present in the given directory. Names denoting the current directory and the parent directory ( <b>&quot;.&quot;</b> and <b>&quot;..&quot;</b> in Unix) are not returned. Each string in the result is a file name rather than a complete path. There is no guarantee that the name strings in the resulting array will appear in any specific order; they are not, in particular, guaranteed to appear in alphabetical order.</p>

<p><i>val io_buffer_size</i> : <b>int</b></p>
<p>Size of C buffers used by the runtime system and IO primitives of the <b>unix</b> library.</p>
<p>Primitives that read from or write to values of type <b>string</b> or <b>bytes</b> generally use an intermediate buffer of this size to avoid holding the domain lock.</p>

<p><b>Since</b> 5.4</p>

<p><i>val interactive</i> : <b>bool ref</b></p>
<p>This reference is initially set to <b>false</b> in standalone programs and to <b>true</b> if the code is being executed under the interactive toplevel system <b>ocaml</b> .</p>

<p><b>Alert unsynchronized_access.</b> The interactive status is a mutable global state.</p>

<p><i>val os_type</i> : <b>string</b></p>
<p>Operating system currently executing the OCaml program. One of</p>
<p>- <b>&quot;Unix&quot;</b> (for all Unix versions, including Linux and Mac OS X),</p>
<p>- <b>&quot;Win32&quot;</b> (for MS-Windows, OCaml compiled with MSVC++ or MinGW-w64),</p>
<p>- <b>&quot;Cygwin&quot;</b> (for MS-Windows, OCaml compiled with Cygwin).</p>

<p><i>type backend_type</i> = <br/> | Native <br/> | Bytecode <br/> | Other <b>of</b> <b>string</b></p>

<p>Currently, the official distribution only supports <b>Native</b> and <b>Bytecode</b> , but it can be other backends with alternative compilers, for example, javascript.</p>

<p><b>Since</b> 4.04</p>

<p><i>val backend_type</i> : <b>backend_type</b></p>
<p>Backend type currently executing the OCaml program.</p>

<p><b>Since</b> 4.04</p>

<p><i>val unix</i> : <b>bool</b></p>
<p>True if <b>Sys.os_type = &quot;Unix&quot;</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val win32</i> : <b>bool</b></p>
<p>True if <b>Sys.os_type = &quot;Win32&quot;</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val cygwin</i> : <b>bool</b></p>
<p>True if <b>Sys.os_type = &quot;Cygwin&quot;</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val word_size</i> : <b>int</b></p>
<p>Size of one word on the machine currently executing the OCaml program, in bits: 32 or 64.</p>

<p><i>val int_size</i> : <b>int</b></p>
<p>Size of <b>int</b> , in bits. It is 31 (resp. 63) when using OCaml on a 32-bit (resp. 64-bit) platform. It may differ for other implementations, e.g. it can be 32 bits when compiling to JavaScript.</p>

<p><b>Since</b> 4.03</p>

<p><i>val big_endian</i> : <b>bool</b></p>
<p>Whether the machine currently executing the Caml program is big-endian.</p>

<p><b>Since</b> 4.00</p>

<p><i>val max_string_length</i> : <b>int</b></p>
<p>Maximum length of strings and byte sequences.</p>

<p><i>val max_array_length</i> : <b>int</b></p>
<p>Maximum length of a normal array (i.e. any array whose elements are not of type <b>float</b> ). The maximum length of a <b>float array</b> is <b>max_floatarray_length</b> if OCaml was configured with <b>--enable-flat-float-array</b> and <b>max_array_length</b> if configured with <b>--disable-flat-float-array</b> .</p>

<p><i>val max_floatarray_length</i> : <b>int</b></p>
<p>Maximum length of a floatarray. This is also the maximum length of a <b>float array</b> when OCaml is configured with <b>--enable-flat-float-array</b> .</p>

<p><i>val runtime_variant</i> : <b>unit -&gt; string</b></p>
<p>Return the name of the runtime variant the program is running on. This is normally the argument given to <b>-runtime-variant</b> at compile time, but for byte-code it can be changed after compilation.</p>

<p><b>Since</b> 4.03</p>

<p><i>val runtime_parameters</i> : <b>unit -&gt; string</b></p>
<p>Return the value of the runtime parameters, in the same format as the contents of the <b>OCAMLRUNPARAM</b> environment variable.</p>

<p><b>Since</b> 4.03</p>

<p><i>val poll_actions</i> : <b>unit -&gt; unit</b></p>
<p>Run any pending runtime actions, such as minor collections, major GC slices, signal handlers, finalizers, or memprof callbacks.</p>

<p><b>Since</b> 5.3</p>

 <h3>Signal handling</h3>
<p><i>type signal</i> = <b>int</b></p>

<p>The type for signal numbers.</p>
<p>Negative numbers are used by OCaml to provide a platform-independent number for signals recognised by OCaml. Positive numbers are always the platform-dependent value for a given signal. The function <b>Sys.signal_of_int</b> converts known platform-dependent numbers to independent ones, and <b>Sys.signal_to_int</b> does the reverse.</p>

<p><b>Since</b> 5.4</p>

<p><i>type signal_behavior</i> = <br/> | Signal_default <br/> | Signal_ignore <br/> | Signal_handle <b>of</b> <b>(signal -&gt; unit)</b></p>

<p>What to do when receiving a signal:</p>
<p>- <b>Signal_default</b> : take the default behavior (usually: abort the program)</p>
<p>- <b>Signal_ignore</b> : ignore the signal</p>
<p>- <b>Signal_handle f</b> : call function <b>f</b> , giving it the signal number as an argument.</p>

<p><i>val signal</i> : <b>signal -&gt; signal_behavior -&gt; signal_behavior</b></p>
<p>Set the behavior of the system on receipt of a given signal. The first argument is the signal number. Return the behavior previously associated with the signal. If the signal number is invalid (or not available on your system), an <b>Invalid_argument</b> exception is raised.</p>
<p>If a platform-dependent signal number is used, it will be converted to a platform-independent signal using <b>Sys.signal_of_int</b> before calling the handler.</p>

<p><i>val set_signal</i> : <b>signal -&gt; signal_behavior -&gt; unit</b></p>
<p>Same as <b>Sys.signal</b> but the return value is ignored.</p>

 <h3>Signal numbers for the standard POSIX signals.</h3>
<p><i>val sigabrt</i> : <b>signal</b></p>
<p>Abnormal termination</p>

<p><i>val sigalrm</i> : <b>signal</b></p>
<p>Timeout</p>

<p><i>val sigfpe</i> : <b>signal</b></p>
<p>Arithmetic exception</p>

<p><i>val sighup</i> : <b>signal</b></p>
<p>Hangup on controlling terminal</p>

<p><i>val sigill</i> : <b>signal</b></p>
<p>Invalid hardware instruction</p>

<p><i>val sigint</i> : <b>signal</b></p>
<p>Interactive interrupt (ctrl-C)</p>

<p><i>val sigkill</i> : <b>signal</b></p>
<p>Termination (cannot be ignored)</p>

<p><i>val sigpipe</i> : <b>signal</b></p>
<p>Broken pipe</p>

<p><i>val sigquit</i> : <b>signal</b></p>
<p>Interactive termination</p>

<p><i>val sigsegv</i> : <b>signal</b></p>
<p>Invalid memory reference</p>

<p><i>val sigterm</i> : <b>signal</b></p>
<p>Termination</p>

<p><i>val sigusr1</i> : <b>signal</b></p>
<p>Application-defined signal 1</p>

<p><i>val sigusr2</i> : <b>signal</b></p>
<p>Application-defined signal 2</p>

<p><i>val sigchld</i> : <b>signal</b></p>
<p>Child process terminated</p>

<p><i>val sigcont</i> : <b>signal</b></p>
<p>Continue</p>

<p><i>val sigstop</i> : <b>signal</b></p>
<p>Stop (cannot be caught or ignored)</p>

<p><i>val sigtstp</i> : <b>signal</b></p>
<p>Interactive stop</p>

<p><i>val sigttin</i> : <b>signal</b></p>
<p>Terminal read from background process</p>

<p><i>val sigttou</i> : <b>signal</b></p>
<p>Terminal write from background process</p>

<p><i>val sigvtalrm</i> : <b>signal</b></p>
<p>Timeout in virtual time</p>

<p><i>val sigprof</i> : <b>signal</b></p>
<p>Profiling interrupt</p>

<p><i>val sigbus</i> : <b>signal</b></p>
<p>Bus error</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigpoll</i> : <b>signal</b></p>
<p>Pollable event</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigsys</i> : <b>signal</b></p>
<p>Bad argument to routine</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigtrap</i> : <b>signal</b></p>
<p>Trace/breakpoint trap</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigurg</i> : <b>signal</b></p>
<p>Urgent condition on socket</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigxcpu</i> : <b>signal</b></p>
<p>Timeout in cpu time</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigxfsz</i> : <b>signal</b></p>
<p>File size limit exceeded</p>

<p><b>Since</b> 4.03</p>

<p><i>val sigio</i> : <b>signal</b></p>
<p>I/O is possible on a descriptor</p>

<p><b>Since</b> 5.4</p>

<p><i>val sigwinch</i> : <b>signal</b></p>
<p>Window size change</p>

<p><b>Since</b> 5.4</p>

<p><i>val signal_to_string</i> : <b>signal -&gt; string</b></p>

<p><b>signal_to_string</b> formats an OCaml <b>signal</b> as a C POSIX constant or <b>&quot;SIG(%d)&quot;</b> for platform-dependent signal numbers.</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> for unrecognised negative numbers.</p>

<p><i>val signal_of_int</i> : <b>int -&gt; signal</b></p>

<p><b>signal_of_int n</b> converts a platform-dependent signal number <b>n</b> to an OCaml signal number.</p>
<p>For positive <b>n</b> this is <b>n</b> itself if OCaml does not have a platform-independent signal number for <b>n</b> .</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is negative.</p>

<p><i>val signal_to_int</i> : <b>signal -&gt; int</b></p>

<p><b>signal_to_int n</b> converts an OCaml signal number <b>n</b> to a platform-dependent signal number.</p>
<p>For positive <b>n</b> this is <b>n</b> itself.</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> for unrecognised negative numbers.</p>

<p><i>exception Break</i></p>

<p>Exception raised on interactive interrupt if <b>Sys.catch_break</b> is enabled.</p>

<p><i>val catch_break</i> : <b>bool -&gt; unit</b></p>

<p><b>catch_break</b> governs whether interactive interrupt (ctrl-C) terminates the program or raises the <b>Break</b> exception. Call <b>catch_break true</b> to enable raising <b>Break</b> , and <b>catch_break false</b> to let the system terminate the program on user interrupt.</p>
<p>Inside multi-threaded programs, the <b>Break</b> exception will arise in any one of the active threads, and will keep arising on further interactive interrupt until all threads are terminated. Use signal masks from <b>Thread.sigmask</b> to direct the interrupt towards a specific thread.</p>

<p><i>val ocaml_version</i> : <b>string</b></p>

<p><b>ocaml_version</b> is the version of OCaml. It is a string of the form <b>&quot;major.minor[.patchlevel][(+|~)additional-info]&quot;</b> , where <b>major</b> , <b>minor</b> , and <b>patchlevel</b> are integers, and <b>additional-info</b> is an arbitrary string. The <b>[.patchlevel]</b> part was absent before version 3.08.0 and became mandatory from 3.08.0 onwards. The <b>[(+|~)additional-info]</b> part may be absent.</p>

<p><i>val development_version</i> : <b>bool</b></p>

<p><b>true</b> if this is a development version, <b>false</b> otherwise.</p>

<p><b>Since</b> 4.14</p>

<p><i>type extra_prefix</i> = <br/> | Plus <br/> | Tilde</p>

<p><i>type extra_info</i> = <b>extra_prefix * string</b></p>

<p><b>Since</b> 4.14</p>

<p><i>type ocaml_release_info</i> = { <br/> major : <b>int</b> ; <br/> minor : <b>int</b> ; <br/> patchlevel : <b>int</b> ; <br/> extra : <b>extra_info option</b> ; <br/> }</p>

<p><b>Since</b> 4.14</p>

<p><i>val ocaml_release</i> : <b>ocaml_release_info</b></p>

<p><b>ocaml_release</b> is the version of OCaml.</p>

<p><b>Since</b> 4.14</p>

<p><i>val enable_runtime_warnings</i> : <b>bool -&gt; unit</b></p>
<p>Control whether the OCaml runtime system can emit warnings on stderr. Currently, the only supported warning is triggered when a channel created by <b>open_*</b> functions is finalized without being closed. Runtime warnings are disabled by default.</p>

<p><b>Since</b> 4.03</p>

<p><b>Alert unsynchronized_access.</b> The status of runtime warnings is a mutable global state.</p>

<p><i>val runtime_warnings_enabled</i> : <b>unit -&gt; bool</b></p>
<p>Return whether runtime warnings are currently enabled.</p>

<p><b>Since</b> 4.03</p>

<p><b>Alert unsynchronized_access.</b> The status of runtime warnings is a mutable global state.</p>

 <h3>Optimization</h3>
<p><i>val opaque_identity</i> : <b>'a -&gt; 'a</b></p>
<p>For the purposes of optimization, <b>opaque_identity</b> behaves like an unknown (and thus possibly side-effecting) function.</p>
<p>At runtime, <b>opaque_identity</b> disappears altogether. However, it does prevent the argument from being garbage collected until the location where the call would have occurred.</p>
<p>A typical use of this function is to prevent pure computations from being optimized away in benchmarking loops. For example:</p>
<pre>      for _round = 1 to 100_000 do
        ignore (Sys.opaque_identity (my_pure_computation ()))
      done
    
</pre>

<p><b>Since</b> 4.03</p>

<p><i>module Immediate64 :</i> <b>sig end</b></p>
