---
title: "redirector(3)"
name: "redirector"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redirector/"
description: "FBB::Redirector – Redirects a file descriptor to another descriptor"
---

<p>FBB::Redirector – Redirects a file descriptor to another descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/redirector&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Objects of the class <b>FBB::Redirector</b> set up a system level file redirection, using file descriptors rather than streams. <i>Redirector</i> objects are effectively <i>wrappers</i> around the <b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2) system call. System level redirection allows the programmer to send output to, e.g., the standard output stream, which actually appears at another stream (e.g., the standard error).</p>
<p><i>Redirector</i> objects are used to redirect the output sent to a stream having file descriptor <i>x</i> to another stream having file descriptor <i>y</i>, much like the shell’s <i>&gt;</i> operator redirects the standard output to some file.</p>
<p><i>Redirector</i> objects can also be used to extract the information from a stream having file descriptor <i>x</i> in fact from another stream having file descriptor <i>y</i>, much like the shell’s <i>&lt;</i> operator is used to read the information in some file from the standard input.</p>
<p>Redirection using <i>Redirector</i> objects represents a stronger form of redirection than redirection offered by <b>C++</b> itself, which uses <i>std::streambuf</i> redirection, and which is, because of that, bound to the program’s scope. System level redirection, on the other hand, is applied at the system level, allowing the programmer to redirect standard streams when starting a program. For example, the standard error is commonly written to the standard output using an invocation like <i>program 2&gt;&amp;1</i>.</p>
<p>When constructing <i>Redirector</i> objects a file descriptor is required. The file descriptor specified at the constructor is the file descriptor that is used by the program to read information from or to write information to. Another file descriptor is required to set up the redirection: the file descriptor used here is the file descriptor of the stream that actually holds the information which is extracted from the file descriptor that was passed to the <i>Redirector</i>’s constructor; or it is the file descriptor of the stream receiving the information which is written to the stream having the file descriptor that was passed to the <i>Redirector</i>’s constructor.</p>
<p>When a <i>Redirector</i> object goes out of scope, its file descriptor are left as-is. In particular, note that no <b><a href="/docs/linux/man/2-close/">close</a></b>(2) operation is performed on the <i>Redirector’s</i> file descriptors. After setting up redirection using the <i>Redirector’s</i> member functions and passing the <i>Redirector’s</i> file descriptors to code that uses the <i>Redirector’s</i> descriptors, the <i>Redirector</i> object could in fact safely be destroyed.</p>
<p>Formally, file descriptors are not defined in <b>C++</b>, but they are available in many types of operating systems. In those systems each `file’ has an associated `file descriptor’. A file descriptor is an <b>int</b>, which is an index into the program’s file allocation table, maintained by the system. Another type of well-known entities which are file descriptors are <i>sockets</i>.</p>
<p>Well-known filedescriptors (defined in, e.g., <i>unistd.h</i>) having fixed values are <i></i> 0 (<i>STDIN_FILENO</i>), representing the standard input stream (<i>std::cin</i>); <i></i> 1, (<i>STDOUT_FILENO</i>), representing the standard output stream (<i>std::cout</i>); <i></i> 2, (<i>STDERR_FILENO</i>), representing the standard error stream (<i>cerr</i>); Notes:</p>
<dl> 
<dt>o</dt> 
<dd>System-level redirections are kept during system calls of the <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) family.</dd> 
<dt>o</dt> 
<dd>Destroying a <i>Redirector</i> object does <i>not</i> undo the redirection set up by that object.  </dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUM</h2>
<p>The enumeration <b>StandardFileno</b> holds the following values:</p>
<dl> 
<dt>o</dt> 
<dd><i>STDIN</i> (0)</dd> 
<dt>o</dt> 
<dd><i>STDOUT</i> (1)</dd> 
<dt>o</dt> 
<dd><i>STDERR</i> (2) These values may be used to set up a redirection instead of the plain numbers.</dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Redirector(int fd)</b>: <br/> The constructor’s <i>fd</i> parameter is the file descriptor of the file containing or receiving information. It is commonly used by child processes of forking programs to allow the child processes to read information from its standard input stream, to write information to its standard output stream, or to write its standard error stream to its standard output stream. <br/> In forking programs <i>fd</i> is usually the reading or writing end of a pipe (cf. <b><a href="/docs/linux/man/3-pipe/">pipe</a></b>(3bobcat)): when the child process reads its standard input stream and <i>pipe</i> is the used pipe object then <pre>    Redirector redir{ pipe.readOnly() };
 </pre> prepares the child process for reading from the pipe via its standard input stream. Alternatively, <pre>    Redirector redir{ pipe.writeOnly() };
 </pre> prepares it for writing to the pipe via, e.g., its standard output stream (see also the member <i>swallow</i>).  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void swallow(int otherFd) const</b>: <br/> This member function expects a file descriptor which becomes a synonym of the constructor’s file descriptor. The <b>Redirector</b> constructor’s file descriptor is used when reading or writing to <i>otherFd</i>. E.g., if a child process reads its information from its standard input stream, which information is in fact available at the file descriptor specified when constructing the <b>Redirector</b> object <i>redir</i> then use <i>redir.swallow(Redirector::STDIN)</i>. Conversely, if the child process writes to its standard output stream which information should be sent to the <b>Redirector</b> object then use <i>redir.swallow(Redirector::STDOUT)</i> (see also the example, illustrating how to redirect the standard error stream’s output to the standard output stream).</dd> 
 
