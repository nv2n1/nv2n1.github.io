---
title: "redi_basic_pstreambuf(3)"
name: "redi_basic_pstreambuf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redi_basic_pstreambuf/"
description: "redi::basic_pstreambuf – Class template for stream buffer"
---

<p>redi::basic_pstreambuf – Class template for stream buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pstream.h&gt;</code></pre><p>Inherits std::basic_streambuf&lt; CharT, std::char_traits&lt; CharT &gt; &gt;, and redi::pstreams.</p><h3>Public Types</h3><pre><code>typedef CharT char_type
typedef Traits traits_type
typedef traits_type::int_type int_type
typedef traits_type::off_type off_type
typedef traits_type::pos_type pos_type
typedef fd_type fd_t
typedef std::ios_base::openmode pmode
Type used to specify how to connect to the process. typedef std::vector&lt; std::string &gt; argv_type
Type used to hold the arguments for a command. typedef int fd_type
Type used for file descriptors.</code></pre><h3>Public Member Functions</h3><p>basic_pstreambuf () Default constructor. basic_pstreambuf (const std::string &amp;cmd, pmode mode) Constructor that initialises the buffer with cmd. basic_pstreambuf (const std::string &amp;file, const argv_type &amp;argv, pmode mode) Constructor that initialises the buffer with file and argv. ~basic_pstreambuf () Destructor. basic_pstreambuf * open (const std::string &amp;cmd, pmode mode) Initialise the stream buffer with cmd. basic_pstreambuf * open (const std::string &amp;file, const argv_type &amp;argv, pmode mode) Initialise the stream buffer with file and argv. basic_pstreambuf * close () Close the stream buffer and wait for the process to exit. basic_pstreambuf * kill (int signal=SIGTERM) Send a signal to the process. basic_pstreambuf * killpg (int signal=SIGTERM) Send a signal to the process' process group. void peof () Close the pipe connected to the process' stdin. bool read_err (bool readerr=true) Change active input source. bool is_open () const Report whether the stream buffer has been initialised. bool exited () Report whether the process has exited. int status () const Return the exit status of the process. int error () const Return the error number (errno) for the most recent failed operation.</p><h3>Static Public Attributes</h3><p>static const pmode pstdin = std::ios_base::out Write to stdin. static const pmode pstdout = std::ios_base::in Read from stdout. static const pmode pstderr = std::ios_base::app Read from stderr. static const pmode newpg = std::ios_base::trunc Create a new process group for the child process.</p><h3>Protected Types</h3><p>enum buf_read_src { rsrc_out = 0, rsrc_err = 1 } Enumerated type to indicate whether stdout or stderr is to be read. enum { bufsz = 32, pbsz = 2 }</p><h3>Protected Member Functions</h3><pre><code>int_type overflow (int_type c)
Transfer characters to the pipe when character buffer overflows. int_type underflow ()
Transfer characters from the pipe when the character buffer is empty. int_type pbackfail (int_type c=traits_type::eof())
Make a character available to be returned by the next extraction. int sync ()
Write any buffered characters to the stream. std::streamsize xsputn (const char_type *s, std::streamsize n)
Insert multiple characters into the pipe. std::streamsize write (const char_type *s, std::streamsize n)
Insert a sequence of characters into the pipe. std::streamsize read (char_type *s, std::streamsize n)
Extract a sequence of characters from the pipe. std::streamsize showmanyc ()
Report how many characters can be read from active input without blocking. pid_t fork (pmode mode)
Initialise pipes and fork process. int wait (bool nohang=false)
Wait for the child process to exit. fd_type &amp; wpipe ()
Return the file descriptor for the output pipe. fd_type &amp; rpipe ()
Return the file descriptor for the active input pipe. fd_type &amp; rpipe (buf_read_src which)
Return the file descriptor for the specified input pipe. void create_buffers (pmode mode)
void destroy_buffers (pmode mode)
bool empty_buffer ()
Writes buffered characters to the process' stdin pipe. bool fill_buffer (bool non_blocking=false)
char_type * rbuffer ()
Return the active input buffer. buf_read_src switch_read_buffer (buf_read_src)</code></pre><h3>Related Symbols</h3><p>(Note that these are not member symbols.) void close_fd (pstreams::fd_type &amp;fd) Helper function to close a file descriptor. template&lt;int N&gt; void close_fd_array (pstreams::fd_type(&amp;fds)[N]) Helper function to close an array of file descriptors.</p><h2>Detailed Description</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt;</h3>
<p>class redi::basic_pstreambuf&lt; CharT, Traits &gt;&quot;Class template for stream buffer.</p>
<p>Provides underlying streambuf functionality for the PStreams classes.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; typedef <b>fd_type</b> <b>redi::basic_pstreambuf</b>&lt; CharT, Traits &gt;::fd_t</h3>
<p><b>Deprecated</b></p>
<p>use <b>pstreams::fd_type</b> instead.</p> <h2>Member Enumeration Documentation</h2> <h3>anonymous enum [protected], [inherited]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>bufsz </i></b></dt> 
<dd>Size of pstreambuf buffers.</dd> 
<dt><b><i>pbsz </i></b></dt> 
<dd>Number of putback characters kept.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename C, typename T&gt; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::basic_pstreambuf () [inline]</h3>
<p>Default constructor. Creates an uninitialised stream buffer.</p>
<p>Referenced by <b>kill()</b>, <b>killpg()</b>, <b>open()</b>, and <b>open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::basic_pstreambuf (const std::string &amp; cmd, <b>pmode</b> mode) [inline]</h3>
<p>Constructor that initialises the buffer with <i>cmd</i>. Initialises the stream buffer by calling <b>open()</b> with the supplied arguments.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>open()</b></p>
<p>References <b>open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::basic_pstreambuf (const std::string &amp; file, const <b>argv_type</b> &amp; argv, <b>pmode</b> mode) [inline]</h3>
<p>Constructor that initialises the buffer with <i>file</i> and <i>argv</i>. Initialises the stream buffer by calling <b>open()</b> with the supplied arguments.</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the name of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passsed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>open()</b></p>
<p>References <b>open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::~<b>basic_pstreambuf</b> () [inline]</h3>
<p>Destructor. Closes the stream by calling <b>close()</b>.</p>
<p><b>See also</b></p>
<p><b>close()</b></p>
<p>References <b>close()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt; * <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::close ()</h3>
<p>Close the stream buffer and wait for the process to exit. Closes all pipes and calls <b>wait()</b> to wait for the process to finish. If an error occurs the error code will be set to one of the possible errors for waitpid(). See your system's documentation for these errors.</p>

