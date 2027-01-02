---
title: "pop3d-ssl(8)"
name: "pop3d-ssl"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pop3d-ssl/"
description: "pop3d, pop3d-ssl – Start or stop the Courier POP3 server"
---

<p>pop3d, pop3d-ssl – Start or stop the Courier POP3 server</p> <h2>SYNOPSIS</h2>
<p>/usr/sbin/pop3d [[start] | [stop]]</p><p>/usr/sbin/pop3d-ssl [[start] | [stop]]</p><h2>DESCRIPTION</h2>
<p>&quot;<b>pop3d start</b>&quot; reads the POP3 server configuration from /etc/courier/pop3d (and /etc/courier/pop3d-ssl) and runs <b></b><b>couriertcpd</b>(8)[1] to accept new POP3 connections.</p>
<p>&quot;<b>pop3d-ssl start</b>&quot; reads /etc/courier/pop3d-ssl (and /etc/courier/pop3d) and runs <b></b><b>couriertcpd</b>(8)[1] to accept new POP3-over-SSL connections.</p>

<p><br/>
<b>Note</b>
</p><p>The Courier POP3 server supports Maildir mailboxes only.</p>
 <p><b>&quot;pop3d stop&quot;</b> <b>&quot;pop3d-ssl stop&quot;</b> shut down their respective servers.</p> <h2>SEE ALSO</h2>
<p><b></b><b>courierpop3d</b>(8)[2], <b></b><b>couriertcpd</b>(8)[1], <b></b><b>authlib</b>(7)[3].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>couriertcpd</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/couriertcpd.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>courierpop3d</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/courierpop3d.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>authlib</b>(7)</dd>
</dl>
<p>https://www.courier-mta.org/authlib.html</p>
