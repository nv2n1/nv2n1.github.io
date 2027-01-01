---
title: "irandstream(3)"
name: "irandstream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-irandstream/"
description: "FBB::IRandStream – Istream producing random numbers"
---

<p>FBB::IRandStream – Istream producing random numbers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/irandstream&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::IRandStream</b> objects may be used to extract random numbers in a given range from a stream.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>std::istream</b>, <br/> <b>FBB::RandBuffer</b> (private)</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>IRandStream(int max)</b>: <br/> This <b>FBB::IRandStream()</b> constructor initializes the random generator. The default seed (i.e., 1) for the <b><a href="/docs/linux/man/3-srand/">srand</a></b>(3) function is used, meaning that every new run of the program will generate the same sequence of random values. Another constructor (see below) is provided when this is not considered appropriate. Random values between 1 and <i>max</i> (inclusive) are returned.</dd> 
<dt>o</dt> 
<dd><b>IRandStream(int min, int max)</b>: <br/> This <b>FBB::IRandStream()</b> constructor initializes the random generator. The default seed (i.e., 1) for the <b><a href="/docs/linux/man/3-srand/">srand</a></b>(3) function is used, meaning that every new run of the program will generate the same sequence of random values. Another constructor (see below) is provided when this is not considered appropriate. Random values between <i>min</i> and <i>max</i> (inclusive) are returned.</dd> 
<dt>o</dt> 
<dd><b>IRandStream(int min, int max, size_t seed)</b>: <br/> This <b>FBB::IRandStream()</b> constructor initializes the random generator. The seed is used to initialize the random number generator. To start the random generator at some unpredictable point, <i>time(0)</i> could be used. Random values between <i>min</i> and <i>max</i> (inclusive) are returned.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>INHERITED MEMBERS</h2>
<p>Since the class uses public derivation from <b>std::istream</b>, all members of this class can be used.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/irandstream&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    if (argc == 1)
        cout &lt;&lt; &quot;\n&quot;
                &quot;Showing one random value between 1 and 1000 (inclusive).\n&quot;
                &quot;If you want more values specify the requested number of\n&quot;
                &quot;values as the program’s first argument\n&quot;
                &quot;On repeated calls the same numbers are generated\n\n&quot;;
    IRandStream in(1000);
    for (size_t count = argc == 1? 1 : stoul(argv[1]); count--; )
    {
        size_t random;
        in &gt;&gt; random;
        cout &lt;&lt; random &lt;&lt; endl;
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/irandstream</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>randbuf</b>(3bobcat), <b>randommt</b>(3bobcat)</p> <h2>BUGS</h2>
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
