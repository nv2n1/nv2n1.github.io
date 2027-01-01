---
title: "multibuf(3)"
name: "multibuf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-multibuf/"
description: "FBB::MultiBuf – Selectively writes multiple streams"
---

<p>FBB::MultiBuf – Selectively writes multiple streams</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/multibuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::MultiBuf</b> class is a specialization of <i>std::streambuf</i>. It can be used to write selectively to multiple <i>std::ostreams</i>. Each <i>std::ostream</i> that is associated with a <b>MultiBuf</b> has a mode-tag indicating whether the stream should always be used when information is inserted into the <b>MultiBuf</b>, just once, or not at all.</p>
<p>A <i>std::ostream</i> initialized with the address of a <b>MultiBuf</b> then the constructed <i>std::ostream</i> becomes an output-multiplexer: by inserting information into the <i>std::ostream</i> object all <i>std::ostream</i> objects added to its <b>MultiBuf</b> buffer which have an active mode receive that information.</p>
<p>All active streams passed to a <b>MultiBuf</b> object should outlive the <i>MultiBuf</i> object. It is the responsibility of the <i>MultiBuf</i> user that this requirement is met.</p>
<p><b>MultiBuf</b> objects insert information to their configured <i>std::ostream</i> objects (not directly to those streams’ <i>std::streambuf</i> objects).</p>
<p>No assumptions should be made about the order in which the <i>std::ostream</i> objects that are associated with the <b>MultiBuf</b> objects are visited when information is inserted.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>std::streambuf</i></p> <h2>ENUMERATION</h2>
<p>The <b>MultiBuf::Mode</b> enumeration defines the following values:</p>
<dl> 
<dt>o</dt> 
<dd><b>OFF</b>: <br/> No information is inserted into <i>std::ostreams</i> associated with the mode <i>OFF</i>;</dd> 
<dt>o</dt> 
<dd><b>ON</b>: <br/> Information inserted into the <i>std::ostream</i> using a <i>MultiBuf</i> streambuf is inserted in all <i>std::ostream</i> objects associated with the mode <i>ON</i>;</dd> 
<dt>o</dt> 
<dd><b>ONCE</b>: <br/> Information inserted into the <i>std::ostream</i> using a <i>MultiBuf</i> streambuf is inserted in all <i>std::ostream</i> objects associated with the mode <i>ONCE</i> up through the next <i>std::flush</i>. Following the <i>std::flush</i> insertion the <i>std::ostream’s</i> mode is set to <i>RESET</i>;</dd> 
<dt>o</dt> 
<dd><b>RESET</b>: <br/> No information is inserted into <i>std::ostreams</i> associated with the mode <i>RESET</i>. See also the members <i>reset</i> and <i>setOnce</i> below.  </dd>
</dl> <h2>NESTED CLASS</h2>
<p>The class <b>MultiBuf::Stream</b> is a nested class of <b>MultiBuf</b>. It offers the following public members:</p>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;ostream() const</b>: <br/> This member returns a reference to the <b>Stream</b>’s <i>std::ostream</i>. The returned <i>ostream</i> can be processed independently from the other <i>ostream</i> objects provided to the <i>MultiBuf</i> object. See also the members <i>begin</i> and <i>streamVect</i> below;</dd> 
<dt>o</dt> 
<dd><b>Mode mode() const</b>: <br/> This member returns the <b>Stream</b>’s <b>Mode</b>.  </dd>
</dl> <h2>TYPES</h2>
<p>The following types are defined by the class <b>FBB:MultiBuf</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>StreamVect</b>: <br/> A synonym of <i>std::vector&lt;MultiBuf::Stream&gt;</i>;</dd> 
<dt>o</dt> 
<dd><b>const_iterator</b>: <br/> A synonym of <i>StreamVect::const_iterator</i>.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>MultiBuf()</b>: <br/> A <b>MultiBuf</b> object is initialized without associated <i>std::ostream</i> objects;</dd> 
<dt>o</dt> 
<dd><b>MultiBuf(std::ostream, ...)</b>: <br/> This constructor creates a <b>MultiBuf</b> object associated with one or more <i>std::ostream</i> objects specified as the constructor’s arguments, using <i>Mode ON</i> for all the specified <i>ostream</i> objects;</dd> 
<dt>o</dt> 
<dd><b>MultiBuf(std::ostream, Mode mode, ...)</b>: <br/> This constructor creates a <b>MultiBuf</b> object receiving pairs of arguments. The first element of each pair is a <i>std::ostream</i>, the second element is the <i>std::ostream’s Mode</i>.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <i>std::ostringstream</i> and <i>std::exception</i> are available, as <b>MultiBuf</b> inherits from these classes. However, the <i>std::streambuf’s</i> default <i>seek_off</i> and <i>seek_pos</i> (both returning -1) are used as the streams handled by a <b>MultiBuf</b> object may not all support seek operations.</p>
<dl> 
<dt>o</dt> 
<dd><b>const_iterator begin() const</b>: <br/> A const-iterator to the first <i>Stream</i> object stored in the <b>MultiBuf</b> object is returned;</dd> 
<dt>o</dt> 
<dd><b>void clear()</b>: <br/> The <i>MultiBuf’s StreamVect</i> is cleared;</dd> 
<dt>o</dt> 
<dd><b>const_iterator end() const</b>: <br/> A const-iterator referring just beyond the last <i>Stream</i> object stored in the <i>MultiBuf</i> object is returned;</dd> 
<dt>o</dt> 
<dd><b>void insert(std::ostream &amp;os, Mode mode = ON)</b>: <br/> A <i>Stream</i> object referring to the arguments’ <i>std::ostream</i> object using the specified <b>Mode</b> is added to the current set of <b>Stream</b> objects. Note that <i>insert</i> may be called repeatedly with the same <i>std::ostream</i> arguments;</dd> 
<dt>o</dt> 
<dd><b>void insert(std::vector&lt;stream&gt; const &amp;os)</b>: <br/> This member adds all <b>stream</b> objects stored in the <b>os</b> vector to</dd> 
<dt>o</dt> 
<dd><b>Mode mode() const</b>: <br/> The <i>Mode</i> associated with a <i>Stream</i> object referring to <i>os</i> is returned. If no such <i>Stream</i> object is available <i>Mode</i> <i>OFF</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>bool remove(std::ostream &amp;os)</b>: <br/> The (first) <i>Stream</i> object referring to <i>os</i> is removed from <b>MultiBuf’s StreamVect</b>, and <i>true</i> is returned. If no <i>Stream</i> object refers to <i>os</i> then <i>false</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>bool remove(size_t idx)</b>: <br/> If <i>idx</i> is at least equal to the <i>StreamVect’s</i> size <i>false</i> is returned. Otherwise element <i>idx</i> of the <b>MultiBuf’s StreamVect</b> is removed, and <i>true</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>void reset(Mode mode)</b>: <br/> The <i>Mode</i> values of all <i>Stream</i> objects maintained by the <i>MultiBuf</i> object are set to <i>mode</i>;</dd> 
<dt>o</dt> 
<dd><b>bool reset(ostream &amp;os, Mode mode)</b>: <br/> The <i>Mode</i> of the first <i>Stream</i> object referring to <i>os</i> is set to <i>mode</i> and <i>true</i> is returned. If no such <i>Stream</i> object is available <i>false</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>void void setOnce()</b>: <br/> The <i>Mode RESET</i> values of all <i>Stream</i> objects are changed to <i>Mode ONCE</i>;</dd> 
<dt>o</dt> 
<dd><b>void void setOnce(std::ostream &amp;os)</b>: <br/> The <i>Mode</i> value of the first <i>Stream</i> object referring to <i>os</i> is set to <i>Mode ONCE</i>;</dd> 
<dt>o</dt> 
<dd><b>bool void setOnce(size_t idx)</b>: <br/> If <i>idx</i> is at least equal to the <i>StreamVect’s</i> size <i>false</i> is returned. Otherwise the <i>Mode</i> value of element <i>idx</i> of the <i>StreamVect</i> is set to <i>ONCE</i> and <i>true</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>size_t size() const</b>: <br/> Returns the <i>StreamVect’s</i> size;</dd> 
<dt>o</dt> 
<dd><b>MultiBuf::StreamVect const &amp;streamVect() const</b>: <br/> Returns a const-reference to the <i>MultiBuf’s StreamVect</i>.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;fstream&gt;
#include &lt;bobcat/multibuf&gt;
using namespace std;
using namespace FBB;
int main()
{
    MultiBuf  msb(cout);
    ostream         os(&amp;msb);
    ofstream        out(&quot;out&quot;);
    msb.insert(out, MultiBuf::ONCE);
    os &lt;&lt; &quot;This is on cout and out\n&quot;
          &quot;This is on cout only\n&quot;;
    msb.setOnce();
    os &lt;&lt; &quot;This is on cout and out\n&quot;
          &quot;This is on cout only\n&quot;;
}
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/multibuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
