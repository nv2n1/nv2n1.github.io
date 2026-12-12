---

title: "mtbatch(1)"
name: "mtbatch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtbatch/"
description: "mtbatch – Sends SMS in batch mode"
---

<p> mtbatch &#8211; Sends SMS in batch mode</p>
<h2>SYNOPSIS</h2>
<p> <code>mtbatch</code> <i></i>[options]<i>content-file</i>receivers-file<i>&#8230;</i></p>
<h2>DESCRIPTION</h2>
<p> <code>mtbatch</code> -v number<br/>
&nbsp;set log level for stderr logging -b host<br/>
&nbsp;defines the host of bearerbox&nbsp;(default: localhost) -p port<br/>
&nbsp;the smsbox port to connect to&nbsp;(default: 13002) -s<br/>
&nbsp;inidicatr to use SSL for bearerbox connection&nbsp;(default: no) -i smsbox-id<br/>
&nbsp;defines the smsbox-id to be used for bearerbox connection&nbsp;(default: none) -f sender<br/>
&nbsp;which sender address should be used -n service<br/>
&nbsp;defines which service name should be logged&nbsp;(default: none) -a account<br/>
&nbsp;defines which account name should be logged&nbsp;(default: none) -d seconds<br/>
&nbsp;delay between message sending to bearerbox&nbsp;(default: 0) -r smsc-id<br/>
&nbsp;use a specific route for the MT traffic</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-kannel/">kannel</a></code>(8) </p>
