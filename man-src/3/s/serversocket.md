---
title: "serversocket(3)"
name: "serversocket"
section: "3"
letter: "s"
url: "/docs/linux/man/3-serversocket/"
description: "FBB::ServerSocket – Server socket accepting Internet connection requests"
---

<p>FBB::ServerSocket – Server socket accepting Internet connection requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/serversocket&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>An <b>FBB::ServerSocket</b> may be constructed to listen for connection requests from the Internet or from the local host. Connection requests may be accepted in either <i>blocking</i> or <i>non-blocking</i> modes. When a connection is accepted a socket is returned which may be used to read information from or write information to the client that requested the connection. The socket that is made available is a <i>file descriptor</i> which may be used to initialize a <b>std::istream</b> and/or <b>std::ostream</b>. The <b>std::istream</b> is used to read information from the client process; the <b>std::ostream</b> is used to send information to the client process. Since a socket may be considered a <i>file</i> <i>descriptor</i> the available <b>FBB::IFdStream</b>, <b>FBB::IFdStreamBuf</b>, <b>FBB::OFdStream</b>, and <b>FBB::OFdStreamBuf</b> classes may be used profitably here. Note that having available a socket does not mean that this defines the communication protocol. It is (still) the responsibility of the programmer to comply with an existing protocol or to implement a tailor-made protocol. The latter situation implies that the sequence of input- and output operations is defined by the programmer.</p>
<p>A Unix Domain server socket can be defined using <i>FBB::LocalServerSocket</i>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::SocketBase</b></p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>ServerSocket(size_t port)</b>: <br/> This constructor initializes an <b>FBB::ServerSocket</b> object, which will listen for connections at the specified port. The construction of the socket does not mean that the <b>FBB::ServerSocket</b> object is actually listening for connections. To start listening, the member <b>listen()</b> should be used.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::SocketBase</b> (and thus of <b>FBB::InetAddress</b>) are available, as <b>FBB::ServerSocket</b> inherits from <b>FBB::SocketBase</b>.</p>
<dl> 
<dt>o</dt> 
<dd><b>void listen(size_t backlog = 5, bool blocking = true)</b>: <br/> The <b>listen()</b> member defines the way the <b>FBB::ServerSocket</b> will listen for clients requesting a connection. It can be used only once with a <b>FBB::ServerSocket</b>. An <b>FBB::Exception</b> object is thrown if listening fails, if the constructor could not create a socket, or if the <b>SocketBase</b> base class could not properly be constructed.</dd> 
 
<dd>The <b>listen()</b> member’s <i>backlog</i> parameter defines the size of the <b>FBB::ServerSocket</b>’s internal queue in which connection requests may be stored waiting for their turn to be serviced. When <i>backlog</i> requests are waiting and another request arrives, then that request is lost.</dd> 
 
<dd>The member’s second parameter, <i>blocking</i>, is used to control the blocking mode. By default, blocking is used, and <i>listen()</i> will wait until a connection is established. This is ok in situations where clients connect infrquently and for relatively short time intervals. Otherwise, in more complex programs, an <b>FBB::Selector</b> object can be used to sense input on the server socket and/or on various client sockets.</dd> 
<dt>o</dt> 
<dd><b>SocketBase accept()</b>: <br/> The <b>accept()</b> member returns an <b>FBB::SocketBase</b> object containing information about the client whose connection request was accepted. The <b>FBB::SocketBase</b> object’s socket value may be used to initialize streams that can be used to communicate with the client. In more complex programs the <b>FBB::SocketBase</b> could be passed to a class derived from <b>FBB::Fork</b>, handling the communication with the child as a separate (child) process.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See also the <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat) example.</p>
<pre>    #include &lt;iostream&gt;
    #include &lt;string&gt;
    #include &lt;bobcat/serversocket&gt;
    #include &lt;bobcat/ifdstream&gt;
    #include &lt;bobcat/ofdstream&gt;
    using namespace std;
    using namespace FBB;
    int main(int argc, char **argv)
    try
    {
        if (argc == 1)
        {
            cerr &lt;&lt; &quot;Provide server port number\n&quot;;
            return 1;
        }
        size_t portnr = stoul(argv[1]);
        ServerSocket server(portnr);
        cerr &lt;&lt; &quot;server listens on port &quot; &lt;&lt; argv[1] &lt;&lt; endl;
        cerr &lt;&lt; &quot;serversocket returns:\n&quot; &lt;&lt;
            &quot;address = &quot; &lt;&lt; server.dottedDecimalAddress() &lt;&lt; &quot;\n&quot;
            &quot;port    = &quot; &lt;&lt; server.port() &lt;&lt; endl;
        int fd = server.socket();       // open the socket’s descriptor
        cout &lt;&lt; &quot;File descriptor of the socket is &quot; &lt;&lt; fd &lt;&lt; &quot;\n&quot;
            &quot;The server terminates when it receives a &quot;
                                        &quot;single `q’ on a line\n&quot;
            &quot;A connection is terminated when no input &quot;
                                        &quot;is received anymore.\n&quot;
            &quot;Then another connection is possible&quot; &lt;&lt; endl;
        server.listen();                // listen in blocking mode
        while (true)
        {
            SocketBase fdb = server.accept();
            int fd = fdb.socket();
            cerr &lt;&lt; &quot;Client FD = &quot; &lt;&lt; fd &lt;&lt; &quot;, &quot; &lt;&lt; endl &lt;&lt;
                    &quot;address = &quot; &lt;&lt; fdb.dottedDecimalAddress() &lt;&lt; &quot;, &quot; &lt;&lt;
                    endl &lt;&lt;
                    &quot;communication through port &quot; &lt;&lt; fdb.port() &lt;&lt; endl;
            IFdStream in(fd);           // stream to read from client
            OFdStream out(fd);          // stream to write to client
            string cmd;
            while (getline(in, cmd))
            {
                cout &lt;&lt; &quot;Got: &quot; &lt;&lt; cmd &lt;&lt; endl;
                out &lt;&lt; &quot;Got: &quot; &lt;&lt; cmd &lt;&lt; &quot;\r&quot; &lt;&lt; endl;
                if (cmd[0] == ’q’)
                    return 0;
            }
            cout &lt;&lt; &quot;Ready for another connection\n&quot;;
        }
    }
    catch (Exception const &amp;err)
    {
        cerr &lt;&lt;
            err.what() &lt;&lt; endl &lt;&lt;
            &quot;Server socket on port &quot; &lt;&lt; argv[1] &lt;&lt;
            &quot; can’t be opened&quot; &lt;&lt; endl;
        return -1;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/serversocket</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-clientsocket/">clientsocket</a></b>(3bobcat), <b><a href="/docs/linux/man/3-fork/">fork</a></b>(3bobcat), <b>ifdstream</b>(3bobcat), <b>ifdbuf</b>(3bobcat), <b>inetaddress</b>(3bobcat), <b>localserversocket</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b>selector</b>(3bobcat), <b>socketbase</b>(3bobcat)</p> <h2>BUGS</h2>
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
