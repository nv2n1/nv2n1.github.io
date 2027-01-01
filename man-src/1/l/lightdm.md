---

title: "lightdm(1)"
name: "lightdm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lightdm/"
description: "lightdm – a display manager"
---

<p>lightdm – a display manager</p> <h2>SYNOPSIS</h2>
<pre><code>lightdm [ OPTION ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lightdm</b> is a display manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-c, --config=FILE</b></dt> 
<dd>Use configuration file</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Print debugging messages</dd> 
<dt><b>--test-mode</b></dt> 
<dd>Run as unprivileged user, skipping things that require root access</dd> 
<dt><b>--pid-file=FILE</b></dt> 
<dd>File to write PID into</dd> 
<dt><b>--xsessions-dir=DIRECTORY</b></dt> 
<dd>Directory to load X sessions from</dd> 
<dt><b>--xgreeters-dir=DIRECTORY</b></dt> 
<dd>Directory to load X greeters from</dd> 
<dt><b>--log-dir=DIRECTORY</b></dt> 
<dd>Directory to write logs to</dd> 
<dt><b>--run-dir=DIRECTORY</b></dt> 
<dd>Directory to store running state</dd> 
<dt><b>--cache-dir=DIRECTORY</b></dt> 
<dd>Directory to cached information</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show release version</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/lightdm/lightdm.conf</b></dt> 
<dd>Configuration</dd> 
<dt><b>/etc/lightdm/users.conf</b></dt> 
<dd>User list configuration (if not using Accounts Service)</dd> 
<dt><b>/etc/lightdm/keys.conf</b></dt> 
<dd>XDMCP keys</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dm-tool/">dm-tool</a></b>(1)</p>
