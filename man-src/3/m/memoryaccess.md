---
title: "memoryaccess(3)"
name: "memoryaccess"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoryaccess/"
description: "FBB::MemoryAccess – Shared Memory data structure"
---

<p>FBB::MemoryAccess – Shared Memory data structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/memoryaccess&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The class <b>FBB::MemoryAccess</b> manages the access to the shared memory data blocks used by Bobcat’s <i>Memory...</i> classes. It is not normally used directly. Instead, it is a support class used by <b>FBB::MemoryBridge</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<p>There are no publicly available constructors. The static member <i>create</i> (see below) returns a pointer to a <i>MemoryAccess</i> object.</p>
<p>Copy and move constructors and assignment operators are not available.</p>
<p>Note: the <i>MemoryAccess</i> destructor performs no actions. See also the static member <i>create</i> below.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>char *beginPtr() const</b>: <br/> Returns a pointer to the first byte of the memory block (cf. <b>memoryblock</b>(3bobcat)) corresponding to the current offset (cf. member <i>offset()</i>, below).</dd> 
<dt>o</dt> 
<dd><b>size_t blockBegin() const</b>: <br/> Returns the offset of the first byte of the memory block corresponding to the current offset.</dd> 
<dt>o</dt> 
<dd><b>size_t blockEnd() const</b>: <br/> Returns the offset just beyond the last byte of the memory block corresponding to the current offset.</dd> 
<dt>o</dt> 
<dd><b>size_t bufLimits(size_t offset)</b>: <br/> Computes the values returned by <i>blockBegin</i> and <i>blockEnd</i> corresponding to the absolute offset position <i>offset</i>.</dd> 
<dt>o</dt> 
<dd><b>char *endPtr() const</b>: <br/> Returns a pointer to the memory block’s byte corresponding to offset <i>blockEnd()</i>.</dd> 
<dt>o</dt> 
<dd><b>char *endReadPtr(size_t offset) const</b>: <br/> Returns a pointer to the position in the current memory block corresponding to the absolute offset position <i>offset</i>.</dd> 
<dt>o</dt> 
<dd><b>int id() const</b>: <br/> The ID of the memory block (cf. <b>MemoryAccess</b>(3bobcat)) controlling access to the memory data blocks is returned.</dd> 
<dt>o</dt> 
<dd><b>void info(std::ostream &amp;out)</b>: <br/> Information about the <i>MemoryAccess</i> is inserted into <i>out</i>: the IDs of the memory data blocks, their sizes, the current maximum number of memory data blocks, the number of bytes that can be read from the shared memory, and its actual storage capacity.</dd> 
<dt>o</dt> 
<dd><b>void load()</b>: <br/> Loads (makes available) the memory block corresponding to the current <i>offset</i>.</dd> 
<dt>o</dt> 
<dd><b>size_t maxEnd() const</b>: <br/> Returns the absolute offset position corresponding to <i>blockEnd</i> of the current last available memory block. The value returned by this member can be updated to a larger value after calling <i>extend()</i>.</dd> 
<dt>o</dt> 
<dd><b>char *offsetPtr(size_t offset)</b>: <br/> Returns a pointer to the byte of the memory block corresponding to the absolute offset position <i>offset</i>.</dd> 
<dt>o</dt> 
<dd><b>size_t read(char *dest, size_t len, size_t offset)</b>: <br/> Copies at most <i>len</i> bytes from absolute offset position <i>offset</i> of the <i>MemoryAccess’s</i> data to <i>dest</i>, returning the actual number of copied bytes. Reading always stops when reaching the value returned by <i>writtenUntil()</i> (see below).</dd> 
<dt>o</dt> 
<dd><b>bool truncate(std::streamsize offset)</b>: <br/> This member reduces or enlarges the available memory size of a <b>MemoryAccess</b> object to <i>size</i>. If it’s reduced then the shared memory’s data bytes from <i>size</i> to its original size are set to 0: newly allocated shared memory areas are always initialized to 0 byte values.</dd> 
<dt>o</dt> 
<dd><b>size_t write(char *src, std::streamsize len, size_t offset)</b>: <br/> Copies <i>len</i> bytes from <i>src</i> to the <i>MemoryAccess’s</i> data, starting at the absolute offset position <i>offset</i>, returning the actual number of copied bytes. Unless there’s no more physical memory available writing succeeds. If the physical memory is exhausted an exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>size_t writtenUntil() const</b>: <br/> Returns the highest offset of the byte that was ever written to the <i>MemoryAccess</i>.</dd> 
<dt>o</dt> 
<dd><b>void writtenUntil(size_t offset) const</b>: <br/> Updates the value returned by <i>writtenUntil()</i> to <i>offset</i> if <i>offset</i> is larger than that value.  </dd>
</dl> <h2>STATIC MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MemoryAccess *create(std::string const &amp;bufSize, size_t access)</b>: <br/> Returns a pointer to a newly created <b>MemoryAccess</b> object, defined in the computer’s shared memory.</dd> 
 
