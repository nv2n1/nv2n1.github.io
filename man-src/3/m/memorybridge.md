---
title: "memorybridge(3)"
name: "memorybridge"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memorybridge/"
description: "FBB::MemoryBridge – Memory Segments Data Structure"
---

<p>FBB::MemoryBridge – Memory Segments Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/memorybridge&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The class <b>FBB::MemoryBridge</b> provides the interface to the memory segments used by Bobcat’s <i>Memory...</i> classes. Bobcat’s <i>MemoryBridge</i> class accesses or modifies those segments via <b>FBB::MemoryAccess</b> wrapper class objects. <b>FBB::MemoryAccess</b> objects are normally not directly defined by user programs but only by <b>FBB::MemoryBridge</b> objects, controlling all read and write operations to the shared memory blocks.</p>
<p>Although multiple programs executed in parallel may access the same shared memory <b>FBB::MemoryBridge</b> objects do not offer mutex facilities to prevent those programs from accessing information while it’s being modified. Such mutex facilities could be made available using <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2).</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MemoryBridge()</b>: <br/> The default constructor defines a stub <b>MemoryBridge</b> object that cannot immediately be used to access memory segments. The class’s move-assignment operator can be used to turn it into a usable object.</dd> 
<dt>o</dt> 
<dd><b>MemoryBridge(std::string const &amp;bufSize, bool erase,</b> <b>size_t access = 0600)</b>: <br/> Constructs a <b>MemoryBridge</b> object. Its default capacity is specified by <i>bufSize</i> (cf. section <i>BUFSIZE</i>), using memory segments containing the stream’s bytes.</dd> 
 
<dd>The access rights of the data stored in <b>MemoryStream</b> objects are defined by the <i>access</i> parameter, interpreted as an octal value, using the specifications used by (<b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)).</dd> 
 
<dd>The <i>erase</i> parameter is used to specify what happens to the memory segments once the <b>MemoryBridge</b> object goes out of scope. When specified as <i>false</i> the allocated memory segments are not destroyed when the object goes out of scope (and can be reaccessed until the computer is rebooted) using the memory object’s <i>ID</i> (see the next constructor). When specified as <i>true</i> the memory segments are erased from memory when the object goes out of scope. <br/> If construction fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>MemoryBridge(int id, bool erase)</b>: <br/> This constructor connects to a memory segment having ID <i>id</i>.</dd> 
 
<dd>The <i>erase</i> parameter is used as it is used by the previous constructor.</dd> 
 
