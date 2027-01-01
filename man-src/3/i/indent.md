---
title: "indent(3)"
name: "indent"
section: "3"
letter: "i"
url: "/docs/linux/man/3-indent/"
description: "FBB::Indent – Configurable text indentation"
---

<p>FBB::Indent – Configurable text indentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/indent&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::Indent</b> and its various manipulators offer text-indentation. Text inserted into streams is indented over a fully configurable amount using a set of manipulators and (static) member functions.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>STATIC MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void clear()</b>: <br/> Resets the indentation level to zero. The <b>indent</b> manipulator will have no visible effect after calling this member.</dd> 
<dt>o</dt> 
<dd><b>void dec()</b>: <br/> Reduces the indentation level by the current increment (4 by default). The indentation level is never reduces to a negative value.</dd> 
<dt>o</dt> 
<dd><b>void inc()</b>: <br/> Increments the indentation level by the current increment (4 by default).</dd> 
<dt>o</dt> 
<dd><b>void setInc(size_t inc)</b>: <br/> Defines the increment value used with the <b>dec</b> and <b>inc</b> members.</dd> 
<dt>o</dt> 
<dd><b>void setWidth(size_t width)</b>: <br/> Defines the indentation to a specific value <b>width</b>.  </dd>
</dl> <h2>MANIPULATORS</h2>
<p>The following manipulators (which are <i>not</i> part of the <b>FBB::Indent</b>, class, but <i>are</i> defined in the <b>FBB</b> namespace) can be inserted into the <b>FBB::Indent</b> object:</p>
<dl> 
<dt>o</dt> 
<dd><b>FBB::decindent</b>: <br/> This manipulator will first call <b>Indent::dec</b>. Then <b>FBB::indent</b> is called. The effect will be that the indentation level is reduced just before the indentation is inserted.</dd> 
<dt>o</dt> 
<dd><b>FBB::incindent</b>: <br/> This manipulator will first call <b>Indent::inc</b>. Then <b>FBB::indent</b> is called. The effect will be that the indentation level is incremented just before the indentation is inserted.</dd> 
<dt>o</dt> 
<dd><b>FBB::indent</b>: <br/> This manipulator will insert the currently defined number of indentation blanks into the <i>ostream</i> for which it it called.</dd> 
<dt>o</dt> 
<dd><b>FBB::indentdec</b>: <br/> This manipulator will first call <b>FBB::indent</b>, Then <b>Indent::dec</b> is called. The effect will be that the indentation is inserted first, immediately followed by a reduction of the indentation level.</dd> 
<dt>o</dt> 
<dd><b>FBB::indentinc</b>: <br/> This manipulator will first call <b>FBB::indent</b>, Then <b>Indent::inc</b> is called. The effect will be that the indentation is inserted first, immediately followed by a increment of the indentation level.</dd> 
<dt>o</dt> 
<dd><b>FBB::nlindent</b>: <br/> This manipulator will insert a newline character (<i>\n</i>). Then <b>FBB::indent</b> is called, indenting the next line over the currently defined number of blanks.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    using namespace std;
    using namespace FBB;
    int main()
    {
        cout &lt;&lt; indentinc &lt;&lt; &quot;Not indented&quot; &lt;&lt;
                nlindent &lt;&lt; &quot;Indenting with 4 blanks\n&quot;;
        Indent::clear();
        cout &lt;&lt; &quot;No indentation\n&quot;;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/indent</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
