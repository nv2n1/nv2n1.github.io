---

title: "globus_url_t(3)"
name: "globus_url_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_url_t/"
description: "globus_url_t – Parsed URLs."
---

<p>globus_url_t – Parsed URLs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;globus_url.h&gt;</code></pre><h3>Data Fields</h3><p>char * scheme globus_url_scheme_t scheme_type char * user char * password char * host unsigned short port char * url_path char * dn char * attributes char * scope char * filter char * url_specific_part</p><h2>Detailed Description</h2>
<p>Parsed URLs.</p>
<p>This structure contains the fields which were parsed from an string representation of an URL. There are no methods to access fields of this structure.</p> <h2>Field Documentation</h2> <h3>char* globus_url_t::attributes</h3>
<p>The list of attributes which should be returned from an LDAP search. [ldap]</p> <h3>char* globus_url_t::dn</h3>
<p>The distinguished name for the base of an LDAP search. [ldap]</p> <h3>char* globus_url_t::filter</h3>
<p>The filter to be applied to an LDAP search [ldap]</p> <h3>char* globus_url_t::host</h3>
<p>The host name or IP address of the URL. [ftp, gsiftp, http, https, ldap, x-nexus</p> <h3>char* globus_url_t::password</h3>
<p>The user's password from the URL. [ftp, gsiftp]</p> <h3>unsigned short globus_url_t::port</h3>
<p>The TCP port number of the service providing the URL [ftp, gsiftp, http, https, ldap, x-nexus]</p> <h3>char* globus_url_t::scheme</h3>
<p>A string containing the URL's scheme (http, ftp, etc)</p> <h3><b>globus_url_scheme_t</b> globus_url_t::scheme_type</h3>
<p>An enumerated scheme type. This is derived from the scheme string</p> <h3>char* globus_url_t::scope</h3>
<p>The scope of an LDAP search. [ldap]</p> <h3>char* globus_url_t::url_path</h3>
<p>The path name of the resource on the service providing the URL. [ftp, gsiftp, http, https]</p> <h3>char* globus_url_t::url_specific_part</h3>
<p>An unparsed string containing the remaining text after the optional host and port of an unknown URL, or the contents of a x-gass-cache URL [x-gass-cache, unknown]</p> <h3>char* globus_url_t::user</h3>
<p>The username portion of the URL. [ftp, gsiftp]</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
