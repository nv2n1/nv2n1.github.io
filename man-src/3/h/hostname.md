---
title: "hostname(3)"
name: "hostname"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hostname/"
description: "FBB::Hostname – Contains name/address info about a host"
---

<p>FBB::Hostname – Contains name/address info about a host</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/hostname&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>FBB::Hostname</b> objects inherit from <i>Hostent</i>, and offers information about a host, like <b>Hostent</b>. Apart from being initialized by a hostname or host address, they can also be initialized by a <b>FBB::InetAddress</b> object. Most of the functionality of an <b>FBB::Hostname</b> object is available through its parent-class <b>FBB::Hostent</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::Hostent</b></p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Hostname()</b>: <br/> The default constructor initializes an empty <b>FBB::Hostname</b> object.</dd> 
<dt>o</dt> 
<dd><b>Hostname((std::string const &amp;host))</b>: <br/> This constructor initializes an <b>FBB::Hostname</b> object from a string representing the name or dotted decimal address of a host. An <b>FBB::Exception</b> object is thrown if the hostname information could not be retrieved.</dd> 
<dt>o</dt> 
<dd><b>Hostname(InetAddress const &amp;inetAddress)</b>: <br/> This constructor initializes an <b>FBB::Hostname</b> object from an <b>InetAddress</b> object. An <b>FBB::Exception</b> object is thrown if the hostname information could not be retrieved.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>All members of <b>FBB::Hostent</b> are available, as <b>FBB::Hostname</b> inherits from this class. There are no additional members.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/hostname&gt;
#include &lt;bobcat/exception&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    while (true)
    {
        cout &lt;&lt; &quot;Enter name or address:\n&quot;;
        string str;
        if (!getline(cin, str))
            return 0;
        if (str == &quot;&quot;)
            break;
        try
        {
            Hostname h(str);
            cout &lt;&lt; &quot;Official name:\n&quot;;
                cout &lt;&lt; h.hostname() &lt;&lt; endl;
            cout &lt;&lt; &quot;Aliases:\n&quot;;
            for (size_t idx = 0; idx &lt; h.nAliases(); idx++)
                cout &lt;&lt; h.alias(idx) &lt;&lt; &quot; &quot;;
            cout &lt;&lt; endl;
            cout &lt;&lt; &quot;Adresses:\n&quot;;
            for (size_t idx = 0; idx &lt; h.nAddresses(); idx++)
                cout &lt;&lt; h.dottedDecimalAddress(idx) &lt;&lt; &quot; &quot;;
            cout &lt;&lt; endl;
        }
        catch (exception const &amp;err)
        {
            cout &lt;&lt; err.what() &lt;&lt; endl;
        }
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/hostname</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>hostent</b>(3bobcat)</p> <h2>BUGS</h2>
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
