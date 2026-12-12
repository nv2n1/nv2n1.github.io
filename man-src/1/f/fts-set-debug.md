---

title: "fts-set-debug(1)"
name: "fts-set-debug"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fts-set-debug/"
description: "fts-set-debug"
---

fts-set-debug

<h2>SYNOPSIS</h2>

 fts-set-debug [options] LEVEL

<h2>DESCRIPTION</h2>

 fts-set-debug is a tool for setting the debug mode to one of the possible levels: 0, 1, 2 or 3 for a source SE, destination SE or a SE pair.

<h2>OPTIONS</h2>

 
&nbsp;&nbsp;-h&nbsp;[&nbsp;--help&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print this help text and exit. 
&nbsp;&nbsp;-q&nbsp;[&nbsp;--quite&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Quiet operation. 
&nbsp;&nbsp;-v&nbsp;[&nbsp;--verbose&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Be more verbose. 
&nbsp;&nbsp;-s&nbsp;[&nbsp;--service&nbsp;]&nbsp;arg&nbsp;&nbsp;Use the transfer service at the specified URL. 
&nbsp;&nbsp;-V&nbsp;[&nbsp;--version&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the version number and exit. 

 
&nbsp;&nbsp;--source arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Source SE. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Example: --source&nbsp;$SE_NAME) 
&nbsp;&nbsp;--destination arg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Destination SE. 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Example: --destination&nbsp;$SE_NAME)

<h2>SEE ALSO</h2>

 <a rel="nofollow" HREF="http://fts3-service.web.cern.ch/">http://fts3-service.web.cern.ch/</a>
