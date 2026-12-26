---
title: "slapd-perl(5)"
name: "slapd-perl"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-perl/"
description: "slapd-perl – Perl backend to slapd"
---

<p>slapd-perl – Perl backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Perl backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) works by embedding a <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) interpreter into <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8). Any perl database section of the configuration file <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) must then specify what Perl module to use. <b>Slapd</b> then creates a new Perl object that handles all the requests for that particular instance of the backend.</p>
<p>You will need to create a method for each one of the following actions:</p>

<pre>  * new        # creates a new object,
  * search     # performs the ldap search,
  * compare    # does a compare,
  * modify     # modifies an entry,
  * add        # adds an entry to backend,
  * modrdn     # modifies an entry's rdn,
  * delete     # deletes an ldap entry,
  * config     # module-specific config directives,
  * init       # called after backend is initialized.</pre>
<p>Unless otherwise specified, the methods return the result code which will be returned to the client. Unimplemented actions can just return unwillingToPerform (53).</p>
<dl> 
<dt><b>new</b></dt> 
<dd>This method is called when the configuration file encounters a <b>perlmod</b> line. The module in that line is then effectively `use'd into the perl interpreter, then the <b>new</b> method is called to create a new object. Note that multiple instances of that object may be instantiated, as with any perl object. The <b>new</b> method receives the class name as argument.</dd> 
<dt><b>search</b></dt> 
<dd>This method is called when a search request comes from a client. It arguments are as follows: <pre>  * object reference
  * base DN
  * scope
  * alias dereferencing policy
  * size limit
  * time limit
  * filter string
  * attributes only flag (1 for yes)
  * list of attributes to return (may be empty)</pre> </dd>
</dl>
<p>Return value: (resultcode, ldif-entry, ldif-entry, ...)</p>
<dl> 
<dt><b>compare</b></dt> 
<dd>This method is called when a compare request comes from a client. Its arguments are as follows. <pre>  * object reference
  * dn
  * attribute assertion string</pre> </dd> 
<dt><b>modify</b></dt> 
<dd>This method is called when a modify request comes from a client. Its arguments are as follows. <pre>  * object reference
  * dn
  * a list formatted as follows
    ({ &quot;ADD&quot; | &quot;DELETE&quot; | &quot;REPLACE&quot; },
     attributetype, value...)...</pre> </dd> 
<dt><b>add</b></dt> 
<dd>This method is called when a add request comes from a client. Its arguments are as follows. <pre>  * object reference
  * entry in string format</pre> </dd> 
<dt><b>modrdn</b></dt> 
<dd>This method is called when a modrdn request comes from a client. Its arguments are as follows. <pre>  * object reference
  * dn
  * new rdn
  * delete old dn flag (1 means yes)</pre> </dd> 
<dt><b>delete</b></dt> 
<dd>This method is called when a delete request comes from a client. Its arguments are as follows. <pre>  * object reference
  * dn</pre> </dd> 
<dt><b>config</b></dt> 
<dd>This method is called once for each perlModuleConfig line in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) configuration file. Its arguments are as follows. <pre>  * object reference
  * array of arguments on line</pre> </dd>
</dl>
<p>Return value: nonzero if this is not a valid option.</p>
<dl> 
<dt><b>init</b></dt> 
<dd>This method is called after backend is initialized. Its argument is as follows. <pre>  * object reference</pre> </dd>
</dl>
<p>Return value: nonzero if initialization failed.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the PERL backend database. That is, they must follow a &quot;database perl&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p>
<dl> 
<dt><b>perlModulePath /path/to/libs</b></dt> 
<dd>Add the path to the @INC variable.</dd> 
<dt><b>perlModule ModName</b></dt> 
<dd>`Use' the module name ModName from ModName.pm</dd> 
<dt><b>filterSearchResults</b></dt> 
<dd>Search results are candidates that need to be filtered (with the filter in the search request), rather than search results to be returned directly to the client.</dd> 
<dt><b>perlModuleConfig &lt;arguments&gt;</b></dt> 
<dd>Invoke the module's config method with the given arguments.</dd>
</dl> <h2>EXAMPLE</h2>
<p>There is an example Perl module `SampleLDAP' in the slapd/back-perl/ directory in the OpenLDAP source tree.</p> <h2>ACCESS CONTROL</h2>
<p>The <b>perl</b> backend does not honor any of the access control semantics described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5); all access control is delegated to the underlying PERL scripting. Only <b>read (=r)</b> access to the <b>entry</b> pseudo-attribute and to the other attribute values of the entries returned by the <b>search</b> operation is honored, which is performed by the frontend.</p> <h2>WARNING</h2>
<p>The interface of this backend to the perl module MAY change. Any suggestions would greatly be appreciated.</p>
<p>Note: in previous versions, any unrecognized lines in the slapd.conf file were passed to the perl module's config method. This behavior is deprecated (but still allowed for backward compatibility), and the perlModuleConfig directive should instead be used to invoke the module's config method. This compatibility feature will be removed at some future date.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
