---
title: "redi_pstream_common(3)"
name: "redi_pstream_common"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redi_pstream_common/"
description: "redi::pstream_common – Class template for common base class"
---

<p>redi::pstream_common – Class template for common base class</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pstream.h&gt;</code></pre><p>Inherits std::basic_ios&lt; CharT, std::char_traits&lt; CharT &gt; &gt;, and redi::pstreams.</p><p>Inherited by redi::basic_ipstream&lt; char &gt;, redi::basic_opstream&lt; char &gt;, redi::basic_pstream&lt; char &gt;, redi::basic_rpstream&lt; char &gt; [private], redi::basic_ipstream&lt; CharT, Traits &gt;, redi::basic_opstream&lt; CharT, Traits &gt;, redi::basic_pstream&lt; CharT, Traits &gt;, and redi::basic_rpstream&lt; CharT, Traits &gt; [private].</p><h3>Public Types</h3><pre><code>typedef int fd_type
Type used for file descriptors.</code></pre><h3>Public Member Functions</h3><p>int close () bool is_open () const Report whether the stream's buffer has been initialised. const std::string &amp; command () const Return the command used to initialise the stream. streambuf_type * rdbuf () const Return a pointer to the stream buffer.</p><h3>Static Public Attributes</h3><p>static const pmode pstdin = std::ios_base::out Write to stdin. static const pmode pstdout = std::ios_base::in Read from stdout. static const pmode pstderr = std::ios_base::app Read from stderr. static const pmode newpg = std::ios_base::trunc Create a new process group for the child process.</p><h3>Protected Types</h3><pre><code>typedef basic_pstreambuf&lt; CharT, Traits &gt; streambuf_type
typedef std::basic_ios&lt; CharT, Traits &gt; ios_type
typedef pstreams::pmode pmode
typedef pstreams::argv_type argv_type
enum { bufsz = 32, pbsz = 2 }</code></pre><h3>Protected Member Functions</h3><p>pstream_common () Default constructor. pstream_common (const std::string &amp;cmd, pmode mode) Constructor that initialises the stream by starting a process. pstream_common (const std::string &amp;file, const argv_type &amp;argv, pmode mode) Constructor that initialises the stream by starting a process. virtual ~pstream_common ()=0 Pure virtual destructor. void do_open (const std::string &amp;cmd, pmode mode) Start a process. void do_open (const std::string &amp;file, const argv_type &amp;argv, pmode mode) Start a process.</p><h3>Protected Attributes</h3><p>std::string command_ The command used to start the process. streambuf_type buf_ The stream buffer.</p><h2>Detailed Description</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt;</h3>
<p>class redi::pstream_common&lt; CharT, Traits &gt;&quot;Class template for common base class.</p>
<p>Abstract Base Class providing common functionality for <b>basic_ipstream</b>, <b>basic_opstream</b> and <b>basic_pstream</b>. <b>pstream_common</b> manages the <b>basic_pstreambuf</b> stream buffer that is used by the derived classes to initialise an iostream class.</p> <h2>Member Enumeration Documentation</h2> <h3>anonymous enum [protected], [inherited]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>bufsz </i></b></dt> 
<dd>Size of pstreambuf buffers.</dd> 
<dt><b><i>pbsz </i></b></dt> 
<dd>Number of putback characters kept.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename C, typename T&gt; <b>redi::pstream_common</b>&lt; C, T &gt;::pstream_common () [inline], [protected]</h3>
<p>Default constructor. Creates an uninitialised stream.</p>
<p>References <b>buf_</b>, and <b>command_</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>redi::pstream_common</b>&lt; C, T &gt;::pstream_common (const std::string &amp; cmd, pmode mode) [inline], [protected]</h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling do_open( <i>command</i> , <i>mode</i> )</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, pmode)</b></p>
<p>References <b>buf_</b>, <b>command_</b>, and <b>do_open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>redi::pstream_common</b>&lt; C, T &gt;::pstream_common (const std::string &amp; file, const argv_type &amp; argv, pmode mode) [inline], [protected]</h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling do_open( <i>file</i> , <i>argv</i> , <i>mode</i> )</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p>
<p>References <b>buf_</b>, <b>command_</b>, and <b>do_open()</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>redi::pstream_common</b>&lt; C, T &gt;::~<b>pstream_common</b> () [inline], [protected], [pure virtual]</h3>
<p>Pure virtual destructor. This is a pure virtual function to make <b>pstream_common</b><b> abstract. Because it is the destructor it will be called by derived classes and so must be defined. It is also protected, to discourage use of the PStreams classes through pointers or references to the base class.</b></p>

