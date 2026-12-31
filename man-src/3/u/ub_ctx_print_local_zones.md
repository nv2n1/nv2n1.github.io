---
title: "ub_ctx_print_local_zones(3)"
name: "ub_ctx_print_local_zones"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ub_ctx_print_local_zones/"
description: "libunbound – Unbound DNS validating resolver 1.25.1 functions."
---

<p>libunbound – Unbound DNS validating resolver 1.25.1 functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unbound.h&gt;
struct ub_ctx * ub_ctx_create(void);
void ub_ctx_delete(struct ub_ctx* ctx);
int ub_ctx_set_option(struct ub_ctx* ctx, char* opt, char* val);
int ub_ctx_get_option(struct ub_ctx* ctx, char* opt, char** val);
int ub_ctx_config(struct ub_ctx* ctx, char* fname);
int ub_ctx_set_fwd(struct ub_ctx* ctx, char* addr);</code></pre><dl> 
<dt>int <b>ub_ctx_set_stub</b>(struct ub_ctx* ctx, char* zone, char* addr,</dt> 
<dd>int isprime);</dd>
</dl><pre><code>int ub_ctx_set_tls(struct ub_ctx* ctx, int tls);
int ub_ctx_resolvconf(struct ub_ctx* ctx, char* fname);
int ub_ctx_hosts(struct ub_ctx* ctx, char* fname);
int ub_ctx_add_ta(struct ub_ctx* ctx, char* ta);
int ub_ctx_add_ta_autr(struct ub_ctx* ctx, char* fname);
int ub_ctx_add_ta_file(struct ub_ctx* ctx, char* fname);
int ub_ctx_trustedkeys(struct ub_ctx* ctx, char* fname);
int ub_ctx_debugout(struct ub_ctx* ctx, FILE* out);
int ub_ctx_debuglevel(struct ub_ctx* ctx, int d);
int ub_ctx_async(struct ub_ctx* ctx, int dothread);
int ub_poll(struct ub_ctx* ctx);
int ub_wait(struct ub_ctx* ctx);
int ub_fd(struct ub_ctx* ctx);
int ub_process(struct ub_ctx* ctx);</code></pre><dl> 
<dt>int <b>ub_resolve</b>(struct ub_ctx* ctx, char* name,</dt> 
<dd>int rrtype, int rrclass, struct ub_result** result);</dd> 
<dt>int <b>ub_resolve_async</b>(struct ub_ctx* ctx, char* name,</dt> 
<dd>int rrtype, int rrclass, void* mydata, ub_callback_type* callback, int* async_id);</dd>
</dl><pre><code>int ub_cancel(struct ub_ctx* ctx, int async_id);
void ub_resolve_free(struct ub_result* result);
const char * ub_strerror(int err);
int ub_ctx_print_local_zones(struct ub_ctx* ctx);
int ub_ctx_zone_add(struct ub_ctx* ctx, char* zone_name, char* zone_type);
int ub_ctx_zone_remove(struct ub_ctx* ctx, char* zone_name);
int ub_ctx_data_add(struct ub_ctx* ctx, char* data);
int ub_ctx_data_remove(struct ub_ctx* ctx, char* data);</code></pre><h2>DESCRIPTION</h2>
<p>Unbound is an implementation of a DNS resolver, that does caching and DNSSEC validation. This is the library API, for using the <b>-lunbound</b> library. The server daemon is described in <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i>. The library works independent from a running unbound server, and can be used to convert hostnames to ip addresses, and back, and obtain other information from the DNS. The library performs public-key validation of results with DNSSEC.</p>
<p>The library uses a variable of type <i>struct ub_ctx</i> to keep context between calls. The user must maintain it, creating it with <b>ub_ctx_create</b> and deleting it with <b>ub_ctx_delete</b>. It can be created and deleted at any time. Creating it anew removes any previous configuration (such as trusted keys) and clears any cached results.</p>
<p>The functions are thread-safe, and a context can be used in a threaded (as well as in a non-threaded) environment. Also resolution (and validation) can be performed blocking and non-blocking (also called asynchronous). The async method returns from the call immediately, so that processing can go on, while the results become available later.</p>
<p>The functions are discussed in turn below.</p> <h2>FUNCTIONS</h2> <dl> 
<dt><b>ub_ctx_create</b></dt> 
<dd>Create a new context, initialised with defaults. The information from <b>/etc/resolv.conf</b> and <b>/etc/hosts</b> is not utilised by default. Use <b>ub_ctx_resolvconf</b> and <b>ub_ctx_hosts</b> to read them. Before you call this, use the openssl functions <b>CRYPTO_set_id_callback</b> and <b>CRYPTO_set_locking_callback</b> to set up asynchronous operation if you use lib openssl (the application calls these functions once for initialisation). Openssl 1.0.0 or later uses the <b>CRYPTO_THREADID_set_callback</b> function.</dd> 
<dt><b>ub_ctx_delete</b></dt> 
<dd>Delete validation context and free associated resources. Outstanding async queries are killed and callbacks are not called for them.</dd> 
<dt><b>ub_ctx_set_option</b></dt> 
<dd>A power-user interface that lets you specify one of the options from the config file format, see <i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>. Not all options are relevant. For some specific options, such as adding trust anchors, special routines exist. Pass the option name with the trailing <b>':'</b>.</dd> 
<dt><b>ub_ctx_get_option</b></dt> 
<dd>A power-user interface that gets an option value. Some options cannot be gotten, and others return a newline separated list. Pass the option name without trailing <b>':'</b>. The returned value must be free(2)d by the caller.</dd> 
<dt><b>ub_ctx_config</b></dt> 
<dd>A power-user interface that lets you specify an unbound config file, see <i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>, which is read for configuration. Not all options are relevant. For some specific options, such as adding trust anchors, special routines exist. This function is thread-safe only if a single instance of <b>ub_ctx</b>* exists in the application. If several instances exist the application has to ensure that <b>ub_ctx_config</b> is not called in parallel by the different instances.</dd> 
<dt><b>ub_ctx_set_fwd</b></dt> 
<dd>Set machine to forward DNS queries to, the caching resolver to use. IP4 or IP6 address. Forwards all DNS requests to that machine, which is expected to run a recursive resolver. If the proxy is not DNSSEC capable, validation may fail. Can be called several times, in that case the addresses are used as backup servers. At this time it is only possible to set configuration before the first resolve is done.</dd> 
<dt><b>ub_ctx_set_stub</b></dt> 
<dd>Set a stub zone, authoritative dns servers to use for a particular zone. IP4 or IP6 address. If the address is NULL the stub entry is removed. Set isprime true if you configure root hints with it. Otherwise similar to the stub zone item from unbound's config file. Can be called several times, for different zones, or to add multiple addresses for a particular zone. At this time it is only possible to set configuration before the first resolve is done.</dd> 
<dt><b>ub_ctx_set_tls</b></dt> 
<dd>Enable DNS over TLS (DoT) for machines set with <b>ub_ctx_set_fwd</b>. At this time it is only possible to set configuration before the first resolve is done.</dd> 
<dt><b>ub_ctx_resolvconf</b></dt> 
<dd>By default the root servers are queried and full resolver mode is used, but you can use this call to read the list of nameservers to use from the filename given. Usually <b>&quot;/etc/resolv.conf&quot;</b>. Uses those nameservers as caching proxies. If they do not support DNSSEC, validation may fail. Only nameservers are picked up, the searchdomain, ndots and other settings from <i><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5)</i> are ignored. If fname NULL is passed, <b>&quot;/etc/resolv.conf&quot;</b> is used (if on Windows, the system-wide configured nameserver is picked instead). At this time it is only possible to set configuration before the first resolve is done.</dd> 
<dt><b>ub_ctx_hosts</b></dt> 
<dd>Read list of hosts from the filename given. Usually <b>&quot;/etc/hosts&quot;</b>. When queried for, these addresses are not marked DNSSEC secure. If fname NULL is passed, <b>&quot;/etc/hosts&quot;</b> is used (if on Windows, <b>etc/hosts</b> from WINDIR is picked instead). At this time it is only possible to set configuration before the first resolve is done.</dd> 
<dt><b>ub_ctx_add_ta</b></dt> 
<dd>Add a trust anchor to the given context. At this time it is only possible to add trusted keys before the first resolve is done. The format is a string, similar to the zone-file format, <b>[domainname]</b> <b>[type]</b> <b>[rdata contents]</b>. Both DS and DNSKEY records are accepted.</dd> 
<dt><b>ub_ctx_add_ta_autr</b></dt> 
<dd>Add filename with automatically tracked trust anchor to the given context. Pass name of a file with the managed trust anchor. You can create this file with <i><a href="/docs/linux/man/8-unbound-anchor/">unbound-anchor</a>(8)</i> for the root anchor. You can also create it with an initial file with one line with a DNSKEY or DS record. If the file is writable, it is updated when the trust anchor changes. At this time it is only possible to add trusted keys before the first resolve is done.</dd> 
<dt><b>ub_ctx_add_ta_file</b></dt> 
<dd>Add trust anchors to the given context. Pass name of a file with DS and DNSKEY records in zone file format. At this time it is only possible to add trusted keys before the first resolve is done.</dd> 
<dt><b>ub_ctx_trustedkeys</b></dt> 
<dd>Add trust anchors to the given context. Pass the name of a bind-style config file with <b>trusted-keys{}</b>. At this time it is only possible to add trusted keys before the first resolve is done.</dd> 
<dt><b>ub_ctx_debugout</b></dt> 
<dd>Set debug and error log output to the given stream. Pass NULL to disable output. Default is stderr. File-names or using syslog can be enabled using config options, this routine is for using your own stream.</dd> 
<dt><b>ub_ctx_debuglevel</b></dt> 
<dd>Set debug verbosity for the context. Output is directed to stderr. Higher debug level gives more output.</dd> 
<dt><b>ub_ctx_async</b></dt> 
<dd>Set a context behaviour for asynchronous action. if set to true, enables threading and a call to <b>ub_resolve_async</b> creates a thread to handle work in the background. If false, a process is forked to handle work in the background. Changes to this setting after <b>ub_resolve_async</b> calls have been made have no effect (delete and re-create the context to change).</dd> 
<dt><b>ub_poll</b></dt> 
<dd>Poll a context to see if it has any new results. Do not poll in a loop, instead extract the <b>fd</b> below to poll for readiness, and then check, or wait using the wait routine. Returns 0 if nothing to read, or nonzero if a result is available. If nonzero, call <b>ub_process</b> to do callbacks.</dd> 
<dt><b>ub_wait</b></dt> 
<dd>Wait for a context to finish with results. Calls <b>ub_process</b> after the wait for you. After the wait, there are no more outstanding asynchronous queries.</dd> 
<dt><b>ub_fd</b></dt> 
<dd>Get file descriptor. Wait for it to become readable, at this point answers are returned from the asynchronous validating resolver. Then call the <b>ub_process</b> to continue processing.</dd> 
<dt><b>ub_process</b></dt> 
<dd>Call this routine to continue processing results from the validating resolver (when the <b>fd</b> becomes readable). Will perform necessary callbacks.</dd> 
<dt><b>ub_resolve</b></dt> 
<dd>Perform resolution and validation of the target name. The name is a domain name in a zero terminated text string. The rrtype and rrclass are DNS type and class codes. The result structure is newly allocated with the resulting data.</dd> 
<dt><b>ub_resolve_async</b></dt> 
<dd>Perform asynchronous resolution and validation of the target name. Arguments mean the same as for <b>ub_resolve</b> except no data is returned immediately, instead a callback is called later. The callback receives a copy of the mydata pointer, that you can use to pass information to the callback. The callback type is a function pointer to a function declared as:</dd>
</dl> 
<pre>void my_callback_function(void* my_arg, int err,
                struct ub_result* result);
