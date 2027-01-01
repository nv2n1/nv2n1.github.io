---
title: "tty(3)"
name: "tty"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tty/"
description: "FBB::Tty – Controls echoing of characters entered at the terminal"
---

<p>FBB::Tty – Controls echoing of characters entered at the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/tty&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>Tty</b>(3bobcat) objects can be used to control the echoing of characters entered at the terminal (usually at <i>/dev/tty</i>). Directly reading from <i>/dev/tty</i> allows programs to read information (e.g., passwords or pass phrases) even if the standard input stream is redirected to a file. Unless redirected, <i>std::cin</i> is connected to <i>/dev/tty</i>.</p>
<p><b>Tty</b>(3bobcat) objects may be used as stand-alone objects or (usually anonymous) <b>Tty</b>(3bobcat) objects may be inserted into or extracted from streams. When inserting or extracting objects the involved streams are not affected; only the echoing of characters entered at <i>/dev/tty</i> is manipulated.</p>
<p><b>Tty</b>(3bobcat)’s destructor does not reset the echo-state of <i>/dev/tty</i> to its original value. If that is required a <b>Tty</b>(3bobcat) object must be created first, calling its <b>echo(Tty::RESET)</b> member at the appropriate time.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUM</h2>
<p>The <i>enum EchoType</i> requests the type of echo-handling:</p>
<dl> 
<dt>o</dt> 
<dd><b>RESET</b> is used to reset <i>/dev/tty</i>’s state to the actual state when a <b>Tty</b>(3bobcat) object was constructed</dd> 
<dt>o</dt> 
<dd><b>ON</b> is used to activate echoing of characters entered at <i>/dev/tty</i>.</dd> 
<dt>o</dt> 
<dd><b>OFF</b> is used to suppress echoing of characters entered at <i>/dev/tty</i>.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Tty()</b>: <br/> The current state of <i>/dev/tty</i> is saved.</dd> 
<dt>o</dt> 
<dd><b>Tty(EchoType type)</b>: <br/> The current state of <i>/dev/tty</i> is saved, and the object’s member <i>echo(type)</i> is called.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::istream &amp;operator&gt;&gt;(std::istream &amp;in, Tty const &amp;tty)</b>: <br/> The extraction operator does not affect <i>in</i>, but <i>/dev/tty</i>’s state is set according to the way the <i>tty</i> object was constructed.</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, Tty const &amp;tty)</b>: <br/> The insertion operator does not affect <i>out</i>, but <i>/dev/tty</i>’s state is set according to the way the <i>tty</i> object was constructed.  </dd>
</dl> <h2>MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>echo(EchoType type)</b>: <br/> <i>/Dev/tty</i>’s state is set according to the <i>EchoType</i> value that is passed to this member.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/tty&gt;
using namespace std;
using namespace FBB;
int main()
{
    cout &lt;&lt; &quot;Enter some text (not echoed): &quot; &lt;&lt; Tty(Tty::OFF);
    string line;
    getline(cin, line);
    cout &lt;&lt; &quot;\n&quot;
            &quot;You entered: `&quot; &lt;&lt; line &lt;&lt; &quot;’\n&quot;;
    cout &lt;&lt; &quot;Enter some text (echoed): &quot;;
    getline(cin &gt;&gt; Tty(Tty::ON), line);
    cout &lt;&lt; &quot;You entered: `&quot; &lt;&lt; line &lt;&lt; &quot;’\n&quot;;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/tty</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>onekey</b>(3bobcat)</p> <h2>BUGS</h2>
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