<p><b>Returns</b></p>
<p>this on successful close or NULL if there is no process to close or if an error occurs.</p>
<p>References <b>error()</b>, <b>is_open()</b>, <b>redi::pstreams::pstderr</b>, <b>redi::pstreams::pstdin</b>, <b>redi::pstreams::pstdout</b>, <b>sync()</b>, and <b>wait()</b>.</p>
<p>Referenced by <b>fork()</b>, <b>open()</b>, and <b>~basic_pstreambuf()</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::empty_buffer () [protected]</h3>
<p>Writes buffered characters to the process' stdin pipe.</p>
<p><b>Returns</b></p>
<p>true if the buffer was emptied, false otherwise.</p>
<p>References <b>write()</b>.</p>
<p>Referenced by <b>overflow()</b>, <b>sync()</b>, and <b>xsputn()</b>.</p> <h3>template&lt;typename C, typename T&gt; int <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::error () const [inline]</h3>
<p>Return the error number (errno) for the most recent failed operation.</p>
<p><b>Returns</b></p>
<p>The error code of the most recently failed operation, or zero.</p>
<p>Referenced by <b>close()</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::exited () [inline]</h3>
<p>Report whether the process has exited. This function can call <b>pstreambuf::wait()</b> and so may change the object's state if the child process has already exited.</p>

<p><b>Returns</b></p>
<p>True if the associated process has exited, false otherwise.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf&lt;C,T&gt;::wait()</b></p>
<p>References <b>wait()</b>.</p>
<p>Referenced by <b>kill()</b>, and <b>sync()</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::fill_buffer (bool non_blocking = false) [protected]</h3>
<p><b>Returns</b></p>
<p>true if the buffer was filled, false otherwise.</p>
<p>References <b>redi::pstreams::bufsz</b>, <b>redi::pstreams::pbsz</b>, <b>rbuffer()</b>, <b>read()</b>, and <b>rpipe()</b>.</p>
<p>Referenced by <b>showmanyc()</b>, and <b>underflow()</b>.</p> <h3>template&lt;typename C, typename T&gt; pid_t <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::fork (<b>pmode</b> mode) [protected]</h3>
<p>Initialise pipes and fork process. Creates pipes as specified by <i>mode</i> and calls <b>fork()</b><b> to create a new process. If the fork is successful the parent process stores the child's PID and the opened pipes and the child process replaces its standard streams with the opened pipes.</b></p>

