---
title: "ifdbuf(3)"
name: "ifdbuf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ifdbuf/"
description: "FBB::IFdBuf – Input stream buffer initialized by a file descriptor"
---

<p>FBB::IFdBuf – Input stream buffer initialized by a file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ifdbuf&gt; (when using FBB::IFdBuf
#include &lt;bobcat/ifdbufs&gt; (when using FBB::IFdBufS</code></pre><p>Linking option: -lbobcat</p><h2>DESCRIPTION</h2>
<p><b>FBB::IFdBuf</b> objects may be used as a <i>std::streambuf</i> of <i>std::istream</i> objects to allow extractions from a file descriptor.</p>
<p><b>FBB::IFdBufS</b> objects operate like <b>FBB::IFdBuf</b> objects but use <b>FBB::Selector</b> objects to check whether information on the object’s file descriptor is available before reading information from the file descriptor.</p>
<p>File descriptors are not defined within the context of <b>C++</b>, but they can be used on operating systems that support the concept. Realize that using file descriptors introduces operating system dependencies.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>ENUMERATION</h2>
<p>The public enumeration <i>Mode</i> defined in the class <i>FBB::IFdStreamBuf</i> has the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>CLOSE_FD</b>, indicating that the file descriptor used by the object must be closed;</dd> 
<dt>o</dt> 
<dd><b>KEEP_FD</b> (the default) indicating that the file descriptor used by the object must not be closed.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IFdBuf()</b>: <br/> This constructor initializes the streambuf, without associating it to a file descriptor, and without using buffering. The member <i>reset</i> can be used subsequently to associate the object with a file descriptor and optionally a buffer size. When the object is destroyed or if the mode-less overloaded version of the <i>reset</i> member is called, the file descriptor is not closed.</dd> 
<dt>o</dt> 
<dd><b>IFdBuf(Mode mode)</b>: <br/> This constructor initializes the streambuf, without associating it to a file descriptor, and without using buffering. The member <i>reset</i> can be used subsequently to associate the object with a file descriptor and optionally a buffer size. When the object is destroyed or if the mode-less overloaded version of the member <i>reset</i> is called, the <i>Mode</i> argument determines whether the file descriptor will be closed or will remain open.</dd> 
<dt>o</dt> 
<dd><b>IFdBuf(int fd, size_t n = 1)</b>: <br/> This constructor initializes the streambuf, associating it to file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When the object is destroyed or if the mode-less overloaded version of the member <i>reset</i> is called, the file descriptor is not closed.</dd> 
<dt>o</dt> 
<dd><b>IFdBuf(int fd, Mode mode, size_t n = 1)</b>: <br/> This constructor initializes the streambuf, associating it to file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When the object is destroyed or if the mode-less overloaded version of the <i>reset</i> member is called, the <i>Mode</i> argument determines whether the file descriptor will be closed or will remain open.</dd> 
<dt>o</dt> 
<dd><b>IFdBufS constructors</b>: <br/> Use <b>IFdBufS</b> constructors corresponding to <b>IFdBuf</b> constructors to construct the corresponding <b>IFdBufS</b> objects.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std::streambuf</i> are available, as <i>FBB::IFdBuf(S)</i> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>void close()</b>: <br/> The file descriptor used by the <i>IFdBuf(S)</i> is closed, irrespective of the <i>Mode</i> that was specified when the <i>IFdBuf(S)</i> object was constructed. Following <i>close</i> the <i>IFdBuf(S)</i> object can no longer be used until one of its <i>reset</i> members has been called.</dd> 
<dt>o</dt> 
<dd><b>int fd() const</b>: <br/> The file descriptor used by the <i>IFdBuf(S)</i> object is returned. If the <i>OFdBuf</i> is not associated with a file descriptor -1 is returned.</dd> 
<dt>o</dt> 
<dd><b>void reset(int fd, size_t n = 1)</b>: <br/> The streambuf is (re)initialized, using file descriptor <i>fd</i>, and an optional unget buffer size (by default having size 1). When called repeatedly, the <i>Mode</i> specification used whem the object was constructed determines whether the file descriptor will be closed or will remain open.</dd> 
<dt>o</dt> 
<dd><b>void reset(int fd, Mode mode, size_t n = 1)</b>: <br/> The streambuf is (re)initialized, using file descriptor <i>fd</i>, a file descriptor closing parameter and an optional unget buffer size (by default having size 1). Depending on the <i>Mode</i> argument the object’s currently used file descriptor will be closed or will remain open when the <i>IFdBuf(S)</i> object is destroyed.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;unistd.h&gt;
#include &lt;istream&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/ifdbuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
                           // define a streambuf of 20 or argv[1] characters
    IFdBuf buf{ STDIN_FILENO, argc == 1 ? 20 : stoul(argv[1]) };
    istream in{ &amp;buf };
    cout &lt;&lt; in.rdbuf();
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ifdbuf</i> - defines the <b>FBB::IFdBuf</b> class interface <br/> <i>bobcat/ifdbufs</i> - defines the <b>FBB::IFdBufS</b> class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdstream</b>(3bobcat), <b>ofdbuf</b>(3bobcat), <b>std::streambuf</b></p> <h2>BUGS</h2>
<p>The member <i>xsgetn(char *dest, std::streamsize n)</i> sets <i>istream::good()</i> to <i>false</i> when fewer bytes than <i>n</i> were read using <i>istream::read()</i>. Also see <i>xsgetn</i>’s description.</p>
<p>Note that by default the provided file descriptors remain open. The complementary class <b>ofdbuf</b>(3bobcat) by default <i>closes</i> the file descriptor.</p> <h2>BOBCAT PROJECT FILES</h2>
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