</pre>
<p>The <b>async_id</b> is returned so you can (at your option) decide to track it and cancel the request if needed. If you pass a NULL pointer the <b>async_id</b> is not returned.</p>
<dl> 
<dt><b>ub_cancel</b></dt> 
<dd>Cancel an async query in progress. This may return an error if the query does not exist, or the query is already being delivered, in that case you may still get a callback for the query.</dd> 
<dt><b>ub_resolve_free</b></dt> 
<dd>Free struct <b>ub_result</b> contents after use.</dd> 
<dt><b>ub_strerror</b></dt> 
<dd>Convert error value from one of the unbound library functions to a human readable string.</dd> 
<dt><b>ub_ctx_print_local_zones</b></dt> 
<dd>Debug printout the local authority information to debug output.</dd> 
<dt><b>ub_ctx_zone_add</b></dt> 
<dd>Add new zone to local authority info, like local-zone <i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i> statement.</dd> 
<dt><b>ub_ctx_zone_remove</b></dt> 
<dd>Delete zone from local authority info.</dd> 
<dt><b>ub_ctx_data_add</b></dt> 
<dd>Add resource record data to local authority info, like local-data <i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i> statement.</dd> 
<dt><b>ub_ctx_data_remove</b></dt> 
<dd>Delete local authority data from the name given.</dd>
</dl><h2>RESULT DATA STRUCTURE</h2>
<p>The result of the DNS resolution and validation is returned as <i>struct</i> <i>ub_result</i>. The result structure contains the following entries:</p> 
<pre>struct ub_result {
     char* qname;         /* text string, original question */
     int qtype;           /* type code asked for */
     int qclass;          /* class code asked for */
     char** data;         /* array of rdata items, NULL terminated*/
     int* len;            /* array with lengths of rdata items */
     char* canonname;     /* canonical name of result */
     int rcode;           /* additional error code in case of no data */
     void* answer_packet; /* full network format answer packet */
     int answer_len;      /* length of packet in octets */
     int havedata;        /* true if there is data */
     int nxdomain;        /* true if nodata because name does not exist */
     int secure;          /* true if result is secure */
     int bogus;           /* true if a security failure happened */
     char* why_bogus;     /* string with error if bogus */
     int was_ratelimited; /* true if the query was ratelimited (SERVFAIL) by unbound */
     int ttl;             /* number of seconds the result is valid */
};
</pre>
<p>If both secure and bogus are false, security was not enabled for the domain of the query. Else, they are not both true, one of them is true.</p> <h2>RETURN VALUES</h2>
<p>Many routines return an error code. The value 0 (zero) denotes no error happened. Other values can be passed to <b>ub_strerror</b> to obtain a readable error string. <b>ub_strerror</b> returns a zero terminated string. <b>ub_ctx_create</b> returns NULL on an error (a malloc failure). <b>ub_poll</b> returns true if some information may be available, false otherwise. <b>ub_fd</b> returns a file descriptor or -1 on error. <b>ub_ctx_config</b> and <b>ub_ctx_resolvconf</b> attempt to leave errno informative on a function return with file read failure.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i>.</p> <h2>AUTHOR</h2>
<p>Unbound developers are mentioned in the CREDITS file in the distribution.</p> <h2>COPYRIGHT</h2>
<p>1999-2026, NLnet Labs</p>
