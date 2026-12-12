---

title: "fts-transfer-list(1)"
name: "fts-transfer-list"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fts-transfer-list/"
description: "fts-transfer-list"
---

fts-transfer-list

<h2>SYNOPSIS</h2>

 fts-transfer-list [options] [STATE...]

<h2>DESCRIPTION</h2>

 fts-transfer-list is a tool for listing transfer-jobs in a given state (provided by user). By default the transfer-jobs in SUBMITTED, READY and ACTIVE states are listed.

<h2>OPTIONS</h2>

 
&nbsp;&nbsp;-h&nbsp;[&nbsp;--help&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print this help text and exit. 
&nbsp;&nbsp;-q&nbsp;[&nbsp;--quite&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Quiet operation. 
&nbsp;&nbsp;-v&nbsp;[&nbsp;--verbose&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Be more verbose. 
&nbsp;&nbsp;-s&nbsp;[&nbsp;--service&nbsp;]&nbsp;arg&nbsp;&nbsp;Use the transfer service at the specified URL. 
&nbsp;&nbsp;-V&nbsp;[&nbsp;--version&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the version number and exit. 
&nbsp;&nbsp;-j&nbsp;[&nbsp;--json&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The output should be printed in JSON format 

 
&nbsp;&nbsp;-u&nbsp;[&nbsp;--userdn&nbsp;]&nbsp;arg&nbsp;&nbsp;&nbsp;Restrict to specific user DN. 
&nbsp;&nbsp;-o&nbsp;[&nbsp;--voname&nbsp;]&nbsp;arg&nbsp;&nbsp;&nbsp;Restrict to specific VO 
&nbsp;&nbsp;--rest&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the RESTful interface. 
&nbsp;&nbsp;--capath arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Path to the GRID security certificates&nbsp;(e.g.&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/etc/grid-security/certificates). 
&nbsp;&nbsp;--proxy arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Path to the proxy certificate&nbsp;(e.g.&nbsp;/tmp/x509up_u500). 

<h2>SEE ALSO</h2>

 <a rel="nofollow" HREF="http://fts3-service.web.cern.ch/">http://fts3-service.web.cern.ch/</a>
