---

title: "getprotobynumber(3)"
name: "getprotobynumber"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getprotobynumber/"
description: "getprotoent, getprotobyname, getprotobynumber, setprotoent, endprotoent – get protocol entry"
---

<p>getprotoent, getprotobyname, getprotobynumber, setprotoent, endprotoent – get protocol entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
struct protoent *getprotoent(void);
struct protoent *getprotobyname(const char *name);
struct protoent *getprotobynumber(int proto);
void setprotoent(int stayopen);
void endprotoent(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getprotoent</b>() function reads the next entry from the protocols database (see <b><a href="/docs/linux/man/5-protocols/">protocols</a></b>(5)) and returns a <i>protoent</i> structure containing the broken-out fields from the entry. A connection is opened to the database if necessary.</p>
<p>The <b>getprotobyname</b>() function returns a <i>protoent</i> structure for the entry from the database that matches the protocol name <i>name</i>. A connection is opened to the database if necessary.</p>
<p>The <b>getprotobynumber</b>() function returns a <i>protoent</i> structure for the entry from the database that matches the protocol number <i>number</i>. A connection is opened to the database if necessary.</p>
<p>The <b>setprotoent</b>() function opens a connection to the database, and sets the next entry to the first entry. If <i>stayopen</i> is nonzero, then the connection to the database will not be closed between calls to one of the <b>getproto*</b>() functions.</p>
<p>The <b>endprotoent</b>() function closes the connection to the database.</p>
<p>The <i>protoent</i> structure is defined in <i>&lt;netdb.h&gt;</i> as follows:</p>

<pre>struct protoent {
    char  *p_name;       /* official protocol name */
    char **p_aliases;    /* alias list */
    int    p_proto;      /* protocol number */
}
</pre><p>The members of the <i>protoent</i> structure are:</p>
<dl> 
<dt><i>p_name</i></dt> 
<dd>The official name of the protocol.</dd> 
<dt><i>p_aliases</i></dt> 
<dd>A NULL-terminated list of alternative names for the protocol.</dd> 
<dt><i>p_proto</i></dt> 
<dd>The protocol number.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>getprotoent</b>(), <b>getprotobyname</b>(), and <b>getprotobynumber</b>() functions return a pointer to a statically allocated <i>protoent</i> structure, or a null pointer if an error occurs or the end of the file is reached.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/protocols</i></dt> 
<dd>protocol database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getprotoent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:protoent race:protoentbuf locale</td> </tr> <tr> <td>getprotobyname ()</td> <td>Thread safety</td> <td>MT-Unsafe race:protobyname locale</td> </tr> <tr> <td>getprotobynumber ()</td> <td>Thread safety</td> <td>MT-Unsafe race:protobynumber locale</td> </tr> <tr> <td>setprotoent (), endprotoent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:protoent locale</td> </tr>
</table>
<p>In the above table, <i>protoent</i> in <i>race:protoent</i> signifies that if any of the functions <b>setprotoent</b>(), <b>getprotoent</b>(), or <b>endprotoent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), <b><a href="/docs/linux/man/3-getprotoent_r/">getprotoent_r</a></b>(3), <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3), <b><a href="/docs/linux/man/5-protocols/">protocols</a></b>(5)</p>
