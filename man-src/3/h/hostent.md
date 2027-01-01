---
title: "hostent(3)"
name: "hostent"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hostent/"
description: "FBB::Hostent – Wrapper around a struct hostent"
---

<p>FBB::Hostent – Wrapper around a <b>struct hostent</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/hostent&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p><b>@CLASS</b> objects are wrappers around <b>hostent</b> structs which may be used by other objects. A <b>struct hostent</b> is defined as follows:</p>
<pre>    struct hostent
    {
        char    *h_name;        // official name of host
        char    **h_aliases;    // alias list
        int     h_addrtype;     // host address type (always AF_INET)
        int     h_length;       // length of address
        char    **h_addr_list;  // list of addresses
    }
        </pre>

<p>The <i>address</i> fields are binary values of the addresses, each address requiring <i>h_length</i> bytes, the last address being equal to 0. The <b>@CLASS</b> objects offer a <b>C++</b>-like interface to this struct.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Hostent(hostent const *hostentPtr)</b>: <br/> This constructor initializes an <b>@CLASS</b> object from an existing <b>hostent</b> struct. Functions like <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) and <b>gethostbyaddress</b>(3) return pointers to <b>hostent</b> structs.  </dd>
</dl>
<p>The default, copy and move constructors (and the copy and move assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t addressLength() const</b>: <br/> This member returns the length of the binary addresses in bytes.</dd> 
<dt>o</dt> 
<dd><b>size_t addressType() const</b>: <br/> This member returns the type of the address. Currently this is always <b>AF_INET</b>.</dd> 
<dt>o</dt> 
<dd><b>char const *alias(size_t index) const</b>: <br/> This member returns alias `<i>index</i>’ of the host. The first alias has <i>index 0</i>. If alias `<i>index</i>’ does not exist, 0 is returned.</dd> 
<dt>o</dt> 
<dd><b>char const * const *beginAlias() const</b>: <br/> This member returns an iterator to the first alias. The hostname itself is not included in the list of aliases.</dd> 
<dt>o</dt> 
<dd><b>char const *binaryAddress(size_t index) const</b>: <br/> This member returns the binary address `<i>index</i>’ of the host. The first address has <i>index 0</i>. If address `<i>index</i>’ does not exist, 0 is returned. The pointer to the binary address points to a series of <b>addressLength()</b> bytes. Note that the returned address is in <i>network</i> <i>byte order</i>. It can be converted to host byte order by the functions described in <b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3).</dd> 
<dt>o</dt> 
<dd><b>std::string dottedDecimalAddress(size_t index) const</b>: <br/> This member returns address `<i>index</i>’ as a dotted decimal address in a string. The first address has <i>index 0</i>. If address `<i>index</i>’ does not exist, an empty string is returned.</dd> 
<dt>o</dt> 
<dd><b>char const * const *endAlias() const</b>: <br/> This member returns an iterator pointing beyond the last alias.</dd> 
<dt>o</dt> 
<dd><b>char const *hostname() const</b>: <br/> This member returns the standard (first) name of the host.</dd> 
<dt>o</dt> 
<dd><b>size_t nAddresses() const</b>: <br/> This member returns the number of addresses that are available. When requesting a particular address, the requested index should be less than the value returned by this member.</dd> 
<dt>o</dt> 
<dd><b>size_t nAliases() const</b>: <br/> This member returns the number of aliases that are available. When requesting a particular alias, the requested index should be less than the value returned by this member.</dd> 
<dt>o</dt> 
<dd><b>void swap(Hostent &amp;other)</b>: <br/> The current <i>Hostent</i> object’s content are swapped with the other object’s content.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;iostream&gt;
    #include &lt;algorithm&gt;
    #include &lt;iterator&gt;
    #include &lt;bobcat/hostent&gt;
    using namespace std;
    using namespace FBB;
    int main(int argc, char **argv)
    {
        Hostent he(gethostbyname(&quot;localhost&quot;));
        cout &lt;&lt; &quot;The local hostname = &quot; &lt;&lt; he.hostname() &lt;&lt; endl;
        cout &lt;&lt; &quot;All aliases: &quot; &lt;&lt; endl;
        copy(he.beginAlias(), he.endAlias(),
                    ostream_iterator&lt;char const *&gt;(cout, &quot;\n&quot;));
        cout &lt;&lt; &quot;Addresses:\n&quot;;
        for (size_t idx = 0; idx &lt; he.nAddresses(); idx++)
            cout &lt;&lt; he.dottedDecimalAddress(idx) &lt;&lt; endl;
    }
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/hostent</i> - defines the class interface</p> <h2>SEE ALSO</h2>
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
