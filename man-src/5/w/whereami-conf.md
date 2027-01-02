---
title: "whereami.conf(5)"
name: "whereami-conf"
section: "5"
letter: "w"
url: "/docs/linux/man/5-whereami-conf/"
description: "whereami.conf – configuration file for whereami"
---

<p>whereami.conf – configuration file for <b>whereami</b></p> <h2>DESCRIPTION</h2>
<p>The <b>whereami.conf</b> file specifies what <b>whereami</b> does on leaving, remaining at or arriving at locations.</p>
<p>(Locations are detected by <b>whereami</b> according to specifications in the <b>detect.conf</b> file.)</p>
<p>Comments are lines starting with the `#' character. Leading whitespace is ignored on all lines, including comment lines.</p>
<p>Other lines are of the form:</p>
<dl> 
<dt><b>-</b><i>location</i> <i>action</i></dt> 
<dd>The action is performed if your system was previously at this location, but is now at another location.</dd> 
<dt><b>=</b><i>location</i> <i>action</i></dt> 
<dd>The action is performed if your system is now at this location.</dd> 
<dt><b>+</b><i>location</i> <i>action</i></dt> 
<dd>The action is performed if your system is now at this location, but was previously at another location.</dd> 
<dt><b>!</b><i>location</i> <i>action</i></dt> 
<dd>The action is performed if your system is not at this location.</dd>
</dl> <h2>HELPER SCRIPTS</h2>
<p>In addition to the normal commands available within any shell script, <b>whereami</b> includes a number of helper scripts which may be useful.</p>
<dl> 
<dt>setmailrelay <i>(none | queue [smarthost] | smarthost)</i></dt> 
<dd>Set the mail relay (i.e. smarthost) to &quot;none&quot; if you have a permanent connection, and can send e-mail directly to the recipient's mailserver.  </dd> 
 
<dd>If you are not connected, set the relay to &quot;queue&quot; (optionally for a specific smarthost).  </dd> 
 
<dd>Or send all mail to a specific smarthost, if that is what you need in this location.  </dd> 
<dt>setresolver <i>&lt;resolv.conf stanza&gt;</i></dt> 
<dd>The <i>&lt;resolv.conf stanza&gt;</i> should be something like: <i>search localhost mydomain.com</i> <i>nameserver 1.2.3.4</i> (all on one line) to specify the domain search path and the nameserver to use.  </dd> 
 
<dd>If you have <b>resolvconf</b> installed, this script will interface with that to manupulate the /etc/resolv.conf file and control DNS resolution. This is recommended.  </dd> 
 
<dd>If you are not using resolvconf, then this will directly rewrite your /etc/resolv.conf file, inserting a section similar to the manner in which DHCP works.  </dd> 
<dt>setproxy <i>(start | stop | none | &lt;upstream_proxy&gt;)</i></dt> 
<dd>Use this script to reconfigure your local <b>oops</b> or <b>squid</b> proxy server to use a specific upstream proxy, no upstream proxy, or to stop the proxy server completely.  </dd> 
 
<dd>The upstream proxy should be specified as &quot;&lt;name or ip&gt; &lt;port&gt;&quot;, e.g.: <b>setproxy 192.168.55.3 3128</b></dd> 
 
<dd>For a local <b>squid</b> proxy you can optionally also provide a complete set of parameters for the &quot;cache_peer&quot; directive (without the &quot;cache_peer&quot; name itself). See the squid.conf file for full details of this syntax. e.g.: <b>setproxy 192.168.55.3 parent 3128 3140 login=user:password</b></dd> 
<dt>settimezone <i>timezone</i></dt> 
<dd>Use this to set your timezone differently.  </dd> 
<dt>masqmail_route <i>route_name</i></dt> 
<dd>Use this to reconfigure <b>masqmail</b> to use a different masqmail routing.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>whereami</b>(8), <b>detect.conf</b>(5)</p>
<p>Further documentation is available in the /usr/share/doc/whereami directory.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/whereami/whereami.conf</b></dt> 
<dd>The file we are talking about in this here manpage.</dd> 
<dt><b>/etc/whereami/whereiam.sh</b></dt> 
<dd>The script that is built based on the information in this configuration file and then executed by <b>whereami</b>.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>There should be a configuration program so that the user does not have to do any script programming.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew McMillan &lt;debian@mcmillan.net.nz&gt; for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL version 2.</p>
