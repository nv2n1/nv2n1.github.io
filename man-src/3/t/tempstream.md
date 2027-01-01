---
title: "tempstream(3)"
name: "tempstream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tempstream/"
description: "FBB::TempStream – Temporary fstream"
---

<p>FBB::TempStream – Temporary fstream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/tempstream&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::TempStream</b> objects are temporary <i>std::fstreams</i> opened with mode 0600 (user only read+write). The file created by a <i>TempStream</i> object is removed from the file system once the <i>TempStream</i> object goes out of scope.</p>
<p>A <i>TempStream</i> object creates an empty file, and information can immediately be inserted into the <i>TempStream</i> object. To switch between insertion and extraction simply call <i>seekg</i> (for extraction) or <i>seekp</i> (for insertion).</p>
<p><b>TempStream</b> calls <b><a href="/docs/linux/man/3-mkostemp/">mkostemp</a></b>(3) to construct the temporary file, which uses an extension of six characters beyond the base name specified as argument to <b>TempStream’s</b> constructor.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::fstream</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>TempStream(std::string const &amp;base = &quot;/tmp/FBB::TempStream&quot;)</b>: <br/> The constructor initializes the object and creates a file with the given base-name to which six random characters are appended. If the <i>TempStream</i> could not be constructed an <i>FBB::Exception</i> is thrown.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All <b>std::fstream</b> members are available, as <b>FBB::TempStream</b> inherits from this class. In addition, <i>TempStream</i> itself offers</p>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;fileName() const</b>: <br/> The name of the created temporary file.</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;filename() const</b>: <br/> The name of the created temporary file.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;iostream&gt;
    #include &lt;bobcat/tempstream&gt;
    using namespace std;
    using namespace FBB;
    int main()
    {
        TempStream ts(&quot;/tmp/demo&quot;);
        ts &lt;&lt; &quot;Hello world\n&quot;;
        ts.seekg(0);
        string line;
        getline(ts, line);
        cout &lt;&lt; line &lt;&lt; &quot;, removed: &quot; &lt;&lt; ts.fileName() &lt;&lt; ’\n’;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/tempstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-mkostemp/">mkostemp</a></b>(3)</p> <h2>BUGS</h2>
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
