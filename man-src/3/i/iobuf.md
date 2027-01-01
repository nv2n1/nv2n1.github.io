---
title: "iobuf(3)"
name: "iobuf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iobuf/"
description: "FBB::IOBuf – streambuf allowing input and output operations"
---

<p>FBB::IOBuf – streambuf allowing input and output operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/iobuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a specialization of the <b>std::streambuf</b> class, allowing input operations from and output operations to different files. It is intended to be used in combination with <b>FBB::IOStream</b>, thus allowing all stream-based input and output operations using the same object without the need to use <i>seek</i>-operations. Using an <b>FBB::IOStream</b> object it is, e.g., possible to construct two-way communications using pipes, much like the facilities offered by sockets.</p>
<p>If the streams that will be associated with the <b>IOBuf</b> object support seeking, then the <b>IOBuf</b> will do so to. Seeking might also be available for a single stream (either the <b>std::istream</b> or the <b>std::ostream</b>).</p>
<p>When the <b>IOBuf</b> object goes out of scope, its associated <b>std::ostream</b> object is flushed.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::streambuf</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IOBuf()</b>: <br/> The default constructor results in a <b>IOBuf</b> object that cannot be immediately used. Its member <b>open()</b> must be called first.</dd> 
<dt>o</dt> 
<dd><b>IOBuf(std::istream &amp;in, std::ostream &amp;out)</b>: <br/> This constructor associates the <b>IOBuf</b> object with a <b>std::istream</b> and a <b>std::ostream</b>. All output operations will be passed on to the <b>std::ostream</b>, all input operations to the <b>std::istream</b>. The streams passed to <b>IOBuf()</b> should outlive the <b>IOBuf</b> object.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::streambuf</b> are available, as <b>FBB::IOBuf</b> inherits from these classes.</p>
<dl> 
<dt>o</dt> 
<dd><b>void open(std::istream &amp;in, std::ostream &amp;out)</b>: <br/> This member (re)associates the <b>IOBuf</b> object with a <b>std::istream</b> and a <b>std::ostream</b>. All output operations will be passed on to the <b>std::ostream</b>, all input operations to the <b>std::istream</b>. The streams passed to <b>IOBuf()</b> should outlive the <b>IOBuf</b> object. If this member is called for an <b>IOBuf</b> object already associated with an <b>std::ostream</b> object, the already associated <b>std::ostream</b> object is flushed before setting up the new association.  </dd>
</dl> <h2>VIRTUAL PROTECTED MEMBER FUNCTIONS</h2>
<p>The following <b>std::streambuf</b> member functions should only be called when the <b>FBB::Streambuf</b> object is associated with <b>std::istream</b> and <b>std::ostream</b> objects (i.e., they should not be called between the construction of a default <b>FBB:IOBuf</b> object and a subsequent call of <b>IOBuf::open()</b>):</p>
<p>The members listed in this section implement the tasks of comparably named virtual function in the class’s private interface. This separates the redefinable interface from the user-interface. The class <b>IOStreamBuf</b> can, in accordance with Liskov’s Substitution Principle, be used as a <i>std:streambuf</i>; but it also offers facilities for classes deriving from <b>IOStreamBuf</b>. These facilities are listed here.</p>
<dl> 
<dt>o</dt> 
<dd><b>pos_type pSeekoff(off_type offset, std::ios::seekdir way,</b> <b>std::ios::openmode mode =</b> <b>std::ios::in | std::ios::out)</b>: <br/> With seekable streams, repositions the associated <b>std::istream</b> or <b>std::ostream</b> is repositioned to offset <i>offset</i>, relative to <i>way</i>.</dd> 
<dt>o</dt> 
<dd><b>pos_type pSeekpos(off_type offset, std::ios::openmode mode =</b> <b>std::ios::in | std::ios::out)</b>: <br/> With seekable streams, repositions the associated <b>std::istream</b> or <b>std::ostream</b> is repositioned to offset <i>offset</i>, relative to</dd> 
<dt>o</dt> 
<dd><b>std::streamsize pXsputn(char const *buffer, std::streamsize n)</b>: <br/> This member inserts <i>n</i> characters from <i>buffer</i> into the associated <b>std::ostream</b> stream.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the example provided with <b><a href="/docs/linux/man/3-process/">process</a></b>(3bobcat).</p> <h2>FILES</h2>
<p><i>bobcat/iobuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>iostream</b>(3bobcat), <b><a href="/docs/linux/man/3-process/">process</a></b>(3bobcat)</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>BOBCAT PROJECT FILES</h2>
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
