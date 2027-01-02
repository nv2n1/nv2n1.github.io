---
title: "wseventmgr(1)"
name: "wseventmgr"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wseventmgr/"
description: "wseventmgr – WS-MAN CLI"
---

<p>wseventmgr – WS-MAN CLI</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>wseventmgr [Option...] &lt;action&gt; &lt;Resource Uri&gt;</dd>
</dl>
<p>Help Options</p>
<p>-?, <b>--help</b></p>
<dl> 
<dt><b>--help-all</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-event</b></dt> 
<dd>Subscription Options</dd>
</dl>
<p>Application Options</p>
<dl> 
<dt><b>-d</b>, <b>--debug</b>=<i>1-6</i></dt> 
<dd>Set the verbosity of debugging output.</dd> 
<dt><b>-R</b>, <b>--print-request</b></dt> 
<dd>print request on stdout</dd> 
<dt><b>-j</b>, <b>--encoding</b></dt> 
<dd>Set request message encoding</dd> 
<dt><b>-c</b>, <b>--cacert=</b>&lt;filename&gt;</dt> 
<dd>Certificate file to verify the peer</dd> 
<dt><b>-A</b>, <b>--cert=</b>&lt;filename&gt;</dt> 
<dd>Certificate file. The certificate must be in PEM format.</dd> 
<dt><b>-K</b>, <b>--sslkey=</b>&lt;key&gt;</dt> 
<dd>SSL Key.</dd> 
<dt><b>-u</b>, <b>--username=</b>&lt;username&gt;</dt> 
<dd>User name Can also be passed by setting the WSEVENTMGR_USER environment variable. The command line option takes precedence.</dd> 
<dt><b>-g</b>, <b>--path=</b>&lt;path&gt;</dt> 
<dd>Path</dd> 
<dt><b>-p</b>, <b>--password=</b>&lt;password&gt;</dt> 
<dd>Password Can also be passed by setting the WSEVENTMGR_PASS environment variable. The command line option takes precedence.</dd> 
<dt><b>-h</b>, <b>--hostname=</b>&lt;hostname&gt;</dt> 
<dd>Host name</dd> 
<dt><b>-b</b>, <b>--endpoint=</b>&lt;url&gt;</dt> 
<dd>End point</dd> 
<dt><b>-P</b>, <b>--port=</b>&lt;port&gt;</dt> 
<dd>Server Port</dd> 
<dt><b>-X</b>, <b>--proxy=</b>&lt;proxy&gt;</dt> 
<dd>Proxy name</dd> 
<dt><b>-Y</b>, <b>--proxyauth=</b>&lt;proxyauth&gt;</dt> 
<dd>Proxy user:pwd</dd> 
<dt><b>-y</b>, <b>--auth=</b>&lt;basic|digest|gss&gt;</dt> 
<dd>Authentication Method</dd> 
<dt><b>-C</b>, <b>--config-file=</b>&lt;file&gt;</dt> 
<dd>Alternate configuration file</dd> 
<dt><b>-O</b>, <b>--out-file=</b>&lt;file&gt;</dt> 
<dd>Write output to file</dd> 
<dt><b>-V</b>, <b>--noverifypeer</b></dt> 
<dd>Not to verify peer certificate</dd> 
<dt><b>-v</b>, <b>--noverifyhost</b></dt> 
<dd>Not to verify hostname</dd> 
<dt><b>-I</b>, <b>--transport-timeout=</b>&lt;time in sec&gt;</dt> 
<dd>Transport timeout in seconds</dd>
</dl>
