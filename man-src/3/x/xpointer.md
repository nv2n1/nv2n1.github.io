---
title: "xpointer(3)"
name: "xpointer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpointer/"
description: "FBB::Xpointer – Sets the location of the X-windows pointer"
---

<p>FBB::Xpointer – Sets the location of the X-windows pointer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/xpointer&gt;</code></pre><p>Linking option: -lbobcat -lX11</p><h2>DESCRIPTION</h2>
<p>This class allows programs running within the X-graphical environment to set and retrieve the X-windows pointer location.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Xpointer()</b>: <br/> The default constructor. Connects to the Display. throws an <b>Exception</b> exception if the display cannot be opened. With multiple <b>Xpointer</b> objects, the connection to the display is opened only once.</dd> 
 
<dd>This constructor throws an <i>Exception</i> exception if it could not connect to the Display.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>bool get(int *x, int *y) const</b>: <br/> Returns in its arguments the currnet pointer coordinates relative to the root-window. On success <i>true</i> is returned; <i>false</i> is returned if the pointer could not be moved.</dd> 
<dt>o</dt> 
<dd><b>bool set(int x, int y) const</b>: <br/> Sets the pointer to a location whose pixel coordinates are given with respect to the root-window. A negative x-coordinate is measured from the right screen-margin of the root window (going left), a negative y-coordinate is measured from the bottom screen-margin of the root window (going up). On success <i>true</i> is returned; <i>false</i> is returned if the pointer could not be moved.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/xpointer&gt;
using namespace FBB;
int main()
try
{
    Xpointer xpointer;
    xpointer.verify();
    if (!xpointer.set(100, 200))
        throw string(&quot;Set pointer failed&quot;);
    int x;
    int y;
    if (!xpointer.get(&amp;x, &amp;y))
        throw string(&quot;Get pointer failed&quot;);
    cout &lt;&lt; &quot;Pointer now at &quot; &lt;&lt; x &lt;&lt; &quot;, &quot; &lt;&lt; y &lt;&lt; ’\n’;
}
catch (string msg)
{
    cout &lt;&lt; msg &lt;&lt; ’\n’;
    return 1;
}
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/xpointer</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
<p>Note that <i>-lX11</i> must be specified as well.</p> <h2>BOBCAT PROJECT FILES</h2>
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
