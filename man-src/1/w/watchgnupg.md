---

title: "watchgnupg(1)"
name: "watchgnupg"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watchgnupg/"
description: "watchgnupg – Read and print logs from a socket"
---

<p><b>watchgnupg</b> - Read and print logs from a socket</p> <h2>SYNOPSIS</h2>
<pre><code>watchgnupg [--force] [--verbose]
    socketname</code></pre><h2>DESCRIPTION</h2>
<p>Most of the main utilities are able to write their log files to a Unix Domain socket if configured that way. <b>watchgnupg</b> is a simple listener for such a socket. It ameliorates the output with a time stamp and makes sure that long lines are not interspersed with log output from other utilities. This tool is not available for Windows.</p>

<p><b>watchgnupg</b> is commonly invoked as</p>
 <pre>watchgnupg</pre> <p>which is a shorthand for</p>
 <pre>watchgnupg --force $(gpgconf --list-dirs socketdir)/S.log</pre> <p>To watch GnuPG running with a different home directory, use</p>
 <pre>watchgnupg --homedir DIR
</pre> <h2>OPTIONS</h2>
<p><b>watchgnupg</b> understands these options:</p>

<dl> 
<dt><b>--force</b></dt> 
<dd>Delete an already existing socket file. This option is implicitly used if no socket name has been given on the command line.  </dd> 
<dt><b>--homedir <i>DIR</i></b></dt> 
<dd>If no socket name is given on the command line, pass <i>DIR</i> to gpgconf so that the socket for a GnuPG running with DIR has its home directory is used. Note that the environment variable <i>GNUPGHOME</i> is ignored by watchgnupg.   </dd> 
<dt><b>--tcp <i>n</i></b></dt> 
<dd>Instead of reading from a local socket, listen for connects on TCP port <i>n</i>. A Unix domain socket can optionally also be given as a second source. This option does not use a default socket name.  </dd> 
<dt><b>--time-only</b></dt> 
<dd>Do not print the date part of the timestamp.  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable extra informational output.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version of the program and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display a brief help page and exit.  </dd>
</dl>

 <h2>EXAMPLES</h2> <pre>$ watchgnupg --time-only</pre> <p>This waits for connections on the local socket (e.g. ‘<i>/var/run/user/1234/gnupg/S.log</i>’) and shows all log entries. To make this work the option <b>log-file</b> needs to be used with all modules which logs are to be shown. The suggested entry for the configuration files is:</p>
 <pre>log-file socket://</pre> <p>If the default socket as given above and returned by &quot;echo $(gpgconf –list-dirs socketdir)/S.log&quot; is not desired an arbitrary socket name can be specified, for example ‘<i>socket:///home/foo/bar/mysocket</i>’. For debugging purposes it is also possible to do remote logging. Take care if you use this feature because the information is send in the clear over the network. Use this syntax in the conf files:</p>
 <pre>log-file tcp://192.168.1.1:4711</pre> <p>You may use any port and not just 4711 as shown above; only IP addresses are supported (v4 and v6) and no host names. You need to start <b>watchgnupg</b> with the <b>tcp</b> option. Note that under Windows the registry entry <i>HKCU\Software\GNU\GnuPG:DefaultLogFile</i> can be used to change the default log output from <b>stderr</b> to whatever is given by that entry. However the only useful entry is a TCP name for remote debugging.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-gpgsm/">gpgsm</a></b>(1), <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1), <b><a href="/docs/linux/man/1-scdaemon/">scdaemon</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
