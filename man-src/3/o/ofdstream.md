---
title: "ofdstream(3)"
name: "ofdstream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ofdstream/"
description: "FBB::Ofdstream – Output Stream initialized by a File Descriptor"
---

<p>FBB::Ofdstream – Output Stream initialized by a File Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ofdstream&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::OFdStream</b> objects may be used to insert information into a device whose file descriptor is available.</p>
<p>File descriptors are not defined within the context of <b>C++</b>, but they can be used on operating systems that support the concept. Realize that using file descriptors introduces operating system dependencies.</p>
<p>Note that <i>sockets</i> can be used as file descriptors.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::ostream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OFdStream(int fd, size_t n = 1)</b>: <br/> The constructor initializes the object to write to descriptor <i>fd</i>, using a buffer of size <i>n</i>, by default having size 1.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::ostream</b> are available, as <b>FBB::OFdStream</b> inherits from this class. There are no additional members.</p> <h2>EXAMPLE</h2>
<p>See the <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat) man-page for an example showing how to use <i>OFdStream</i>.</p> <h2>FILES</h2>
<p><i>bobcat/ofdstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdstream</b>(3bobcat), <b>ofdbuf</b>(3bobcat)</p> <h2>BUGS</h2>
<p>The <i>OFdStream</i> object uses an <i>OFdBuf</i> for its <i>std::streambuf</i>. This buffer is associated with the file descriptor passed to <i>OFdStream</i>’s constructor. When the <i>OFdStream</i> object goes out of scope the device (file, socket, etc.) to which the file descriptor that was passed to <i>OFdStream</i>’s constructor is <i>not</i> closed.</p> <h2>BOBCAT PROJECT FILES</h2>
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
