---

title: "getservbyport(3)"
name: "getservbyport"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getservbyport/"
description: "getservent, getservbyname, getservbyport, setservent, endservent – get service entry"
---

<p>getservent, getservbyname, getservbyport, setservent, endservent – get service entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
struct servent *getservent(void);
struct servent *getservbyname(const char *name, const char *proto);
struct servent *getservbyport(int port, const char *proto);
void setservent(int stayopen);
void endservent(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getservent</b>() function reads the next entry from the services database (see <b><a href="/docs/linux/man/5-services/">services</a></b>(5)) and returns a <i>servent</i> structure containing the broken-out fields from the entry. A connection is opened to the database if necessary.</p>
<p>The <b>getservbyname</b>() function returns a <i>servent</i> structure for the entry from the database that matches the service <i>name</i> using protocol <i>proto</i>. If <i>proto</i> is NULL, any protocol will be matched. A connection is opened to the database if necessary.</p>
<p>The <b>getservbyport</b>() function returns a <i>servent</i> structure for the entry from the database that matches the port <i>port</i> (given in network byte order) using protocol <i>proto</i>. If <i>proto</i> is NULL, any protocol will be matched. A connection is opened to the database if necessary.</p>
<p>The <b>setservent</b>() function opens a connection to the database, and sets the next entry to the first entry. If <i>stayopen</i> is nonzero, then the connection to the database will not be closed between calls to one of the <b>getserv*</b>() functions.</p>
<p>The <b>endservent</b>() function closes the connection to the database.</p>
<p>The <i>servent</i> structure is defined in <i>&lt;netdb.h&gt;</i> as follows:</p>

<pre>struct servent {
    char  *s_name;       /* official service name */
    char **s_aliases;    /* alias list */
    int    s_port;       /* port number */
    char  *s_proto;      /* protocol to use */
}
</pre><p>The members of the <i>servent</i> structure are:</p>
<dl> 
<dt><i>s_name</i></dt> 
<dd>The official name of the service.</dd> 
<dt><i>s_aliases</i></dt> 
<dd>A NULL-terminated list of alternative names for the service.</dd> 
<dt><i>s_port</i></dt> 
<dd>The port number for the service given in network byte order.</dd> 
<dt><i>s_proto</i></dt> 
<dd>The name of the protocol to use with this service.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>getservent</b>(), <b>getservbyname</b>(), and <b>getservbyport</b>() functions return a pointer to a statically allocated <i>servent</i> structure, or NULL if an error occurs or the end of the file is reached.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/services</i></dt> 
<dd>services database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getservent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:servent race:serventbuf locale</td> </tr> <tr> <td>getservbyname ()</td> <td>Thread safety</td> <td>MT-Unsafe race:servbyname locale</td> </tr> <tr> <td>getservbyport ()</td> <td>Thread safety</td> <td>MT-Unsafe race:servbyport locale</td> </tr> <tr> <td>setservent (), endservent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:servent locale</td> </tr>
</table>
<p>In the above table, <i>servent</i> in <i>race:servent</i> signifies that if any of the functions <b>setservent</b>(), <b>getservent</b>(), or <b>endservent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3), <b><a href="/docs/linux/man/3-getservent_r/">getservent_r</a></b>(3), <b><a href="/docs/linux/man/5-services/">services</a></b>(5)</p>
