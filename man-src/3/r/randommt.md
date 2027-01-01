---
title: "randommt(3)"
name: "randommt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-randommt/"
description: "FBB::RandomMT – Class template generating random numbers"
---

<p>FBB::RandomMT – Class template generating random numbers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/randommt&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The class template <i>RandomMT</i> uses the <i>std::mt19937</i> Mercenne Twister to produce random numbers. The class template has one template type parameter, which can be any integral or floating point type. By default <i>size_t</i>-valued random numbers are generated.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>RandomMT&lt;typename Type = size_t&gt;::RandomMT(Type minimum,</b> <b>Type maximum, size_t mtSeed)</b>: <br/> The <i>Type</i> template type parameter can be any integral or floating point type. If not specified <i>size_t</i> is used. The parameters <i>minimum</i> and <i>maximum</i> define the range of the generated random values. <i>minimum</i> must be less or equal to <i>maximum</i>, or an exception is thrown. The <i>mtSeed</i> parameter is used to initialize (seed) the <i>mt19937</i> Mercenne Twister.  </dd>
</dl>
<p>The default copy and move constructors and assignment operators are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Type operator()()</b>: <br/> The function call operator returns the next random value.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/randommt&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
try
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;arg[1]: minimum value, arg[2]: maximum value,\n&quot;
                &quot;arg[3]: (optional) seed (or time(0))\n&quot;;
        return 0;
    }
    // specify, e.g., RandomMt&lt;double&gt; to generate random double values
    RandomMT&lt;&gt; rmt( stoull(argv[1]), stoull(argv[2]),
                  argc &gt;= 4 ? stoull(argv[3]) : time(0) );
    while (true)
    {
        cout &lt;&lt; rmt() &lt;&lt; &quot;\n&quot;
                &quot;Enter: next&quot;;
        cin.ignore(1000, ’\n’);
    }
}
catch (exception const &amp;exc)
{
    cerr &lt;&lt; exc.what() &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/randommt</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>irandstream</b>(3bobcat), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b>randbuf</b>(3bobcat), <b><a href="/docs/linux/man/3-srand/">srand</a></b>(3)</p> <h2>BUGS</h2>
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