<p>If an error occurs the error code will be set to one of the possible errors for pipe() or <b>fork()</b><b>. See your system's documentation for these error codes.</b></p>

<p><b>Parameters</b></p>
<p><i>mode</i> an OR of pmodes specifying which of the child's standard streams to connect to.</p>
<p><b>Returns</b></p>
<p>On success the PID of the child is returned in the parent's context and zero is returned in the child's context. On error -1 is returned and the error code is set appropriately.</p>
<p>References <b>close()</b>, <b>fork()</b>, <b>redi::pstreams::newpg</b>, <b>redi::pstreams::pstderr</b>, <b>redi::pstreams::pstdin</b>, and <b>redi::pstreams::pstdout</b>.</p>
<p>Referenced by <b>fork()</b>, <b>open()</b>, and <b>open()</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::is_open () const [inline]</h3>
<p>Report whether the stream buffer has been initialised. Unlike <b>pstreambuf::exited()</b>, this function will not call <b>wait()</b> and so will not change the object's state. This means that once a child process is executed successfully this function will continue to return true even after the process exits (until <b>wait()</b> is called.)</p>

<p><b>Returns</b></p>
<p>true if a previous call to <b>open()</b> succeeded and <b>wait()</b> has not been called and determined that the process has exited, false otherwise.</p>
<p>Referenced by <b>close()</b>, <b>kill()</b>, <b>killpg()</b>, <b>open()</b>, <b>open()</b>, and <b>wait()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt; * <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::kill (int signal = SIGTERM) [inline]</h3>
<p>Send a signal to the process. Sends the specified signal to the process. A signal can be used to terminate a child process that would not exit otherwise.</p>

<p>If an error occurs the error code will be set to one of the possible errors for <b>kill()</b><b>. See your system's documentation for these errors.</b></p>

<p><b>Parameters</b></p>
<p><i>signal</i> A signal to send to the child process.</p>
<p><b>Returns</b></p>
<p>this or NULL if <b>kill()</b><b> fails.</b></p>
<p>References <b>basic_pstreambuf()</b>, <b>exited()</b>, <b>is_open()</b>, and <b>kill()</b>.</p>
<p>Referenced by <b>kill()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt; * <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::killpg (int signal = SIGTERM) [inline]</h3>
<p>Send a signal to the process' process group. Sends the specified signal to the process group of the child process. A signal can be used to terminate a child process that would not exit otherwise, or to kill the process and its own children.</p>

<p>If an error occurs the error code will be set to one of the possible errors for getpgid() or <b>kill()</b><b>. See your system's documentation for these errors. If the child is in the current process group then NULL will be returned and the error code set to EPERM.</b></p>

<p><b>Parameters</b></p>
<p><i>signal</i> A signal to send to the child process.</p>
<p><b>Returns</b></p>
<p>this on success or NULL on failure.</p>
<p>References <b>basic_pstreambuf()</b>, <b>is_open()</b>, and <b>killpg()</b>.</p>
<p>Referenced by <b>killpg()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt; * <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::open (const std::string &amp; command, <b>pmode</b> mode)</h3>
<p>Initialise the stream buffer with <i>cmd</i>. Starts a new process by passing <i>command</i> to the shell (/bin/sh) and opens pipes to the process with the specified <i>mode</i>.</p>

<p>If <i>mode</i> contains pstdout the initial read source will be the child process' stdout, otherwise if <i>mode</i> contains pstderr the initial read source will be the child's stderr.</p>

<p>Will duplicate the actions of the shell in searching for an executable file if the specified file name does not contain a slash (/) character.</p>

<p><b>Warning</b></p>
<p>There is no way to tell whether the shell command succeeded, this function will always succeed unless resource limits (such as memory usage, or number of processes or open files) are exceeded. This means <b>is_open()</b> will return true even if <i>command</i> cannot be executed. Use <b>pstreambuf::open(const std::string&amp;, const argv_type&amp;, pmode)</b> if you need to know whether the command failed to execute.</p>
<p><b>Parameters</b></p>
<p><i>command</i> a string containing a shell command.
<br/>
<i>mode</i> a bitwise OR of one or more of out, in, err.</p>
<p><b>Returns</b></p>
<p>NULL if the shell could not be started or the pipes could not be opened, this otherwise.</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-execl/">execl</a></b>(3)</p>
<p>References <b>basic_pstreambuf()</b>, <b>fork()</b>, <b>is_open()</b>, and <b>open()</b>.</p>
<p>Referenced by <b>basic_pstreambuf()</b>, <b>basic_pstreambuf()</b>, and <b>open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt; * <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::open (const std::string &amp; file, const <b>argv_type</b> &amp; argv, <b>pmode</b> mode)</h3>
<p>Initialise the stream buffer with <i>file</i> and <i>argv</i>. Starts a new process by executing <i>file</i> with the arguments in <i>argv</i> and opens pipes to the process with the specified <i>mode</i>.</p>

