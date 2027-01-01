---
title: "ares_getaddrinfo(3)"
name: "ares_getaddrinfo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_getaddrinfo/"
description: "ares_getaddrinfo – Initiate a host query by name and service"
---

<p>ares_getaddrinfo – Initiate a host query by name and service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_addrinfo_callback)(void *arg, int status,
                                       int timeouts,
                                       struct ares_addrinfo *result)
void ares_getaddrinfo(ares_channel_t *channel, const char *name,
                      const char* service,
                      const struct ares_addrinfo_hints *hints,
                      ares_addrinfo_callback callback, void *arg)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_getaddrinfo(3)</b> function initiates a host query by name on the name service channel identified by <i>channel</i>. The <i>name</i> and <i>service</i> parameters give the hostname and service as NULL-terminated C strings. Either <i>name</i> or <i>service</i> may be NULL, but not both. If <i>name</i> is NULL, the returned addresses are synthesized from <i>service</i>: the wildcard address (0.0.0.0 or ::) is returned when <b>ARES_AI_PASSIVE</b> is set in <i>ai_flags</i>, otherwise the loopback address (127.0.0.1 or ::1) is returned. The <i>hints</i> parameter is an <b>ares_addrinfo_hints</b> structure:</p>
 <pre>struct ares_addrinfo_hints {
  int ai_flags;
  int ai_family;
  int ai_socktype;
  int ai_protocol;
};
</pre> <dl> 
<dt><i>ai_family</i></dt> 
<dd>Specifies desired address family. AF_UNSPEC means return both AF_INET and AF_INET6.</dd> 
<dt><i>ai_socktype</i></dt> 
<dd>Specifies desired socket type, for example SOCK_STREAM or SOCK_DGRAM. Setting this to 0 means any type.</dd> 
<dt><i>ai_protocol</i></dt> 
<dd>Setting this to 0 means any protocol.</dd> 
<dt><i>ai_flags</i></dt> 
<dd>Specifies additional options, see below.</dd> 
<dt><b>ARES_AI_NUMERICSERV</b></dt> 
<dd>If this option is set <i>service</i> field will be treated as a numeric value.</dd> 
<dt><b>ARES_AI_PASSIVE</b></dt> 
<dd>If this option is set and <i>name</i> is NULL, the returned addresses will use the wildcard address (0.0.0.0 or ::), suitable for <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2)ing a socket that will accept connections. If not set and <i>name</i> is NULL, the loopback address (127.0.0.1 or ::1) is returned instead.</dd> 
<dt><b>ARES_AI_CANONNAME</b></dt> 
<dd>The ares_addrinfo structure will return a canonical names list.</dd> 
<dt><b>ARES_AI_NOSORT</b></dt> 
<dd>Result addresses will not be sorted and no connections to resolved addresses will be attempted.</dd> 
<dt><b>ARES_AI_ENVHOSTS</b></dt> 
<dd>Read hosts file path from the environment variable <i>CARES_HOSTS .</i></dd>
</dl>
<p>When the query is complete or has failed, the ares library will invoke <i>callback</i>. Completion or failure of the query may happen immediately, or may happen during a later call to <i><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</i>, <i><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</i> or <i><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a>(3)</i>.</p>
<p>When the associated callback is called, it is called with a channel lock so care must be taken to ensure any processing is minimal to prevent DNS channel stalls.</p>
<p>The callback may be triggered from a different thread than the one which called <i>ares_getaddrinfo(3)</i>.</p>
<p>For integrators running their own event loops and not using <b>ARES_OPT_EVENT_THREAD</b>, care needs to be taken to ensure any file descriptor lists are updated immediately within the eventloop when notified.</p>
<p>The callback argument <i>arg</i> is copied from the <b>ares_getaddrinfo(3)</b> argument <i>arg</i>. The callback argument <i>status</i> indicates whether the query succeeded and, if not, how it failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The host lookup completed successfully.</dd> 
<dt><b>ARES_ENOTIMP</b></dt> 
<dd>The ares library does not know how to find addresses of type <i>family</i>.</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>The <i>name</i> was not found.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd> 
<dt><b>ARES_ESERVICE</b></dt> 
<dd>The textual service name provided could not be dereferenced into a port.</dd> 
<dt><b>ARES_ECANCELLED</b></dt> 
<dd>The query was cancelled.</dd> 
<dt><b>ARES_EDESTRUCTION</b></dt> 
<dd>The name service channel <i>channel</i> is being destroyed; the query will not be completed.</dd>
</dl>
<p>On successful completion of the query, the callback argument <i>result</i> points to a <b>struct ares_addrinfo</b> which contains two linked lists, one with resolved addresses and another with canonical names. Also included is the official name of the host (analogous to gethostbyname() h_name).</p>
 <pre>struct ares_addrinfo {
  struct ares_addrinfo_cname *cnames;
  struct ares_addrinfo_node  *nodes;
  char *name;
};
</pre> <p><i>ares_addrinfo_node</i> structure is similar to RFC3493 addrinfo, but without canonname and with extra ttl field.</p> 
<pre>struct ares_addrinfo_node {
  int                        ai_ttl;
  int                        ai_flags;
  int                        ai_family;
  int                        ai_socktype;
  int                        ai_protocol;
  ares_socklen_t             ai_addrlen;
  struct sockaddr           *ai_addr;
  struct ares_addrinfo_node *ai_next;
};
</pre> <p><i>ares_addrinfo_cname</i> structure is a linked list of CNAME records where <i>ttl</i> is a time to live <i>alias</i> is a label of the resource record and <i>name</i> is a value (canonical name) of the resource record. See RFC2181 10.1.1. CNAME terminology.</p> 
<pre>struct ares_addrinfo_cname {
  int                         ttl;
  char                       *alias;
  char                       *name;
  struct ares_addrinfo_cname *next;
};
</pre> <p>The reserved memory has to be deleted by <b>ares_freeaddrinfo(3)</b>.</p>
<p>The result is sorted according to RFC6724 except: <br/> - Rule 3 (Avoid deprecated addresses) <br/> - Rule 4 (Prefer home addresses) <br/> - Rule 7 (Prefer native transport)</p>
<p>Please note that the function will attempt a connection on each of the resolved addresses as per RFC6724.</p> <h2>AVAILABILITY</h2>
<p>This function was added in c-ares 1.16.0, released in March 2020.</p> <h2>SEE ALSO</h2>
<p><b>ares_freeaddrinfo</b>(3)</p>
