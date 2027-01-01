---
title: "onekey(3)"
name: "onekey"
section: "3"
letter: "o"
url: "/docs/linux/man/3-onekey/"
description: "FBB::OneKey – Single keystroke input, not requiring `Return’"
---

<p>FBB::OneKey – Single keystroke input, not requiring `Return’</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/onekey&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>OneKey</b> objects may be used to realize `direct keyboard input’: a pressed key becomes available without the need for pressing <i>Enter</i>. The characters are obtained from the standard input stream. Direct key entry remains in effect for as long as the <b>OneKey</b> object exists. Once the object is destroyed the standard input stream will return to its default mode of operation, in which input is `confirmed’ by a newline character.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATION</h2>
<p>The <b>OneKey::Mode</b> enumeration is used to control echoing of returned characters. It has two values:</p>
<dl> 
<dt>o</dt> 
<dd><b>OFF</b>: returned characters are <i>not</i> echoed to the standard output stream;</dd> 
<dt>o</dt> 
<dd><b>ON</b>: returned characters <i>are</i> echoed to the standard output stream.</dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>OneKey(OneKey::Mode state = OneKey::OFF)</b>: <br/> This constructor initializes the <b>OneKey</b> input object. By default, entered characters are not echoed. By constructing the object with the <b>OneKey::ON</b> argument, entered characters are echoed to the standard output stream.</dd> 
 
<dd>This construct throws an <i>Exception</i> exception if it not properly complete. The constructor may fail for the following reasons:</dd> 
<dt>o</dt> 
<dd>the standard input stream is not a tty (e.g., when the standard input stream is redirected to a file);</dd> 
<dt>o</dt> 
<dd>the current state of the standard input stream can’t be determined;</dd> 
<dt>o</dt> 
<dd>the standard input stream’s state can’t be changed to the `direct keyboard input’ mode.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>int get() const</b>: <br/> Returns the next character from the standard input stream, without the need for pressing <i>Enter</i>.</dd> 
<dt>o</dt> 
<dd><b>void setEcho(OneKey::Mode state)</b>: <br/> Changes the echo-state of the <b>OneKey</b> object. The argument may be either <b>OneKey::ON</b> or <b>OneKey::OFF</b>.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>/*
                              driver.cc
*/
#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/onekey&gt;
using namespace std;
using namespace FBB;
int main()
{
    try
    {
        OneKey onekey;
        cout &lt;&lt; &quot;Usage: 1: next chars are echoed, 0: no echo, q: quits\n&quot;;
        while (true)
        {
            char c;
            cout &lt;&lt; &quot;ready...\n&quot;;
            cout &lt;&lt; &quot;Got character ’&quot; &lt;&lt; (c = onekey.get()) &lt;&lt; &quot;’\n&quot;;
            switch (c)
            {
                case ’1’:
                    onekey.setEcho(OneKey::ON);
                break;
                case ’0’:
                    onekey.setEcho(OneKey::OFF);
                break;
                case ’q’:
                return 0;
            }
        }
    }
    catch (exception const &amp;e)
    {
        cout &lt;&lt; e.what() &lt;&lt; endl;
        return 1;
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/onekey</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>tty</b>(3bobcat)</p> <h2>BUGS</h2>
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