<p>By convention argv[0] should be the file name of the file being executed.</p>

<p>If <i>mode</i> contains pstdout the initial read source will be the child process' stdout, otherwise if <i>mode</i> contains pstderr the initial read source will be the child's stderr.</p>

<p>Will duplicate the actions of the shell in searching for an executable file if the specified file name does not contain a slash (/) character.</p>

<p>Iff <i>file</i> is successfully executed then <b>is_open()</b> will return true. Otherwise, <b>pstreambuf::error()</b> can be used to obtain the value of errno that was set by <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3) in the child process.</p>

<p>The exit status of the new process will be returned by <b>pstreambuf::status()</b> after <b>pstreambuf::exited()</b> returns true.</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> a bitwise OR of one or more of out, in and err.</p>
<p><b>Returns</b></p>
<p>NULL if a pipe could not be opened or if the program could not be executed, this otherwise.</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3)</p>
<p>References <b>basic_pstreambuf()</b>, <b>close()</b>, <b>fork()</b>, <b>is_open()</b>, <b>read()</b>, <b>wait()</b>, and <b>write()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt;::int_type <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::overflow (int_type c) [protected]</h3>
<p>Transfer characters to the pipe when character buffer overflows. Called when the internal character buffer is not present or is full, to transfer the buffer contents to the pipe.</p>

<p><b>Parameters</b></p>
<p><i>c</i> a character to be written to the pipe.</p>
<p><b>Returns</b></p>
<p>traits_type::eof() if an error occurs, otherwise if <i>c</i> is not equal to traits_type::eof() it will be buffered and a value other than traits_type::eof() returned to indicate success.</p>
<p>References <b>empty_buffer()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt;::int_type <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::pbackfail (int_type c = traits_type::eof()) [protected]</h3>
<p>Make a character available to be returned by the next extraction. Attempts to make <i>c</i> available as the next character to be read by sgetc().</p>

<p><b>Parameters</b></p>
<p><i>c</i> a character to make available for extraction.</p>
<p><b>Returns</b></p>
<p><i>c</i> if the character can be made available, traits_type::eof() otherwise.</p> <h3>template&lt;typename C, typename T&gt; void <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::peof () [inline]</h3>
<p>Close the pipe connected to the process' stdin. Closes the output pipe, causing the child process to receive the end-of-file indicator on subsequent reads from its stdin stream.</p>
<p>References <b>redi::pstreams::pstdin</b>, and <b>sync()</b>.</p>
<p>Referenced by <b>redi::basic_opstream&lt; char &gt;::peof()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt;::char_type * <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::rbuffer () [inline], [protected]</h3>
<p>Return the active input buffer.</p>
<p><b>Returns</b></p>
<p>a pointer to the start of the active input buffer area.</p>
<p>Referenced by <b>fill_buffer()</b>.</p> <h3>template&lt;typename C, typename T&gt; std::streamsize <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::read (char_type * s, std::streamsize n) [inline], [protected]</h3>
<p>Extract a sequence of characters from the pipe. Reads up to <i>n</i> characters from the pipe to the buffer <i>s</i>.</p>

<p><b>Parameters</b></p>
<p><i>s</i> character buffer.
<br/>
<i>n</i> buffer length.</p>
<p><b>Returns</b></p>
<p>the number of characters read.</p>
<p>References <b>read()</b>, and <b>rpipe()</b>.</p>
<p>Referenced by <b>fill_buffer()</b>, <b>open()</b>, and <b>read()</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::read_err (bool readerr = true) [inline]</h3>
<p>Change active input source. Toggle the stream used for reading. If <i>readerr</i> is true then the process' stderr output will be used for subsequent extractions, if <i>readerr</i> is false the the process' stdout will be used.</p>
<p><b>Parameters</b></p>
<p><i>readerr</i> true to read stderr, false to read stdout.</p>
<p><b>Returns</b></p>
<p>true if the requested stream is open and will be used for subsequent extractions, false otherwise.</p> <h3>template&lt;typename C, typename T&gt; <b>pstreams::fd_type</b> &amp; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::rpipe () [inline], [protected]</h3>
<p>Return the file descriptor for the active input pipe.</p>
<p><b>Returns</b></p>
<p>a reference to the active input file descriptor</p>
<p>Referenced by <b>fill_buffer()</b>, <b>read()</b>, and <b>showmanyc()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>pstreams::fd_type</b> &amp; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::rpipe (<b>buf_read_src</b> which) [inline], [protected]</h3>
<p>Return the file descriptor for the specified input pipe.</p>
<p><b>Returns</b></p>
<p>a reference to the specified input file descriptor</p> <h3>template&lt;typename C, typename T&gt; int <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::status () const [inline]</h3>
<p>Return the exit status of the process.</p>
<p><b>Returns</b></p>
<p>The exit status of the child process, or -1 if <b>wait()</b> has not yet been called to wait for the child to exit.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf&lt;C,T&gt;::wait()</b></p> <h3>template&lt;typename C, typename T&gt; <b>basic_pstreambuf</b>&lt; C, T &gt;::int_type <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::underflow () [protected]</h3>
<p>Transfer characters from the pipe when the character buffer is empty. Called when the internal character buffer is is empty, to re-fill it from the pipe.</p>

