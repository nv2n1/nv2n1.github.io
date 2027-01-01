---

title: "gnucash(1)"
name: "gnucash"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnucash/"
description: "gnucash – personal finance manager"
---

<p>gnucash – personal finance manager</p> <h2>SYNOPSIS</h2>
<pre><code>gnucash [options] [ accounts.gnucash ]</code></pre><h2>DESCRIPTION</h2>
<p><b>GnuCash</b> is a personal accounting package that allows you to record and track income, expenses, assets, and investments. It supports reconciliation, has substantial reporting capabilities, and is extensible using guile. It can import QIF data from Quicken(TM) and many other commercial accounting packages. It uses GTK+ and GNOME to provide an attractive user interface, and has extensive online help.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Show <b>GnuCash</b> version</dd> 
<dt>--help</dt> 
<dd>Show this help message</dd> 
<dt>--debug</dt> 
<dd>Enable debugging mode: increasing logging to provide deep detail.</dd> 
<dt>--extra</dt> 
<dd>Enable extra/development/debugging features.</dd> 
<dt>--log</dt> 
<dd>Log level overrides, of the form &quot;log.ger.path={debug,info,warn,crit,error}&quot; This option can be specified multiple times.</dd> 
<dt>--logto</dt> 
<dd>File to log into; defaults to &quot;$TMPDIR/gnucash.trace&quot;; use &quot;stderr&quot; or &quot;stdout&quot; to write to the terminal.</dd> 
<dt>--paths</dt> 
<dd>Show installation and configuration paths.</dd> 
<dt>--nofile</dt> 
<dd>Do not load the last file opened</dd>
</dl> <h2>FILES</h2>
<p><i>~/.gnucash/config.auto</i></p>
<p>Automatically generated per-user configuration file. DO NOT EDIT MANUALLY!</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GNC_DEBUG</dt> 
<dd>Enable debugging output. This allows you to turn on the debugging earlier in the startup process than you can with <b>--debug.</b></dd> 
<dt>GUILE_LOAD_PATH</dt> 
<dd>An override for the <b>GnuCash</b> scheme load path. You shouldn't need to alter this. For more information see the README file.</dd> 
<dt>GNC_MODULE_PATH</dt> 
<dd>An override for the <b>GnuCash</b> scheme load path for <b>Gnucash</b> modules. You shouldn't need to alter this. For more information see the README file.</dd>
</dl> <h2>BUGS</h2>
<p><b>Please report any bugs using the bug reporting form on the</b> <b>GnuCash</b> web site.</p>
 <h2>SEE ALSO</h2>
<p><b>GnuCash</b> has extensive on-line help available from the &quot;help&quot; menu.</p>
<p>Additional information and the latest version is available at the web site: <b>https://www.gnucash.org</b></p>
 <h2>AUTHOR</h2>
<p>Robert Merkel &lt;rgmerk@mira.net&gt; wrote this manpage.</p>
<p><b>GnuCash</b> was written by Robin Clark, Linas Vepstas, and a cast of thousands.</p>
