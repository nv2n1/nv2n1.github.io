---
title: "Authen::Krb5(3)"
name: "authen-krb5"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-krb5/"
description: "Authen::Krb5 – XS bindings for Kerberos 5"
---

<p>Authen::Krb5 – XS bindings for Kerberos 5</p> <h2>VERSION</h2>
<p>version 1.906</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::Krb5;
  Authen::Krb5::init_context();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Authen::Krb5&quot; is an object oriented interface to the Kerberos 5 API. Both the implementation and documentation are nowhere near complete, and may require previous experience with Kerberos 5 programming. Most of the functions here are documented in detail in the Kerberos 5 API documentation &lt;http://web.mit.edu/kerberos/krb5-current/doc/appdev/refs/api/index.html&gt;</p> <h2>FUNCTIONS</h2> <h3>error(n)</h3>
<p>Returns the error code from the most recent &quot;Authen::Krb5&quot; call. If provided with an error code &quot;n&quot;, this function will return a textual description of the error.</p> <h3>init_context()</h3>
<p>Initializes a context for the application. Returns a &quot;Authen::Krb5::Context&quot; object, or &quot;undef&quot; if there was an error.</p> <h3>&quot;init_ets() (DEPRECATED)&quot;</h3>
<p>Initializes the Kerberos error tables. Should be called along with &quot;<b>init_context()</b>&quot; at the beginning of a script.</p> <h3>get_default_realm()</h3>
<p>Returns the default realm of your host.</p> <h3>get_host_realm(host)</h3>
<p>Returns the realm of the specified host.</p> <h3>get_krbhst(realm)</h3>
<p>Returns a list of the Kerberos servers from the specified realm.</p> <h3>build_principal_ext(p)</h3>
<p>Not like the actual &quot;krb5_build_principal_ext&quot;. This is legacy code from Malcolm's code, which I'll probably change in future releases. In any case, it creates a 'server' principal for use in getting a TGT. Pass it the principal for which you would like a TGT.</p> <h3>parse_name(name)</h3>
<p>Converts a string representation of a principal to a principal object. You can use this to create a principal from your username.</p> <h3>&quot;sname_to_principal(hostname,sname,type)&quot;</h3>
<p>Generates a server principal from the given hostname, service, and type. Type can be one of the following: NT_UNKNOWN, NT_PRINCIPAL, NT_SRV_INST, NT_SRV_HST, NT_SRV_XHST, NT_UID. See the Kerberos documentation for details.</p> <h3>cc_resolve(name)</h3>
<p>Returns a credentials cache identifier which corresponds to the given name. 'name' must be in the form TYPE:RESIDUAL. See the Kerberos documentation for more information.</p> <h3>cc_default_name()</h3>
<p>Returns the name of the default credentials cache, which may be equivalent to KRB5CCACHE.</p> <h3>cc_default()</h3>
<p>Returns a Authen::Krb5::Ccache object representing the default credentials cache.</p> <h3>kt_resolve(name)</h3>
<p>Returns a Authen::Krb5::Keytab object representing the specified keytab name.</p> <h3>kt_default_name()</h3>
<p>Returns a sting containing the default keytab name.</p> <h3>kt_default()</h3>
<p>Returns an Authen::Krb5::Keytab object representing the default keytab.</p> <h3>&quot;kt_read_service_key(name, principal[, kvno, enctype])&quot;</h3>
<p>Searches the keytab specified by <i>name</i> (the default keytab if <i>name</i> is undef) for a key matching <i>principal</i> (and optionally <i>kvno</i> and <i>enctype</i>) and returns the key in the form of an Authen::Krb5::Keyblock object.</p> <h3>&quot;get_init_creds_password(client, password[, service])&quot;</h3>
<p>Attempt to get an initial ticket for the client. 'client' is a principal object for which you want an initial ticket. 'password' is the password for the client. 'service', if given, is the string representation (not a principal object) for the ticket to acquire. If not given, it defaults to &quot;krbtgt/REALM@REALM&quot; for the local realm. Returns an Authen::Krb5::Creds object or undef on failure.</p> <h3>&quot;get_init_creds_keytab(client, keytab[, service])&quot;</h3>
<p>Attempt to get an inintial ticket for the client using a keytab. 'client' is a principal object for which you want an initial ticket. 'keytab' is a keytab object created with kt_resolve. 'service', if given, is the string representation (not a principal object) for the ticket to acquire. If not given, it defaults to &quot;krbtgt/REALM@REALM&quot; for the local realm. Returns an Authen::Krb5::Creds object or undef on failure.</p> <h3>&quot;get_in_tkt_with_password(client,server,password,cc)&quot;</h3>
<p>Attempt to get an initial ticket for the client. 'client' is a principal object for which you want an initial ticket. 'server' is a principal object for the service (usually &quot;krbtgt/REALM@REALM&quot;). 'password' is the password for the client, and 'cc' is a Authen::Krb5::Ccache object representing the current credentials cache. Returns a Kerberos error code.</p>
<p>Although this interface is deprecated in the Kerberos C libraries, it's supported in the Perl module. In this module, it's implemented in terms of &quot;krb5_get_init_creds_password&quot;, krb5_cc_initialize, and krb5_cc_store_cred.</p> <h3>&quot;get_in_tkt_with_keytab(client,server,keytab,cc)&quot;</h3>
<p>Obtain an initial ticket for the client using a keytab. 'client' is a principal object for which you want an initial ticket. 'server' is a principal object for the service (usually &quot;krbtgt/REALM@REALM&quot;). 'keytab' is a keytab object createed with kt_resolve. 'cc' is a Authen::Krb5::Ccache object representing the current credentials cache. Returns a Kerberos error code.</p>
<p>Although this interface is deprecated in the Kerberos C libraries, it's supported in the Perl module. In this module, it's implemented in terms of krb5_get_init_creds_keytab, krb5_cc_initialize, and krb5_cc_store_cred.</p> <h3>&quot;mk_req(auth_context,ap_req_options,service,hostname,in,cc)&quot;</h3>
<p>Obtains a ticket for a specified service and returns a &quot;KRB_AP_REQ&quot; message suitable for passing to rd_req. 'auth_context' is the Authen::Krb5::AuthContext object you want to use for this connection, 'ap_req_options' is an OR'ed representation of the possible options (see Kerberos docs), 'service' is the name of the service for which you want a ticket (like 'host'), hostname is the hostname of the server, 'in' can be any user-specified data that can be verified at the server end, and 'cc' is your credentials cache object.</p> <h3>&quot;rd_req(auth_context,in,server,keytab)&quot;</h3>
<p>Parses a &quot;KRB_AP_REQ&quot; message and returns its contents in a Authen::Krb5::Ticket object. 'auth_context' is the connection's Authen::Krb5::AuthContext object, 'in' is the &quot;KRB_AP_REQ&quot; message (usually from mk_req), and server is the expected server's name for the ticket. 'keytab' is a Authen::Krb5::Keytab object for the keytab you want to use. Specify &quot;undef&quot; or leave off to use the default keytab.</p> <h3>&quot;mk_priv(auth_context,in)&quot;</h3>
<p>Encrypts 'in' using parameters specified in auth_context, and returns the encrypted data. Requires use of a replay cache.</p> <h3>&quot;rd_priv(auth_context,in)&quot;</h3>
<p>Decrypts 'in' using parameters specified in auth_context, and returns the decrypted data.</p> <h3>&quot;sendauth(auth_context,fh,version,client,server,options,in,in_creds,cc)&quot;</h3>
<p>Obtains and sends an authenticated ticket from a client program to a server program using the filehandle 'fh'. 'version' is an application-defined version string that recvauth compares to its own version string. 'client' is the client principal, e.g. &quot;username@REALM&quot;. 'server' is the service principal to which you are authenticating, e.g. &quot;service.hostname@REALM&quot;. The only useful option right now is &quot;AP_OPTS_MUTUAL_REQUIRED&quot;, which forces sendauth to perform mutual authentication with the server. 'in' is a string that will be received by recvauth and verified by the server--it's up to the application. 'in_creds' is not yet supported, so just use 'undef' here. 'cc' should be set to the current credentials cache. sendauth returns true on success and undefined on failure.</p> <h3>&quot;recvauth(auth_context,fh,version,server,keytab)&quot;</h3>
<p>Receives authentication data from a client using the sendauth function through the filehandle 'fh'. 'version' is as described in the sendauth section. 'server' is the server principal to which the client will be authenticating. 'keytab' is a &quot;Authen::Krb5::Keytab&quot; object specifying the keytab to use for this service. recvauth returns a &quot;Authen::Krb5::Ticket&quot; object on success or undefined on failure.</p> <h3>&quot;genaddrs(auth_context,fh,flags)&quot;</h3>
<p>Uses the open socket filehandle 'fh' to generate local and remote addresses for auth_context. Flags should be one of the following, depending on the type of address you want to generate (flags can be OR'ed):</p>

<pre>  KRB5_AUTH_CONTEXT_GENERATE_LOCAL_ADDR
  KRB5_AUTH_CONTEXT_GENERATE_LOCAL_FULL_ADDR
  KRB5_AUTH_CONTEXT_GENERATE_REMOTE_ADDR
  KRB5_AUTH_CONTEXT_GENERATE_REMOTE_FULL_ADDR
</pre> <h3>&quot;gen_portaddr(addr,port)&quot;</h3>
<p>Generates a local port address that can be used to name a replay cache. 'addr' is a Authen::Krb5::Address object, and port is a port number in network byte order. For generateing a replay cache name, you should supply the local address of the client and the socket's local port number. Returns a Authen::Krb5::Address object containing the address.</p> <h3>&quot;gen_replay_name(addr,string)&quot;</h3>
<p>Generate a unique replay cache name. 'addr' is a Authen::Krb5::Address object created by gen_portaddr. 'string' is used as a unique identifier for the replay cache. Returns the replay cache name.</p> <h3>get_server_rcache(name)</h3>
<p>Returns a Authen::Krb5::Rcache object using the replay cache name 'name.'</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Based on the original work by Doug MacEachern and Malcolm Beattie. Code contributions from Scott Hutton (shutton@indiana.edu).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-kerberos/">kerberos</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Jeff Horwitz &lt;jeff@smashing.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Jeff Horwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
