---
title: "iostream(3)"
name: "iostream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iostream/"
description: "FBB::IOStream – Combines std::istream and std::ostream features"
---

<p>FBB::IOStream – Combines std::istream and std::ostream features</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/iostream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class combines the features of the <b>std::istream</b> and <b>std::ostream</b> classes. The <b>std::istream</b> and <b>std::ostream</b> may be physically different streams. <b>FBB:IOStream</b> objects may, e.g., be associated with streams wrapped around <i>pipes</i> (see, e.g., <b>FBB::IfdStream</b> and <b>FBB::OFdStream</b>), to construct bi-directional pipes.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::IOBuf</b> (private inheritance), <br/> <b>std::istream</b>, <br/> <b>std::ostream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IOStream()</b>: <br/> The default constructor constructs an empty <b>FBB::IOStream</b> objects. It should not be used before its <i>open</i> member (see below) was called.</dd> 
<dt>o</dt> 
<dd><b>IOStream(std::istream &amp;in, std::ostream &amp;out)</b>: <br/> This constructor associates the <b>IOStream</b> object with a <i>std::istream</i> and a <i>std::ostream</i>. All output operations will be passed on to the <i>std::ostream</i>, all input operations to the <i>std::istream</i>. The streams passed to <i>IOStream</i> should outlive the <b>IOStream</b> object. This constructor performs the actions of the default constructor and then calls the <i>IOStream::open</i> member  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std::istream</i> and <i>std::ostream</i> are available, as <b>FBB::IOStream</b> inherits from these classes. Furthermore, when switching between <i>std::istream</i> and <i>std::ostream</i> operations, no intermediate <i>seekg()</i> or <i>seekp()</i> operation will normally be required, since the base classes will normally be associated with physically different streams.</p>
<dl> 
<dt>o</dt> 
<dd><b>void open(std::istream &amp;in, std::ostream &amp;out)</b>: <br/> This member (re)associates the <b>IOStream</b> object with a <i>std::istream</i> and a <i>std::ostream</i>. All output operations will be passed on to the <i>std::ostream</i>, all input operations to the <i>std::istream</i>. The streams passed to <i>IOStream()</i> should outlive the <b>IOStream</b> object. If this member is called for an <b>IOStream</b> object already associated with an <i>std::ostream</i> object, the already associated <i>std::ostream</i> object is flushed before setting up the new association.</dd> 
<dt>o</dt> 
<dd><b>void clear()</b>: <br/> This member clears the error states of the associated <i>std::istream</i> and <i>std::ostream</i> objects.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the example provided with <b><a href="/docs/linux/man/3-process/">process</a></b>(3bobcat).</p> <h2>FILES</h2>
<p><i>bobcat/iostream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>ifdstream</b>(3bobcat), <b>iobuf</b>(3bobcat), <b>ofdstream</b>(3bobcat), <b><a href="/docs/linux/man/3-process/">process</a></b>(3bobcat)</p> <h2>BUGS</h2>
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
