---
title: "redi(3)"
name: "redi"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redi/"
description: "redi – All PStreams classes are declared in namespace redi"
---

<p>redi – All PStreams classes are declared in namespace redi</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>struct pstreams Common base class providing constants and typenames. class basic_pstreambuf Class template for stream buffer. class pstream_common Class template for common base class. class basic_ipstream Class template for Input PStreams. class basic_opstream Class template for Output PStreams. class basic_pstream Class template for Bidirectional PStreams. class basic_rpstream Class template for Restricted PStreams.</p><h3>Typedefs</h3><pre><code>typedef basic_pstreambuf&lt; char &gt; pstreambuf
Type definition for common template specialisation. typedef basic_ipstream&lt; char &gt; ipstream
Type definition for common template specialisation. typedef basic_opstream&lt; char &gt; opstream
Type definition for common template specialisation. typedef basic_pstream&lt; char &gt; pstream
Type definition for common template specialisation. typedef basic_rpstream&lt; char &gt; rpstream
Type definition for common template specialisation.</code></pre><h3>Functions</h3><p>template&lt;typename C, typename T&gt; std::basic_ostream&lt; C, T &gt; &amp; peof (std::basic_ostream&lt; C, T &gt; &amp;s) Manipulator to close the pipe connected to the process' stdin. void close_fd (pstreams::fd_type &amp;fd) Helper function to close a file descriptor. template&lt;int N&gt; void close_fd_array (pstreams::fd_type(&amp;fds)[N]) Helper function to close an array of file descriptors.</p><h2>Detailed Description</h2>
<p>All PStreams classes are declared in namespace redi.</p>
<p>Like the standard iostreams, PStreams is a set of class templates, taking a character type and traits type. As with the standard streams they are most likely to be used with char and the default traits type, so typedefs for this most common case are provided.</p>

<p>The <b>pstream_common</b><b> class template is not intended to be used directly, it is used internally to provide the common functionality for the other stream classes.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
