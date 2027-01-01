---
title: "stringline(3)"
name: "stringline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringline/"
description: "FBB::StringLine – extracting lines using operator>>"
---

<p>FBB::StringLine – extracting lines using operator&gt;&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/stringline&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The standard <i>operator&gt;&gt;(std::istream &amp;, std::string &amp;)</i> string extracion operator extracts the first `word’ from a stream. In cases where the intent it to extract lines from the stream this operator cannot be used, but <i>getline(std::istream &amp;, std::string &amp;)</i> is usually called.</p>
<p>However, <i>getline</i> is not called by many tools of generic algorithms, like the <i>istream_iterator</i>.</p>
<p>The class (actually: struct) <i>StringLine</i> was simply derived from <i>std::string</i>, and defines its own <i>operator&gt;&gt;</i>, reading the next line from the specified <i>std::istream</i>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>std::string</i></p> <h2>CONSTRUCTORS</h2>
<p><i>StringLine</i> is an empty shell around <i>std::string</i>. It does not explicitly define constructors.</p>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::istream &amp;operator&gt;&gt;(std::istream &amp;in, StringLine &amp;str)</b>: <br/> The extraction operator returns the next line on <i>in</i> in <i>str</i>, calling <i>getline(std::istream &amp;, std::string &amp;)</i>.  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>std::string</b> are available, as <b>FBB::StringLine</b> inherits from these classes.</p> <h2>EXAMPLE</h2>
<p>The following example extracts all lines from <i>std::cin</i> and adds them to the <i>std::vector&lt;std::string&gt; lines</i>:</p>
<pre>#include &lt;iostream&gt;
#include &lt;algorithm&gt;
#include &lt;iterator&gt;
#include &lt;vector&gt;
#include &lt;bobcat/stringline&gt;
using namespace std;
using namespace FBB;
int main()
{
    vector&lt;string&gt; lines;
    copy(
        istream_iterator&lt;StringLine&gt;(cin), istream_iterator&lt;StringLine&gt;(),
        back_inserter(lines)
    );
}
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/stringline</i> - defines the class interface and <i>operator&gt;&gt;</i>.</p>
<p>There are <i>StringLine</i> object files in the Bobcat library, so linking to Bobcat when using <i>StringLine</i> is not necessary.</p> <h2>SEE ALSO</h2>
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