<p><b>See also</b></p>
<p>If defining a pure virtual seems odd you should read http://www.gotw.ca/gotw/031.htm (and the rest of the site as well!)</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename C, typename T&gt; int <b>redi::pstream_common</b>&lt; C, T &gt;::close () [inline]</h3>
<p>Close the pipe, returning the program's exit status, as <a href="/docs/linux/man/3-pclose/">pclose</a>(3) does.</p>

<p>Calls rdbuf-&gt;<b>close()</b> and sets failbit on error. Returns process's exit status, as <a href="/docs/linux/man/3-pclose/">pclose</a>(3) does.</p>
<p>References <b>buf_</b>.</p> <h3>template&lt;typename C, typename T&gt; const std::string &amp; <b>redi::pstream_common</b>&lt; C, T &gt;::command () const [inline]</h3>
<p>Return the command used to initialise the stream.</p>
<p><b>Returns</b></p>
<p>a string containing the command used to initialise the stream.</p>
<p>References <b>command_</b>.</p> <h3>template&lt;typename C, typename T&gt; void <b>redi::pstream_common</b>&lt; C, T &gt;::do_open (const std::string &amp; cmd, pmode mode) [inline], [protected]</h3>
<p>Start a process. Calls <b>rdbuf()</b>-&gt;open( <i>command</i> , <i>mode</i> ) and sets failbit on error.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf::open(const std::string&amp;, pmode)</b></p>
<p>References <b>buf_</b>, and <b>command_</b>.</p>
<p>Referenced by <b>redi::basic_ipstream&lt; char &gt;::open()</b>, <b>redi::basic_ipstream&lt; char &gt;::open()</b>, <b>redi::basic_opstream&lt; char &gt;::open()</b>, <b>redi::basic_opstream&lt; char &gt;::open()</b>, <b>redi::basic_pstream&lt; char &gt;::open()</b>, <b>redi::basic_pstream&lt; char &gt;::open()</b>, <b>redi::basic_rpstream&lt; char &gt;::open()</b>, <b>redi::basic_rpstream&lt; char &gt;::open()</b>, <b>pstream_common()</b>, and <b>pstream_common()</b>.</p> <h3>template&lt;typename C, typename T&gt; void <b>redi::pstream_common</b>&lt; C, T &gt;::do_open (const std::string &amp; file, const argv_type &amp; argv, pmode mode) [inline], [protected]</h3>
<p>Start a process. Calls <b>rdbuf()</b>-&gt;open( <i>file</i>, <i>argv</i>, <i>mode</i> ) and sets failbit on error.</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf::open(const std::string&amp;, const argv_type&amp;, pmode)</b></p>
<p>References <b>buf_</b>, and <b>command_</b>.</p> <h3>template&lt;typename C, typename T&gt; bool <b>redi::pstream_common</b>&lt; C, T &gt;::is_open () const [inline]</h3>
<p>Report whether the stream's buffer has been initialised.</p>
<p><b>Returns</b></p>
<p><b>rdbuf()</b>-&gt;<b>is_open()</b>.</p>
<p><b>See also</b></p>
<p><b>basic_pstreambuf::is_open()</b></p>
<p>References <b>buf_</b>.</p> <h3>template&lt;typename C, typename T&gt; <b>pstream_common</b>&lt; C, T &gt;::streambuf_type * <b>redi::pstream_common</b>&lt; C, T &gt;::rdbuf () const [inline]</h3>
<p>Return a pointer to the stream buffer.</p>
<p><b>Returns</b></p>
<p>a pointer to the private stream buffer member.</p>
<p>References <b>buf_</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
