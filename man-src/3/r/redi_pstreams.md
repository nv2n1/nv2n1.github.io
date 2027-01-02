---
title: "redi_pstreams(3)"
name: "redi_pstreams"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redi_pstreams/"
description: "redi::pstreams – Common base class providing constants and typenames"
---

<p>redi::pstreams – Common base class providing constants and typenames</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pstream.h&gt;</code></pre><p>Inherited by redi::basic_ipstream&lt; char &gt; [virtual], redi::basic_opstream&lt; char &gt; [virtual], redi::basic_pstream&lt; char &gt; [virtual], redi::basic_pstreambuf&lt; CharT, Traits &gt;, redi::basic_pstreambuf&lt; char &gt;, redi::basic_pstreambuf&lt; CharT, std::char_traits&lt; CharT &gt; &gt;, redi::basic_rpstream&lt; char &gt; [virtual], redi::pstream_common&lt; CharT, Traits &gt; [virtual], redi::pstream_common&lt; CharT, std::char_traits&lt; CharT &gt; &gt; [virtual], redi::basic_ipstream&lt; CharT, Traits &gt; [virtual], redi::basic_opstream&lt; CharT, Traits &gt; [virtual], redi::basic_pstream&lt; CharT, Traits &gt; [virtual], redi::basic_pstreambuf&lt; CharT, Traits &gt;, redi::basic_rpstream&lt; CharT, Traits &gt; [virtual], and redi::pstream_common&lt; CharT, Traits &gt; [virtual].</p><h3>Public Types</h3><pre><code>typedef std::ios_base::openmode pmode
Type used to specify how to connect to the process. typedef std::vector&lt; std::string &gt; argv_type
Type used to hold the arguments for a command. typedef int fd_type
Type used for file descriptors.</code></pre><h3>Static Public Attributes</h3><p>static const pmode pstdin = std::ios_base::out Write to stdin. static const pmode pstdout = std::ios_base::in Read from stdout. static const pmode pstderr = std::ios_base::app Read from stderr. static const pmode newpg = std::ios_base::trunc Create a new process group for the child process.</p><h3>Protected Types</h3><p>enum { bufsz = 32, pbsz = 2 }</p><h2>Detailed Description</h2>
<p>Common base class providing constants and typenames.</p> <h2>Member Enumeration Documentation</h2> <h3>anonymous enum [protected]</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>bufsz </i></b></dt> 
<dd>Size of pstreambuf buffers.</dd> 
<dt><b><i>pbsz </i></b></dt> 
<dd>Number of putback characters kept.  </dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
