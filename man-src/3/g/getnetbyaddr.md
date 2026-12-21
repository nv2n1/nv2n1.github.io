---

title: "getnetbyaddr(3)"
name: "getnetbyaddr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getnetbyaddr/"
description: "getnetent, getnetbyname, getnetbyaddr, setnetent, endnetent – get network entry"
---

<p>getnetent, getnetbyname, getnetbyaddr, setnetent, endnetent – get network entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
struct netent *getnetent(void);
struct netent *getnetbyname(const char *name);
struct netent *getnetbyaddr(uint32_t net, int type);
void setnetent(int stayopen);
void endnetent(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getnetent</b>() function reads the next entry from the networks database and returns a <i>netent</i> structure containing the broken-out fields from the entry. A connection is opened to the database if necessary.</p>
<p>The <b>getnetbyname</b>() function returns a <i>netent</i> structure for the entry from the database that matches the network <i>name</i>.</p>
<p>The <b>getnetbyaddr</b>() function returns a <i>netent</i> structure for the entry from the database that matches the network number <i>net</i> of type <i>type</i>. The <i>net</i> argument must be in host byte order.</p>
<p>The <b>setnetent</b>() function opens a connection to the database, and sets the next entry to the first entry. If <i>stayopen</i> is nonzero, then the connection to the database will not be closed between calls to one of the <b>getnet*</b>() functions.</p>
<p>The <b>endnetent</b>() function closes the connection to the database.</p>
<p>The <i>netent</i> structure is defined in <i>&lt;netdb.h&gt;</i> as follows:</p>

<pre>struct netent {
    char      *n_name;     /* official network name */
    char     **n_aliases;  /* alias list */
    int        n_addrtype; /* net address type */
    uint32_t   n_net;      /* network number */
}
</pre><p>The members of the <i>netent</i> structure are:</p>
<dl> 
<dt><i>n_name</i></dt> 
<dd>The official name of the network.</dd> 
<dt><i>n_aliases</i></dt> 
<dd>A NULL-terminated list of alternative names for the network.</dd> 
<dt><i>n_addrtype</i></dt> 
<dd>The type of the network number; always <b>AF_INET</b>.</dd> 
<dt><i>n_net</i></dt> 
<dd>The network number in host byte order.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>getnetent</b>(), <b>getnetbyname</b>(), and <b>getnetbyaddr</b>() functions return a pointer to a statically allocated <i>netent</i> structure, or a null pointer if an error occurs or the end of the file is reached.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/networks</i></dt> 
<dd>networks database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getnetent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netent race:netentbuf env locale</td> </tr> <tr> <td>getnetbyname ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netbyname env locale</td> </tr> <tr> <td>getnetbyaddr ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netbyaddr locale</td> </tr> <tr> <td>setnetent (), endnetent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:netent env locale</td> </tr>
</table>
<p>In the above table, <i>netent</i> in <i>race:netent</i> signifies that if any of the functions <b>setnetent</b>(), <b>getnetent</b>(), or <b>endnetent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p>
<p>Before glibc 2.2, the <i>net</i> argument of <b>getnetbyaddr</b>() was of type <i>long</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getnetent_r/">getnetent_r</a></b>(3), <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3), <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3) <br/> RFC 1101</p>
