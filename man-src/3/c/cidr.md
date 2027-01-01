---
title: "cidr(3)"
name: "cidr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cidr/"
description: "FBB::Cidr – Compares IP4 addresses to CIDR specifications"
---

<p>FBB::Cidr – Compares IP4 addresses to CIDR specifications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/cidr&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Objects of the class <i>Cidr</i> can be used for testing whether IP4 Internet addresses belong to address ranges defined by Classless Inter-Domain Routing (CIDR) address block specifications. CIDR blocks are specified as <i>a.b.c.d/m</i> where <i>a.b.c.d</i> are the four octets of a dotted decimal IP4 address specification (e.g., 129.125.14.80) and <i>m</i> is a mask-size (ranging from 0 to 32) defining the number of most significant bits to remain as-is. The CIDR specification 129.125.14.80/16 defines a class B network, with addresses ranging from 129.125.0.0 to 129.125.255.255.</p>
<p>The mask size does not have to be a multiple of 8. E.g., when specifying 129.125.14.80/5 only the most significant 5 bits of the first octed are fixed, resulting in an address range ranging from 128.0.0.0 to 135.255.255.255.</p>
<p>CIDR specifications passed to a <i>Cidr</i> object must be of the form <i>a.b.c.d</i> or <i>a.b.c.d/m</i>. If the mask is not specified a mask-size of 32 is used, effectively defining an address range of only one address. Mask values of 0 are ignored. Mask values of 0 are ignored by <i>Cidr</i> objects.</p>
<p>When specifying CIDRs on a stream, empty lines and comment lines (having a hash-character (#) as their first non-blank character) are ignored. Non-empty lines must start with a CIDR specification, and the <i>Cidr</i> object will ignore all information on a line trailing a CIDR specification.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>Cidr(std::string const &amp;cidrPattern)</b>: <br/> The <i>Cidr</i> object is initialized with a single CIDR specification.</dd> 
<dt>o</dt> 
<dd><b>Cidr(std::istream &amp;cidrStream)</b>: <br/> The <i>Cidr</i> object is initialized with CIDR specifications read from the <i>std::istream cidrStream</i>.  </dd>
</dl>
<p>Default, copy and move constructors and the copy and move assignment operators are available.</p> <h2>MEMBER FUNCTIONS</h2>
<p>The return valuess of the accessors (i.e., the <i>const</i> members) are only defined following a successful match (see below, the <i>match</i> members).</p>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;address() const</b>: <br/> returns the address matching a CIDR.</dd> 
<dt>o</dt> 
<dd><b>std::string cidr() const</b>: <br/> returns the CIDR containing a specified address.</dd> 
<dt>o</dt> 
<dd><b>std::string first() const</b>: <br/> returns the first address of the range of addresses defined by the CIDR specification.</dd> 
<dt>o</dt> 
<dd><b>std::string last() const</b>: <br/> returns the last address of the range of addresses defined by the CIDR specification. Note that <i>first, last</i> do not define an iterator range. The address returned by <i>last</i> still belongs to the CIDR-range.</dd> 
<dt>o</dt> 
<dd><b>bool match(std::istream &amp;in)</b>: <br/> The value <i>true</i> is returned when an IP4 address found in the lines of <i>in</i> belongs to a CIDR range inspected by the <i>Cidr</i> object. The <i>match</i> function returns <i>true</i> at the first matching address. E.g., if a line contains the text <pre>    This is address 1.2.3.4 and this is 5.6.7.8
            </pre> and the CIDR specifications <pre>        5.1.1.1/8
        1.2.1.1/16
            </pre> were provided to the <i>Cidr</i> object, then the object will report a match for <i>5.6.7.8</i>.</dd> 
 
<dd>As soon as a match is found <i>match</i> returns <i>true</i>. If none of the addresses found in the lines of <i>in</i> matches any of the object’s CIDR specifications, <i>false</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>std::string mask() const</b>: <br/> returns the mask used by the <i>CIDR</i> specification.</dd> 
<dt>o</dt> 
<dd><b>bool match(std::string const &amp;line)</b>: <br/> The value <i>true</i> is returned when an IP4 address found in <i>line</i> belongs to a CIDR range inspected by the <i>Cidr</i> object. The <i>match</i> function returns <i>true</i> at the first matching address.</dd> 
 
<dd>If none of the addresses found in <i>line</i> matches any of the object’s CIDR specifications, <i>false</i> is returned.</dd> 
<dt>o</dt> 
<dd><b>void setCidr(std::istream &amp;cidrStream)</b>: <br/> A new set of CIDR specification is loaded into the <i>Cidr</i> object, reading the specifications from <i>cidrStream</i>.</dd> 
<dt>o</dt> 
<dd><b>void setCidr(std::string const &amp;cidrPattern)</b>: <br/> A new CIDR specification is loaded into the <i>Cidr</i> object, using the specification found in <i>cidrPattern</i>. The <i>Cidr</i> object is initialized with a single CIDR specification which must be of the form <i>a.b.c.d</i> or <i>a.b.c.d/m</i>. If the mask is not specified a mask-size of 32 is used, effectively defining an address range of only one address. Mask values of 0 are ignored.</dd> 
<dt>o</dt> 
<dd><b>void swap(Cidr &amp;other)</b>: <br/> The current and <i>other</i> object are swapped.  </dd>
</dl> <h2>STATIC MEMBERS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t dotted2binary(std::string const &amp;dotted)</b>: <br/> Converts &quot;a.b.c.d&quot; to a 32-bits value</dd> 
<dt>o</dt> 
<dd><b>std::string binary2dotted(size_t binary)</b>: <br/> Converts a 32-bits value to a dotted decimal IP4 address  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;fstream&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/exception&gt;
#ifdef BOBCAT
    #include &lt;bobcat/cidr&gt;
#else
    #include &quot;cidr&quot;
#endif
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    enum Spec
    {
        NONE,
        FILE,
        CIN
    };
    Spec spec = CIN;
    ifstream in;
    if (argc &gt; 1)
    {
        Exception::open(in, argv[1]);       // file containing cidr-specs
        spec = FILE;
    }
    while (true)
    {
        string cidrSpec;
        if (spec == CIN)
        {
            cout &lt;&lt; &quot;Specify cidr (empty to quit): &quot;;
            if (!getline(cin, cidrSpec) || cidrSpec.empty())
                break;
        }
        try
        {
            Cidr cidr;
            switch (spec)
            {
                case NONE:
                return 0;
                case FILE:
                    cidr.setCidr(in);
                    spec = NONE;
                break;
                case CIN:
                    cidr.setCidr(cidrSpec);
            }
            while (true)
            {
                cout &lt;&lt; &quot;Specify address to test (empty to &quot; &lt;&lt;
                    (spec == CIN ? &quot;respec. CIDR&quot; : &quot;quit&quot;) &lt;&lt; &quot;): &quot;;
                string address;
                if (!getline(cin, address) || address.empty())
                    break;
                if (!cidr.match(address))
                {
                    cout &lt;&lt; &quot;Address &quot; &lt;&lt; address &lt;&lt; &quot; not in &quot;;
                    if (spec == CIN)
                        cout &lt;&lt; cidrSpec &lt;&lt; ’\n’;
                    else
                        cout &lt;&lt; &quot;specifications in &quot; &lt;&lt; argv[1] &lt;&lt; ’\n’;
                }
                else
                    cout &lt;&lt; &quot;Address &quot; &lt;&lt; address &lt;&lt; &quot; in &quot; &lt;&lt; cidr.cidr() &lt;&lt;
                                                                        &quot;\n&quot;
                        &quot;Lowest address: &quot; &lt;&lt; cidr.first() &lt;&lt; &quot;\n&quot;
                        &quot;Highest address: &quot; &lt;&lt; cidr.last() &lt;&lt; &quot;\n&quot;
                        &quot;CIDR mask: &quot; &lt;&lt; cidr.mask() &lt;&lt; &quot;\n&quot;
                        &quot;Address: &quot; &lt;&lt; cidr.address() &lt;&lt; ’\n’;
            }
        }
        catch (exception const &amp;err)
        {
            cout &lt;&lt; &quot;Oops... &quot; &lt;&lt; err.what() &lt;&lt; &quot;\n&quot;
                    &quot;Try again...\n&quot;;
        }
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/cidr</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7)</p> <h2>BUGS</h2>
<p>Members of <i>Cidr</i> use static data. The current implementation of <i>Cidr</i> is therefore not thread-safe.</p> <h2>BOBCAT PROJECT FILES</h2>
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
