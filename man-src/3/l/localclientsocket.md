---
title: "localclientsocket(3)"
name: "localclientsocket"
section: "3"
letter: "l"
url: "/docs/linux/man/3-localclientsocket/"
description: "FBB::LocalClientSocket – Client Socket connecting to a Server in the Unix Domain"
---

<p>FBB::LocalClientSocket – Client Socket connecting to a Server in the Unix Domain</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/localclientsocket&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>An <b>FBB::LocalClientSocket</b> may be constructed to connect to a server process in the Unix Domain. The socket made available by the <b>FBB:LocalClientSocket</b> may be used to initialize a <b>std::istream</b> and/or <b>std::ostream</b>. The <b>std::istream</b> is used to read information from the server process to which the <b>FBB::LocalClientSocket</b> connects, The <b>std::ostream</b> is used to send information to the server process to which the <b>FBB::LocalClientSocket</b> connects. Since a socket may be considered a <i>file descriptor</i> the available <b>FBB::IFdStream</b>, <b>FBB::IFdStreamBuf</b>, <b>FBB::OFdStream</b>, and <b>FBB::OFdStreamBuf</b> classes may be used profitably here. Note that having available a socket does not mean that this defines the communication protocol. It is (still) the responsibility of the programmer to comply with an existing protocol or to implement a tailor-made protocol. The latter situation implies that the sequence of input- and output operations is defined by the programmer.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::LocalSocketBase</b></p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>LocalClientSocket()</b>: <br/> This constructor merely creates a <b>FBB::LocalClientSocket</b> object. Before it can be used, its <i>open()</i> member must be called.</dd> 
<dt>o</dt> 
<dd><b>LocalClientSocket(std::string const &amp;name)</b>: <br/> This constructor initializes an <b>FBB::LocalClientSocket</b> object, using the named Unix Domain socket to connect to the server using the named Unix Domain socket. An <b>FBB::Exception</b> is thrown if the socket could not be constructed. The construction of the socket does not mean that a connection has actually been established. In order to connect to the server, the member <b>connect()</b> (see below) should be used.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>int connect()</b>: <br/> This member returns a socket that can be used to communicate with the server process. An <b>FBB::Exception</b> exception is thrown if the connection could not be established.</dd> 
<dt>o</dt> 
<dd><b>open(std::string const &amp;name)</b>: <br/> This member function prepares the <b>FBB::LocalClientSocket</b> object, constructed earlier using the default constructor, for use. The named Unix Domain socket is used to connect to the server using the named Unix Domain socket. An <b>FBB::Exception</b> is thrown if the socket could not be constructed. The construction of the socket does not mean that a connection has actually been established. In order to connect to the server, the member <b>connect()</b> should be used.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See also the <b>localserversocket</b>(3bobcat) example.</p>
<pre>    #include &lt;iostream&gt;
    #include &lt;bobcat/localclientsocket&gt;
    #include &lt;bobcat/ifdstream&gt;
    #include &lt;bobcat/ofdstream&gt;
    using namespace std;
    using namespace FBB;
    int main(int argc, char **argv)
    try
    {
        if (argc == 1)
        {
            cerr &lt;&lt; &quot;Provide filename representing the unix domain socket\n&quot;;
            return 1;
        }
        LocalClientSocket client(argv[1]);
        int fd = client.connect();
        string line;
        cout &lt;&lt; &quot;Connecting to socket &quot; &lt;&lt; fd &lt;&lt; endl;
        IFdStream in(fd);                 // stream to read from
        OFdStream out(fd);                // stream to write to
        while (true)
        {
                                    // Ask for a textline, stop if empty / none
            cout &lt;&lt; &quot;? &quot;;
            if (!getline(cin, line) || line.length() == 0)
                return 0;
            cout &lt;&lt; &quot;Line read: &quot; &lt;&lt; line &lt;&lt; endl;
                                    // Return the line to the server
            out &lt;&lt; line.c_str() &lt;&lt; endl;
            cout &lt;&lt; &quot;wrote line\n&quot;;
                                    // Wait for a reply from the server
            getline(in, line);
            cout &lt;&lt; &quot;Answer: &quot; &lt;&lt; line &lt;&lt; endl;
        }
    }
    catch (Exception const &amp;err)
    {
        cerr &lt;&lt; err.what() &lt;&lt; &quot;\n&quot; &lt;&lt;
                &quot;Can’t connect to &quot; &lt;&lt; argv[1] &lt;&lt; &quot;, port &quot; &lt;&lt; argv[2] &lt;&lt; endl;
        return 1;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/localclientsocket</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdstream</b>(3bobcat), <b>ifdbuf</b>(3bobcat), <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat), <b>localserversocket</b>(3bobcat), <b>localsocketbase</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>ofdstream</b>(3bobcat)</p> <h2>BUGS</h2>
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