<p><b>Returns</b></p>
<p>The first available character in the buffer, or traits_type::eof() in case of failure.</p>
<p>References <b>fill_buffer()</b>.</p> <h3>template&lt;typename C, typename T&gt; int <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::wait (bool nohang = false) [protected]</h3>
<p>Wait for the child process to exit. Suspends execution and waits for the associated process to exit, or until a signal is delivered whose action is to terminate the current process or to call a signal handling function. If the process has already exited (i.e. it is a &quot;zombie&quot; process) then <b>wait()</b> returns immediately. Waiting for the child process causes all its system resources to be freed.</p>

<p><b>error()</b> will return EINTR if <b>wait()</b> is interrupted by a signal.</p>

<p><b>Parameters</b></p>
<p><i>nohang</i> true to return immediately if the process has not exited.</p>
<p><b>Returns</b></p>
<p>1 if the process has exited and <b>wait()</b> has not yet been called. 0 if <i>nohang</i> is true and the process has not exited yet. -1 if no process has been started or if an error occurs, in which case the error can be found using <b>error()</b>.</p>
<p>References <b>is_open()</b>, and <b>redi::pstreams::pstdin</b>.</p>
<p>Referenced by <b>close()</b>, <b>exited()</b>, and <b>open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>pstreams::fd_type</b> &amp; <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::wpipe () [inline], [protected]</h3>
<p>Return the file descriptor for the output pipe.</p>
<p><b>Returns</b></p>
<p>a reference to the output file descriptor</p>
<p>Referenced by <b>write()</b>.</p> <h3>template&lt;typename C, typename T&gt; std::streamsize <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::write (const char_type * s, std::streamsize n) [inline], [protected]</h3>
<p>Insert a sequence of characters into the pipe. Writes up to <i>n</i> characters to the pipe from the buffer <i>s</i>.</p>

<p><b>Parameters</b></p>
<p><i>s</i> character buffer.
<br/>
<i>n</i> buffer length.</p>
<p><b>Returns</b></p>
<p>the number of characters written.</p>
<p>References <b>wpipe()</b>, and <b>write()</b>.</p>
<p>Referenced by <b>empty_buffer()</b>, <b>open()</b>, and <b>write()</b>.</p> <h3>template&lt;typename C, typename T&gt; std::streamsize <b>redi::basic_pstreambuf</b>&lt; C, T &gt;::xsputn (const char_type * s, std::streamsize n) [protected]</h3>
<p>Insert multiple characters into the pipe.</p>
<p><b>Parameters</b></p>
<p><i>s</i> character buffer.
<br/>
<i>n</i> buffer length.</p>
<p><b>Returns</b></p>
<p>the number of characters written.</p>
<p>References <b>empty_buffer()</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; void close_fd (<b>pstreams::fd_type</b> &amp; fd) [related]</h3>
<p>Helper function to close a file descriptor. Inspects <i>fd</i> and calls <b><a href="/docs/linux/man/3-close/">close</a></b>(3) if it has a non-negative value.</p>

<p><b>Parameters</b></p>
<p><i>fd</i> a file descriptor.</p> <h3>template&lt;int N&gt; void close_fd_array (<b>pstreams::fd_type</b>(&amp;) fds[N]) [related]</h3>
<p>Helper function to close an array of file descriptors. Calls <b>close_fd()</b><b> on each member of the array. The length of the array is determined automatically by template argument deduction to avoid errors.</b></p>

<p><b>Parameters</b></p>
<p><i>fds</i> an array of file descriptors.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
