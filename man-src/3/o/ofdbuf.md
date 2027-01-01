---
title: "ofdbuf(3)"
name: "ofdbuf"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ofdbuf/"
description: "FBB::OFdBuf – Output stream buffer initialized by a file descriptor"
---

<p>FBB::OFdBuf – Output stream buffer initialized by a file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ofdbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::OFdBuf</b> objects may be used as a <i>std::streambuf</i> of <i>std::ostream</i> objects to allow insertions into a file descriptor.</p>
<p>File descriptors are not defined within the context of <b>C++</b>, but they can be used on operating systems that support the concept. Realize that using file descriptors introduces operating system dependencies.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>ENUMERATION</h2>
<p>The public enumeration <i>Mode</i> defined in the class <i>FBB::OFdStreamBuf</i> has the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>CLOSE_FD</b>, indicating that the file descriptor used by the object must be closed;</dd> 
<dt>o</dt> 
<dd><b>KEEP_FD</b> (the default) indicating that the file descriptor used by the object must not be closed.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OFdBuf()</b>: <br/> This constructor initializes the streambuf, without associating it to a file descriptor, and without using buffering. The member <i>reset</i> can be used to associate the object later on with a file descriptor and optionally a buffer size. When the object is destroyed or if the mode-less overloaded version of the <i>reset</i> member is called, the file descriptor is closed.</dd> 
<dt>o</dt> 
<dd><b>OFdBuf(Mode mode)</b>: <br/> This constructor initializes the streambuf, without associating it to a file descriptor, and without using buffering. The member <i>reset</i> can be used to associate the object later on with a file descriptor and optionally a buffer size. When the object is destroyed or if the mode-less overloaded version of the member <i>reset</i> is called, the <i>Mode</i> argument determines whether the file descriptor will be closed or will remain open.</dd> 
<dt>o</dt> 
<dd><b>OFdBuf(int fd, size_t n = 1)</b>: <br/> This constructor initializes the streambuf, associating it to file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When <i>reset</i> is called subsequently, or if the object is destroyed the provided file descriptor will be closed.</dd> 
<dt>o</dt> 
<dd><b>OFdBuf(int fd, size_t n = 1)</b>: <br/> This constructor initializes the streambuf, associating it to file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When the object is destroyed or if the mode-less overloaded version of the member <i>reset</i> is called, the file descriptor will be closed.</dd> 
<dt>o</dt> 
<dd><b>OFdBuf(int fd, Mode mode, size_t n = 1)</b>: <br/> This constructor initializes the streambuf, associating it to file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When the object is destroyed or if the mode-less overloaded version of the member <i>reset</i> is called, the <i>Mode</i> argument determines whether the file descriptor will be closed or will remain open.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std::streambuf</i> are available, as <i>FBB::OFdBuf</i> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>void eoi()</b>: <br/> The file descriptor used by the <i>OFdBuf</i> is closed, irrespective of the <i>Mode</i> that was specified when the <i>OFdBuf</i> object was constructed. Following <i>eoi</i> the <i>OFdBuf</i> object can no longer be used until one of its <i>reset</i> members has been called. Instead of using this member the <i>eoi</i> manipulator can also be used.</dd> 
<dt>o</dt> 
<dd><b>int fd() const</b>: <br/> The file descriptor used by the <i>OFdBuf</i> object is returned. If the <i>OFdBuf</i> is not associated with a file descriptor -1 is returned.</dd> 
<dt>o</dt> 
<dd><b>void reset(int xfd, size_t n = 1)</b>: <br/> The streambuf is (re)initialized, using file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When called repeatedly, the <i>Mode</i> specification used whem the object was constructed determines whether the file descriptor will be closed or will remain open.</dd> 
<dt>o</dt> 
<dd><b>void reset(int xfd, Mode mode, size_t n = 1)</b>: <br/> The streambuf is (re)initialized, using file descriptor <i>fd</i>, a file descriptor closing parameter and an optional unget buffer size (by default having size 1). Depending on the <i>Mode</i> argument the object’s currently used file descriptor will be closed or will remain open when the <i>IFdBuf</i> object is destroyed.</dd> 
<dt>o</dt> 
<dd><b>void warn(bool on)</b>: <br/> When <i>on == true</i> a warning is written to the standard error stream when its <i>sync</i> member returns -1. If <i>warn</i> is not explicitly called <i>on == true</i> is used.</dd>
</dl> <h2>MANIPULATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>FBB::eoi</b>: <br/> The <i>eoi</i> manipulator can be inserted into the <i>ostream</i> instead of calling the <i>OFdBuf::end</i> member. It performs the same actions as the <i>eoi</i> member. If inserted into a plain <i>std::ostream</i> nothing happens.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;unistd.h&gt;
#include &lt;ostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/ofdbuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
                           // define a streambuf of 20 or argv[1] characters
    OFdBuf buf{ STDOUT_FILENO, argc == 1 ? 20 : stoul(argv[1]) };
    ostream out{ &amp;buf };
    out &lt;&lt; &quot;First line, just to start the insertions\n&quot; &lt;&lt;
            argv[0] &lt;&lt; endl &lt;&lt;          // using an explicit flush
            argc &lt;&lt; &quot;\n&quot;
            &quot;a long line to end this multiple-insertions statement\n&quot;;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ofdbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdbuf</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>std::streambuf</b></p> <h2>BUGS</h2>
<p>None reported</p> <h2>BOBCAT PROJECT FILES</h2>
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
