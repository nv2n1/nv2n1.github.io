---
title: "clientsocket(3)"
name: "clientsocket"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clientsocket/"
description: "FBB::ClientSocket – Client Socket connecting to a Server in the Internet"
---

<p>FBB::ClientSocket – Client Socket connecting to a Server in the Internet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/clientsocket&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>An <b>FBB::ClientSocket</b> may be constructed to connect to some server process in the internet. The socket made available by the <b>FBB:ClientSocket</b> may be used to initialize a <b>std::istream</b> and/or <b>std::ostream</b>. The <b>std::istream</b> is used to read information from the server process to which the <b>FBB::ClientSocket</b> connects, The <b>std::ostream</b> is used to send information to the server process to which the <b>FBB::ClientSocket</b> connects. Since a socket may be considered a <i>file descriptor</i> the available <b>FBB::IFdStream</b>, <b>FBB::IFdStreamBuf</b>, <b>FBB::OFdStream</b>, and <b>FBB::OFdStreamBuf</b> classes may be used profitably here. Note that having available a socket does not mean that this defines the communication protocol. It is (still) the responsibility of the programmer to comply with an existing protocol or to implement a tailor-made protocol. The latter situation implies that the sequence of input- and output operations is defined by the programmer.</p>
<p>A Unix Domain client socket can be defined using <i>FBB::LocalClientSocket</i>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::SocketBase</b></p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>ClientSocket(std::string const &amp;host, uint16_t port)</b>: <br/> This constructor initializes an <b>FBB::ClientSocket</b> object, preparing it for a connection to the specified port at the given host. An <b>FBB::Exception</b> is thrown if the socket could not be constructed. The construction of the socket does not mean that a connection has actually been established. In order to connect to the server, the member <b>connect()</b> (see below) should be used.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::SocketBase</b> (and thus of <b>FBB::InetAddress</b>) are available, as <b>FBB::ClientSocket</b> inherits from these classes.</p>
<dl> 
<dt>o</dt> 
<dd><b>int connect()</b>: <br/> This member returns a socket that can be used to communicate with the server process. An <b>FBB::Exception</b> exception is thrown if the connection could not be established or if the <b>SocketBase</b> base class could not properly be constructed.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See also the <b>serversocket</b>(3bobcat) example.</p>
<pre>    #include &lt;iostream&gt;
    #include &lt;string&gt;
    #include &lt;bobcat/clientsocket&gt;
    #include &lt;bobcat/ifdstream&gt;
    #include &lt;bobcat/ofdstream&gt;
    using namespace std;
    using namespace FBB;
    int main(int argc, char **argv)
    try
    {
        if (argc == 1)
        {
            cerr &lt;&lt; &quot;Provide servername and port number\n&quot;;
            return 1;
        }
        size_t     port = stoul(argv[2]);
        ClientSocket client(argv[1], port);
        int fd = client.connect();
        string line;
        cout &lt;&lt; &quot;Connecting to socket &quot; &lt;&lt; fd &lt;&lt; endl &lt;&lt;
                &quot;address = &quot; &lt;&lt; client.dottedDecimalAddress() &lt;&lt; &quot;, &quot; &lt;&lt;
                                                                 endl &lt;&lt;
                &quot;communication through port &quot; &lt;&lt; client.port() &lt;&lt; endl;
        IFdStream in(fd);                 // stream to read from
        OFdStream out(fd);                // stream to write to
        while (true)
        {
                                    // Ask for a textline, stop if
            cout &lt;&lt; &quot;? &quot;;           // empty / none
            if (!getline(cin, line) || line.length() == 0)
                return 0;
            cout &lt;&lt; &quot;Line read: &quot; &lt;&lt; line &lt;&lt; endl;
                                    // Return the line to the server
            out &lt;&lt; line.c_str() &lt;&lt; endl;
            cout &lt;&lt; &quot;wrote line\n&quot;;
            getline(in, line);      // Wait for a reply from the server
            cout &lt;&lt; &quot;Answer: &quot; &lt;&lt; line &lt;&lt; endl;
        }
    }
    catch (Exception const &amp;err)
    {
        cerr &lt;&lt; err.what() &lt;&lt; &quot;\n&quot; &lt;&lt;
                &quot;Can’t connect to &quot; &lt;&lt; argv[1] &lt;&lt; &quot;, port &quot; &lt;&lt;
                argv[2] &lt;&lt; endl;
        return 1;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/clientsocket</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdstream</b>(3bobcat), <b>ifdbuf</b>(3bobcat), <b>inetaddress</b>(3bobcat), <b>localclientsocket</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>serversocket</b>(3bobcat), <b>socketbase</b>(3bobcat)</p> <h2>BUGS</h2>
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
