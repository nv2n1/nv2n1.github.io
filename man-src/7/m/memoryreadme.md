---
title: "memoryreadme(7)"
name: "memoryreadme"
section: "7"
letter: "m"
url: "/docs/linux/man/7-memoryreadme/"
description: "MemoryREADME – Bobcat’s classes accessing memory segments"
---

<p>MemoryREADME – Bobcat’s classes accessing memory segments</p> <h2>DESCRIPTION</h2>
<p>The following classes accessing memory segments are available:</p>
<dl> 
<dt>o</dt> 
<dd><b>MemoryAccess</b>(3bobcat)</dd> 
 
<dd>The class <b>MemoryAccess</b>(3bobcat) defines an object interfacing to a shared memory segment (cf. <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)). If offers functionality to set and retrieve its <i>id</i>, and write and read bytes from its shared memory segment. <b>MemoryAccess</b> objects are used by <b>MemoryBridge</b>(3bobcat) objects keeping track of which segments actually contain the data bytes.</dd> 
 
<dd><b>MemoryAccess</b> objects are used by <b>MemoryBridge</b> and are normally not directly constructed by user programs.</dd> 
<dt>o</dt> 
<dd><b>MemoryBridge</b>(3bobcat)</dd> 
 
<dd>The class <b>MemoryBridge</b> (cf. figure <i>images/sharedsegment1.jpg</i>) interfaces to shared memory using <b>MemoryAccess</b> objects. Its main member function is the static member <i>create</i>, returning a pointer to a newly allocated <i>MemoryMemory</i> object.</dd> 
 
<dd>The member <i>create</i> receives as its input parameters the number of blocks, the size of the segments allocated by <b>MemoryBridge</b>, and the segment’s access mode (as used by, e.g., <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)). It returns a pointer to the allocated <i>MemoryBridge</i>, and its ID (set using a pointer to an <i>int</i>, passed as its first parameter).</dd> 
 
<dd>Although the <b>MemoryBridge</b> class defines an array of a single <b>MemoryAccess</b>(3bobcat) object, in fact it will contain <i>d_nAccesss</i> <b>MemoryAccess</b> objects. The member <i>create</i> first allocates a block of raw memory of the required total size. Next it initializes the first part of this raw, shared memory, using the <i>MemoryBridge</i> constructor and placement new. Next, the remaining amount of raw shared memory is initialized with <i>d_nAccesss - 1</i> <b>MemoryAccess</b> objects, again using placement new (cf. figure <i>images/sharedsegment2.jpg</i> in the source distribution).</dd> 
 
<dd>Following read/write operations the offset is updated accordingly. There’s only one offset, which is used by <i>[IO]?MemoryStream</i> objects when requesting or updating offsets. a <b>MemoryMemory</b> object offers safeguards against inappropriate use. E.g., if no memory has been allocated yet it may thow exceptions. Also, offsets can never exceed the <i>MemoryMemory’s</i> maximum possible offset.</dd> 
<dt>o</dt> 
<dd><b>MemoryBuf</b>(3bobcat)</dd> 
 
<dd>The class <b>MemoryBuf</b> implements a <i>std::streambuf</i> specialization interfacing to a <i>MemoryMemory</i> object. In addition to a default constructor which is an empty stub the class offers constructors which immediately interface to a <i>MemoryBridge</i> object.</dd> 
<dt>o</dt> 
<dd><b>MemoryStream</b>(3bobcat)</dd> 
 
<dd>The <b>MemoryStream</b> class offers stream-facilities operating on shared memory maintained by a <i>MemoryBuf</i> object.  </dd>
</dl>
<p>An overview of currently defined shared memory segments is shown by the command <i>ipcs -ma</i>. To erase a defined shared memory segment the command <i>ipcrm -m &lt;id&gt;</i> can be used, where <i>&lt;id&gt;</i> is the shared memory segment’s ID.</p> <h2>EXAMPLE</h2>
<p>See the <b>memorystream</b>(3bobcat) man page.</p> <h2>FILES</h2>
<p>Images referred to in this man-page are located in the source distribution in <i>bobcat/documents/images</i>, or they can be found in the standard location of documentation files in your distribution (e.g., they are located in <i>/usr/share/doc/libbobcat6/images</i>).</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1), <b><a href="/docs/linux/man/1-ipcrm/">ipcrm</a></b>(1), <b>memoryaccess</b>(3bobcat), <b>memorybridge</b>(3bobcat), <b>memorybuf</b>(3bobcat), <b>memorystream</b>(3bobcat)</p> <h2>BUGS</h2>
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
