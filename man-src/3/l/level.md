---

title: "level(3)"
name: "level"
section: "3"
letter: "l"
url: "/docs/linux/man/3-level/"
description: "FBB::level – Manipulator setting the log-level of FBB::Log objects"
---

<p>FBB::level – Manipulator setting the log-level of <b>FBB::Log</b> objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/level&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>An <b>FBB::level</b> object is used to specify insertion `forces’ of information that is inserted into <b>FBB::Log</b> objects. When inserted into <i>Log</i> objects it defines the `force’ of subsequent insertions (or <i>write</i> calls) into those <i>Log</i> objects.</p>
<p>Conversely, <i>Log</i> objects may specify insertion `resistances’ through their <i>setLevel</i> members. If the <i>level’s</i> `force’ is equal to or exceeds the <i>Log</i> object’s `resistance’ then the insertion is performed, otherwise the insertion is ignored. A single insertion statement may contain multiple <i>level</i> calls. If so, then each <i>level</i> call updates the `force’ of insertions following the <i>level</i> call.</p>
<p>By default insertions into <i>Log</i> objects not preceded by <i>level</i> insertions are completed.</p>
<p>When a <i>level</i> object is inserted into another kind of <i>std::ostream</i> object the <i>level</i> object performs no actions.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>level(size_t force)</b>: <br/> This constructor is used in insertion statements, usually inserting it as anonymous object into an <i>FBB::Log</i> object.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>OVERLOADED OPERATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;::operator&lt;&lt;(std::ostream &amp;ostr,</b> <b>FBB::level const &amp;force)</b>: <br/> If the <i>ostr</i> can be downcasted to an <i>FBB::Log</i> object then subsequent insertions are performed if <i>force</i> exceeds the <i>Log</i> object’s `resistance’ as specified by its <i>setLevel</i> member. If <i>ostr</i> does not actually refer to a <i>Log</i> object then <i>ostr</i> is returned without any further action, and <i>ostr</i> handles subsequent insertions in its default way.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;iomanip&gt;
#include &lt;bobcat/log&gt;
#include &lt;bobcat/level&gt;
using namespace std;
using namespace FBB;
int main()
{
//    Log &amp;log = Log::initialize(&quot;&amp;1&quot;); // uses the static Log object
    Log log;                        // explicitly defining a Log object
//    log.open(&quot;/tmp/out&quot;);           // or at once: Log log{ &quot;/tmp/out&quot; }
    log &lt;&lt; &quot;This message is written to cout&quot; &lt;&lt; nl &lt;&lt;
           setw(16) &lt;&lt; ’ ’ &lt;&lt; &quot;occupying multiple lines\n&quot;;
    log.off();
    log &lt;&lt; &quot;This message is not shown\n&quot;;
    log &lt;&lt; &quot;This message is not shown\n&quot;;
    log &lt;&lt; fnl;
    log &lt;&lt; &quot;This message is not shown\n&quot;;
    log.on(2);
    log &lt;&lt; &quot;This message is shown\n&quot;;
    log &lt;&lt; level(0) &lt;&lt; &quot;not shown&quot; &lt;&lt; level(2) &lt;&lt; &quot;shown at level 2\n&quot;;
    log &lt;&lt; level(3) &lt;&lt; &quot;at level(3)&quot; &lt;&lt; level(1) &lt;&lt; &quot;not shown&quot; &lt;&lt; fnl;
    log &lt;&lt; &quot;separate new line\n&quot;;
    log &lt;&lt; level(2) &lt;&lt; &quot;in business again\n&quot;;
    log &lt;&lt; &quot;final line\n&quot;;
    log.str(&quot;ab&quot;);
    log(’a’) &lt;&lt; &quot;hello a!&quot; &lt;&lt; endl;
    log(’b’) &lt;&lt; &quot;hello b!&quot; &lt;&lt; nl &lt;&lt;
                setw(16) &lt;&lt; ’ ’ &lt;&lt; &quot;so far, so good&quot; &lt;&lt; endl;
    log &lt;&lt; &quot;not shown&quot; &lt;&lt; endl;
    log(’c’) &lt;&lt; &quot;not shown\n&quot;;
    log &lt;&lt; &quot;not shown\n&quot;;
    log.setLevel(2);
    log &lt;&lt; level(2) &lt;&lt; &quot;in business again\n&quot;;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/level</i> - defines the class interface.</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-log/">log</a></b>(3bobcat)</p> <h2>BUGS</h2>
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
