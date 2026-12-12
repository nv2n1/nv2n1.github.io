---

title: "fts-set-blacklist(1)"
name: "fts-set-blacklist"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fts-set-blacklist/"
description: "fts-set-blacklist"
---

fts-set-blacklist

<h2>SYNOPSIS</h2>

 fts-set-blacklist [options] TYPE SUBJECT MODE

<h2>DESCRIPTION</h2>

 fts-set-blacklist is a tool for blacklisting SEs and DNs. Accepted values for TYPE are: 'se', and 'dn', subject is either the DN or SE name, MODE is either 'on' (blacklisted) or 'off' (unblacklisted)

<h2>OPTIONS</h2>

 
&nbsp;&nbsp;-h&nbsp;[&nbsp;--help&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print this help text and exit. 
&nbsp;&nbsp;-q&nbsp;[&nbsp;--quite&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Quiet operation. 
&nbsp;&nbsp;-v&nbsp;[&nbsp;--verbose&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Be more verbose. 
&nbsp;&nbsp;-s&nbsp;[&nbsp;--service&nbsp;]&nbsp;arg&nbsp;&nbsp;Use the transfer service at the specified URL. 
&nbsp;&nbsp;-V&nbsp;[&nbsp;--version&nbsp;]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print the version number and exit.

<h2>EXAMPLE</h2>

 
&nbsp;&nbsp;- To blacklist a SE: 
&nbsp;fts-set-blacklist -s&nbsp;$FTSENDPOINT se&nbsp;$SE on 
&nbsp;&nbsp;- To blacklist a SE for given VO: 
&nbsp;fts-set-blacklist -s&nbsp;$FTSENDPOINT se&nbsp;$SE on --vo&nbsp;$VO 
&nbsp;&nbsp;- To blacklist a SE but still accept transfer-jobs: 
&nbsp;fts-set-blacklist -s&nbsp;$FTSENDPOINT se&nbsp;$SE on --allow-submit 
&nbsp;&nbsp;- To remove a SE from blacklist: 
&nbsp;fts-set-blacklist -s&nbsp;$FTSENDPOINT se&nbsp;$SE off 
&nbsp;&nbsp;- To blacklist a DN: 
&nbsp;fts-set-blacklist -s&nbsp;$FTSENDPOINT dn&nbsp;$DN on 
&nbsp;&nbsp;- To remove a DN from blacklist: 
&nbsp;fts-set-blacklist -s&nbsp;$FTSENDPOINT dn&nbsp;$DN off

<h2>SEE ALSO</h2>

 <a rel="nofollow" HREF="http://fts3-service.web.cern.ch/">http://fts3-service.web.cern.ch/</a>
