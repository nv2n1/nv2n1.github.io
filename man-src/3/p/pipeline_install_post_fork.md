---
title: "pipeline_install_post_fork(3)"
name: "pipeline_install_post_fork"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pipeline_install_post_fork/"
description: "libpipeline – pipeline manipulation library"
---

<p><code>libpipeline</code> – pipeline manipulation library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pipeline.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><code>libpipeline</code> is a C library for setting up and running pipelines of processes, without needing to involve shell command-line parsing which is often error-prone and insecure. This relieves programmers of the need to laboriously construct pipelines using lower-level primitives such as <code>fork</code> and <code>execve</code>.</p>
<p>The general way to use <code>libpipeline</code> involves constructing a <var>pipeline</var> structure and adding one or more <var>pipecmd</var> structures to it. A <var>pipecmd</var> represents a subprocess (or “command”), while a <var>pipeline</var> represents a sequence of subprocesses each of whose outputs is connected to the next one's input, as in the example <code>ls</code> | <code>grep pattern</code> | <code>less</code>. The calling program may adjust certain properties of each command independently, such as its environment and <a href="/docs/linux/man/3-nice/">nice</a>(3) priority, as well as properties of the entire pipeline such as its input and output and the way signals are handled while executing it. The calling program may then start the pipeline, read output from it, wait for it to complete, and gather its exit status.</p>
<p>Strings passed as <var>const char *</var> function arguments will be copied by the library.</p> <h3>Functions to build individual commands</h3>
<dl> 
<dt><var>pipecmd *</var><code>pipecmd_new</code>(<var>const char *name</var>)</dt> 
<dd> <p>Construct a new command representing execution of a program called <var>name</var>.</p>  </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_argv</code>(<var>const char *name</var>, <var>va_list argv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_args</code>(<var>const char *name</var>, <var>...</var>)</dt> 
<dd> <p>Convenience constructors wrapping <code>pipecmd_new</code>() and <code>pipecmd_arg</code>(). Construct a new command representing execution of a program called <var>name</var> with arguments. Terminate arguments with <code>nullptr</code> (before C23: <code>(void *) 0</code>).</p>  </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_argstr</code>(<var>const char *argstr</var>)</dt> 
<dd> <p>Split <var>argstr</var> on whitespace to construct a command and arguments, honouring shell-style single-quoting, double-quoting, and backslashes, but not other shell evilness like wildcards, semicolons, or backquotes. This is included only to support situations where command arguments are encoded into configuration files and the like. While it is safer than <a href="/docs/linux/man/3-system/">system</a>(3), it still involves significant string parsing which is inherently riskier than avoiding it altogether. Please try to avoid using it in new code.</p>  </dd> 
<dt><var>typedef void pipecmd_function_type (void *)</var>;</dt> <dd style="width: auto;"> </dd> 
<dt><var>typedef void pipecmd_function_free_type (void *)</var>;</dt> <dd style="width: auto;"> </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_function</code>(<var>const char *name</var>, <var>pipecmd_function_type *func</var>, <var>pipecmd_function_free_type *free_func</var>, <var>void *data</var>);</dt> 
<dd> <p>Construct a new command that calls a given function rather than executing a process.</p> <p>The data argument is passed as the function's only argument, and will be freed before returning using free_func (if non-<var>NULL</var>).</p> <p><code>pipecmd_*</code> functions that deal with arguments cannot be used with the command returned by this function.</p>  </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_sequencev</code>(<var>const char *name</var>, <var>va_list cmdv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_sequence</code>(<var>const char *name</var>, <var>...</var>)</dt> 
<dd> <p>Construct a new command that itself runs a sequence of commands, supplied as <var>command *</var> arguments following <var>name</var> and terminated by <code>nullptr</code> (before C23: <code>(void *) 0</code>). The commands will be executed in forked children; if any exits non-zero then it will terminate the sequence, as with &quot;&amp;&amp;&quot; in shell.</p> <p><code>pipecmd_*</code> functions that deal with arguments cannot be used with the command returned by this function.</p>  </dd> 
<dt><var>pipecmd *</var><code>pipecmd_new_passthrough</code>(<var>void</var>)</dt> 
<dd> <p>Return a new command that just passes data from its input to its output.</p>  </dd> 
<dt><var>pipecmd *</var><code>pipecmd_dup</code>(<var>pipecmd *cmd</var>)</dt> 
<dd> <p>Return a duplicate of a command.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_arg</code>(<var>pipecmd *cmd</var>, <var>const char *arg</var>)</dt> 
<dd> <p>Add an argument to a command.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_argf</code>(<var>pipecmd *cmd</var>, <var>const char *format</var>, <var>...</var>)</dt> 
<dd> <p>Convenience function to add an argument with printf substitutions.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_argv</code>(<var>pipecmd *cmd</var>, <var>va_list argv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>void</var> <code>pipecmd_args</code>(<var>pipecmd *cmd</var>, <var>...</var>)</dt> 
<dd> <p>Convenience functions wrapping <code>pipecmd_arg</code>() to add multiple arguments at once. Terminate arguments with <code>nullptr</code> (before C23: <code>(void *) 0</code>).</p>  </dd> 
<dt><var>void</var> <code>pipecmd_argstr</code>(<var>pipecmd *cmd</var>, <var>const char *argstr</var>)</dt> 
<dd> <p>Split <var>argstr</var> on whitespace to add a list of arguments, honouring shell-style single-quoting, double-quoting, and backslashes, but not other shell evilness like wildcards, semicolons, or backquotes. This is included only to support situations where command arguments are encoded into configuration files and the like. While it is safer than <a href="/docs/linux/man/3-system/">system</a>(3), it still involves significant string parsing which is inherently riskier than avoiding it altogether. Please try to avoid using it in new code.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_get_nargs</code>(<var>pipecmd *cmd</var>)</dt> 
<dd> <p>Return the number of arguments to this command. Note that this includes the command name as the first argument, so the command ‘echo foo bar’ is counted as having three arguments.</p> <p>Added in <code>libpipeline</code> 1.1.0.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_nice</code>(<var>pipecmd *cmd</var>, <var>int value</var>)</dt> 
<dd> <p>Set the <a href="/docs/linux/man/3-nice/">nice</a>(3) value for this command. Defaults to 0. Errors while attempting to set the nice value are ignored, aside from emitting a debug message.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_discard_err</code>(<var>pipecmd *cmd</var>, <var>int discard_err</var>)</dt> 
<dd> <p>If <var>discard_err</var> is non-zero, redirect this command's standard error to /dev/null. Otherwise, and by default, pass it through. This is usually a bad idea.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_chdir</code>(<var>pipecmd *cmd</var>, <var>const char *directory</var>)</dt> 
<dd> <p>Change the working directory to <var>directory</var> while running this command.</p> <p>Added in <code>libpipeline</code> 1.3.0.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_fchdir</code>(<var>pipecmd *cmd</var>, <var>int directory_fd</var>)</dt> 
<dd> <p>Change the working directory to the directory given by the open file descriptor <var>directory_fd</var> while running this command.</p> <p>Added in <code>libpipeline</code> 1.4.0.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_setenv</code>(<var>pipecmd *cmd</var>, <var>const char *name</var>, <var>const char *value</var>)</dt> 
<dd> <p>Set environment variable <var>name</var> to <var>value</var> while running this command.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_unsetenv</code>(<var>pipecmd *cmd</var>, <var>const char *name</var>)</dt> 
<dd> <p>Unset environment variable <var>name</var> while running this command.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_clearenv</code>(<var>pipecmd *cmd</var>)</dt> 
<dd> <p>Clear the environment while running this command. (Note that environment operations work in sequence; pipecmd_clearenv followed by pipecmd_setenv causes the command to have just a single environment variable set.) Beware that this may cause unexpected failures, for example if some of the contents of the environment are necessary to execute programs at all (say, <code>PATH</code>).</p> <p>Added in <code>libpipeline</code> 1.1.0.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_pre_exec</code>(<var>pipecmd *cmd</var>, <var>pipecmd_function_type *func</var>, <var>pipecmd_function_free_type *free_func</var>, <var>void *data</var>);</dt> 
<dd> <p>Install a pre-exec handler. This will be run immediately before executing the command's payload (process or function). Pass NULL to clear any existing pre-exec handler. The data argument is passed as the function's only argument, and will be freed before returning using free_func (if non-NULL).</p> <p>This is similar to pipeline_install_post_fork, except that is specific to a single command rather than installing a global handler, and it runs slightly later (immediately before exec rather than immediately after fork).</p> <p>Added in <code>libpipeline</code> 1.5.0.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_sequence_command</code>(<var>pipecmd *cmd</var>, <var>pipecmd *child</var>)</dt> 
<dd> <p>Add a command to a sequence created using <code>pipecmd_new_sequence</code>().</p>  </dd> 
<dt><var>void</var> <code>pipecmd_dump</code>(<var>pipecmd *cmd</var>, <var>FILE *stream</var>)</dt> 
<dd> <p>Dump a string representation of a command to stream.</p>  </dd> 
<dt><var>char *</var><code>pipecmd_tostring</code>(<var>pipecmd *cmd</var>)</dt> 
<dd> <p>Return a string representation of a command. The caller should free the result.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_exec</code>(<var>pipecmd *cmd</var>)</dt> 
<dd> <p>Execute a single command, replacing the current process. Never returns, instead exiting non-zero on failure.</p> <p>Added in <code>libpipeline</code> 1.1.0.</p>  </dd> 
<dt><var>void</var> <code>pipecmd_free</code>(<var>pipecmd *cmd</var>)</dt> 
<dd> <p>Destroy a command. Safely does nothing if <var>cmd</var> is <code>NULL</code>.</p> </dd>
</dl> <h3>Functions to build pipelines</h3>
<dl> 
<dt><var>pipeline *</var><code>pipeline_new</code>(<var>void</var>)</dt> 
<dd> <p>Construct a new pipeline.</p>  </dd> 
<dt><var>pipeline *</var><code>pipeline_new_commandv</code>(<var>pipecmd *cmd1</var>, <var>va_list cmdv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>pipeline *</var><code>pipeline_new_commands</code>(<var>pipecmd *cmd1</var>, <var>...</var>)</dt> 
<dd> <p>Convenience constructors wrapping <code>pipeline_new</code>() and <code>pipeline_command</code>(). Construct a new pipeline consisting of the given list of commands. Terminate commands with <code>nullptr</code> (before C23: <code>(void *) 0</code>).</p>  </dd> 
<dt><var>pipeline *</var><code>pipeline_new_command_argv</code>(<var>const char *name</var>, <var>va_list argv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>pipeline *</var><code>pipeline_new_command_args</code>(<var>const char *name</var>, <var>...</var>)</dt> 
<dd> <p>Construct a new pipeline and add a single command to it.</p>  </dd> 
<dt><var>pipeline *</var><code>pipeline_join</code>(<var>pipeline *p1</var>, <var>pipeline *p2</var>)</dt> 
<dd> <p>Joins two pipelines, neither of which are allowed to be started. Discards <var>want_out</var>, <var>want_outfile</var>, and <var>outfd</var> from <var>p1</var>, and <var>want_in</var>, <var>want_infile</var>, and <var>infd</var> from <var>p2</var>.</p>  </dd> 
<dt><var>void</var> <code>pipeline_connect</code>(<var>pipeline *source</var>, <var>pipeline *sink</var>, <var>...</var>)</dt> 
<dd> <p>Connect the input of one or more sink pipelines to the output of a source pipeline. The source pipeline may be started, but in that case <code>pipeline_want_out</code>() must have been called with a negative <var>fd</var>; otherwise, calls <code>pipeline_want_out</code>(<var>source</var>, <var>-1</var>). In any event, calls <code>pipeline_want_in</code>(<var>sink</var>, <var>-1</var>) on all sinks, none of which are allowed to be started. Terminate arguments with <code>nullptr</code> (before C23: <code>(void *) 0</code>).</p> <p>This is an application-level connection; data may be intercepted between the pipelines by the program before calling <code>pipeline_pump</code>(), which sets data flowing from the source to the sinks. It is primarily useful when more than one sink pipeline is involved, in which case the pipelines cannot simply be concatenated into one.</p> <p>The result is similar to <a href="/docs/linux/man/1-tee/">tee</a>(1), except that output can be sent to more than two places and can easily be sent to multiple processes.</p>  </dd> 
<dt><var>void</var> <code>pipeline_command</code>(<var>pipeline *p</var>, <var>pipecmd *cmd</var>)</dt> 
<dd> <p>Add a command to a pipeline.</p>  </dd> 
<dt><var>void</var> <code>pipeline_command_argv</code>(<var>pipeline *p</var>, <var>const char *name</var>, <var>va_list argv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>void</var> <code>pipeline_command_args</code>(<var>pipeline *p</var>, <var>const char *name</var>, <var>...</var>)</dt> 
<dd> <p>Construct a new command and add it to a pipeline in one go.</p>  </dd> 
<dt><var>void</var> <code>pipeline_command_argstr</code>(<var>pipeline *p</var>, <var>const char *argstr</var>)</dt> 
<dd> <p>Construct a new command from a shell-quoted string and add it to a pipeline in one go. See the comment against <code>pipecmd_new_argstr</code>() above if you're tempted to use this function.</p>  </dd> 
<dt><var>void</var> <code>pipeline_commandv</code>(<var>pipeline *p</var>, <var>va_list cmdv</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>void</var> <code>pipeline_commands</code>(<var>pipeline *p</var>, <var>...</var>)</dt> 
<dd> <p>Convenience functions wrapping <code>pipeline_command</code>() to add multiple commands at once. Terminate arguments with <code>nullptr</code> (before C23: <code>(void *) 0</code>).</p>  </dd> 
<dt><var>void</var> <code>pipeline_want_in</code>(<var>pipeline *p</var>, <var>int fd</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>void</var> <code>pipeline_want_out</code>(<var>pipeline *p</var>, <var>int fd</var>)</dt> 
<dd> <p>Set file descriptors to use as the input and output of the whole pipeline. If non-negative, <var>fd</var> is used directly as a file descriptor. If negative, <code>pipeline_start</code>() will create pipes and store the input writing half and the output reading half in the pipeline's <var>infd</var> or <var>outfd</var> field as appropriate. The default is to leave input and output as stdin and stdout unless <code>pipeline_want_infile</code>() or <code>pipeline_want_outfile</code>() respectively has been called.</p> <p>Calling these functions supersedes any previous call to <code>pipeline_want_infile</code>() or <code>pipeline_want_outfile</code>() respectively.</p>  </dd> 
<dt><var>void</var> <code>pipeline_want_infile</code>(<var>pipeline *p</var>, <var>const char *file</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>void</var> <code>pipeline_want_outfile</code>(<var>pipeline *p</var>, <var>const char *file</var>)</dt> 
<dd> <p>Set file names to open and use as the input and output of the whole pipeline. This may be more convenient than supplying file descriptors, and guarantees that the files are opened with the same privileges under which the pipeline is run.</p> <p>Calling these functions (even with <code>NULL</code>, which returns to the default of leaving input and output as stdin and stdout) supersedes any previous call to <code>pipeline_want_in</code>() or <code>pipeline_want_outfile</code>() respectively.</p> <p>The given files will be opened when the pipeline is started. If an output file does not already exist, it is created (with mode 0666 modified in the usual way by umask); if it does exist, then it is truncated.</p>  </dd> 
<dt><var>void</var> <code>pipeline_ignore_signals</code>(<var>pipeline *p</var>, <var>int ignore_signals</var>)</dt> 
<dd> <p>If <var>ignore_signals</var> is non-zero, ignore <code>SIGINT</code> and <code>SIGQUIT</code> in the calling process while the pipeline is running, like <a href="/docs/linux/man/3-system/">system</a>(3). Otherwise, and by default, leave their dispositions unchanged.</p>  </dd> 
<dt><var>int</var> <code>pipeline_get_ncommands</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Return the number of commands in this pipeline.</p>  </dd> 
<dt><var>pipecmd *</var><code>pipeline_get_command</code>(<var>pipeline *p</var>, <var>int n</var>)</dt> 
<dd> <p>Return command number <var>n</var> from this pipeline, counting from zero, or <code>NULL</code> if <var>n</var> is out of range.</p>  </dd> 
<dt><var>pipecmd *</var><code>pipeline_set_command</code>(<var>pipeline *p</var>, <var>int n</var>, <var>pipecmd *cmd</var>)</dt> 
<dd> <p>Set command number <var>n</var> in this pipeline, counting from zero, to <var>cmd</var>, and return the previous command in that position. Do nothing and return <code>NULL</code> if <var>n</var> is out of range.</p>  </dd> 
<dt><var>pid_t</var> <code>pipeline_get_pid</code>(<var>pipeline *p</var>, <var>int n</var>)</dt> 
<dd> <p>Return the process ID of command number <var>n</var> from this pipeline, counting from zero. The pipeline must be started. Return <code>-1</code> if <var>n</var> is out of range or if the command has already exited and been reaped.</p> <p>Added in <code>libpipeline</code> 1.2.0.</p>  </dd> 
<dt><var>FILE *</var><code>pipeline_get_infile</code>(<var>pipeline *p</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><var>FILE *</var><code>pipeline_get_outfile</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Get streams corresponding to <var>infd</var> and <var>outfd</var> respectively. The pipeline must be started.</p>  </dd> 
<dt><var>void</var> <code>pipeline_dump</code>(<var>pipeline *p</var>, <var>FILE *stream</var>)</dt> 
<dd> <p>Dump a string representation of <var>p</var> to stream.</p>  </dd> 
<dt><var>char *</var><code>pipeline_tostring</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Return a string representation of <var>p</var>. The caller should free the result.</p>  </dd> 
<dt><var>void</var> <code>pipeline_free</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Destroy a pipeline and all its commands. Safely does nothing if <var>p</var> is <code>NULL</code>. May wait for the pipeline to complete if it has not already done so.</p> </dd>
</dl> <h3>Functions to run pipelines and handle signals</h3>
<dl> 
<dt><var>typedef void pipeline_post_fork_fn (void)</var>;</dt> <dd style="width: auto;"> </dd> 
<dt><var>void</var> <code>pipeline_install_post_fork</code>(<var>pipeline_post_fork_fn *fn</var>)</dt> 
<dd> <p>Install a post-fork handler. This will be run in any child process immediately after it is forked. For instance, this may be used for cleaning up application-specific signal handlers. Pass <code>NULL</code> to clear any existing post-fork handler.</p> <p>See pipecmd_pre_exec for a similar facility limited to a single command rather than global to the calling process.</p>  </dd> 
<dt><var>void</var> <code>pipeline_start</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Start the processes in a pipeline. Installs this library's <code>SIGCHLD</code> handler if not already installed. Calls <code>error (FATAL)</code> on error.</p> <p>The standard file descriptors (0, 1, and 2) must be open before calling this function.</p>  </dd> 
<dt><var>int</var> <code>pipeline_wait_all</code>(<var>pipeline *p</var>, <var>int **statuses</var>, <var>int *n_statuses</var>)</dt> 
<dd> <p>Wait for a pipeline to complete. Set *<var>statuses</var> to a newly-allocated array of wait statuses, as returned by <a href="/docs/linux/man/2-waitpid/">waitpid</a>(2), and *<var>n_statuses</var> to the length of that array. The return value is similar to the exit status that a shell would return, with some modifications. If the last command exits with a signal (other than <code>SIGPIPE</code>, which is considered equivalent to exiting zero), then the return value is 128 plus the signal number; if the last command exits normally but non-zero, then the return value is its exit status; if any other command exits non-zero, then the return value is 127; otherwise, the return value is 0. This means that the return value is only 0 if all commands in the pipeline exit successfully.</p>  </dd> 
<dt><var>int</var> <code>pipeline_wait</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Wait for a pipeline to complete and return its combined exit status, calculated as for <code>pipeline_wait_all</code>().</p>  </dd> 
<dt><var>int</var> <code>pipeline_run</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Start a pipeline, wait for it to complete, and free it, all in one go.</p>  </dd> 
<dt><var>void</var> <code>pipeline_pump</code>(<var>pipeline *p</var>, <var>...</var>)</dt> 
<dd> <p>Pump data among one or more pipelines connected using <code>pipeline_connect</code>() until all source pipelines have reached end-of-file and all data has been written to all sinks (or failed). All relevant pipelines must be supplied: that is, no pipeline that has been connected to a source pipeline may be supplied unless that source pipeline is also supplied. Automatically starts all pipelines if they are not already started, but does not wait for them. Terminate arguments with <code>nullptr</code> (before C23: <code>(void *) 0</code>).</p> </dd>
</dl> <h3>Functions to read output from pipelines</h3>
<p>In general, output is returned as a pointer into a buffer owned by the pipeline, which is automatically freed when <code>pipeline_free</code>() is called. This saves the caller from having to explicitly free individual blocks of output data.</p>

<dl> 
<dt><var>const char *</var><code>pipeline_read</code>(<var>pipeline *p</var>, <var>size_t *len</var>)</dt> 
<dd> <p>Read <var>len</var> bytes of data from the pipeline, returning the data block. <var>len</var> is updated with the number of bytes read.</p>  </dd> 
<dt><var>const char *</var><code>pipeline_peek</code>(<var>pipeline *p</var>, <var>size_t *len</var>)</dt> 
<dd> <p>Look ahead in the pipeline's output for <var>len</var> bytes of data, returning the data block. <var>len</var> is updated with the number of bytes read. The starting position of the next read or peek is not affected by this call.</p>  </dd> 
<dt><var>size_t</var> <code>pipeline_peek_size</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Return the number of bytes of data that can be read using <code>pipeline_read</code>() or <code>pipeline_peek</code>() solely from the peek cache, without having to read from the pipeline itself (and thus potentially block).</p>  </dd> 
<dt><var>void</var> <code>pipeline_peek_skip</code>(<var>pipeline *p</var>, <var>size_t len</var>)</dt> 
<dd> <p>Skip over and discard <var>len</var> bytes of data from the peek cache. Asserts that enough data is available to skip, so you may want to check using <code>pipeline_peek_size</code>() first.</p>  </dd> 
<dt><var>const char *</var><code>pipeline_readline</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Read a line of data from the pipeline, returning it.</p>  </dd> 
<dt><var>const char *</var><code>pipeline_peekline</code>(<var>pipeline *p</var>)</dt> 
<dd> <p>Look ahead in the pipeline's output for a line of data, returning it. The starting position of the next read or peek is not affected by this call.</p> </dd>
</dl> <h3>Signal handling</h3>
<p><code>libpipeline</code> installs a signal handler for <code>SIGCHLD</code>, and collects the exit status of child processes in <code>pipeline_wait</code>(). Applications using this library must either refrain from changing the disposition of <code>SIGCHLD</code> (in other words, must rely on <code>libpipeline</code> for all child process handling) or else must make sure to restore <code>libpipeline</code>'s <code>SIGCHLD</code> handler before calling any of its functions.</p>
<p>If the <var>ignore_signals</var> flag is set in a pipeline (which is the default), then the <code>SIGINT</code> and <code>SIGQUIT</code> signals will be ignored in the parent process while child processes are running. This mirrors the behaviour of <a href="/docs/linux/man/3-system/">system</a>(3).</p>
<p><code>libpipeline</code> leaves child processes with the default disposition of <code>SIGPIPE</code>, namely to terminate the process. It ignores <code>SIGPIPE</code> in the parent process while running <code>pipeline_pump</code>().</p> <h3>Reaping of child processes</h3>
<p><code>libpipeline</code> installs a <code>SIGCHLD</code> handler that will attempt to reap child processes which have exited. This calls <a href="/docs/linux/man/2-waitpid/">waitpid</a>(2) with <code>-1</code>, so it will reap any child process, not merely those created by way of this library. At present, this means that if the calling program forks other child processes which may exit while a pipeline is running, the program is not guaranteed to be able to collect exit statuses of those processes.</p>
<p>You should not rely on this behaviour, and in future it may be modified either to reap only child processes created by this library or to provide a way to return foreign statuses to the application. Please contact the author if you have an example application and would like to help design such an interface.</p> <h2>ENVIRONMENT</h2>
<p>If the <code>PIPELINE_DEBUG</code> environment variable is set to “1”, then <code>libpipeline</code> will emit debugging messages on standard error.</p>
<p>If the <code>PIPELINE_QUIET</code> environment variable is set to any value, then <code>libpipeline</code> will refrain from printing an error message when a subprocess is terminated by a signal. Added in <code>libpipeline</code> 1.4.0.</p> <h2>EXAMPLES</h2>
<p>In the following examples, function names starting with <code>pipecmd_</code> or <code>pipeline_</code> are real <code>libpipeline</code> functions, while any other function names are pseudocode. These examples use the C23-style <a href="https://en.cppreference.com/w/c/language/nullptr">nullptr</a> keyword to terminate variadic argument lists; on earlier versions of C, use <code>(void *) 0</code> instead.</p>
<p>The simplest case is simple. To run a single command, such as <code>mv</code> source dest:</p> <pre>pipeline *p = pipeline_new_command_args (&quot;mv&quot;, source, dest, nullptr);
int status = pipeline_run (p);</pre> <p><code>libpipeline</code> is often used to mimic shell pipelines, such as the following example:</p>

<p><code>zsoelim &lt; input-file | tbl | nroff -mandoc -Tutf8</code></p>
<p>The code to construct this would be:</p> <pre>pipeline *p;
int status;

p = pipeline_new ();
pipeline_want_infile (p, &quot;input-file&quot;);
pipeline_command_args (p, &quot;zsoelim&quot;, nullptr);
pipeline_command_args (p, &quot;tbl&quot;, nullptr);
pipeline_command_args (p, &quot;nroff&quot;, &quot;-mandoc&quot;, &quot;-Tutf8&quot;, nullptr);
status = pipeline_run (p);</pre> <p>You might want to construct a command more dynamically:</p> <pre>pipecmd *manconv = pipecmd_new_args (&quot;manconv&quot;, &quot;-f&quot;, from_code,
                                     &quot;-t&quot;, &quot;UTF-8&quot;, nullptr);
if (quiet)
        pipecmd_arg (manconv, &quot;-q&quot;);
pipeline_command (p, manconv);</pre> <p>Perhaps you want an environment variable set only while running a certain command:</p> <pre>pipecmd *less = pipecmd_new (&quot;less&quot;);
pipecmd_setenv (less, &quot;LESSCHARSET&quot;, lesscharset);</pre> <p>You might find yourself needing to pass the output of one pipeline to several other pipelines, in a “tee” arrangement:</p> <pre>pipeline *source, *sink1, *sink2;

source = make_source ();
sink1 = make_sink1 ();
sink2 = make_sink2 ();
pipeline_connect (source, sink1, sink2, nullptr);
/* Pump data among these pipelines until there's nothing left. */
pipeline_pump (source, sink1, sink2, nullptr);
pipeline_free (sink2);
pipeline_free (sink1);
pipeline_free (source);</pre> <p>Maybe one of your commands is actually an in-process function, rather than an external program:</p> <pre>pipecmd *inproc = pipecmd_new_function (&quot;in-process&quot;, &amp;func,
                                        NULL, NULL);
pipeline_command (p, inproc);</pre> <p>Sometimes your program needs to consume the output of a pipeline, rather than sending it all to some other subprocess:</p> <pre>pipeline *p = make_pipeline ();
const char *line;

pipeline_want_out (p, -1);
pipeline_start (p);
line = pipeline_peekline (p);
if (!strstr (line, &quot;coding: UTF-8&quot;))
        printf (&quot;Unicode text follows:0);
while (line = pipeline_readline (p))
        printf (&quot;  %s&quot;, line);
pipeline_free (p);</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-execve/">execve</a>(2), <a href="/docs/linux/man/3-system/">system</a>(3), <a href="/docs/linux/man/3-popen/">popen</a>(3).</p> <h2>AUTHORS</h2>
<p>Most of <code>libpipeline</code> was written by Colin Watson ⟨cjwatson@debian.org⟩, originally for use in man-db. The initial version was based very loosely on the <code>run_pipeline</code>() function in GNU groff, written by James Clark ⟨jjc@jclark.com⟩. It also contains library code by Markus Armbruster, and by various contributors to Gnulib.</p>
<p><code>libpipeline</code> is licensed under the GNU General Public License, version 3 or later. See the README file for full details.</p> <h2>BUGS</h2>
<p>Using this library in a program which runs any other child processes and/or installs its own <code>SIGCHLD</code> handler is unlikely to work.</p>
