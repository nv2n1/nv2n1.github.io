---

title: "lightdm(1)"
name: "lightdm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lightdm/"
description: "lightdm – a display manager"
---

<p> lightdm &#8211; a display manager</p>
<h2>SYNOPSIS</h2>
<p> <code>lightdm</code> [ <i>OPTION</i> ]</p>
<h2>DESCRIPTION</h2>
<p> <code>lightdm</code> is a display manager.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Show help options</dd>
<dt><code>-c, --config=FILE</code></dt>
<dd> Use configuration file</dd>
<dt><code>-d, --debug</code></dt>
<dd> Print debugging messages</dd>
<dt><code>--test-mode</code></dt>
<dd> Run as unprivileged user, skipping things that require root access</dd>
<dt><code>--pid-file=FILE</code></dt>
<dd> File to write PID into</dd>
<dt><code>--xsessions-dir=DIRECTORY</code></dt>
<dd> Directory to load X sessions from</dd>
<dt><code>--xgreeters-dir=DIRECTORY</code></dt>
<dd> Directory to load X greeters from</dd>
<dt><code>--log-dir=DIRECTORY</code></dt>
<dd> Directory to write logs to</dd>
<dt><code>--run-dir=DIRECTORY</code></dt>
<dd> Directory to store running state</dd>
<dt><code>--cache-dir=DIRECTORY</code></dt>
<dd> Directory to cached information</dd>
<dt><code>-v, --version</code></dt>
<dd> Show release version</dd></dl>
<h2>FILES</h2>
<dl>
<dt><code>/etc/lightdm/lightdm.conf</code></dt>
<dd> Configuration</dd>
<dt><code>/etc/lightdm/users.conf</code></dt>
<dd> User list configuration (if not using Accounts Service)</dd>
<dt><code>/etc/lightdm/keys.conf</code></dt>
<dd> XDMCP keys</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-dm-tool/">dm-tool</a></code>(1) </p>
