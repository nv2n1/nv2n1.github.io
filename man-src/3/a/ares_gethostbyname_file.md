---

title: "ares_gethostbyname_file(3)"
name: "ares_gethostbyname_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_gethostbyname_file/"
description: "ares_gethostbyname_file – Lookup a name in the system's hosts file"
---

<p>ares_gethostbyname_file – Lookup a name in the system's hosts file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_gethostbyname_file(ares_channel_t *channel, const char *name,
                            int family, struct hostent **host)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_gethostbyname_file</b> function performs a host lookup by name against the system's hosts file (or equivalent local hostname database). The <i>channel</i> parameter is required, but no asynchronous queries are performed. Instead, the lookup is done via the same mechanism used to perform 'f' lookups (see the <i>lookups</i> options field in <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>). The parameter <i>name</i> gives the hostname as a NUL-terminated C string, and <i>family</i> gives the desired type of address for the resulting host entry.</p>
<p>The return value indicates whether the query succeeded and, if not, how it failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The host lookup completed successfully and <i>host</i> now points to the result (and must be freed with <i><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a>(3)</i>).</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>The hostname <i>name</i> was not found.</dd> 
<dt><b>ARES_EFILE</b></dt> 
<dd>There was a file I/O error while performing the lookup.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd>
</dl>
<p>On successful completion of the query, the pointer pointed to by <i>host</i> points to a <b>struct hostent</b> containing the address of the host returned by the lookup. The user must free the memory pointed to by <i>host</i> when finished with it by calling <i><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a>(3)</i>. If the lookup did not complete successfully, <i>host</i> will be <b>NULL</b>.</p> <h2>AVAILABILITY</h2>
<p>Added in c-ares 1.5.4</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_gethostbyname/">ares_gethostbyname</a></b>(3), <b><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3)</p>
