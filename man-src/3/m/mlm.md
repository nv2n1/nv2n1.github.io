---
title: "mlm(3)"
name: "mlm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlm/"
description: "FBB::mlm – Manipulator modifying left margins of OFoldStream objects"
---

<p>FBB::mlm – Manipulator modifying left margins of OFoldStream objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ofoldstream&gt; or
#include &lt;bobcat/ofoldbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mlm</i> class implements a manipulator that can be inserted into <i>OFoldStream</i> objects to modify the stream’s left margin by a requested amount. The request cannot result in a negative left margin value. If a negative left margin would be the arithmetic result of the request then left margin 0 will silently be used.</p>
<p>Depending on the tab-setting of the <i>OFoldStream</i> the inserted value represents the number of blank space characters or the number of tab-characters that will be added to the left margin.</p>
<p>The request will be processed at the next newline character or <i>std::flush</i> or <i>std::endl</i> manipulator that is inserted into the stream. If a line is still empty once an <i>mlm</i> object and a <i>flush</i> manipulator are inserted into the stream then the new left margin will be effective at the next word inserted into that line (cf., the example section below)</p>
<p>A <i>bad_cast</i> exception is thrown when the manipulator is inserted into an <i>ostream</i> that is not using a <i>OFoldBuf</i> buffer.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>mlm(int addValue)</b>:  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;modify(std::ostream &amp;out) const</b>: <br/> This member is normally not directly called from user-programs. Instead, it is called by the insertion operator when inserting the <i>mlm</i> manipulator.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;iostream&gt;
    #include &lt;bobcat/ofoldstream&gt;
    using namespace std;
    using namespace FBB;
    int main()
    {
        OFoldStream out(cout, 0, 80);
        out &lt;&lt; &quot;hello world (left margin is 0)&quot; &lt;&lt; mlm(4) &lt;&lt; &quot;\n&quot;
               &quot;this uses a 4 character wide left margin\n&quot; &lt;&lt;
                mlm(-10) &lt;&lt; flush &lt;&lt;
                &quot;left margin -6 changed to 0, active on this line\n&quot;;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/mlm</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>manipulators</b>(3bobcat), <b>lm</b>(3bobcat), <b>ofoldstream</b>(3bobcat)</p> <h2>BUGS</h2>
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