<dd>An <i>FBB::Exception</i> is thrown if construction fails (e.g., no memory segment having ID <i>id</i> exists),  </dd>
</dl>
<p>The move constructor and move-assignment operator are available, the copy constructor and copy-assignment operator are not available.</p> <h2>BUFSIZE</h2>
<p>The <i>bufSize</i> parameter required by the second <b>MemoryStream</b> constructor and the <i>open</i> member (see below) specifies the default number nummber of shared memory memory blocks and their sizes. The size of the memory blocks is specified as <i>k, M</i> or <i>G</i>, indicating block sizes in kilo-, Mega- and GigaBytes. Before those letters the default number of blocks is specified. E.g., <i>&quot;100M&quot;</i>. Internally the number of kiloBytes is converted to `pages’, using the system’s page size, which is commonly equal to 4 kB (so when specifying <i>&quot;5k&quot;</i> then the stream prepares for two shared data segments, each having a capacity of 4 kB. The number of MegaBytes is used as specified, and when specifying <i>GB</i> the data segments are .5 GB.</p>
<p>The number of shared data segments is aotomatically enlarged when the current capacity is exceeded, and the potentially available data segments are initially not allocated: they’re allocated once information is written into their areas.</p> <h2>MEMBER FUNCTIONS</h2>
<p>Most of the following members throw exceptions when called from a <b>MemoryBridge</b> object that was initialized by its default constructor.</p>
<dl> 
<dt>o</dt> 
<dd><b>char *beginPtr() const</b>: <br/> Returns a pointer to the first byte of the memory block (cf. <b>memoryblock</b>(3bobcat)) corresponding to the current offset (cf. member <i>offset()</i>, below).</dd> 
<dt>o</dt> 
<dd><b>std::streamsize blockBegin() const</b>: <br/> Returns the offset of the first byte of the memory block corresponding to the current offset.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize blockEnd() const</b>: <br/> Returns the offset just beyond the last byte of the memory block corresponding to the current offset.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize blockSize() const</b>: <br/> Returns the size of the used memory blocks.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize bufLimits()</b>: <br/> Computes the values returned by <i>blockBegin</i> and <i>blockEnd</i> corresponding to the current offset.</dd> 
<dt>o</dt> 
<dd><b>char *endPtr() const</b>: <br/> Returns a pointer to the memory block’s byte corresponding to offset <i>blockEnd()</i>.</dd> 
<dt>o</dt> 
<dd><b>char *endReadPtr() const</b>: <br/> Returns a pointer to the position in the current memory block corresponding to the last written byte in that block.</dd> 
<dt>o</dt> 
<dd><b>void extend()</b>: <br/> Extends the amount of memory blocks so that the current offsets is located in a memory block that’s available when bytes are written into that block.</dd> 
<dt>o</dt> 
<dd><b>int id() const</b>: <br/> The ID of the memory block (cf. <b>MemoryAccess</b>(3bobcat)) controlling access to the memory data blocks is returned.</dd> 
<dt>o</dt> 
<dd><b>void info(std::ostream &amp;out)</b>: <br/> Information about the <i>MemoryBridge</i> is inserted into <i>out</i>: the IDs of the memory data blocks, their sizes, the current maximum number of memory data blocks, the number of bytes that can be read from the memory segments, and its actual storage capacity.</dd> 
<dt>o</dt> 
<dd><b>void load()</b>: <br/> Loads (makes available) the memory block corresponding to the current <i>offset</i>.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize maxEnd() const</b>: <br/> Returns the offset position corresponding to <i>blockEnd</i> of the current last available memory block. The value returned by this member can be updated to a larger value after calling <i>extend()</i>.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize offset() const</b>: <br/> Returns the current absolute offset position.</dd> 
<dt>o</dt> 
<dd><b>void offset(std::streamsize pos) const</b>: <br/> Sets the current absolute offset position to <i>pos</i>.</dd> 
<dt>o</dt> 
<dd><b>char *offsetPtr() const</b>: <br/> Returns a pointer to the byte of the memory block corresponding to the current offset.</dd> 
<dt>o</dt> 
<dd><b>size_t read(char *dest, std::streamsize len)</b>: <br/> Copies at most <i>len</i> bytes from the <i>MemoryBridge’s</i> data to <i>dest</i>, returning the actual number of copied bytes. Reading always stops when reaching the value returned by <i>writtenUntil()</i> (see below).</dd> 
<dt>o</dt> 
<dd><b>void setErase(bool erase)</b>: <br/> This member is used to change the <i>erase</i> setting of a <b>MemoryBridge</b> object. It can be used by, e.g., forking programs where the program constructs a <b>MemoryBridge</b> object specifying <i>erase == false</i>, but whose memory segments should be erased when the parent process ends but not also when the child process ends. This is accomplished by calling <i>setErase(true)</i> in the parent process.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize showmanyc() const</b>: <br/> Returns the number of characters that can be read from the current offset to the offset returned by <i>writtenUntil()</i>.</dd> 
<dt>o</dt> 
<dd><b>void swap(MemoryBridge &amp;other)</b>: <br/> The information of the current <i>MemoryBridge</i> object is swapped with the information of the <i>other</i> object.</dd> 
<dt>o</dt> 
<dd><b>bool truncate(std::streamsize offset)</b>: <br/> This member reduces or enlarges the available memory size of a <b>MemoryBridge</b> object to <i>size</i>. If it’s reduced then the memory segments’ data bytes from <i>size</i> to its original size are set to 0: newly allocated memory sements are always initialized to 0 byte values.</dd> 
<dt>o</dt> 
<dd><b>size_t write(char *src, std::streamsize len)</b>: <br/> Copies <i>len</i> bytes from <i>src</i> to the <i>MemoryBridge’s</i> data, starting at <i>offset</i>, returning the actual number of copied bytes. Unless there’s no more physical memory available writing succeeds. If the physical memory is exhausted an exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>std::streamsize writtenUntil() const</b>: <br/> Returns the highest offset of the byte that was ever written to the <i>MemoryBridge</i>.</dd> 
<dt>o</dt> 
<dd><b>void writtenUntil(std::streamsize offset) const</b>: <br/> Updates the value returned by <i>writtenUntil()</i> to <i>offset</i> if <i>offset</i> is larger than that value.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the <b>memorystream</b>(3bobcat) man page.</p> <h2>FILES</h2>
<p><i>bobcat/memorybridge</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b>memoryaccess</b>(3bobcat), <b>memorybuf</b>(3bobcat), <b>memoryreadme</b>(7bobcat), <b>memorystream</b>(3bobcat),</p> <h2>BUGS</h2>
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
