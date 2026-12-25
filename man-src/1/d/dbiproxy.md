---

title: "dbiproxy(1)"
name: "dbiproxy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbiproxy/"
description: "dbiproxy – A proxy server for the DBD::Proxy driver"
---

<p>dbiproxy – A proxy server for the DBD::Proxy driver</p> <h2>SYNOPSIS</h2>
<pre><code>    dbiproxy &lt;options&gt; --localport=&lt;port&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tool is just a front end for the DBI::ProxyServer package. All it does is picking options from the command line and calling <b>DBI::ProxyServer::main()</b>. See DBI::ProxyServer for details.</p>
<p>Available options include:</p>
<dl> 
<dt><b>--chroot=dir</b></dt> 
<dd>(UNIX only) After doing a <b>bind()</b>, change root directory to the given directory by doing a <b>chroot()</b>. This is useful for security, but it restricts the environment a lot. For example, you need to load DBI drivers in the config file or you have to create hard links to Unix sockets, if your drivers are using them. For example, with MySQL, a config file might contain the following lines:  <pre>    my $rootdir = '/var/dbiproxy';
    my $unixsockdir = '/tmp';
    my $unixsockfile = 'mysql.sock';
    foreach $dir ($rootdir, &quot;$rootdir$unixsockdir&quot;) {
        mkdir 0755, $dir;
    }
    link(&quot;$unixsockdir/$unixsockfile&quot;,
         &quot;$rootdir$unixsockdir/$unixsockfile&quot;);
    require DBD::mysql;
    {
        'chroot' =&gt; $rootdir,
        ...
    }
    </pre> <p>If you don't know <b>chroot()</b>, think of an FTP server where you can see a certain directory tree only after logging in. See also the --group and --user options.</p> </dd> 
<dt><b>--configfile=file</b></dt> 
<dd>Config files are assumed to return a single hash ref that overrides the arguments of the new method. However, command line arguments in turn take precedence over the config file. See the &quot;CONFIGURATION FILE&quot; section in the DBI::ProxyServer documentation for details on the config file.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn debugging mode on. Mainly this asserts that logging messages of level &quot;debug&quot; are created.</dd> 
<dt><b>--facility=mode</b></dt> 
<dd>(UNIX only) Facility to use for Sys::Syslog. The default is <b>daemon</b>.</dd> 
<dt><b>--group=gid</b></dt> 
<dd>After doing a <b>bind()</b>, change the real and effective GID to the given. This is useful, if you want your server to bind to a privileged port (&lt;1024), but don't want the server to execute as root. See also the --user option. <p>GID's can be passed as group names or numeric values.</p> </dd> 
<dt><b>--localaddr=ip</b></dt> 
<dd>By default a daemon is listening to any IP number that a machine has. This attribute allows one to restrict the server to the given IP number.</dd> 
<dt><b>--localport=port</b></dt> 
<dd>This attribute sets the port on which the daemon is listening. It must be given somehow, as there's no default.</dd> 
<dt><b>--logfile=file</b></dt> 
<dd>Be default logging messages will be written to the syslog (Unix) or to the event log (Windows NT). On other operating systems you need to specify a log file. The special value &quot;STDERR&quot; forces logging to stderr. See Net::Daemon::Log for details.</dd> 
<dt><b>--mode=modename</b></dt> 
<dd>The server can run in three different modes, depending on the environment. <p>If you are running Perl 5.005 and did compile it for threads, then the server will create a new thread for each connection. The thread will execute the server's <b>Run()</b> method and then terminate. This mode is the default, you can force it with &quot;--mode=threads&quot;.</p> <p>If threads are not available, but you have a working <b>fork()</b>, then the server will behave similar by creating a new process for each connection. This mode will be used automatically in the absence of threads or if you use the &quot;--mode=fork&quot; option.</p> <p>Finally there's a single-connection mode: If the server has accepted a connection, he will enter the <b>Run()</b> method. No other connections are accepted until the <b>Run()</b> method returns (if the client disconnects). This operation mode is useful if you have neither threads nor <b>fork()</b>, for example on the Macintosh. For debugging purposes you can force this mode with &quot;--mode=single&quot;.</p> </dd> 
<dt><b>--pidfile=file</b></dt> 
<dd>(UNIX only) If this option is present, a PID file will be created at the given location. Default is to not create a pidfile.</dd> 
<dt><b>--user=uid</b></dt> 
<dd>After doing a <b>bind()</b>, change the real and effective UID to the given. This is useful, if you want your server to bind to a privileged port (&lt;1024), but don't want the server to execute as root. See also the --group and the --chroot options. <p>UID's can be passed as group names or numeric values.</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Suppresses startup of the server; instead the version string will be printed and the program exits immediately.</dd>
</dl> <h2>AUTHOR</h2>
<pre>    Copyright (c) 1997    Jochen Wiedmann
                          Am Eisteich 9
                          72555 Metzingen
                          Germany
                          Email: joe@ispsoft.de
                          Phone: +49 7123 14881
</pre>
<p>The DBI::ProxyServer module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. In particular permission is granted to Tim Bunce for distributing this as a part of the DBI.</p> <h2>SEE ALSO</h2>
<p>DBI::ProxyServer, DBD::Proxy, DBI</p>
