---
title: "gm_ctl_client(1)"
name: "gm_ctl_client"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm_ctl_client/"
description: "gm_ctl_client – GNUmed XML-RPC connector for legacy applications"
---

<p><b>gm_ctl_client</b> - GNUmed XML-RPC connector for legacy applications</p>
 <h2>SYNOPSIS</h2>
<pre><code>gm_ctl_client [--log-file=FILE] [--conf-file=FILE] [--text-domain=TEXTDOMAIN] [--lang-gettext=LANGUAGE]</code></pre><h2>DESCRIPTION</h2>
<p><b>gm_ctl_client</b> is a small helper program acting as a client for the XML-RPC API of the GNUmed client.</p>
<p>This API can be used by 3rd-Party software to remote control a GNUmed client.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--text-domain=TEXTDOMAIN</b></dt> 
<dd>Set this to change the name of the language file to be loaded. Note, this does not change the directory the file is searched in, only the name of the file where messages are loaded from. The standard textdomain is, of course, &quot;gnumed.mo&quot;. You need only specify the base name of the file without the .mo extension.</dd> 
<dt><b>--log-file=FILE</b></dt> 
<dd>Use this to change the name of the log file. The default log file would be &lt;~/.gnumed/gnumed.log&gt;.</dd> 
<dt><b>--conf-file=FILE</b></dt> 
<dd>Use configuration file FILE instead of searching for it in standard locations.</dd> 
<dt><b>--lang-gettext=LANGUAGE</b></dt> 
<dd>Explicitly set the language to use in gettext translation. The very same effect can be achieved by setting the environment variable $LANG from a launcher script.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LANG, LC_MESSAGES, etc.</b></dt> 
<dd>See <a href="/docs/linux/man/1-gettext/">gettext</a>(1) for how the various locale related environment variables work.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.gm_ctl_client/gm_ctl_client.log</b></dt> 
<dd>The default log file.</dd> 
<dt><b>~/.gm_ctl_client/gm_ctl_client.conf</b></dt> 
<dd>The default configuration file.  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-gettext/">gettext</a>(1)</b></dt> 
 
<dt><b>gnumed(1)</b></dt> 
 
<dt><b>http://www.gnumed.org</b></dt> 
<dd>Users' website</dd> 
<dt><b>http://www.gnumed.de</b></dt> 
<dd>German website</dd> 
<dt><b>http://savannah.gnu.org/projects/gnumed</b></dt> 
<dd>source code repository (CVS)</dd> 
<dt><b>http://wiki.gnumed.de</b></dt> 
<dd>detailed Wiki-style documentation  </dd>
</dl> <h2>BUGS</h2>
<p>A lot of functionality is still missing. However, to make up for that, we deliver a plethora of bugs for your amusement :-)</p>
 <h2>REVISION</h2>
<p>$Id: gm_ctl_client.1,v 1.2 2009-12-21 15:00:39 ncq Exp $</p>
