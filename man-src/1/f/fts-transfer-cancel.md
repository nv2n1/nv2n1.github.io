---

title: "fts-transfer-cancel(1)"
name: "fts-transfer-cancel"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fts-transfer-cancel/"
description: "fts-transfer-cancel"
---

fts-transfer-cancel

<h2>SYNOPSIS</h2>

 fts-transfer-cancel [options] JOBID [JOBID...]

<h2>DESCRIPTION</h2>

 fts-transfer-cancel is a tool that allows canceling transfer-jobs. The user has to provide respective transfer-job(s) ID.

<h2>OPTIONS</h2>

 
&nbsp;&nbsp;-h&nbsp;[&nbsp;--help&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print this help text and exit. 
&nbsp;&nbsp;-q&nbsp;[&nbsp;--quite&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Quiet operation. 
&nbsp;&nbsp;-v&nbsp;[&nbsp;--verbose&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Be more verbose. 
&nbsp;&nbsp;-s&nbsp;[&nbsp;--service&nbsp;]&nbsp;arg&nbsp;&nbsp;Use the transfer service at the specified URL. 
&nbsp;&nbsp;-V&nbsp;[&nbsp;--version&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the version number and exit. 
&nbsp;&nbsp;-j&nbsp;[&nbsp;--json&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The output should be printed in JSON format 

 
&nbsp;&nbsp;--rest&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use the RESTful interface. 
&nbsp;&nbsp;--capath arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Path to the GRID security certificates&nbsp;(e.g.&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/etc/grid-security/certificates). 
&nbsp;&nbsp;--proxy arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Path to the proxy certificate&nbsp;(e.g.&nbsp;/tmp/x509up_u500). 
&nbsp;&nbsp;-f&nbsp;[&nbsp;--file&nbsp;]&nbsp;arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Name of a configuration file. 
&nbsp;&nbsp; 
&nbsp;&nbsp;--cancel-all&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Cancel all running jobs. 
&nbsp;&nbsp;--voname&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Restrict the cancellation to a given VO. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Applies only to --cancel-all 

<h2>SEE ALSO</h2>

 <a rel="nofollow" HREF="http://fts3-service.web.cern.ch/">http://fts3-service.web.cern.ch/</a>
