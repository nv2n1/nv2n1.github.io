---
title: "pstream.h(3)"
name: "pstream-h"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pstream-h/"
description: "pstream.h – Declares all PStreams classes"
---

<p>pstream.h – Declares all PStreams classes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ios&gt;
#include &lt;streambuf&gt;
#include &lt;istream&gt;
#include &lt;ostream&gt;
#include &lt;string&gt;
#include &lt;vector&gt;
#include &lt;algorithm&gt;
#include &lt;cerrno&gt;
#include &lt;cstddef&gt;
#include &lt;cstdlib&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;unistd.h&gt;
#include &lt;signal.h&gt;
#include &lt;fcntl.h&gt;</code></pre><h3>Classes</h3><p>struct redi::pstreams Common base class providing constants and typenames. class redi::basic_pstreambuf&lt; CharT, Traits &gt; Class template for stream buffer. class redi::pstream_common&lt; CharT, Traits &gt; Class template for common base class. class redi::basic_ipstream&lt; CharT, Traits &gt; Class template for Input PStreams. class redi::basic_opstream&lt; CharT, Traits &gt; Class template for Output PStreams. class redi::basic_pstream&lt; CharT, Traits &gt; Class template for Bidirectional PStreams. class redi::basic_rpstream&lt; CharT, Traits &gt; Class template for Restricted PStreams.</p><h3>Namespaces</h3><p>namespace redi All PStreams classes are declared in namespace redi.</p><h3>Macros</h3><pre><code>#define PSTREAMS_VERSION 0x0104
The library version.</code></pre><h3>Typedefs</h3><pre><code>typedef basic_pstreambuf&lt; char &gt; redi::pstreambuf
Type definition for common template specialisation. typedef basic_ipstream&lt; char &gt; redi::ipstream
Type definition for common template specialisation. typedef basic_opstream&lt; char &gt; redi::opstream
Type definition for common template specialisation. typedef basic_pstream&lt; char &gt; redi::pstream
Type definition for common template specialisation. typedef basic_rpstream&lt; char &gt; redi::rpstream
Type definition for common template specialisation.</code></pre><h2>Detailed Description</h2>
<p>Declares all PStreams classes.</p>

<p><b>Author</b></p>
<p>Jonathan Wakely</p>
<p>Defines classes <b>redi::ipstream</b>, <b>redi::opstream</b>, <b>redi::pstream</b> and <b>redi::rpstream</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for PStreams from the source code.</p>
