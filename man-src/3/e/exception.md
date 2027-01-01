---
title: "exception(3)"
name: "exception"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exception/"
description: "FBB::Exception – std::exception objects acception stream insertions"
---

<p>FBB::Exception – std::exception objects acception stream insertions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/exception&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::Exception</b> objects derived from <i>std::exception</i>, but accept stream insertions. Their intended use consists of throwing an anonymous object, into which the text of the <i>std::exception::what</i> message has been inserted.</p>
<p><i>Exception</i> exceptions are thrown by several Bobcat classes. These classes are <i></i> <i>Arg,</i> <i>ArgConfig,</i> <i>BigInt,</i> <i>Cgi,</i> <i>Cidr,</i> <i>ClientSocket,</i> <i>CmdFinderBase,</i> <i>ConfigFile,</i> <i>DateTime,</i> <i>DecryptBuf,</i> <i>DigestBuf,</i> <i>EncryptBuf,</i> <i>Fork,</i> <i>GetHostent,</i> <i>Glob,</i> <i>HMacBuf,</i> <i>Hostname,</i> <i>LocalClientSocket,</i> <i>LocalServerSocket,</i> <i>LocalSocketBase,</i> <i>Log,</i> <i>MailHeaders,</i> <i>Mbuf,</i> <i>Milter,</i> <i>Mstream,</i> <i>OFoldBuf,</i> <i>OneKey,</i> <i>Pattern,</i> <i>Pipe,</i> <i>Process,</i> <i>Redirector,</i> <i>Selector,</i> <i>ServerSocket,</i> <i>Signal,</i> <i>SocketBase,</i> <i>Stat,</i> <i>TempStream,</i> <i>User,</i> <i>Xpointer</i></p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::exception</b></p> <h2>ENUMERATION</h2>
<p>The enumeration <i>Protection</i> is used by the member <i>protection</i> described below. The enumeration has two values:</p>
<dl> 
<dt>o</dt> 
<dd><i>ANY</i>: an existing file may have any set of protection bits;</dd> 
<dt>o</dt> 
<dd><i>EQUAL</i>: an existing file mut have exactly the set of protection bits as specified when calling <i>Exception::protection</i>.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Exception()</b>: <br/> The default constructor (assigns 0 to <i>FBB::g_errno</i>, see the next constructor).</dd> 
<dt>o</dt> 
<dd><b>Exception(int errnoValue)</b>: <br/> This constructor stores the provided <i>errnoValue</i> value in a thread-local variable <i>int FBB::g_errno</i>. Before Bobcat 4.04.00 <i>errnoValue</i> was only stored in the global <i>::errno</i> variable (it still is), but as this variable is also used by many other functions, <i>errno’s</i> value may have changed by the time the exception is caught. The <i>thread_local int</i> <i>FBB::g_errno</i> variable does not have that drawback.</dd> 
 
<dd>When <i>g_errno</i> must be declared without including <i>bobcat/exception</i> then do <pre>    namespace FBB
    {
        extern thread_local int g_errno;
    }
        </pre>  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::exception</b> are available, as <b>FBB::Exception</b> inherits from this class.</p>
<dl> 
<dt>o</dt> 
<dd><b>char const *what() const noexcept(true) override</b>: <br/> Returns the text that was inserted into the <b>FBB::Exception</b> object.  </dd>
</dl> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Exception &amp;&amp;operator&lt;&lt;(Exception &amp;&amp;in, Type const &amp;t)</b>: <br/> A function template implementing the overloaded insertion operator. It can be used to insert values of any type that can also be inserted into an <i>ostringstream</i> object.  </dd>
</dl> <h2>STATIC MEMBERS</h2>
<p>The following convenience functions can be used for controlled opening of stream-type objects, like <i>std::ofstream</i> and <i>std::ifstream</i> objects. These stream-type objects must support <i>open</i> and <i>close</i> members, like those provided by <i>std::ifstream</i> and <i>std::ofstream</i>.</p>
<p>If the stream was already open it is first closed.</p>
<p>If opening fails an <i>FBB::Exception</i> exception is thrown containing a short message stating that the named stream could not be opened.</p>
<dl> 
<dt>o</dt> 
<dd><b>static StreamType factory&lt;StreamType&gt;(std::string const &amp;name)</b>: <br/> Returns an open <i>StreamType&gt;</i> stream object which can be used to move-construct a <i>StreamType</i> object. E.g., <pre>    auto out{ Exception::factory&lt;ofstream&gt;(&quot;/tmp/out&quot;) };
            </pre>  </dd> 
