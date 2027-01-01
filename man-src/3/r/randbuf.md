---
title: "randbuf(3)"
name: "randbuf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-randbuf/"
description: "FBB::RandBuffer – std::streambuf generating random numbers"
---

<p>FBB::RandBuffer – std::streambuf generating random numbers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/randbuf&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB:RandBuffer</b> objects may be used as a <b>std::streambuf</b> of <i>std::istream</i> objects to allow the extraction of random numbers from the stream.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>std::streambuf</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>RandBuf(int min, int max, size_t seed = 1)</b>: <br/> This <b>RandBuf()</b> constructor initializes the random generator. The seed is used to initialize the random number generator.Random values between <i>min</i> and <i>max</i> (inclusive) are returned.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available. `</p> <h2>VIRTUAL MEMBERS</h2>
<dl> 
<dt>o</dt> 
<dd><b>int underflow()</b>: <br/> This function is called by <i>std::istream</i> objects using <b>RandBuf</b>. It produces the next available random number, separating the random numbers by one blanks space. Random values between <i>min</i> and <i>max</i> (inclusive) are returned (see the description of the constructor).  </dd>
</dl> <h2>INHERITED MEMBERS</h2>
<p>Since the class uses public derivation from <b>std::streambuf</b>, all members of this class can be used.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;istream&gt;
#include &lt;bobcat/randbuf&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;expect: nruns min max seed\n&quot;;
        return 1;
    }
    RandBuf rb(stoi(argv[2]), stoi(argv[3]), stoul(argv[4]));
    istream istr(&amp;rb);
    for (unsigned idx = stoul(argv[1]); idx--; )
    {
        int c;
        if (!(istr &gt;&gt; c))
        {
            cout &lt;&lt; &quot;extraction failed\n&quot;;
            break;
        }
        cout &lt;&lt; &quot;next: &quot; &lt;&lt; c &lt;&lt; endl;
    }
    int count = 0;
    while (istr.unget())
        count++;
    cout &lt;&lt; &quot;number of successful unget()-calls: &quot; &lt;&lt; count &lt;&lt; endl;
    istr.clear();
    istr &gt;&gt; count;
    cout &lt;&lt; &quot;and read: &quot; &lt;&lt; count &lt;&lt; endl;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/randbuf</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>irandstream</b>(3bobcat), <b>randommt</b>(3bobcat), <b>std::streambuf</b></p> <h2>BUGS</h2>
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
