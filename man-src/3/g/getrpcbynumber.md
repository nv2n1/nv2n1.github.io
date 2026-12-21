---

title: "getrpcbynumber(3)"
name: "getrpcbynumber"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrpcbynumber/"
description: "getrpcent, getrpcbyname, getrpcbynumber, setrpcent, endrpcent – get RPC entry"
---

<p>getrpcent, getrpcbyname, getrpcbynumber, setrpcent, endrpcent – get RPC entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;
struct rpcent *getrpcent(void);
struct rpcent *getrpcbyname(const char *name);
struct rpcent *getrpcbynumber(int number);
void setrpcent(int stayopen);
void endrpcent(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getrpcent</b>(), <b>getrpcbyname</b>(), and <b>getrpcbynumber</b>() functions each return a pointer to an object with the following structure containing the broken-out fields of an entry in the RPC program number data base.</p>

<pre>struct rpcent {
    char  *r_name;     /* name of server for this RPC program */
    char **r_aliases;  /* alias list */
    long   r_number;   /* RPC program number */
};
</pre><p>The members of this structure are:</p>
<dl> 
<dt><i>r_name</i></dt> 
<dd>The name of the server for this RPC program.</dd> 
<dt><i>r_aliases</i></dt> 
<dd>A NULL-terminated list of alternate names for the RPC program.</dd> 
<dt><i>r_number</i></dt> 
<dd>The RPC program number for this service.</dd>
</dl>
<p>The <b>getrpcent</b>() function reads the next entry from the database. A connection is opened to the database if necessary.</p>
<p>The <b>setrpcent</b>() function opens a connection to the database, and sets the next entry to the first entry. If <i>stayopen</i> is nonzero, then the connection to the database will not be closed between calls to one of the <b>getrpc*</b>() functions.</p>
<p>The <b>endrpcent</b>() function closes the connection to the database.</p>
<p>The <b>getrpcbyname</b>() and <b>getrpcbynumber</b>() functions sequentially search from the beginning of the file until a matching RPC program name or program number is found, or until end-of-file is encountered.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>getrpcent</b>(), <b>getrpcbyname</b>(), and <b>getrpcbynumber</b>() return a pointer to a statically allocated <i>rpcent</i> structure. NULL is returned on EOF or error.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/rpc</i></dt> 
<dd>RPC program number database.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getrpcent (), getrpcbyname (), getrpcbynumber ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr> <tr> <td>setrpcent (), endrpcent ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>BSD, Solaris.</p> <h2>BUGS</h2>
<p>All information is contained in a static area so it must be copied if it is to be saved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getrpcent_r/">getrpcent_r</a></b>(3), <b><a href="/docs/linux/man/5-rpc/">rpc</a></b>(5), <b><a href="/docs/linux/man/8-rpcinfo/">rpcinfo</a></b>(8), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8)</p>
