---
title: "didiwiki(1)"
name: "didiwiki"
section: "1"
letter: "d"
url: "/docs/linux/man/1-didiwiki/"
description: "ciwiki – simple wiki implementation with built-in webserver"
---

<p>ciwiki – simple wiki implementation with built-in webserver</p>
 <h2>SYNOPSIS</h2>
<pre><code>ciwiki [options]</code></pre><h2>DESCRIPTION</h2>
<p>ciwiki is aimed at those who need a quick and lightweight wiki for personal use, such as notes, &quot;to do&quot; lists, etc. It is written in C, and has a low system requirements (binary size of ~73k stripped with <br/> ./configure CFLAGS='-s -Os'). This makes it particularly useful for low-power systems (Raspberry Pi).</p>
<p>ciwiki does not require installation of a separate webserver, scripting language, or database.</p>
<p>The appearance of the wiki pages may be altered by placing a styles.css in <i>~/.ciwiki</i> or in the directory specified using the <b>--home</b> option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--log-less</b></dt> 
<dd>Suppress non-critical syslog output (like logging page visits).  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Start in debug mode. In this case, ciwiki will not bind to any IP address or port: it will only read the requests from standard input (stdin)  </dd> 
<dt><b>-h</b> <i>directory</i>, <b>--home</b>=<i>directory</i></dt> 
<dd>By default ciwiki stores its pages in <i>~/.ciwiki</i>. You can override this by specifying an alternative directory.  </dd> 
<dt><b>-l</b> <i>ipaddr</i>, <b>--listen</b>=<i>ipaddr</i></dt> 
<dd>By default ciwiki binds to &quot;0.0.0.0&quot;. You can override this by specifying an alternative IP address.  </dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>By default ciwiki will listen on port <i>8000</i>. You can override this by specifying an alternative port.  </dd> 
<dt><b>-a</b> <b>--autologin</b></dt> 
<dd>The localhost is logged automaticcally.  </dd> 
<dt><b>-n</b> <b>--nologin</b></dt> 
<dd>No login, all user can modify the wiki.  </dd> 
<dt><b>-s</b> <b>--sendmail</b></dt> 
<dd>Runs notifynewuser.sh. Validation code, login and password are sent via email. ssmtp must be installed.  </dd> 
<dt><b>-i length</b> <b>--index=length</b></dt> 
<dd>Number of links to display in each box of the index page.  </dd> 
<dt><b>-u</b> <b>--unmasked</b></dt> 
<dd>Default: The password is masked. --unmasked allows to show it.  </dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Ciwiki version number.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display the help message  </dd>
</dl>
<p>To notify new users via email of their validation code, login and password, you need ssmpt and the script notifynewuser.sh . (notifynewuser.sh is included in the package and should be located in the folder /usr/local/libexec . If you do not use the default port 8000, you will have to edit notifynewuser.sh line #25 to provide the actual port #.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>ciwiki</b> uses syslog to log when it is launched or stopped, and when a page is accessed or modified. Here an example to list Ciwiki logs:</dt> 

</dl> <pre>$ grep Ciwiki /var/log/syslog
</pre> 
<p>In order to launch <b>ciwiki</b> on a specific IP and port:</p> <pre>$ ciwiki -l 127.0.0.1 -p 8080
</pre> 
 <h2>AUTHOR</h2>
<p><b>ciwiki</b> Jean-Pierre Redonnet &lt;mallum@o-hand.com&gt; , ciwiki is a fork of didiwiki (written by Matthew Allum)</p>
