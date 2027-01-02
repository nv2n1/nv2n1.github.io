---
title: "AuOpenServer(3)"
name: "auopenserver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auopenserver/"
description: "AuOpenServer"
---

<h2><b>Name</b></h2>
<p><b>AuOpenServer</b> - connect to audio server</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuServer *AuOpenServer(servername, num_authproto, authproto, num_authdata, authdata, ret_status) char *servername; int num_authproto; char *authproto; int num_authdata; char *authdata; char **return_status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>servername</i></dt> 
<dd>Specifies the audio server name. This determines the server and communications domain to be used.</dd> 
<dt><i>num_authproto</i></dt> 
<dd>Specifies the length of the connection authorization protocol name.</dd> 
<dt><i>authproto</i></dt> 
<dd>Specifies the name of the connection authorization protocol.</dd> 
<dt><i>num_authdata</i></dt> 
<dd>Specifies the length of the connection authorization data.</dd> 
<dt><i>authdata</i></dt> 
<dd>Specifies the connection authorization data.</dd> 
<dt><i>return_status</i></dt> 
<dd>If non-NULL, and the connection is refused, returns an error message.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuOpenServer</b> creates a connection to the specified audio server and returns a pointer to an <b>AuServer</b> structure or NULL, with <i>return_status</i> (if non-NULL) pointing to an error message describing the reason, if it was unsuccessfull.</p>
<p>If <i>servername</i> is NULL or a pointer to NUL, <b>AuOpenServer</b> get the value from the enviroment. <i>servername</i> has the format <i>hostname</i>:<i>port</i> or <i>hostname</i>::<i>port</i>. If a double colon (::) separates the hostname and port number, <b>AuOpenServer</b> connects using DECnet streams. If a single colon (:) separates the hostname and port number, and the hostname is a host machine name, <b>AuOpenServer</b> connects using TCP streams. If a single colon (:) separates the hostname and port number, and the hostname is &quot;unix&quot;, <b>AuOpenServer</b> connects using UNIX domain sockets (or Streams). If the hostname is not specified, <b>AuOpenServer</b> uses whatever it believes is the fastest transport.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCloseServer</b>, <b>AuServerName</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
