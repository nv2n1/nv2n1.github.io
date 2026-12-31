---

title: "resolv_wrapper(1)"
name: "resolv_wrapper"
section: "1"
letter: "r"
url: "/docs/linux/man/1-resolv_wrapper/"
description: "resolv_wrapper – A wrapper for dns name resolving or dns faking."
---

<p>resolv_wrapper – A wrapper for dns name resolving or dns faking.</p> <h2>SYNOPSIS</h2>
<pre><code>LD_PRELOAD=libresolv_wrapper.so RESOLV_WRAPPER_CONF="/path/to/resolv.conf" ./myapplication</code></pre><h2>DESCRIPTION</h2>
<p>resolv_wrapper makes it possible on most UNIX platforms to contact your own DNS implementation in your test environment. It requires socket_wrapper to be able to contact it. If it doesn’t work on a special platform the wrapper is able to fake DNS queries and return valid responses to your application.</p>

<p>•Redirects name queries to the nameservers specified in your resolv.conf</p>

<p>•Can fake DNS queries using a simple formatted DNS hosts file.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>RESOLV_WRAPPER_CONF</b></p>
<p>This is used to specify the resolv.conf to use. The format of the resolv.conf file is defined in the manpage <i><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5)</i>. Currently only the <b>namserver</b> directive is supported.</p>
<p>In order that this works with socket_wrapper. The res_* symbols need to be in a separate libresolv library. If they are part of libc this wont work. This is the case with glibc &gt;= 2.34.</p>
<p><b>RESOLV_WRAPPER_HOSTS</b></p>
<p>This environment variable is used for faking DNS queries. It must point to a hosts-like text file that specifies fake records for custom queries. The format of the file looks like this:</p> <pre>TYPE    RECORD_NAME RECORD_VALUE</pre> <p>For example:</p>
 <pre>A       dc.cwrap.org 127.0.0.10
AAAA    dc.cwrap.org fd00::5357:5f0a
CNAME   kerberos.cwrap.org dc.cwrap.org
SRV     _kerberos._tcp.cwrap.org kerberos.cwrap.org 88
URI     _vpn.cwrap.org https://vpn.cwrap.org/VPN
TXT     cwrap.org v=spf1 mx</pre> <p><b>RESOLV_WRAPPER_DEBUGLEVEL</b></p>
<p>If you need to see what is going on in resolv_wrapper itself or try to find a bug, you can enable logging support in resolv_wrapper if you built it with debug symbols.</p>
<p>•0 = ERROR</p>

<p>•1 = WARNING</p>

<p>•2 = DEBUG</p>

<p>•3 = TRACE</p> <p><b>RESOLV_WRAPPER_DISABLE_DEEPBIND</b></p>
<p>This allows you to disable deep binding in resolv_wrapper. This is useful for running valgrind tools or sanitizers like (address, undefined, thread).</p> <h2>EXAMPLE</h2>
<p>The following command would trick <i><a href="/docs/linux/man/1-kinit/">kinit</a>(1)</i> into using DNS servers from &quot;./resolv.conf&quot; for Kerberos service resolution:</p>
 <pre>$ LD_PRELOAD=libresolv_wrapper.so RESOLV_WRAPPER_CONF=&quot;./resolv.conf&quot; kinit user@EXAMPLE.COM</pre> <h2>AUTHOR</h2>
<p>The Samba Team</p>
