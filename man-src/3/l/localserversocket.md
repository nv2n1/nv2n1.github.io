---
title: "localserversocket(3)"
name: "localserversocket"
section: "3"
letter: "l"
url: "/docs/linux/man/3-localserversocket/"
description: "FBB::LocalServerSocket – Unix Domain Server socket accepting connection requests"
---

<p>FBB::LocalServerSocket – Unix Domain Server socket accepting connection requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/localserversocket&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>An <b>FBB::LocalServerSocket</b> defines a Unix Domain server socket, listening for connection requests from the local host using a Unix Domain socket. Connection requests may be accepted in either <i>blocking</i> or <i>non-blocking</i> modes. When a connection is accepted a socket is returned which may be used to read information from or write information to the client requesting the connection. The socket that is made available is a <i>file</i> <i>descriptor</i> which may be used to initialize a <b>std::istream</b> and/or <b>std::ostream</b>. The <b>std::istream</b> is used to read information from the client process; the <b>std::ostream</b> is used to send information to the client process. Since a socket may be considered a <i>file descriptor</i> the available <b>FBB::IFdStream</b>, <b>FBB::IFdStreamBuf</b>, <b>FBB::OFdStream</b>, and <b>FBB::OFdStreamBuf</b> classes may be used profitably here. Note that having available a socket does not mean that this defines the communication protocol. It is (still) the responsibility of the programmer to comply with an existing protocol or to implement a tailor-made protocol. The latter situation implies that the sequence of input- and output operations is defined by the programmer.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::LocalSocketBase</b></p> <h2>ENUMERATION</h2>
<p>The following enumeration is defined in th class <b>FBB::LocalServerSocket</b>:</p>
<p><b>enum Socket</b> <br/> This enumeration holds two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>KEEP</b>: <br/> When this value is specified at construction time, the file representing the Unix Domain Socket is not removed when the <b>LocalServerSocket</b> is destroyed.</dd> 
<dt>o</dt> 
<dd><b>UNLINK</b>: <br/> When this value is specified at construction time, the file representing the Unix Domain Socket is removed when the <b>LocalServerSocket</b> is destroyed. As a socket cannot be reused, this is the default value used with the <b>LocalServerSocket</b> constructor.  </dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>LocalServerSocket()</b>: <br/> This constructor creates an empty (non-functioning) <i>FBB::LocalServerSocket</i> object. Before it can be used, the <i>open()</i> member must be called (see below).</dd> 
<dt>o</dt> 
<dd><b>LocalServerSocket(string const &amp;name, Socket action = UNLINK)</b> <b>throw (Exception)</b>: <br/> This constructor initializes an <b>FBB::LocalServerSocket</b> object, which will listen for connection requests using the named Unix Domain socket. An <b>FBB::Exception</b> is thrown if the socket could not be constructed. If the constructor is given a second argument <i>FBB::LocalServerSocket::KEEP</i>, the constructed socket is not unlinked when the <b>FBB::LocalServerSocket</b> object is destroyed. The construction of the socket does not mean that the <b>FBB::LocalServerSocket</b> object is actually listening for connections. To start listening, the member <b>listen()</b> should be called.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t accept()</b>: <br/> The <b>accept()</b> member returns an <i>size_t</i> which is a file descriptor (socket) that may be used to communicate with the client requesting the connection. In more complex programs the returned file descriptor (socket) could be passed to a class derived from <b>FBB::Fork</b>, handling the communication with the child as a separate (child) process.</dd> 
<dt>o</dt> 
<dd><b>void listen(size_t backlog = 5, bool blocking = true)</b>: <br/> The <b>listen()</b> member defines the way the <b>FBB::LocalServerSocket</b> will listen for clients requesting a connection. It can be used only once with a <b>FBB::LocalServerSocket</b>. An <b>FBB::Exception</b> object is thrown if listening fails.</dd> 
 
<dd>The <b>listen()</b> member’s <i>backlog</i> parameter defines the size of the <b>FBB::LocalServerSocket</b>’s internal queue in which connection requests may be stored waiting for their turn to be serviced. When <i>backlog</i> requests are waiting and another request arrives, then that request is lost.</dd> 
 
<dd>The member’s second parameter, <i>blocking</i>, is used to control the blocking mode. By default, blocking is used, and <i>listen()</i> will wait until a connection is established. This is ok in situations where clients connect infrquently and for relatively short time intervals. Otherwise, in more complex programs, an <b>FBB::Selector</b> object can be used to sense input on the server socket and/or on various client sockets.</dd> 
<dt>o</dt> 
<dd><b>void open(string const &amp;name, Socket action = UNLINK)</b>: <br/> This member prepares a <b>FBB::LocalServerSocket</b> object for use. It should only be used in combination with the default constructor. Following <i>open()</i> the <i>FBB:::LocalServerSocket</i> object will be able to listen for connection requests using the named Unix Domain socket. An <b>FBB::Exception</b> is thrown if the socket could not be constructed. If the a second argument <i>FBB::LocalServerSocket::KEEP</i>, is provided the constructed socket is not unlinked when the <b>FBB::LocalServerSocket</b> object is destroyed. The construction of the socket does not mean that the <b>FBB::LocalServerSocket</b> object is actually listening for connections. To start listening, the member <b>listen()</b> should be called next.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See also the <b>localclientsocket</b>(3bobcat) example.</p>
<pre>    #include &lt;iostream&gt;
    #include &lt;bobcat/localserversocket&gt;
    #include &lt;bobcat/ifdstream&gt;
    #include &lt;bobcat/ofdstream&gt;
    using namespace std;
    using namespace FBB;
    int main(int argc, char **argv)
    try
    {
        if (argc == 1)
        {
            cerr &lt;&lt; &quot;Provide local filename, e.g., /tmp/uds\n&quot;;
            return 1;
        }
        LocalServerSocket server(argv[1]);
        cerr &lt;&lt; &quot;server using `&quot; &lt;&lt; argv[1] &lt;&lt; &quot;’&quot; &lt;&lt; endl;
        cout &lt;&lt;
            &quot;The server terminates when it receives a single `q’ on a line\n&quot;
            &quot;A connection is terminated when no input is received anymore.\n&quot;
            &quot;Then another connection is possible&quot; &lt;&lt; endl;
        server.listen();                // listen in blocking mode
        while (true)
        {
            int fd = server.accept();
            cerr &lt;&lt; &quot;Client FD = &quot; &lt;&lt; fd &lt;&lt; &quot;, &quot; &lt;&lt; endl;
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
<p><b>bobcat</b>(7), <b>localclientsocket</b>(3bobcat), <b><a href="/docs/linux/man/3-fork/">fork</a></b>(3bobcat), <b>ifdstream</b>(3bobcat), <b>ifdbuf</b>(3bobcat), <b>localsocketbase</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b>selector</b>(3bobcat), <b>serversocket</b>(3bobcat)</p> <h2>BUGS</h2>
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
