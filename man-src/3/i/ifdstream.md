---
title: "ifdstream(3)"
name: "ifdstream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ifdstream/"
description: "FBB::Ifdstream – Input Stream initialized by a File Descriptor"
---

<p>FBB::Ifdstream – Input Stream initialized by a File Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ifdstream&gt; (when using FBB::IFdStream
#include &lt;bobcat/ifdstreams&gt; (when using FBB::IFdStreamS</code></pre><p>Linking option: -lbobcat</p><h2>DESCRIPTION</h2>
<p><b>FBB::IFdStream</b> objects are used to extract information from devices whose file descriptors are available.</p>
<p><b>FBB::IFdStreamS</b> objects operate like <b>FBB::IFdStream</b> objects but use <b>FBB::Selector</b> objects to check whether information on the object’s file descriptor is available before reading information from the file descriptor.</p>
<p>File descriptors are not defined within the context of <b>C++</b>, but they can be used on operating systems that support the concept. Realize that using file descriptors introduces operating system dependencies.</p>
<p>Note that <i>sockets</i> can be used as file descriptors.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::istream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IFdStream(int fd, size_t n = 1)</b>: <br/> The constructor initializes the object to read from descriptor <i>fd</i>, using a buffer of size <i>n</i>, by default having size 1. <br/> Use <b>IFdStreamS</b>(int fd, size_t n = 1) to construct an <i>IFdStreamS</i> object.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::istream</b> are available, as <b>FBB::IFdStream(S)</b> inherits from this class. There are no additional members.</p> <h2>EXAMPLE</h2>
<p>See the <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat) man-page for an example showing how to use <i>IFdStream</i>.</p> <h2>FILES</h2>
<p><i>bobcat/ifdstream</i> - defines the <b>FBB::IFdStream</b> class interface <br/> <i>bobcat/ifdstreams</i> - defines the <b>FBB::IFdStreamS</b> class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdbuf</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>selector</b>(3bobcat)</p> <h2>BUGS</h2>
<p>The <i>IFdStream(S)</i> object uses an <i>IFdBuf(S)</i> for its <i>std::streambuf</i>. This buffer is associated with the file descriptor passed to <i>IFdStream(S)</i>’s constructor. When the <i>IFdStream(S)</i> object goes out of scope the device (file, socket, etc.) to which the file descriptor that was passed to <i>IFdStream(S)</i>’s constructor is <i>not</i> closed.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