<dd>Note: the <i>MemoryAccess</i> destructor performs no actions. To erase the <i>MemoryAccess</i> object made available by <i>create</i> the static member <i>drop</i> (described next) should be used.</dd> 
 
<dd>Its default capacity is specified by <i>bufSize</i> (cf. section <i>BUFSIZE</i>).</dd> 
 
<dd>An <i>FBB::Exception</i> is thrown if the shared memory data segment could not be created.</dd> 
<dt>o</dt> 
<dd><b>void drop(MemoryAccess *ptr, bool erase)</b>: <br/> The currently attached shared memory data block and the <i>MemoryAccess</i> shared block are detached. If <i>erase</i> is <i>true</i> then all available shared memory blocks and the shared memory block containing the <i>MemoryAccess</i> pointed to by <i>ptr</i> are destroyed. This member is used by <i>MemoryBridge’s</i> destructor to disconnect its <i>MemoryAccess</i> object. The <i>MemoryAccess</i> destructor performs no actions.</dd> 
<dt>o</dt> 
<dd><b>MemoryAccess *extend(size_t offset, MemoryAccess *ptr)</b>: <br/> Returns a newly allocated <i>MemoryAccess</i> object managing shared data blocks until at least the absolute offset position <i>offset</i>. Following <i>extend</i> the information at <i>ptr</i> can no longer be used. The caller is responsible for destroying the <i>MemoryAccess</i> object pointed to by <i>ptr</i>.</dd> 
<dt>o</dt> 
<dd><b>MemoryAccess *loadID(int id)</b>: <br/> Returns a newly allocated <i>MemoryAccess</i> object managing the shared data blocks of the <i>MemoryAccess</i> object having ID <i>id</i> (cf. <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2)).  </dd>
</dl> <h2>BUFSIZE</h2>
<p>The <i>bufSize</i> parameter required by the second <b>MemoryStream</b> constructor and the <i>open</i> member (see below) specifies the default number nummber of shared memory memory blocks and their sizes. The size of the memory blocks is specified as <i>k, M</i> or <i>G</i>, indicating block sizes in kilo-, Mega- and GigaBytes. Before those letters the default number of blocks is specified. E.g., <i>&quot;100M&quot;</i>. Internally the number of kiloBytes is converted to `pages’, using the system’s page size, which is commonly equal to 4 kB (so when specifying <i>&quot;5k&quot;</i> then the stream prepares for two shared data segments, each having a capacity of 4 kB. The number of MegaBytes is used as specified, and when specifying <i>GB</i> the data segments are .5 GB.</p>
<p>The number of shared data segments is aotomatically enlarged when the current capacity is exceeded, and the potentially available data segments are initially not allocated: they’re allocated once information is written into their areas.</p> <h2>EXAMPLE</h2>
<p>See the <b>memorystream</b>(3bobcat) man page.</p> <h2>FILES</h2>
<p><i>bobcat/memoryaccess</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b>memorybridge</b>(3bobcat), <b>memorybuf</b>(3bobcat), <b>memorystream</b>(3bobcat), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2),</p> <h2>BUGS</h2>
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
