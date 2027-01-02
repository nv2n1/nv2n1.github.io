---
title: "etrn(8)"
name: "etrn"
section: "8"
letter: "e"
url: "/docs/linux/man/8-etrn/"
description: "System Administration Commands etrn(8)"
---

<p>System Administration Commands etrn(8)</p>
<p>NAME <br/> etrn - start mail queue run</p>
<p>SYNOPSIS <br/> etrn [-v] server-host [client-hosts]</p>
<p>DESCRIPTION <br/> SMTP's ETRN command allows an SMTP client and server to <br/> interact, giving the server an opportunity to start the pro­ <br/> cessing of its queues for messages to go to a given host. <br/> This is meant to be used in start-up conditions, as well as <br/> for mail nodes that have transient connections to their ser­ <br/> vice providers.</p>
<p> <br/> The etrn utility initiates an SMTP session with the host <br/> server-host and sends one or more ETRN commands as follows: <br/> If no client-hosts are specified, etrn looks up every host <br/> name for which sendmail(1M) accepts email and, for each <br/> name, sends an ETRN command with that name as the argument. <br/> If any client-hosts are specified, etrn uses each of these <br/> as arguments for successive ETRN commands.</p>
<p>OPTIONS <br/> The following option is supported:</p>
<p> <br/> -v The normal mode of operation for etrn is to do all of 	 its work silently. The -v option makes it verbose, 	 which causes etrn to display its conversations with 	 the remote SMTP server.</p>
<p>ENVIRONMENT <br/> No environment variables are used.</p>
<p>FILES <br/> /etc/mail/sendmail.cf 	 sendmail configuration file</p>
<p>SEE ALSO <br/> sendmail(1M), RFC 1985.</p>
<p>CAVEATS <br/> Not all SMTP servers support ETRN.</p>
<p>CREDITS <br/> Leveraged from David Muir Sharnoff's expn.pl script. Chris­ <br/> tian von Roques added support for args and fixed a couple of <br/> bugs.</p>
<p>AVAILABILITY <br/> The latest version of etrn is available in the contrib <br/> directory of the sendmail distribution through anonymous ftp <br/> at ftp://ftp.sendmail.org/ucb/src/sendmail/.</p>
<p>AUTHOR <br/> John T. Beck &lt;john@beck.org&gt;</p>
