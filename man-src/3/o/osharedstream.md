---
title: "osharedstream(3)"
name: "osharedstream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-osharedstream/"
description: "FBB::OSharedStream – std::ostream operations on shared memory"
---

<p>FBB::OSharedStream – std::ostream operations on shared memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/osharedstream&gt;
Linking option: -lpthread -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class offers the features of the <b>std::ostream</b> class, operating on shared memory.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::OSharedBuf</b> (private inheritance), <br/> <b>std::ostream</b>, <br/> <b>FBB::SharedEnum__</b> (cf. <b>sharedmemory(3bobcat)</b> for a description of this last base class).</p> <h2>SIZEUNIT ENUMERATION</h2>
<p>The <b>enum SizeUnit</b> defines the following symbolic constants:</p>
<dl> 
<dt>o</dt> 
<dd><b>kB</b>, representing 1024 (2**10) bytes of memory;</dd> 
<dt>o</dt> 
<dd><b>MB</b>, representing 1048576 (2**20 bytes of memory;</dd> 
<dt>o</dt> 
<dd><b>GB</b>, representing 1073741824 (2**30) bytes of memory )</dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OSharedStream()</b>: <br/> The default constructor defines a stub a <b>OSharedStream</b> object that cannot immediately be used to access shared memory. To use it, its member <i>open</i> must first be called.</dd> 
<dt>o</dt> 
<dd><b>OSharedStream(size_t maxSize, SizeUnit sizeUnit,</b> <b>std::ios::openmode openMode = std::ios::out,</b> <b>size_t access = 0600)</b>: <br/> This constructor creates an <i>std::ostream</i> that interfaces to a shared memory segment having a capacity of at least <i>maxSize *</i> <i>sizeUnit</i> bytes. By default, the shared memory segment is opened for writing. The shared memory’s access rights are defined by the <i>access</i> parameter, using the well-known (<b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)) way to define the access rights for the owner, the group and others, using octal digits. If construction succeeds the shared memory is ready for use. If construction fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>OSharedBuf(int id, std::ios::openmode openMode = std::ios::out |</b> <b>std::ios::in)</b>: <br/> This constructor creates an <i>std::istream</i> that connects to a shared memory segment having ID <i>id</i>. If construction succeeds the shared memory is ready for use. If construction fails (e.g., no shared memory segment having ID <i>id</i> exists), an <i>FBB::Exception</i> is thrown.  </dd> 
 
<dd>Copy and move constructors (and assignment operators) are not available.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
 
<dd>All members of <i>std::istream</i> and <i>std::ostream</i> and the <i>enum</i> values <i>kB, MB</i>, and <i>GB</i>, defined by <i>FBB::OSharedEnum__</i> are available.</dd> 
<dt>o</dt> 
<dd><b>FBB::SharedCondition attachSharedCondition(std::ios::off_type offset,</b> <b>std::ios::seekdir origin)</b>: <br/> Returns an <b>FBB::SharedCondition</b>(3) object, interfacing to a shared condition variable located at offset <i>offset</i> (relative to <i>origin</i>) in the <i>SharedMemory</i> object to which the <b>OSharedStream</b> object interfaces. This member does not alter the value returned by the stream’s <i>tellp</i> member.</dd> 
 
<dd>An <i>FBB::Exception</i> is thrown if the <i>FBB::SharedCondition</i> object could not be constructed.</dd> 
<dt>o</dt> 
<dd><b>FBB::SharedCondition createSharedCondition()</b>: <br/> Returns an <b>FBB::SharedCondition</b>(3) object, interfacing to a newly created shared condition variable which is created at the current offset of the <i>SharedMemory</i> object to which the <b>OSharedStream</b> object interfaces (or at the first offset of the next physical shared memory data block, cf. <b>sharedcondition</b>(3bobcat)). Creating a <i>SharedCondition</i> object does not alter the value returned by the stream’s <i>tellp</i> member.</dd> 
 
<dd>An <i>FBB::Exception</i> is thrown if the <i>FBB::SharedCondition</i> object could not be constructed.</dd> 
<dt>o</dt> 
<dd><b>int id() const</b>: <br/> The ID of the shared memory segment is returned.</dd> 
<dt>o</dt> 
<dd><b>void kill()</b>: <br/> Without locking the shared memory first, all shared memory is returned to the operating system. The <b>FBB::OSharedStream</b> object is unusable after returning from <i>kill</i>. Other processes that were using the shared memory can continue to do so.</dd> 
<dt>o</dt> 
<dd><b>void memInfo(std::ostream &amp;out, char const *end = &quot;\n&quot;)</b>: <br/> Information about the <i>OSharedMemory</i> object is inserted into the provide <i>ostream</i> object. The IDs of the shared segments, their sizes, the maximum number of shared memory segments, the number of bytes that can be read from the shared memory, and its actual storage capacity, etc., are displayed. Following the information about the shaed memory, <i>end</i> is inserted into <i>out</i>.</dd> 
<dt>o</dt> 
<dd><b>void open(size_t maxSize, SizeUnit sizeUnit,</b> <b>std::ios::openmode openMode = std::ios::out,</b> <b>size_t access = 0600)</b>: <br/> This member creates a shared memory segment having a capacity of at least <i>maxSize * sizeUnit</i> bytes, and connects the shared memory segment to the <b>FBB::OSharedStream</b>. A matching <i>close</i> member does not exist and is not required. By default, the shared memory segment is opened for reading. Different from the open modes used for file streams, creating a shared memory stream with open modes <i>ios::in</i> is OK. In this case the shared memory segment is created and once information has been written to the shared memory by another process it can be read. The shared memory’s access rights are defined by the <i>access</i> parameter, using the well-known (<b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)) way to define the access rights for the owner, the group and others, using octal digits. If opening succeeds the shared memory is ready for use. If opening fails, an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>void open(int id, std::ios::openmode openMode = std::ios::in |</b> <b>std::ios::out)</b>: <br/> This member connects the <b>FBB::OSharedStream</b> object to a shared memory segment having ID <i>id</i>. A matching <i>close</i> member does not exist and is not required. If opening succeeds the shared memory is ready for use. If opening fails (e.g., no shared memory segment having ID <i>id</i> exists), an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>void remove()</b>: <br/> The shared memory is first locked. Next, all shared memory is returned to the operating system. The <b>FBB::OSharedStream</b> object is unusable after returning from <i>remove</i>. Other processes that were using the shared memory can continue to do so.</dd> 
<dt>o</dt> 
<dd><b>bool truncate(std::streamsize offset)</b>: <br/> If <i>offset</i> is not exceeding the value returned by <i>seekp(0,</i> <i>std::ios::end)</i> this latter value is changed to <i>offset</i> and <i>true</i> is returned. Otherwise <i>false</i> is returned, and the value returned by <i>seekp</i> is not altered. If the value returned by <i>tellp</i> exceeded <i>offset</i>, <i>tellp</i>’s return value is reduced to <i>offset</i> as well.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the <b>sharedstream</b>(3bobcat) man page.</p> <h2>FILES</h2>
<p><i>bobcat/osharedstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b>isharedstream</b>(3bobcat), <b>sharedblock</b>(3bobcat), <b>sharedcondition</b>(3bobcat), <b>sharedmemory</b>(3bobcat) <b>sharedmutex</b>(3bobcat), <b>sharedpos</b>(3bobcat), <b>sharedreadme</b>(7bobcat), <b>sharedsegment</b>(3bobcat), <b>sharedstream</b>(3bobcat), <b>sharedbuf</b>(3bobcat)</p> <h2>BUGS</h2>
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
