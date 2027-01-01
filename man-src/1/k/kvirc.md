---

title: "kvirc(1)"
name: "kvirc"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kvirc/"
description: "KVIrc – an Internet Relay Chat client."
---

<p>KVIrc – an Internet Relay Chat client.</p> <h2>SYNOPSIS</h2>
<pre><code>kvirc [options] [server [port]] [ircurl [ircurl [...]]]</code></pre><h2>DESCRIPTION</h2>
<p>KVIrc is a Visual Internet Relay Chat client based on the Qt library.</p>
<p>It is intended to be an &quot;user friendly&quot; interface to the IRC protocol (see <i>RFC1459</i>) and its extensions.</p> <h2>OPTIONS</h2>
<p><i>KVIrc</i> accepts the following options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a list of all commandline options and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output the version info.</dd> 
<dt><b>-c <i>&lt;file&gt;</i></b></dt> 
<dd>Use <i>&lt;file&gt;</i> as configuration file instead of ~/.kvirc4.rc . Defaults to $HOME/.kvirc4.rc if <i>&lt;file&gt;</i> doesn't exists</dd> 
<dt><b>-n <i>&lt;file&gt;</i></b></dt> 
<dd>Use <i>&lt;file&gt;</i> as configuration file instead of ~/.kvirc4.rc . Create <i>&lt;file&gt;</i> if it doesn't exist.</dd> 
<dt><b>-f</b></dt> 
<dd>Force a new KVIrc session, even if there is already a running one.</dd> 
<dt><b>-e <i>&lt;commands&gt;</i></b></dt> 
<dd>If a KVIrc session is already running, execute the <i>&lt;commands&gt;</i> in that session, otherwise startup normally and execute <i>&lt;commands&gt;</i>. <i>&lt;commands&gt;</i> must be a single shell token. You can eventually use this switch more than once.</dd> 
<dt><b>-x <i>&lt;commands&gt;</i></b></dt> 
<dd>If a KVIrc session is already running, execute the <i>&lt;commands&gt;</i> in that session, otherwise do nothing and exit. <i>&lt;commands&gt;</i> must be a single shell token. You can eventually use this switch more than once.</dd> 
<dt><b>-r <i>&lt;commands&gt;</i></b></dt> 
<dd>If a KVIrc session is already running, execute the <i>&lt;commands&gt;</i> in that session, otherwise start up normally (do not execute). <i>&lt;commands&gt;</i> must be a single shell token. You can eventually use this switch more than once.</dd> 
<dt><b>-m</b></dt> 
<dd>If a KVIrc session is already running, show an informational popup dialog instead of writing to the console. This is useful when starting KVIrc from a graphical taskbar button.</dd> 
<dt><b>[server]</b></dt> 
<dd>Connect to this server after startup.</dd> 
<dt><b>[port]</b></dt> 
<dd>Use this port for connection. This option requires also a server name.</dd> 
<dt><b>[ircurl]</b></dt> 
<dd>An URL in the following form: <p> <br/> irc[6]://&lt;server&gt;[:&lt;port&gt;][/&lt;channel&gt;[?&lt;pass&gt;]]</p> <p>For each URL on the commandline create a new irc-context and attempt to connect to &lt;server&gt; on the specified &lt;port&gt;. The optional &lt;channel&gt; is joined just after the connection has been established.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>KVIRC_LANG</b></dt> 
<dd>Language setting. If not set KVIrc will check for $LANG</dd> 
<dt><b>LANG</b></dt> 
<dd>Language setting. If not set (or set to 'EN','POSIX' or 'C') KVIrc will use the default language (English).</dd>
</dl> <h2>FILES</h2>
<p><b>$PREFIX</b>/share/kvirc/<b>VERSION</b>/* Directory with the global KVIrc settings, modules etc...</p>
<p><b>$HOME</b>/.kvirc4.rc . This is the first file that KVIrc looks for. If the -c commandline option is specified , the file passed as the option parameter is used instead of this one. If the file is found , KVIrc reads the first non-empty line and treats it as the path to the <i>KVIrc Local directory</i>. If the file can not be found or the <i>KVIrc Local directory</i> is not existing , KVIrc enters the setup mode and allows selecting a new <i>KVIrc Local directory</i>.</p>
<p><b>KVIrc Local directory</b>/* Directory with the local (per user) KVIrc settings. Similar to the global one.</p>
 <h2>SEE ALSO</h2>
<p><b>X</b>(1) <b><a href="/docs/linux/man/1-talk/">talk</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2009 Szymon Stefanek and The KVIrc Development Team</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>
 <h2>SUGGESTIONS AND BUG REPORTS</h2>
<p>Any bugs found (and feature requests) should be reported to the tracker at: <i>&lt;https://github.com/kvirc/KVIrc/issues/&gt;</i></p>
 <h2>OFFICIAL WWW SITE</h2>
<p>http://www.kvirc.net In Russian - http://www.kvirc.net.ru</p>
 <h2>AUTHORS</h2>
<p>Szymon 'Pragma' Stefanek <i>&lt;pragma at kvirc dot net&gt;</i></p>
<p>Code, fixes, new features, and much more from Alessandro 'Noldor@freenode' Carbone, Elvio 'HelLViS69@freenode' Basello, Fabio 'CtrlAltCa@freenode' Bas, Alexey 'Alexey@freenode' Uzhva, Voker57@freenode</p>
<p>Old authors</p>
<p>With patches, fixes, extensions, and more from [Anodine]@efnet, Till 'BuTi@ircnet' Busch, Fritz 'KNFritz@ircnet' Elfert, RAD Kade 1</p>
<p>With bug-hunting, hard-thinking, eyes-consuming, nights spent on IRC, great suggestions and more from lots of people all over the net, including but not limited to Paul 'infected@ircnet' Boehm, Olle 'Crocodile@ircnet' Hällnäs, Diablo@ircnet, Andrew 'Drosha@ircnet' Frolov, MalboroLi@ircnet, munehiro@ircnet</p>