<dd>The <i>swallow</i> member function first closes the original <i>otherFd</i> using <b><a href="/docs/linux/man/2-close/">close</a></b>(2). Following <i>swallow</i> both file descriptors are open, and refer to the constructor’s file descriptor. If, after calling <i>swallow</i>, <b><a href="/docs/linux/man/2-close/">close</a></b>(2) is called for one of them, then the other one remains open.</dd> 
 
<dd>If redirection fails an <b>FBB::Exception</b> object is thrown, whose <i>which()</i> member shows the system’s <i>errno</i> value set by the failing <b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2) function.</dd> 
<dt>o</dt> 
<dd><b>void through(int otherFd) const</b>: <br/> This member function expects a file descriptor which should become a synonym of the constructor’s file descriptor. The constructor’s file descriptor is redirected to <i>otherFd</i>. The constructor’s file descriptor can no longer be used, as it is closed by <b><a href="/docs/linux/man/2-close/">close</a></b>(2).</dd> 
 
<dd>After successfully calling <i>through</i> information written to <i>otherFd</i> is in fact written to the constructor’s file descriptor. E.g., if the constructor’s file descriptor represents a file on disk and <i>otherFd</i> is <i>STDOUT_FILENO</i> then all information sent to the standard output stream is actually sent to the file on disk: <pre>    information sent to otherFd -&gt; is received at the 
    constructor’s Fd (e.g., otherFd = STDOUT_FILENO)
 </pre> Conversely, if the constructor’s file descriptor represents a file on disk and <i>otherFd</i> is <i>STDIN_FILENO</i> then all information extracted from the standard input stream is actually read from the file on disk. <pre>    information extracted from otherFd &lt;- is read from the
    constructor’s Fd (e.g., otherFd = STDIN_FILENO)
            </pre> Before setting up the redirection, the original <i>otherFd</i> is closed by <b><a href="/docs/linux/man/2-close/">close</a></b>(2). Following <i>through</i> only <i>otherFd</i> can be used, and it refers to (i.e., reads or writes) the constructor’s file descriptor.</dd> 
 
<dd>If redirection fails an <b>FBB::Exception</b> object is thrown, whose <i>which()</i> member shows the system’s <i>errno</i> value set by the failing <b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2) function.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;iostream&gt;
    #include &lt;bobcat/redirector&gt;
    using namespace std;
    using namespace FBB;
    int main()
    {
        Redirector redirector(Redirector::STDOUT);
        redirector.swallow(Redirector::STDERR);
        cerr &lt;&lt; &quot;This appears at the standard output stream\n&quot;
                &quot;use `a.out &gt; /dev/null’ to suppress this message&quot; &lt;&lt;
                                                                endl;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/redirector</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/2-dup2/">dup2</a></b>(2), <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3), <b><a href="/docs/linux/man/3-pipe/">pipe</a></b>(3bobcat)</p> <h2>BUGS</h2>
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
