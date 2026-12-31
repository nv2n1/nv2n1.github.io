---

title: "cannaserver(1)"
name: "cannaserver"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cannaserver/"
description: "cannaserver – Kana-Kanji conversion server"
---

<p>cannaserver – Kana-Kanji conversion server</p> <h2>SYNOPSIS</h2>
<pre><code>cannaserver [-d] [-u userid] [-inet] [-inet6] [-l n] [-syslog] [-p num] [ddpath]</code></pre><h2>DESCRIPTION</h2>
<p><a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) provides the Kana-Kanji conversion service. Most commonly this daemon starts at daemon bootup framework like /etc/rc depending on your system, so you do not usually start it up manually.</p>
<p>By default, <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) only accepts connections from clients at the same host where the server is running (via UNIX domain socket). You can make it accessible from other hosts via TCP by using option -inet (or -inet6). Whether you use this option or not, you can get access control based on user and host using /etc/hosts.canna.</p>
<p><a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) immediately forks and gets into the background after it starts. You do not need to use '&amp;' explicitly to make it run in the background.</p>
<p>When it starts, <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) creates the UNIX domain socket /tmp/.iroha_unix/IROHA[:num] to communicate clients. The socket is deleted automatically if <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) terminates normally. The socket may exist while <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) is not running (because, for example, <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) terminated abnormally). In this case, delete the file manually or you cannot start it.</p>
<p>/var/lib/canna/dic/*/dics.dir includes the list of dictionaries which are available to clients. Users (i.e. clients) can choose which to use and specify them in ~/.canna.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>ddpath</i></dt> 
<dd>Specifies the directory that contains dictionaries.</dd> 
<dt>-inet</dt> 
<dd>This option lets <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) accept connections from remote hosts using inet domain socket (IPv4). By default, the <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) uses only UNIX domain socket, i.e. only clients in your local machine can connect to the server.</dd> 
<dt>-inet6</dt> 
<dd>Enable IPv6. If this option is used solely, IPv4 access is disabled. If you want to use IPv4 at the same time, use both -inet and -inet6.</dd> 
<dt>-l <i>n</i></dt> 
<dd>Outputs the <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) log to /tmp/canna.log. n (1 to 5) specifies the log level.</dd> 
<dt>-d</dt> 
<dd>Starts <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) in debug mode. It is executed as the foreground process. Log data at log level 5 is output to the standard output.</dd> 
<dt>-u <i>userid</i></dt> 
<dd>Specifies which user <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) runs as. By default, <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) runs as the user who started <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1).</dd> 
<dt>-syslog</dt> 
<dd>Outputs the <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) log to syslogd(8). If you specify this option, logs are not output to /var/log/canna/CANNA?msgs.</dd> 
<dt>-p <i>num</i></dt> 
<dd>By this option <a href="/docs/linux/man/1-cannaserver/">cannaserver</a>(1) uses the port number 5680 + num. The default port number is 5680. This option also has an effect on the filename of the socket and the log file. See below.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/tmp/.iroha_unix/IROHA[:num]</dt> 
<dd>Socket. [:num] part is added only when you specify -p.</dd> 
<dt>/var/lib/canna/dic/*/dics.dir</dt> 
<dd>Dictionary directory</dd> 
<dt>/etc/hosts.canna</dt> 
<dd>Access control file</dd> 
<dt>/var/log/canna/CANNA?msgs</dt> 
<dd>Log file. &quot;?&quot; is replaced with <i>num</i> specified with -p, and defaults to 0 without -p <i>num</i>. Log messages are not output to this file when -syslog is specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cannakill/">cannakill</a>(1), <a href="/docs/linux/man/1-cannastat/">cannastat</a>(1), <a href="/docs/linux/man/1-cannacheck/">cannacheck</a>(1), <a href="/docs/linux/man/1-cshost/">cshost</a>(1)</p>
