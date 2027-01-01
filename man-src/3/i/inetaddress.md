---
title: "inetaddress(3)"
name: "inetaddress"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inetaddress/"
description: "FBB::InetAddress – Converting between host byte order and network byte order"
---

<p>FBB::InetAddress – Converting between host byte order and network byte order</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/inetaddress&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Computers differ their word-byte order, called `endianness’. A little-endian computer has its least significant byte at the byte having the lower address of a two-byte value, whereas a big-endian computer has its least significant byte at at the byte having the higher address of a two-byte value. In order to allow these computers to communicate over over Internet, <i>host byte order</i> was designed. Objects of the class <b>FBB::InetAddress</b> may be used to convert between network byte order and host byte order (and vice versa).</p>
<p>The class only has a few public members. Most members are protected, and <b>FBB::InetAddress</b> is therefore primarily used as a base class from which other classes are derived. In practice there will be little need to construct objects of the class <b>FBB::InetAddress</b>, which is primarily a support class for the <b>FBB</b> socket-classes.</p>
<p>Internally, all data are stored in network byte order.</p>
<p>As the class’ constructors depend on the proper functioning of members of the <b>FBB:GetHostent</b> class, the class’ objects can only be constructed when the host whose name or address is searched can be resolved by a name resolution process, e.g., <b><a href="/docs/linux/man/1-bind/">bind</a></b>(1).</p>
<p>Objects of the class <b>FBB::InetAddress</b> store address information about a host in a <b>struct sockaddr_in</b> data member. A <b>struct sockaddr_in</b> is the data type used to represent socket addresses in the Internet namespace. It has the following members:</p>
<dl> 
<dt>o</dt> 
<dd><b>sa_family_t sin_family</b>: <br/> This identifies the address family or format of the socket address. It holds the value <b>AF_INET</b>.</dd> 
<dt>o</dt> 
<dd><b>struct in_addr sin_addr</b>: <br/> This is the Internet address of the host machine stored as a binary value.</dd> 
<dt>o</dt> 
<dd><b>size_t short int sin_port</b>: <br/> This field holds the port number.  </dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>PROTECTED CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>InetAddress(std::string const &amp;host, uint16_t port)</b>: <br/> This constructor expects a host name or dotted decimal address and and an (size_t) port number, and determines the host’s address information. An <b>FBB::Exception</b> exception is thrown if the address could not be determined.</dd> 
<dt>o</dt> 
<dd><b>InetAddress(uint16_t port)</b>: <br/> This constructor constructs the `generic’ address information that is used when constructing, e.g. server sockets.</dd> 
<dt>o</dt> 
<dd><b>InetAddress(sockaddr_in const &amp;address)</b>: <br/> This constructor constructs an <b>FBB::InetAddress</b> object from an initialized <b>sockaddr_in</b> object. It is primarily used to promote a <b>sockaddr_in</b> to an <b>FBB::InetAddresss</b>.  </dd>
</dl>
<p>The (public) copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>uint16_t port() const</b>: <br/> Accessor returning the object’s port value.</dd> 
<dt>o</dt> 
<dd><b>std::string dottedDecimalAddress() const</b>: <br/> Accessor returning the object’s Internet address as a dotted decimal string. If the address could not be determined, an <b>FBB::Exception</b> object is thrown.</dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> Accessor returning the size of the object’s <b>sockaddr_in</b> (address) information.</dd> 
<dt>o</dt> 
<dd><b>sockaddr const *sockaddrPtr() const</b>: <br/> Accessor returning the pointer to the object’s <b>sockaddr</b> data member.</dd> 
<dt>o</dt> 
<dd><b>sockaddr_in const *sockaddr_inPtr() const</b>: <br/> Accessor returning the pointer to the object’s <b>sockaddr_in</b> data member.  </dd>
</dl> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>sockaddr *sockaddrPtr()</b>: <br/> This member returns the object’s address information as a pointer to a modifiable <b>struct sockaddr</b>. This allows (contrary to the public member having the same name) derived objects to manipulate the object’s address information directly.</dd> 
<dt>o</dt> 
<dd><b>sockaddr_in *sockaddr_inPtr()</b>: <br/> This member returns the object’s address information as a pointer to a modifiable <b>struct sockaddr_in</b>. This allows (contrary to the public member having the same name) derived objects to manipulate the object’s address information directly.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/inetaddress&gt;
#include &lt;bobcat/exception&gt;
using namespace std;
using namespace FBB;
InetAddress X()
{
    class A: public InetAddress
    {
        public:
        A(uint16_t port)
        :
            InetAddress(port)
        {}
    };
    return A(2000);
}
int main(int argc, char **argv)
try
{
    InetAddress const &amp;ia = X();
    cout &lt;&lt; &quot;A InetAddress was constructed for port &quot; &lt;&lt; ia.port() &lt;&lt;
            endl;
    cout &lt;&lt; &quot;It has the generic `ANY’ address: &quot; &lt;&lt;
            ia.dottedDecimalAddress() &lt;&lt; endl;
}
catch (exception const &amp;e)
{
    cout &lt;&lt; &quot;Exception: &quot; &lt;&lt; e.what() &lt;&lt; endl;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/inetaddress</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bind/">bind</a></b>(1), <b>bobcat</b>(7), <b><a href="/docs/linux/man/3-gethostent/">gethostent</a></b>(3bobcat), <b>socketbase</b>(3bobcat)</p> <h2>BUGS</h2>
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
