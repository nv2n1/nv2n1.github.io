---
title: "redi_basic_opstream(3)"
name: "redi_basic_opstream"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redi_basic_opstream/"
description: "redi::basic_opstream – Class template for Output PStreams"
---

<p>redi::basic_opstream – Class template for Output PStreams</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pstream.h&gt;</code></pre><p>Inherits std::basic_ostream&lt; CharT, std::char_traits&lt; CharT &gt; &gt;, redi::pstream_common&lt; CharT, Traits &gt;, and redi::pstreams.</p><h3>Public Types</h3><pre><code>typedef pbase_type::pmode pmode
Type used to specify how to connect to the process. typedef pbase_type::argv_type argv_type
Type used to hold the arguments for a command. typedef int fd_type
Type used for file descriptors.</code></pre><h3>Public Member Functions</h3><p>basic_opstream () Default constructor, creates an uninitialised stream. basic_opstream (const std::string &amp;cmd, pmode mode=pstdin) Constructor that initialises the stream by starting a process. basic_opstream (const std::string &amp;file, const argv_type &amp;argv, pmode mode=pstdin) Constructor that initialises the stream by starting a process. basic_opstream (const argv_type &amp;argv, pmode mode=pstdin) Constructor that initialises the stream by starting a process. ~basic_opstream () Destructor. void open (const std::string &amp;cmd, pmode mode=pstdin) Start a process. void open (const std::string &amp;file, const argv_type &amp;argv, pmode mode=pstdin) Start a process. int close () bool is_open () const Report whether the stream's buffer has been initialised. const std::string &amp; command () const Return the command used to initialise the stream. streambuf_type * rdbuf () const Return a pointer to the stream buffer.</p><h3>Static Public Attributes</h3><p>static const pmode pstdin = std::ios_base::out Write to stdin. static const pmode pstdout = std::ios_base::in Read from stdout. static const pmode pstderr = std::ios_base::app Read from stderr. static const pmode newpg = std::ios_base::trunc Create a new process group for the child process.</p><h3>Protected Types</h3><pre><code>typedef basic_pstreambuf&lt; CharT, Traits &gt; streambuf_type
typedef std::basic_ios&lt; CharT, Traits &gt; ios_type
enum { bufsz = 32, pbsz = 2 }</code></pre><h3>Protected Member Functions</h3><p>void do_open (const std::string &amp;cmd, pmode mode) Start a process. void do_open (const std::string &amp;file, const argv_type &amp;argv, pmode mode) Start a process.</p><h3>Protected Attributes</h3><p>std::string command_ The command used to start the process.</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename C, typename T&gt; std::basic_ostream&lt; C, T &gt; &amp; peof (std::basic_ostream&lt; C, T &gt; &amp;s) Manipulator to close the pipe connected to the process' stdin.</p><h2>Detailed Description</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt;</h3>
<p>class redi::basic_opstream&lt; CharT, Traits &gt;&quot;Class template for Output PStreams.</p>
<p>Writing to an open opstream writes to the standard input of the command; the command's standard output is the same as that of the process that created the pstream object, unless altered by the command itself.</p> <h2>Member Enumeration Documentation</h2> <h3>anonymous enum [protected], [inherited]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>bufsz </i></b></dt> 
<dd>Size of pstreambuf buffers.</dd> 
<dt><b><i>pbsz </i></b></dt> 
<dd>Number of putback characters kept.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_opstream</b>&lt; CharT, Traits &gt;::basic_opstream (const std::string &amp; cmd, <b>pmode</b> mode = <b>pstdin</b><b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling <b>do_open()</b> with the supplied arguments.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_opstream</b>&lt; CharT, Traits &gt;::basic_opstream (const std::string &amp; file, const <b>argv_type</b> &amp; argv, <b>pmode</b> mode = <b>pstdin</b><b>)</b> [inline]<b></b></h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling <b>do_open()</b> with the supplied arguments.</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_opstream</b>&lt; CharT, Traits &gt;::basic_opstream (const <b>argv_type</b> &amp; argv, <b>pmode</b> mode = <b>pstdin</b><b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling do_open(argv[0],argv,mode|pstdin)</p>

<p><b>Parameters</b></p>
<p><i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_opstream</b>&lt; CharT, Traits &gt;::~<b>basic_opstream</b> () [inline]</h3>
<p>Destructor. Closes the stream and waits for the child to exit.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename C, typename T&gt; int <b>redi::pstream_common</b>&lt; C, T &gt;::close () [inline], [inherited]</h3>
<p>Close the pipe, returning the program's exit status, as <a href="/docs/linux/man/3-pclose/">pclose</a>(3) does.</p>

<p>Calls rdbuf-&gt;<b>close()</b> and sets failbit on error. Returns process's exit status, as <a href="/docs/linux/man/3-pclose/">pclose</a>(3) does.</p>
<p>References <b>buf_</b>.</p> <h3>template&lt;typename C, typename T&gt; const std::string &amp; <b>redi::pstream_common</b>&lt; C, T &gt;::command () const [inline], [inherited]</h3>
<p>Return the command used to initialise the stream.</p>
<p><b>Returns</b></p>
<p>a string containing the command used to initialise the stream.</p>
<p>References <b>command_</b>.</p> <h3>template&lt;typename C, typename T&gt; void <b>redi::pstream_common</b>&lt; C, T &gt;::do_open (const std::string &amp; cmd, pmode mode) [inline], [protected], [inherited]</h3>
<p>Start a process. Calls <b>rdbuf()</b>-&gt;open( <i>command</i> , <i>mode</i> ) and sets failbit on error.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf::open(const std::string&amp;, pmode)</b></p>
<p>References <b>buf_</b>, and <b>command_</b>.</p>
<p>Referenced by <b>redi::basic_ipstream&lt; char &gt;::open()</b>, <b>redi::basic_ipstream&lt; char &gt;::open()</b>, <b>redi::basic_opstream&lt; char &gt;::open()</b>, <b>redi::basic_opstream&lt; char &gt;::open()</b>, <b>redi::basic_pstream&lt; char &gt;::open()</b>, <b>redi::basic_pstream&lt; char &gt;::open()</b>, <b>redi::basic_rpstream&lt; char &gt;::open()</b>, <b>redi::basic_rpstream&lt; char &gt;::open()</b>, <b>pstream_common()</b>, and <b>pstream_common()</b>.</p> <h3>template&lt;typename C, typename T&gt; void <b>redi::pstream_common</b>&lt; C, T &gt;::do_open (const std::string &amp; file, const argv_type &amp; argv, pmode mode) [inline], [protected], [inherited]</h3>
<p>Start a process. Calls <b>rdbuf()</b>-&gt;open( <i>file</i>, <i>argv</i>, <i>mode</i> ) and sets failbit on error.</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf::open(const std::string&amp;, const argv_type&amp;, pmode)</b></p>
<p>References <b>buf_</b>, and <b>command_</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::pstream_common</b>&lt; C, T &gt;::is_open () const [inline], [inherited]</h3>
<p>Report whether the stream's buffer has been initialised.</p>
<p><b>Returns</b></p>
<p><b>rdbuf()</b>-&gt;<b>is_open()</b>.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf::is_open()</b></p>
<p>References <b>buf_</b>.</p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; void <b>redi::basic_opstream</b>&lt; CharT, Traits &gt;::open (const std::string &amp; cmd, <b>pmode</b> mode = <b>pstdin</b><b>)</b> [inline]<b></b></h3>
<p>Start a process. Calls do_open( <i>cmd</i> , <i>mode|pstdin</i> ).</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; void <b>redi::basic_opstream</b>&lt; CharT, Traits &gt;::open (const std::string &amp; file, const <b>argv_type</b> &amp; argv, <b>pmode</b> mode = <b>pstdin</b><b>)</b> [inline]<b></b></h3>
<p>Start a process. Calls do_open( <i>file</i> , <i>argv</i> , <i>mode|pstdin</i> ).</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p> <h3>template&lt;typename C, typename T&gt; <b>pstream_common</b>&lt; C, T &gt;::streambuf_type * <b>redi::pstream_common</b>&lt; C, T &gt;::rdbuf () const [inline], [inherited]</h3>
<p>Return a pointer to the stream buffer.</p>
<p><b>Returns</b></p>
<p>a pointer to the private stream buffer member.</p>
<p>References <b>buf_</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename C, typename T&gt; std::basic_ostream&lt; C, T &gt; &amp; peof (std::basic_ostream&lt; C, T &gt; &amp; s) [related]</h3>
<p>Manipulator to close the pipe connected to the process' stdin. When inserted into an output pstream the manipulator calls <b>basic_pstreambuf&lt;C,T&gt;::peof()</b> to close the output pipe, causing the child process to receive the end-of-file indicator on subsequent reads from its stdin stream.</p>

<p><b>Parameters</b></p>
<p><i>s</i> An output PStream class.</p>
<p><b>Returns</b></p>
<p>The stream object the manipulator was invoked on.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf&lt;C,T&gt;::peof()</b> <b>basic_pstream</b> <b>basic_rpstream</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
