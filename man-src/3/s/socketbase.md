---
title: "socketbase(3)"
name: "socketbase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socketbase/"
description: "FBB::SocketBase – Base class for socket-constructing classes"
---

<p>FBB::SocketBase – Base class for socket-constructing classes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/socketbase&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class is a base class for the <b>FBB::ServerSocket</b> and <b>FBB::ClientSocket</b> classes. Since it is designed as a base class, all its constructors are protected.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::InetAddress</b></p> <h2>PROTECTED CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>SocketBase(size_t port)</b>: <br/> This constructor creates a <b>SocketBase</b> to be used with <b>ServerSocket</b>-objects, listening on <i>port</i>.</dd> 
<dt>o</dt> 
<dd><b>SocketBase(std::string const &amp;host, uint16_t port)</b>: <br/> This constructor creates a <b>FBB::SocketBase</b> to be used with a <b>ClientSocket</b>-object, connecting to <i>hostname</i>, at port `<i>port</i>’.  </dd>
</dl>
<p>These constructors throw a <i>std::exception</i> if they could not properly complete.</p>
<p>The copy constructor and copy assignment operator are available. Both offer protected access rights.</p> <h2>PROTECTED MEMBER</h2>
<dl> 
<dt>o</dt> 
<dd><b>SocketBase makeBase(int socket, sockaddr_in const &amp;address)</b>: <br/> This member returns a <b>FBB::SocketBase</b> object initializing its socket and <b>FBB::InetAddress</b> from the provided arguments.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::InetAddress</b> are available, as <b>FBB::SocketBase</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>bool debug() const</b>: <br/> This accessor returns <b>true</b> if the socket’s <i>debug</i> (<b>SO_DEBUG</b>) socket option is active. It throws an <b>FBB::Exception</b> exception if the status of the debug option could not be determined;</dd> 
<dt>o</dt> 
<dd><b>bool reuse() const</b>: <br/> This accessor returns <b>true</b> if the socket’s <i>reuse</i> (<b>SO_REUSEADDR</b>) socket option is active. It throws an <b>FBB::Exception</b> exception if the status of the reuse option could not be determined;</dd> 
<dt>o</dt> 
<dd><b>void setDebug(bool trueIsOn) const</b>: <br/> This member may be used to modify the socket’s <i>debug</i> (<b>SO_DEBUG</b>) socket option. It throws an <b>FBB::Exception</b> exception if the socket’s debug option could not be modified;</dd> 
<dt>o</dt> 
<dd><b>void setReuse(bool trueIsOn) const</b>: <br/> This member may be used to modify the socket’s <i>reuse</i> (<b>SO_REUSEADDR</b>) socket option. It throws an <b>FBB::Exception</b> exception if the socket’s reuse option could not be modified;</dd> 
<dt>o</dt> 
<dd><b>int socket() const</b>: <br/> This accessor returns the <b>FBB::SocketBase</b>’s socket value.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The classes <i>FBB::ClientSocket</i> and <i>FBB::ServerSocket</i> were derived from <i>SocketBase</i>. E.g.,</p>
<pre>#ifndef INCLUDED_BOBCAT_CLIENTSOCKET_
#define INCLUDED_BOBCAT_CLIENTSOCKET_
#include &lt;string&gt;
#include &lt;bobcat/socketbase&gt;
#include &lt;bobcat/exception&gt;
namespace FBB
{
class ClientSocket: public SocketBase
{
    public:
                                // host may be address or name
        ClientSocket(std::string const &amp;host, uint16_t port);
        int connect();          // returns fd (socket) to talk to the server
};
} // FBB
#endif
</pre>

<p>See the <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat) man-page for an example showing how to use <i>FBB::ClientSocket</i>.</p> <h2>FILES</h2>
<p><i>bobcat/socketbase</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat), <b>inetaddress</b>(3bobcat), <b>localsocketbase</b>(3bobcat), <b>serversocket</b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
