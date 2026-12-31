---

title: "imclient(3)"
name: "imclient"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imclient/"
description: "imclient library – authenticating callback interface to IMAP/IMSP servers"
---

<p>imclient – Cyrus IMAP documentation</p>
<p>Authenticating callback interface to IMAP servers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cyrus/imclient.h&gt;
int imclient_connect(struct imclient **imclient , const char *host ,
    const char *port);
void imclient_close (struct imclient *imclient);
void imclient_setflags(struct imclient *imclient , int flags);
void imclient_clearflags (struct imclient *imclient , int flags);
char* imclient_servername (struct imclient *imclient);
void imclient_addcallback (struct imclient *imclient,...);
void imclient_send (struct imclient *imclient, void (*finishproc)(),
    void *finishrock, const char *fmt,...);
void imclient_getselectinfo (struct imclient *imclient, int * fd,
    int * wanttowrite);
void imclient_processoneevent (struct imclient *imclient);
int imclient_authenticate (struct imclient *imclient,
    struct sasl_client **availmech, const char *service,
    const char *user, int protallowed);
int imclient_havetls ();
int imclient_starttls (struct imclient *imclient, char *cert_file,
    char *key_file, char *CAfile, char *CApath);</code></pre><h2>DESCRIPTION</h2>
<p>The imclient library functions are distributed with Cyrus IMAP. These functions are used for building IMAP client software. These functions handle Kerberos authentication and can set callbacks based on the keyword in untagged replies or based on the command tag at the end of command replies.</p>
<p>Users must link with the -lcyrus switch, and must supply a function called <i>fatal</i> to be called in case of any error within <i>libcyrus.la</i>.</p>
<p>All of the <b>imclient</b> functions begin with the prefix <i>imclient</i> and take an argument of type <b>struct imclient *</b> as the first argument which is initialized by <b>imclient_connect</b> and freed by <b>imclient_close</b>.</p>
<p>See below for a description of each function.</p> <dl> 
<dt><b>imclient_connect()</b></dt> 
<dd>Connects the client server to the host. If successful, it returns 0 and sets the imclient argument to a pointer to an <b>imclient</b> struct. The <b>imclient</b> struct represents the current connection, flags, and callbacks. On failure, the current <b>errno</b> is returned if a system call failed, -1 is returned if the host name was not found, and -2 is returned if the service name was not found.</dd> 
<dt><b>imclient_close()</b></dt> 
<dd>Closes and frees the <b>imclient</b> connection.</dd> 
<dt><b>imclient_setflags()</b></dt> 
<dd>Sets the flags specified by the <i>flags</i> argument on the <b>imclient</b> connection. Currently the only flag allowed is <b>IMCLIENT_CONN_NONSYNCLITERAL</b> (this flag indicates that the server supports non-synchronizing literals described by the LITERAL+ extension).</dd> 
<dt><b>imclient_clearflags()</b></dt> 
<dd>Clears the flags specified by the <i>flags</i> argument on the <b>imclient</b> connection.</dd> 
<dt><b>imclient_servername()</b></dt> 
<dd>Returns a char * pointer to the name of the server connected to by <b>imclient</b>.</dd> 
<dt><b>imclient_addcallback()</b></dt> 
<dd>Adds an untagged data callback to the <b>imclient</b> connection. The function <b>imclient_addcallback</b> takes callbacks of the type <b>imclient_proc_t</b> which is defined to be:</dd>
</dl> 
<pre>typedef void imclient_proc_t (struct imclient *imclient, void *rock, struct imclient_reply *reply);
</pre>
<p>and <b>struct imclient_reply *</b> is defined to be:</p> 
<pre>struct imclient_reply {
    char *keyword;
    long msgno;
    char *text;
};
</pre>
<p>After the first argument, <i>imclient</i>, there can be zero or more instances of the set of <i>keyword</i>, <i>flags</i>, <i>proc</i>, and <i>rock</i>, each adding or changing a single callback. Each instance adds or changes the callback for <i>keyword</i>. The argument <i>flags</i> specifies information about the parsing of the untagged data. <i>proc</i> and <i>rock</i> specify the callback function and rock to invoke when the untagged data is received. <i>proc</i> may be a null pointer, in which case no function is invoked. The callback function may not call the functions <b>imclient_close(), imclient_send(), imclient_eof(),</b> <b>imclient_processoneevent()</b>, or <b>imclient_authenticate()</b> on the connection. The callback function may overwrite the text of untagged data.</p>
<dl> 
<dt><b>imclient_send()</b></dt> 
<dd>Sends a new command to the <b>imclient</b> connection. <i>finishproc</i> and <i>finishrock</i> are the function and rock called when the command completes. <i>functionproc</i> may be a null pointer, in which case no callback is made. The callback function may not call the functions <b>imclient_close(), imclient_send(), imclient_eof(),</b> <b>imclient_processoneevent()</b>, or <b>imclient_authenticate()</b> on the connection. The argument <i>fmt</i> is a <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b> like specification of the command. It must not include the tag as the tag is automatically added by <b>imclient_send()</b>. <p>The defined %-sequences are:</p> </dd>
</dl> 
<pre>%% for %
%a for an IMAP atom
%s for an astring (which will be quoted or literalized as needed)
%d for a decimal
%u for an unsigned decimal
%v for #astring (argument is a null-terminated array of char *
which are written as space separated astrings)
</pre>
<dl> 
<dt><b>imclient_getselectinfo()</b></dt> 
<dd>Gets the information for calling <b><a href="/docs/linux/man/2-select/">select</a>(2)</b>. <i>fd</i> is filled in with the file descriptor to <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> for read. <i>wanttowrite</i> is filled in with a nonzero value if <b>select</b> should be used for write as well.</dd> 
<dt><b>imclient_processoneevent()</b></dt> 
<dd>Processes one input or output event on the <b>imclient</b> connection.</dd> 
<dt><b>imclient_authenticate()</b></dt> 
<dd>Authenticates the <b>imclient</b> connection using one of the mechanisms in <i>availmech</i>. The argument <i>user</i>, if not NULL, specifies the user to authenticate as. If the user is NULL, the current user is used. The argument <i>protallowed</i> is a bitmask of permissible protection mechanisms. On success, 0 is returned. On failure (i.e., &quot;BAD&quot; keyboard, or no authentication mechanisms worked), 1 is returned. On extreme failure (premature &quot;OK&quot;), 2 is returned.</dd> 
<dt><b>imclient_havetls()</b></dt> 
<dd>Returns a Boolean indicating whether the <b>imclient</b> library was compiled with TLS (SSL) support. If so, <b>imclient_starttls()</b> may be used to secure the IMAP connection.</dd> 
<dt><b>imclient_starttls()</b></dt> 
<dd>Issues a STARTTLS command on an existing IMAP connection and negotiates the secure link. The <i>cert_file</i> and <i>key_file</i> arguments specify the client certificate and secret key to use to authenticate ourselves to the server. If client authentication is not needed, set both of these arguments to NULL. <p>The <i>CAfile</i> and <i>CApath</i> arguments specify a file or directory, respectively, of CA certificates for validating server certificates. (See <b><a href="/docs/linux/man/3-ssl_ctx_load_verify_locations/">SSL_CTX_load_verify_locations</a>(3)</b> for details.) If both of these are NULL, the client will be unable to validate the server's certificate, in which case the connection may succeed but a warning will be printed to stdout.</p> </dd>
</dl><h2>EXAMPLES</h2>
<p>The following code is a possible skeleton of <b>imclient</b> that relies on Kerberos to do authentication. This code performs an IMAP CAPABILITY request and prints out the result.</p> 
<pre>#include &lt;cyrus/xmalloc.h&gt; /* example uses xstrdup */
#include &lt;cyrus/sasl.h&gt;
#include &lt;cyrus/imclient.h&gt;
#include &lt;stdio.h&gt;
extern struct sasl_client krb_sasl_client;
struct sasl_client *login_sasl_client[] = {
    &amp;krb_sasl_client,
    NULL
};
struct imclient *imclient;
char server[] = &quot;cyrus.andrew.cmu.edu&quot; ;
char port[] = &quot;imap&quot;;
void fatal(char* message, int rc) {
    fprintf(stderr, &quot;fatal error: %s\en&quot;, message);
    exit(rc);
}
static void callback_capability(struct imclient *imclient,
                                void *rock,
                                struct imclient_reply *reply) {
    if (reply-&gt;text != NULL) {
        *((char**)rock) = xstrdup( reply-&gt;text );
    }
}
static void end_command(struct imclient *connection, void*
                        rock,  struct imclient_reply *inmsg) {
    (*(int*)rock)--;
}
main() {
    char* capability_string;
    int nc;
    if (imclient_connect(&amp;imclient, server, port)) {
        fprintf(stderr,
                &quot;error: Couldn't connect to %s %s\en&quot;,
                server, port);
        exit(1);
    }
    if (imclient_authenticate(imclient, login_sasl_client, &quot;imap&quot;
                              /* service */,
                              NULL /* user */, SASL_PROT_ANY)) {
        exit(1);
    }
    imclient_addcallback(imclient, &quot;CAPABILITY&quot;,
                         CALLBACK_NOLITERAL,
                         callback_capability,
                         &amp;capability_string,
                         NULL);
    nc = 1;
    imclient_send(imclient, end_command,
                  (void*) &amp;nc, &quot;CAPABILITY&quot;);
    while(nc &gt; 0) {
        imclient_processoneevent(imclient);
    }
    if (strstr(&quot;LITERAL+&quot;, capability_string)) {
        imclient_setflags(imclient, IMCLIENT_CONN_NONSYNCLITERAL);
    }
    imclient_send(imclient, NULL, NULL, &quot;LOGOUT&quot;);
    imclient_close(imclient);
    printf(&quot;capability text is: %s\en&quot;, capability_string);
    free(capability_string);
}
</pre>
<h2>BUGS</h2>
<p>No known bugs.</p> <h2>SEE ALSO</h2>
<p><i>cyradm(8)</i>, <i>imapd(8)</i>, <i>RFC 2033</i> (IMAP LITERAL+ extension), <i>RFC 2060</i> (IMAP4rev1 specification), and <b><a href="/docs/linux/man/2-select/">select</a>(2)</b></p> <h2>KEYWORDS</h2>
<p>IMAP, ACAP, Kerberos, Authentication</p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
