---

title: "varnishadm(1)"
name: "varnishadm"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishadm/"
description: "varnishadm – Control a running Varnish instance"
---

<p>varnishadm - Control a running Varnish instance</p> <h2>SYNOPSIS</h2>
<pre><code>varnishadm [-h] [-n workdir] [-p] [-S secretfile] [-T
    [address]:port] [-t timeout] [command [...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>varnishadm</i> utility establishes a CLI connection to varnishd either using -n <i>workdir</i> or using the -T and -S arguments. If -n <i>workdir</i> is given, the location of the secret file and the address:port are looked up in shared memory. If neither is given, <i>varnishadm</i> uses the -n defaults documented for <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p>
<p>If a command is given, the command and arguments are sent over the CLI connection and the result returned on stdout.</p>
<p>If no command argument is given <i>varnishadm</i> will pass commands and replies between the CLI socket and stdin/stdout.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Print program usage and exit.</dd> 
<dt><b>-n</b><i> workdir</i></dt> 
<dd>Specify the varnish working directory of the instance to attach to. See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <b>-n</b> option documentation for additional information and defaults.</dd> 
<dt><b>-p</b></dt> 
<dd>Force <i>pass</i> mode and make the output follow the VCLI protocol. This disables command-history/command-completion and makes it easier for programs to parse the response(s).</dd> 
<dt><b>-S</b><i> secretfile</i></dt> 
<dd>Specify the authentication secret file. This should be the same -S argument as was given to <i>varnishd</i>. Only processes which can read the contents of this file, will be able to authenticate the CLI connection.</dd> 
<dt><b>-T</b><i> &lt;address:port&gt;</i></dt> 
<dd>Connect to the management interface at the specified address and port.</dd> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Wait no longer than this many seconds for an operation to finish.</dd>
</dl><p>The syntax and operation of the actual CLI interface is described in the <i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i> manual page. Parameters are described in <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> manual page.</p>
<p>Additionally, a summary of commands can be obtained by issuing the <i>help</i> command, and a summary of parameters can be obtained by issuing the <i>param.show</i> command.</p> <h2>EXIT STATUS</h2>
<p>If a command is given, the exit status of the <i>varnishadm</i> utility is zero if the command succeeded, and non-zero otherwise.</p> <h2>EXAMPLES</h2>
<p>Some ways you can use varnishadm:</p> 
<pre>varnishadm -T localhost:999 -S /var/db/secret vcl.use foo
echo vcl.use foo | varnishadm -T localhost:999 -S /var/db/secret
echo vcl.use foo | ssh vhost varnishadm -T localhost:999 -S /var/db/secret
</pre>
<h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-varnish-cli/">varnish-cli</a>(7)</i></li>
</ul><h2>AUTHORS</h2>
<p>The <i>varnishadm</i> utility and this manual page were written by Cecilie Fritzvold. This man page has later been modified by Per Buer, Federico G. Schwindt and Lasse Karstensen.</p>
