---
title: "Perlbal::FAQ(3)"
name: "perlbal-faq"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-faq/"
description: "Perlbal::FAQ – Frequently Asked Questions about Perlbal"
---

<p>Perlbal::FAQ – Frequently Asked Questions about Perlbal</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>This document aims at listing several Frequently Asked Questions regarding Perlbal.</p> <h3>Configuring Perlbal</h3>
<p><i>Is there a sample </i><i>&quot;perlbal.*&quot;</i><i> I can use for my </i><i>&quot;init.d&quot;</i><i>?</i></p>
<p>Yes, you can find one under &quot;debian/perlbal.init&quot;. It implements &quot;start&quot;, &quot;stop&quot; and &quot;restart/force-reload&quot;. Make sure you adjust it to your particular taste and/or needs.</p>
<p><i>Is there a way to make perlbal re-read the config file without shuting it down?</i></p>
<p>No, there is not. But typically, if you're making changes, you can just make them on the management console, which doesn't require any restart whatsoever.</p>
<p>Still, restarting is probably easy. The trick to it is to simulate a graceful restart.</p>
<p><i>How can I implement a graceful restart?</i></p>
<p>Here's a sample script that will allow you to perform a graceful restart:</p>

<pre>    $ cat restart-perlbal.sh
    echo &quot;shutdown graceful&quot; | nc localhost 60000
    /usr/local/bin/perlbal --conf=/etc/perlbal.conf
</pre>
<p>The idea is that you tell the old Perlbal to do a graceful shutdown; that immediately closes all of the listening sockets, so new connections are not accepted. As soon as that's done (which is instant) you can start up a new Perlbal.</p>
<p>This gives you a minimum of downtime that can be measured on the order of milliseconds (the time it takes for the new Perlbal to start up).</p>
<p>Remember that you need to have a &quot;management&quot; service listening on port 60000 for this example to work. See Perlbal::Manual::Management.</p> <h3>Load Balancing</h3>
<p><i>What balancing algorithm does Perlbal use?</i></p>
<p>Currently, Perlbal supports only one balancing method: &quot;random&quot;.</p>

<pre>    SET pool balance_method = 'random'
</pre>
<p>With this mode, Perlbal selects one of the nodes within the pool randomly for each request received. It prefers reusing existing idle backend connections if backend_persist is enabled, which is faster than waiting for a new connection to open each time.</p> <h3>Plugins</h3>
<p><i>Can I influence the order plugins are used?</i></p>
<p>Yes. When you set the plugins for your service they get to register their hooks in order.</p>

<pre>    SET plugins = AccessControl HighPri
</pre>
<p>These hooks are pushed into an array, which means that they preserve the order of the plugins.</p> <h3>HTTP, SSL</h3>
<p><i>Does perlbal support HTTP 1.1?</i></p>
<p>Perlbal for the most part only speaks HTTP/1.0 both to clients and to backend webservers. It happily takes requests advertising HTTP/1.1 and downgrading them to HTTP/1.0 when speaking to backend serves.</p>
<p>It knows all about persistent connections (in both 1.0 and 1.1) and will reply with HTTP/1.0 Connection: keep-alive the request was only implicitly keep-alive with HTTP/1.1. etc.</p>
<p>Perlbal is now also starting to speak more of 1.1. For instance, Perlbal does support receiving transfer-encoding &quot;chunked&quot; requests from clients (a feature of HTTP/1.1), will send a &quot;100 Continue&quot; in response to &quot;Expect: 100-continue&quot;, and will parse the chunked requests, writing the request-of-unknown-length to disk (only if &quot;buffered_uploads&quot; is enabled), and then will send an HTTP/1.0 request to the backends, with the actual &quot;Content-Length&quot; (now known) filled in.</p>
<p>When more of 1.1 is supported, it will become an option, and later become the default. However, after several years of usage, there just hasn't been that much of a reason. The chunked requests (common from mobile phones uploading large images) has been the most annoying shortcoming but now that it's solved, it's questionable whether or not more of HTTP/1.1 will be supported.</p>
<p><i>Does perlbal support SSL?</i></p>
<p>Yes. To use SSL mode you'll need IO::Socket::SSL &quot;v0.98+&quot; installed.</p>
<p>You can do SSL either on &quot;web_server&quot;, &quot;reverse_proxy&quot; or &quot;selector&quot; modes, but not on a vhost-based &quot;selector&quot; service, because SSL and vhosts aren't compatible.</p>
<p>See the configuration file <i>ssl.conf</i> under <i>conf/</i> for an example.</p> <h3>SEE ALSO</h3>
<p>Perlbal::Manual.</p>
