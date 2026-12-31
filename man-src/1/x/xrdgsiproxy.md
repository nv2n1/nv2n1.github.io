---

title: "xrdgsiproxy(1)"
name: "xrdgsiproxy"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrdgsiproxy/"
description: "xrdgsiproxy – generate a proxy X.509 certificate"
---

<p>xrdgsiproxy – generate a proxy X.509 certificate</p> <h2>SYNOPSIS</h2>
<pre><code>xrdgsiproxy [-h] [mode] [-debug] [-f [-out] file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xrdgsiproxy</b> utility displays, creates, and destroys X.509 user proxy certificates used by the grid security infrastructure (<b>gsi</b>) security protocol.</p> <h2>OPERANDS</h2>
<p><i>mode</i></p>
<p><b>init</b> create proxy certificate and related proxy file
<br/>
<b>info</b> display content of existing proxy file
<br/>
<b>destroy</b> delete existing proxy file</p> <h2>OPTIONS</h2>
<p><b>-h</b> display help</p>
<dl> 
<dt><b>-f</b> [<b>-out</b>] <i>file</i></dt> 
<dd>Non-standard location of proxy file</dd> 
<dt><b>init</b><i> </i><b>mode</b><i> </i><b>only:</b></dt> 
 
<dt><b>-certdir</b> <i>dir</i></dt> 
<dd>Non-standard location of directory with information about known CAs</dd> 
<dt><b>-cert</b> <i>file</i></dt> 
<dd>Non-standard location of certificate for which proxies are wanted</dd> 
<dt><b>-key</b> <i>file</i></dt> 
<dd>Non-standard location of private key to be used to sign the proxy</dd> 
<dt><b>-bits</b> <i>n</i></dt> 
<dd>Strength in bits of the key [default 2048]</dd> 
<dt><b>-valid</b> <i>hh:mm</i></dt> 
<dd>Time validity of the proxy certificate [default 12:00]</dd> 
<dt><b>-path-length</b> <i>len</i></dt> 
<dd>Max number of descendent levels below this proxy [default 0]</dd>
</dl> <h2>NOTES</h2>
<p>Complete HTML documentation can be found at <br/> https://xrootd.web.cern.ch/doc/dev56/sec_config.htm <br/> <br/> Documentation for all components associated with <b>xrdgsiproxy</b> can be found at https://xrootd.org/docs.html</p> <h2>DIAGNOSTICS</h2>
<p>Errors yield an error message and a non-zero exit status.</p> <h2>LICENSE</h2>
<p>License terms can be displayed by typing &quot;<b>xrootd -H</b>&quot;.</p> <h2>SUPPORT LEVEL</h2>
<p>The <b>xrdgsiproxy</b> command is supported by the xrootd collaboration. Contact information can be found at <br/> https://xrootd.org/contact.html <br/>
</p>
