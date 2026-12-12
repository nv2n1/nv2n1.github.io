---

title: "fts-transfer-status(1)"
name: "fts-transfer-status"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fts-transfer-status/"
description: "fts-transfer-status"
---

fts-transfer-status

<h2>SYNOPSIS</h2>

 fts-transfer-status [options] JOBID [JOBID...]

<h2>DESCRIPTION</h2>

 fts-transfer-status is a tool for checking transfer-job status. The has to provide the transfer-job ID.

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
&nbsp;&nbsp;-l&nbsp;[&nbsp;--list&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;List status for all files. 
&nbsp;&nbsp;-a&nbsp;[&nbsp;--archive&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Query the archive. 
&nbsp;&nbsp;-d&nbsp;[&nbsp;--detailed&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Retrieve details&nbsp;(i.e. transfer retries) 
&nbsp;&nbsp;-F&nbsp;[&nbsp;--dump-failed&nbsp;]&nbsp;&nbsp;Dump failed transfers into a file that can be used as&nbsp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;input for submission

<h2>SEE ALSO</h2>

 <a rel="nofollow" HREF="http://fts3-service.web.cern.ch/">http://fts3-service.web.cern.ch/</a>
