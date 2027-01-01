---
title: "memorybuf(3)"
name: "memorybuf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memorybuf/"
description: "FBB::MemoryBuf – streambuf interfacing to memory segments"
---

<p>FBB::MemoryBuf – streambuf interfacing to memory segments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/memorybuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>MemoryBuf</b> implements a specialization of the <b>std::streambuf</b> class, allowing stream classes (<i>std::iostream, FBB::MemoryStream</i>) to perform I/O operations on memory segmnts (cf. <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)).</p>
<p><b>FBB::MemoryBuf</b> povides the <i>streambufs</i> of <i>FBB::MemoryStream</i> objects using a <b>FBB::MemoryBridge</b> object interfacing to the shared memory blocks read/written by a <b>FBB::MemoryBuf</b> object.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b>.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MemoryBuf()</b>: <br/> The default constructor defines a stub <b>MemoryBuf</b> object that cannot immediately be used to access memory segments. In practice usable <i>FBB::MemoryBuf</i> objects are constructed by one of the following constructors.</dd> 
<dt>o</dt> 
<dd><b>MemoryBuf(std::string const &amp;bufSize, [bool erase = false,]</b> <b>std::ios::openmode openMode = std::ios::in | std::ios::out,</b> <b>size_t access = 0600)</b>: <br/> Constructs a <b>MemoryBuf</b> object. Its default capacity is specified by <i>bufSize</i> (cf. section <i>BUFSIZE</i>), using memory segment(s) containing the stream’s bytes.</dd> 
 
<dd>The access rights of the data stored in <b>MemoryStream</b> objects are defined by the <i>access</i> parameter, interpreted as an octal value, using the specifications used by (<b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)).</dd> 
 
<dd>The <i>erase</i> parameter is used to specify what happens to the memory segments once the <b>MemoryBuf</b> object goes out of scope. When omitted or specified as <i>false</i> the allocated memory segments are not erased from memory when the object goes out of scope (and can be reaccessed until the computer is rebooted) using the memory object’s <i>ID</i> (see the next constructor). When specified as <i>true</i> the memory segments are erased from memory when the object goes out of scope.</dd> 
 
<dd>If construction fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>MemoryBuf(int id, [bool erase,]</b> <b>std::ios::openmode openMode = std::ios::in | std::ios::out)</b>: <br/> This constructor connects to a memory segment having ID <i>id</i>.</dd> 
 
<dd>The <i>erase</i> parameter is used as it is used by the previous constructor.</dd> 
 
<dd>Specifying the <i>ios::trunc</i> flag (or a comparable flag, like merely <i>ios::out</i>) immediately clears the current content of the memory segments.</dd> 
 
<dd>An <i>FBB::Exception</i> is thrown if construction fails (e.g., no memory segment having ID <i>id</i> exists),  </dd>
</dl>
<p>The move constructor and the move assignment operator are available, the copy constructor and copy assignment operator are not available.</p> <h2>BUFSIZE</h2>
<p>The <i>bufSize</i> parameter required by the second <b>MemoryStream</b> constructor and the <i>open</i> member (see below) specifies the default number nummber of shared memory memory blocks and their sizes. The size of the memory blocks is specified as <i>k, M</i> or <i>G</i>, indicating block sizes in kilo-, Mega- and GigaBytes. Before those letters the default number of blocks is specified. E.g., <i>&quot;100M&quot;</i>. Internally the number of kiloBytes is converted to `pages’, using the system’s page size, which is commonly equal to 4 kB (so when specifying <i>&quot;5k&quot;</i> then the stream prepares for two shared data segments, each having a capacity of 4 kB. The number of MegaBytes is used as specified, and when specifying <i>GB</i> the data segments are .5 GB.</p>
<p>The number of shared data segments is aotomatically enlarged when the current capacity is exceeded, and the potentially available data segments are initially not allocated: they’re allocated once information is written into their areas.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available.</p>
<dl> 
<dt>o</dt> 
<dd><b>int id() const</b>: <br/> The ID of the memory segments is returned.</dd> 
<dt>o</dt> 
<dd><b>void info(std::ostream &amp;out)</b>: <br/> Information about the <i>MemoryBridge</i> is inserted into <i>out</i>: the IDs of the memory data blocks, their sizes, the current maximum number of memory data blocks, the number of bytes that can be read from the memory segments, and its actual storage capacity.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize maxEnd() const</b>: <br/> When using a <b>MemoryBuf</b> object the offset just beyond thecurrent maximum offset is returned. E.g., if a <b>MemoryBuf</b> object is configured with 5 data blocks of 1 MB each, then <i>maxEnd</i> returns 5 * 1024 * 1024. When the object extends its number of data blocks <i>maxEnd</i> returns the corresponding new value.</dd> 
<dt>o</dt> 
<dd><b>void setErase(bool erase)</b>: <br/> This member is used to change the <i>erase</i> setting of a <b>MemoryBuf</b> object. It can be used by, e.g., forking programs where the program constructs a <b>MemoryBuf</b> object specifying <i>erase == false</i>, but whose memory segments should be erased when the parent process ends but not also when the child process ends. This is accomplished by calling <i>setErase(true)</i> in the parent process.</dd> 
<dt>o</dt> 
<dd><b>void truncate(std::streamsize size)</b>: <br/> This member can be used to reduce or enlarge the available memory size of a <b>MemoryBuf</b> object to <i>size</i>. If it’s reduced then the memory segements’ data bytes from <i>size</i> to its original size are set to 0: newly allocated memory segments are always initialized to 0 byte values.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize writtenUntil() const</b>: <br/> Returns the highest ever byte-offset where a value was written.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the <b>memorystream</b>(3bobcat) man page.</p> <h2>FILES</h2>
<p><i>bobcat/memorybuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b>memorybridge</b>(3bobcat), <b>memoryreadme</b>(7bobcat), <b>memorystream</b>(3bobcat), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2),</p> <h2>BUGS</h2>
<p>Note that by default exceptions thrown from within a <b>std::stream</b> object are caught by the stream object, setting its <i>ios::failbit</i> flag. To allow exceptions to leave a stream object, its <i>exceptions</i> member can be called, e.g., using:</p>
<pre>    myStream.exceptions(ios::failbit | ios::badbit | ios::eofbit);
        </pre>
 <h2>BOBCAT PROJECT FILES</h2>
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
