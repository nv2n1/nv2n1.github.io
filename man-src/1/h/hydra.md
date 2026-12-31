---

title: "hydra(1)"
name: "hydra"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydra/"
description: "hydra – a very fast network logon cracker which supports many different services"
---

<p>hydra – a very fast network logon cracker which supports many different services</p> <h2>SYNOPSIS</h2>
<pre><code>hydra
[[[-l LOGIN|-L FILE] [-p PASS|-P FILE|-x OPT -y]] | [-C FILE]]
[-e nsr] [-u] [-f|-F] [-M FILE] [-o FILE] [-b FORMAT]
[-t TASKS] [-T TASKS] [-w TIME] [-W TIME] [-m OPTIONS] [-s PORT]
[-c TIME] [-S] [-O] [-4|6] [-I] [-vV] [-d]
server service [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Hydra is a parallelized login cracker which supports numerous protocols to attack. New modules are easy to add, beside that, it is flexible and very fast.</p>
<p>This tool gives researchers and security consultants the possibility to show how easy it would be to gain unauthorized access from remote to a system.</p>
<dl> 
<dt>Currently this tool supports:</dt> 
<dd>adam6500 afp asterisk cisco cisco-enable cvs firebird ftp ftps http[s]-{head|get|post} http[s]-{get|post}-form http-proxy http-proxy-urlenum icq imap[s] irc ldap2[s] ldap3[-{cram|digest}md5][s] mssql mysql(v4) mysql5 ncp nntp oracle oracle-listener oracle-sid pcanywhere pcnfs pop3[s] postgres rdp radmin2 redis rexec rlogin rpcap rsh rtsp s7-300 sapr3 sip smb smtp[s] smtp-enum snmp socks5 ssh sshkey svn teamspeak telnet[s] vmauthd vnc xmpp</dd>
</dl>
<p>For most protocols SSL is supported (e.g. https-get, ftp-ssl, etc.). If not all necessary libraries are found during compile time, your available services will be less. Type &quot;hydra&quot; to see what is available.</p> <h2>Options</h2>
<dl> 
<dt><b>target</b></dt> 
<dd>a target to attack, can be an IPv4 address, IPv6 address or DNS name.</dd> 
<dt><b>service</b></dt> 
<dd>a service to attack, see the list of protocols available</dd> 
<dt><b>OPTIONAL SERVICE PARAMETER</b></dt> 
<dd>Some modules have optional or mandatory options. type &quot;hydra -U &lt;servicename&gt;&quot; <br/> to get help on on the options of a service.</dd> 
<dt><b>-R</b></dt> 
<dd>restore a previously aborted session. Requires a hydra.restore file was written. Options are restored, but can be changed by setting them after -R on the command line</dd> 
<dt><b>-S</b></dt> 
<dd>connect via SSL</dd> 
<dt><b>-O</b></dt> 
<dd>use old SSL v2 and v3</dd> 
<dt><b>-s PORT</b></dt> 
<dd>if the service is on a different default port, define it here</dd> 
<dt><b>-l LOGIN</b></dt> 
<dd>or -L FILE login with LOGIN name, or load several logins from FILE</dd> 
<dt><b>-p PASS</b></dt> 
<dd>or -P FILE try password PASS, or load several passwords from FILE</dd> 
<dt><b>-x min:max:charset</b></dt> 
<dd>generate passwords from min to max length. charset can contain 1 <br/> for numbers, a for lowcase and A for upcase characters. <br/> Any other character is added is put to the list. <br/> Example: 1:2:a1%. <br/> The generated passwords will be of length 1 to 2 and contain <br/> lowcase letters, numbers and/or percent signs and dots.</dd> 
<dt><b>-y</b></dt> 
<dd>disable use of symbols in -x bruteforce, see above</dd> 
<dt><b>-e nsr</b></dt> 
<dd>additional checks, &quot;n&quot; for null password, &quot;s&quot; try login as pass, &quot;r&quot; try the reverse login as pass</dd> 
<dt><b>-C FILE</b></dt> 
<dd>colon separated &quot;login:pass&quot; format, instead of -L/-P options</dd> 
<dt><b>-u</b></dt> 
<dd>by default Hydra checks all passwords for one login and then tries the next login. This option loops around the passwords, so the first password is tried on all logins, then the next password.</dd> 
<dt><b>-f</b></dt> 
<dd>exit after the first found login/password pair (per host if -M)</dd> 
<dt><b>-F</b></dt> 
<dd>exit after the first found login/password pair for any host (for usage with -M)</dd> 
<dt><b>-M FILE</b></dt> 
<dd>server list for parallel attacks, one entry per line</dd> 
<dt><b>-o FILE</b></dt> 
<dd>write found login/password pairs to FILE instead of stdout</dd> 
<dt><b>-b FORMAT</b></dt> 
<dd>specify the format for the -o FILE: text(default), json, jsonv1</dd> 
<dt><b>-t TASKS</b></dt> 
<dd>run TASKS number of connects in parallel (default: 16)</dd> 
<dt><b>-m OPTIONS</b></dt> 
<dd>module specific options. See hydra -U &lt;module&gt; what options are available.</dd> 
<dt><b>-w TIME</b></dt> 
<dd>defines the max wait time in seconds for responses (default: 32)</dd> 
<dt><b>-W TIME</b></dt> 
<dd>defines a wait time between each connection a task performs. This usually only makes sense if a low task number is used, .e.g -t 1</dd> 
<dt><b>-c TIME</b></dt> 
<dd>the wait time in seconds per login attempt over all threads (-t 1 is recommended) This usually only makes sense if a low task number is used, .e.g -t 1</dd> 
<dt><b>-4 / -6</b></dt> 
<dd>prefer IPv4 (default) or IPv6 addresses</dd> 
<dt><b>-v / -V</b></dt> 
<dd>verbose mode / show login+pass combination for each attempt</dd> 
<dt><b>-d</b></dt> 
<dd>debug mode</dd> 
<dt><b>-I</b></dt> 
<dd>ignore an existing restore file (don't wait 10 seconds)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xhydra/">xhydra</a></b>(1), <b><a href="/docs/linux/man/1-pw-inspector/">pw-inspector</a></b>(1). <br/> The programs are documented fully by van Hauser &lt;vh@thc.org&gt;</p> <h2>AUTHOR</h2>
<p>hydra was written by van Hauser / THC &lt;vh@thc.org&gt; Find new versions or report bugs at https://github.com/vanhauser-thc/thc-hydra</p>
<p>This manual page was written by Daniel Echeverry &lt;epsilon77@gmail.com&gt;, for the Debian project (and may be used by others).</p>
