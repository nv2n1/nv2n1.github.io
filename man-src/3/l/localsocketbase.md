---
title: "localsocketbase(3)"
name: "localsocketbase"
section: "3"
letter: "l"
url: "/docs/linux/man/3-localsocketbase/"
description: "FBB::LocalSocketBase – Base class for Unix Domain socket-constructing classes"
---

<p>FBB::LocalSocketBase – Base class for Unix Domain socket-constructing classes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/localsocketbase&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class is a base class for the <b>FBB::LocalServerSocket</b> and <b>FBB::LocalClientSocket</b> classes. Since it is designed as a base class, its constructor is protected. All its remaining members are protected as well.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>PROTECTED CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>LocalSocketBase()</b>: <br/> The default constructor merely constructs a <i>FBB::LocalSocketBase</i> object. Before the object can be used, its <i>open()</i> member must be called first.</dd> 
<dt>o</dt> 
<dd><b>LocalSocketBase(string const &amp;name)</b>: <br/> This constructor creates a <b>LocalSocketBase</b> using the file specified in <i>name</i> as the Unix domain socket interface. If the socket could not be constructed, an <b>FBB::Exception</b> exception is thrown.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>open(string const &amp;name)</b>: <br/> This member initiaizes a <b>LocalSocketBase</b> object following its construction using the default constructor. The file specified in <i>name</i> is used as the Unix domain socket interface. If the socket could not be constructed, an <b>FBB::Exception</b> exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> Accessor returning the size of the object’s <b>sockaddr_un</b> (address)</dd> 
<dt>o</dt> 
<dd><b>int socket() const</b>: <br/> This accessor returns the <b>FBB::LocalSocketBase</b>’s socket value.</dd> 
<dt>o</dt> 
<dd><b>sockaddr const *sockaddrPtr() const</b>: <br/> Accessor returning the pointer to the object’s <b>sockaddr</b>.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the examples presented with the <b>localclientsocket</b>(3bobcat) and <b>localserversocket</b>(3bobcat) classes.</p> <h2>FILES</h2>
<p><i>bobcat/localsocketbase</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>localclientsocket</b>(3bobcat), <b>localserversocket</b>(3bobcat), <b>socketbase</b>(3bobcat)</p> <h2>BUGS</h2>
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
