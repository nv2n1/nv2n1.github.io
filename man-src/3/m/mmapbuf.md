---
title: "mmapbuf(3)"
name: "mmapbuf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mmapbuf/"
description: "FBB::MmapBuf – a std::streambuf using mmap(2) for file I/O"
---

<p>FBB::MmapBuf – a std::streambuf using <a href="/docs/linux/man/2-mmap/">mmap</a>(2) for file I/O</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/mmapbuf&gt;</code></pre><p>Linking option: -lbobcat</p><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) functions map files in the virtual address space of the calling process. Using <i>mmap</i> in <b>C++</b> is doable, but complex. The <b>MmapBuf</b> <i>std::streambuf</i> class embeds the features of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), allowing the use of <b>C++</b>’s streams instead of using the raw <i>mmap</i> calls. the <b>FBB::Mmapbase</b> class defines a <i>std::streambuf</i> which can be used by <i>istream, ostream,</i> and <i>iostream</i> objects.</p>
<p>An <i>std::exception</i> is thrown, and an error message is written to <i>cerr</i> if the details about the specified filename (cf. section <b>CONSTRUCORS</b> cannot be determined, or when <i>mmap</i> or <i>munmap</i> return errors.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MmapBuf()</b>: <br/> The default constructor merely constructs an empty <b>MmapBuf</b> object. To change it to a usable object use move assignment;</dd> 
<dt>o</dt> 
<dd><b>MmapBuf(std::string const &amp;fname,</b> <b>std::ios::openmode openMode,</b> <b>char const *bufSize = 0, mode_t mode = 0644)</b>: <br/> The constructor initializes the <i>MmapBuf</i> object for a file named <i>fname</i>. The <i>openmode</i> can be any combination of the <i>std::ios::openmode</i> values. The required values are usually provided when constructing <i>ImapStream, OmapStream,</i> or <i>IOmapStream</i> objects (cf. section <b>SEE ALSO</b> below).</dd> 
 
<dd>The <i>opnemMode</i> parameter specifies how <i>fname</i> is used. The standard <i>ios::in, ios::out, ios::trunc, ios::app,</i> and <i>ios::ate</i> modes are supported.</dd> 
 
<dd>By default bfMmapBuf uses a mapping buffer size of 10 times the standard page size, (cf. <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), and the member <i>pageSize</i> below). The size of the mapping buffer can also be specified using the <i>bufSize</i> parameter. To specify it use a value followed by <i>K, M,</i> or <i>G</i>, representing, resp. 1024, 1024 * 1024, and 1024 * 1024 * 1024 bytes. The final buffer size is at least equal to the standard page size. When a larger value is specified the used buffer size is set to <i>specified / pageSize * pageSize</i>.</dd>
</dl>
<p>The <i>mode</i> parameter specifies the user/group/other access mode which is used when the file is created by <i>MmapBuf</i>. Its default value specifies read/write access by the user, and read access by others. )</p>
<p>The move constructor and move assignment operator are available. <br/> The copy constructor and copy assignment operator are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::stringstream</b> are available, as <b>FBB::MmapBuf</b> inherits from that class.</p>
<dl> 
<dt>o</dt> 
<dd><b>size_t bufSize() const</b>: <br/> returns the used t(mmap) buffer size;</dd> 
<dt>o</dt> 
<dd><b>size_t fileSize() const</b>: <br/> returns the size of the used file. The size is updated to a larger size when writing beyond the current file size. Once <b>MmapBuf</b> objects cease to exist the used file’s size is modified to the current <i>fileSize</i> value. The size of a file that can only be read is never altered.</dd> 
<dt>o</dt> 
<dd><b>size_t pageSize() const</b>: <br/> returns the smallest page size used by t(mmap).  </dd>
</dl> <h2>EXAMPLE</h2>
<p>An example is provided in bobcat’s source archive and gitlab repository at <i>bobcat/mmapbuf/demo</i>.</p> <h2>FILES</h2>
<p><i>bobcat/mmapbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b>immapstream</b>(3bobcat), <b>iommapstream</b>(3bobcat), <b>ommapstream</b>(3bobcat), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)</p> <h2>BUGS</h2>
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