<dt>o</dt> 
<dd><b>static StreamType factory&lt;StreamType&gt;(int errnoValue,</b> <b>std::string const &amp;name)</b>: <br/> Returns an open <i>StreamType&gt;</i> stream object which can be used to move-construct a <i>StreamType</i> object. If constructing the stream object fails, then the thrown <b>FBB::Exception</b> assigns <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static StreamType factory&lt;StreamType&gt;(std::string const &amp;name,</b> <b>std::ios::openmode mode)</b>: <br/> Returns an open <i>StreamType&gt;</i> stream object, created using the <i>openmode mode</i> flags, which can be used to move-construct a <i>StreamType</i> object.</dd> 
<dt>o</dt> 
<dd><b>static StreamType factory&lt;StreamType&gt;(int errnoValue,</b> <b>std::string const &amp;name,</b> <b>std::ios::openmode mode)</b>: <br/> Returns an open <i>StreamType&gt;</i> stream object, created using the <i>openmode mode</i> flags, which can be used to move-construct a <i>StreamType</i> object. If constructing the stream object fails, then the thrown <b>FBB::Exception</b> assigns <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static StreamType factory&lt;StreamType&gt;(std::string const &amp;name,</b> <b>std::ios::openmode mode1,</b> <b>std::ios::openmode mode2)</b>: <br/> Returns an open <i>StreamType&gt;</i> stream object. the stream is initially opened using <i>mode1</i>. If that fails, <i>mode2</i> is used. If both ways to open the stream fail, then an <i>Exception</i> is thrown. The returned stream can be used to move-construct a <i>StreamType</i> object. This member can be used to open an <i>std::fstream</i> which may or may not yet exist for both reading and writing. E.g., <pre>    auto out{ Exception::factory&lt;fstream&gt;(&quot;/tmp/out&quot;,
                ios::in | ios::out,
                ios::in | ios::out | ios::trunc) };
            </pre> If <i>/tmp/out</i> already exists, then <i>ios::in | ios::out</i> should succeed. If it doesn’t, then it’s created empty for reading and writing, using <i>ios::in | ios::out | ios::trunc</i>.</dd> 
<dt>o</dt> 
<dd><b>static StreamType factory&lt;StreamType&gt;(int errnoValue,</b> <b>std::string const &amp;name,</b> <b>std::ios::openmode mode1,</b> <b>std::ios::openmode mode2)</b>: <br/> Returns an open <i>StreamType&gt;</i> stream object. the stream is initially opened using <i>mode1</i>. If that fails, <i>mode2</i> is used. If both ways to open the stream fail, then an <i>Exception</i> is thrown, assigning <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static void open(int errnoValue, StreamType &amp;stream,</b> <b>std::string const &amp;name, std::ios::openmode mode)</b>: <br/> Opens the stream object, using its <i>open</i> member, passing <i>mode</i> to <i>open</i>. If opening the stream fails, then the thrown <b>FBB::Exception</b> assigns <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static void open(StreamType &amp;stream, std::string const &amp;name)</b>: <br/> Opens the stream object, using its default <i>open</i> member.</dd> 
<dt>o</dt> 
<dd><b>static void open(int errnoValue,</b> <b>StreamType &amp;stream, std::string const &amp;name)</b>: <br/> Opens the stream object, using its default <i>open</i> member. If opening the stream fails, then the thrown <b>FBB::Exception</b> assigns <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static void open(StreamType &amp;stream, std::string const &amp;name,</b> <b>std::ios::openmode mode)</b>: <br/> Opens the stream object, using its <i>open</i> member, passing <i>mode</i> to <i>open</i>.</dd> 
<dt>o</dt> 
<dd><b>static void open(int errnoValue, StreamType &amp;stream,</b> <b>std::string const &amp;name, std::ios::openmode mode)</b>: <br/> Opens the stream object, using its <i>open</i> member, passing <i>mode</i> to <i>open</i>. If opening the stream fails, then the thrown <b>FBB::Exception</b> assigns <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static void open(StreamType &amp;stream, std::string const &amp;name,</b> <b>std::ios::openmode mode1,</b> <b>std::ios::openmode mode2)</b>: <br/> Opens the stream object, using its <i>open</i> member, , initially passing <i>mode1</i> to <i>open</i>. If that fails, <i>mode2</i> is used. If both ways to open the stream fail, then an <i>Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>static void open(int errnoValue, StreamType &amp;stream,</b> <b>std::string const &amp;name, std::ios::openmode mode1,</b> <b>std::ios::openmode mode2)</b>: <br/> Opens the stream object, using its <i>open</i> member, initially passing <i>mode1</i> to <i>open</i>. If that fails, <i>mode2</i> is used. If both ways to open the stream fail, then an <i>Exception</i> is thrown, assigning <i>errnoValue</i> to <i>FBB::g_errno</i>.</dd> 
<dt>o</dt> 
<dd><b>static size_t protection(std::string const &amp;path, size_t protect,</b> <b>Protection type = EQUAL)</b>: <br/> Returns the protection bits (cf. <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) of <i>path</i>. The <i>protect</i> parameter is used to specify the requested protection bits. This value is usually specified as an octal value. If the specified value exceeds 0777 an exception is thrown. The third parameter is only used in combination with already existing files. If specified as <i>ANY</i> the file’s actual permission bits are not compared with <i>protect</i>; if specified as <i>EQUAL</i> the file’s permission bits must be identical to <i>protect</i>, or an exception is thrown. If <i>path</i> does not yet exist a file <i>path</i> with permission <i>protect</i> is created. This member returns <i>path</i>’s permission bits.</dd> 
 
<dd>If <i>path</i> is created by <i>protection</i>, then opening a stream for <i>path</i> does not change <i>path</i>’s protection.  </dd>
</dl> <h2>MANIPULATOR</h2>
<p>The following manipulator (which is <i>not</i> part of the <b>FBB::Exception</b>, class, but <i>is</i> defined in the <b>FBB</b> namespace) can be inserted into the <b>FBB::Exception</b> object:</p>
<dl> 
<dt>o</dt> 
<dd><b>FBB::errnodescr</b>: <br/> The descriptive text associated with the current <i>errno</i> value is inserted into the <b>FBB::Exception</b> object (it can also be used to insert the descriptive text in a <i>std::ostream</i> object). No text is inserted if <i>errno</i> equals zero. This manipulator is thread-safe (but <i>errno</i> may be modified when <i>errno</i> holds an invalid value).  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    if (exceptionalCondition)
        throw FBB::Exception{ 1 } &lt;&lt; &quot;Exceptional condition occurred&quot;;
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/exception</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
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
