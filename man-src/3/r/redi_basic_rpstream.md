---
title: "redi_basic_rpstream(3)"
name: "redi_basic_rpstream"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redi_basic_rpstream/"
description: "redi::basic_rpstream – Class template for Restricted PStreams"
---

<p>redi::basic_rpstream – Class template for Restricted PStreams</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pstream.h&gt;</code></pre><p>Inherits std::basic_ostream&lt; CharT, std::char_traits&lt; CharT &gt; &gt;, std::basic_istream&lt; CharT, std::char_traits&lt; CharT &gt; &gt;, redi::pstream_common&lt; CharT, Traits &gt;, and redi::pstreams.</p><h3>Public Types</h3><pre><code>typedef pbase_type::pmode pmode
Type used to specify how to connect to the process. typedef pbase_type::argv_type argv_type
Type used to hold the arguments for a command. typedef int fd_type
Type used for file descriptors.</code></pre><h3>Public Member Functions</h3><p>basic_rpstream () Default constructor, creates an uninitialised stream. basic_rpstream (const std::string &amp;cmd, pmode mode=pstdout|pstdin) Constructor that initialises the stream by starting a process. basic_rpstream (const std::string &amp;file, const argv_type &amp;argv, pmode mode=pstdout|pstdin) Constructor that initialises the stream by starting a process. basic_rpstream (const argv_type &amp;argv, pmode mode=pstdout|pstdin) Constructor that initialises the stream by starting a process. ~basic_rpstream () Destructor. void open (const std::string &amp;cmd, pmode mode=pstdout|pstdin) Start a process. void open (const std::string &amp;file, const argv_type &amp;argv, pmode mode=pstdout|pstdin) Start a process. istream_type &amp; out () Obtain a reference to the istream that reads the process' stdout. istream_type &amp; err () Obtain a reference to the istream that reads the process' stderr.</p><h3>Static Public Attributes</h3><p>static const pmode pstdin = std::ios_base::out Write to stdin. static const pmode pstdout = std::ios_base::in Read from stdout. static const pmode pstderr = std::ios_base::app Read from stderr. static const pmode newpg = std::ios_base::trunc Create a new process group for the child process.</p><h3>Protected Types</h3><p>enum { bufsz = 32, pbsz = 2 }</p><h2>Detailed Description</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt;</h3>
<p>class redi::basic_rpstream&lt; CharT, Traits &gt;&quot;Class template for Restricted PStreams.</p>
<p>Writing to an rpstream opened with pmode pstdin writes to the standard input of the command. It is not possible to read directly from an rpstream object, to use an rpstream as in istream you must call either <b>basic_rpstream::out()</b> or <b>basic_rpstream::err()</b>. This is to prevent accidental reads from the wrong input source. If the rpstream was not opened with pmode pstderr then the class cannot read the process' stderr, and <b>basic_rpstream::err()</b> will return an istream that reads from the process' stdout, and vice versa. Reading from an rpstream opened with pmode pstdout and/or pstderr reads the command's standard output and/or standard error. Any of the process' stdin, stdout or stderr that is not connected to the pstream (as specified by the pmode) will be the same as the process that created the pstream object, unless altered by the command itself.</p> <h2>Member Enumeration Documentation</h2> <h3>anonymous enum [protected], [inherited]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>bufsz </i></b></dt> 
<dd>Size of pstreambuf buffers.</dd> 
<dt><b><i>pbsz </i></b></dt> 
<dd>Number of putback characters kept.</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::basic_rpstream (const std::string &amp; cmd, <b>pmode</b> mode = <b>pstdout</b>|<b>pstdin</b><b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling <b>do_open()</b> with the supplied arguments.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::basic_rpstream (const std::string &amp; file, const <b>argv_type</b> &amp; argv, <b>pmode</b> mode = <b>pstdout</b>|<b>pstdin</b><b>)</b> [inline]<b></b></h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling <b>do_open()</b> with the supplied arguments.</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::basic_rpstream (const <b>argv_type</b> &amp; argv, <b>pmode</b> mode = <b>pstdout</b>|<b>pstdin</b><b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Constructor that initialises the stream by starting a process. Initialises the stream buffer by calling do_open(argv[0],argv,mode)</p>

<p><b>Parameters</b></p>
<p><i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p> <h2>Member Function Documentation</h2> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; istream_type &amp; <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::err () [inline]</h3>
<p>Obtain a reference to the istream that reads the process' stderr.</p>
<p><b>Returns</b></p>
<p>*this</p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; void <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::open (const std::string &amp; cmd, <b>pmode</b> mode = <b>pstdout</b>|<b>pstdin</b><b>)</b> [inline]<b></b></h3>
<p>Start a process. Calls do_open( <i>cmd</i> , <i>mode</i> ).</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> a string containing a shell command.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; void <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::open (const std::string &amp; file, const <b>argv_type</b> &amp; argv, <b>pmode</b> mode = <b>pstdout</b>|<b>pstdin</b><b>)</b> [inline]<b></b></h3>
<p>Start a process. Calls do_open( <i>file</i> , <i>argv</i> , <i>mode</i> ).</p>

<p><b>Parameters</b></p>
<p><i>file</i> a string containing the pathname of a program to execute.
<br/>
<i>argv</i> a vector of argument strings passed to the new program.
<br/>
<i>mode</i> the I/O mode to use when opening the pipe.</p>
<p><b>See also</b></p>
<p><b>do_open(const std::string&amp;, const argv_type&amp;, pmode)</b></p> <h3>template&lt;typename CharT, typename Traits = std::char_traits&lt;CharT&gt;&gt; istream_type &amp; <b>redi::basic_rpstream</b>&lt; CharT, Traits &gt;::out () [inline]</h3>
<p>Obtain a reference to the istream that reads the process' stdout.</p>
<p><b>Returns</b></p>
<p>*this</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
