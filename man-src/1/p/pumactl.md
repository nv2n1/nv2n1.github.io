---
title: "pumactl(1)"
name: "pumactl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pumactl/"
description: "pumactl – command line client for puma"
---

<p>pumactl – command line client for puma</p>
 <h2>USAGE</h2>
<p><b>pumactl [options...] [commands]</b></p>
<p><b>pumactl [-h | --help | -V | --version]</b></p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>halt</b></dt> 
<dd>Halt the server.</dd> 
<dt><b>restart</b></dt> 
<dd>Restart the server.</dd> 
<dt><b>phased-restart</b></dt> 
<dd>Restart server but phase out old workers while starting new workers one at a time.</dd> 
<dt><b>start</b></dt> 
<dd>Start the server.</dd> 
<dt><b>stats</b></dt> 
<dd>Show stats about the server.</dd> 
<dt><b>status</b></dt> 
<dd>Show server status.</dd> 
<dt><b>stop</b></dt> 
<dd>Stop server.</dd> 
<dt><b>reload-worker-directory</b></dt> 
<dd>Reload the worker directory.</dd> 
<dt><b>gc</b></dt> 
<dd>Start garbage collector.</dd> 
<dt><b>gc-stats</b></dt> 
<dd>Show information about garbage collector.  </dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-F, --config-file </b><i>PATH</i></dt> 
<dd>Load given path as a config file.</dd> 
<dt><b>-T, --control-token </b><i>TOKEN</i></dt> 
<dd>The <i>TOKEN</i> to use as authentication for the control server.</dd> 
<dt><b>-C, --control-url </b><i>URL</i></dt> 
<dd>The bind <i>URL</i> to use for the control server and app. Use <i>auto</i> to use a temp unix server. This requires to use a <b>--control-token</b>, which needs to be given with every request to the control server (<i>token=foo</i>).</dd> 
<dt><b>-p, --pid </b><i>PID</i></dt> 
<dd>Define the TCP port to bind to. Use <b>-b</b> for more advanced options.</dd> 
<dt><b>-P, --pidfile </b><i>PATH</i></dt> 
<dd>Use the given path as PID file.</dd> 
<dt><b>-Q, --quiet</b></dt> 
<dd>Don't display messages.</dd> 
<dt><b>-S, --state </b><i>PATH</i></dt> 
<dd>Where the state file is.</dd> 
<dt><b>-H, --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a control server and use <b>pumactl</b>(1) to interact with the control server to restart <b>puma</b>.</p>
<p><b>puma --control-url tcp://127.0.0.1:9293 --control-token foo</b>
<br/>
<b>pumactl --control-url 'tcp://127.0.0.1:9293' --control-token foo restart</b></p> <h2>SEE ALSO</h2>
<p><b>puma</b>(1)</p>
<p>There is extensive documentation at &lt;https://puma.io/puma/&gt; and &lt;https://github.com/puma/puma&gt;.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
