---
title: "razor-agents(5)"
name: "razor-agents"
section: "5"
letter: "r"
url: "/docs/linux/man/5-razor-agents/"
description: "Razor-Agents – Collection of files for checking, reporting, and revoking spam"
---

<p>Razor-Agents – Collection of files for checking, reporting, and revoking spam</p> <h2>DESCRIPTION</h2>
<p>Vipul's Razor is a distributed, collaborative, spam detection, reporting, and filtering network. The primary focus of the system is to identify and remove all email spam from the internet. Visit the website at http://razor.sourceforge.net/.</p> <h2>USAGE</h2>
<p>First a razorhome directory should be created where log, conf, and cached server information will live. This is done via &quot;-create&quot; option to <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1). See man page for details.</p>
<p>You can immediately check spam using <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1). See man page for details.</p>
<p>To report spam, an identity must be registered. This is done via &quot;-register&quot; option to <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1). After that, <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1) and <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1) will work flawlessly.</p> <h2>CONFIGURATION</h2>
<p>All Razor-Agents share a configuration file. The contents of the configuration file are detailed in the <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5) manpage.</p>
<p>Config file is computed before razorhome, in the following order:</p>

<pre> -conf=/path/file.conf           used if readable, else
 &lt;home&gt;/.razor/razor-agent.conf  used if readable, else
 /etc/razor/razor-agent.conf     used if readable, else
 all defaults are used.
</pre>
<p>To see configuration defaults, do <br/> razor-admin -create -conf=/tmp/razor2-defaults.conf</p> <h2>RAZORHOME</h2>
<p>All Razor-Agents also share a razorhome directory, where identity, logging, and cached information about servers is stored. Razorhome is computed after configuration file, in the following order.</p>

<pre> -home=/tmp/razor/                     used if readable, else
 'razorhome' from configuration file   used if readable, else
 &lt;home&gt;/.razor/                        used if readable, else
 &lt;home&gt;/.razor/                        is created.  if that fails, 
                                       no razorhome.
 NOTE: If there is no razorhome, razor-report and razor-revoke will 
       not work unless you specify  -ident=/path/identity 
       razor-check will still work.
</pre> <h2>FILES</h2>
<p>Besides those listed at the end with their own manpages, Razor Agents also has the following files.</p>
<dl> 
<dt><b>razorhome/identity</b></dt> 
<dd>Usually a symlink to identity file containing user+pass. Used by <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1) and <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1).</dd> 
<dt><b>razorhome/razor-agent.log</b></dt> 
<dd>Default log file. To change, edit <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5).</dd> 
<dt><b>razorhome/servers.*.lst</b></dt> 
<dd>Cached list of Razor Servers. If more than one, they are ordered by closest ping time.</dd> 
<dt><b>razorhome/server.&lt;name&gt;.lst</b></dt> 
<dd>Cached info for &lt;name&gt; server. The &quot;srl&quot; key in this file is compared against the server greeting, and if server's is greater, new cache info is retrieved from the server.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>razor-check -d -debuglevel=9 mbox</dt> 
<dd>Checks spam in mbox. prints numbers for those found to be spam. -d logs to stdout, -debuglevel=9 is verbose logging</dd> 
<dt>razor-admin -create -home=/home/chad/.razor -d -s</dt> 
<dd>Creates razorhome in /home/chad/.razor, log to stdout, does not connect to server (-s simulate).</dd> 
<dt>razor-report spam -debuglevel=0</dt> 
<dd>sends spam to server, with no log msgs.</dd>
</dl> <h2>AUTHORS</h2>
<p>Vipul Ved Prakash, &lt;mail@vipul.net&gt; and Chad Norwood &lt;chad@samo.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5), <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1), <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1), <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1), <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1), <b><a href="/docs/linux/man/5-razor-whitelist/">razor-whitelist</a></b>(5)</p>
