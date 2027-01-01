---
title: "puma(1)"
name: "puma"
section: "1"
letter: "p"
url: "/docs/linux/man/1-puma/"
description: "puma – fast, concurrent web server for ruby and rack"
---

<p>puma – fast, concurrent web server for ruby and rack</p>
 <h2>USAGE</h2>
<p><b>puma [options...]</b><i> [rackup file]</i></p>
<p><b>puma [-h | --help | -V | --version]</b></p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-b, --bind </b><i>URI</i></dt> 
<dd>URI to bind to (tcp://, unix://, ssl://).</dd> 
<dt><b>-C, --config </b><i>PATH</i></dt> 
<dd>Load given path as a config file.</dd> 
<dt><b>--control </b><i>URL</i></dt> 
<dd>DEPRECATED alias for <b>--control-url</b>.</dd> 
<dt><b>--control-token </b><i>TOKEN</i></dt> 
<dd>The <i>TOKEN</i> to use as authentication for the control server.</dd> 
<dt><b>--control-url </b><i>URL</i></dt> 
<dd>The bind <i>URL</i> to use for the control server and app. Use <i>auto</i> to use a temp unix server. This requires to use a <b>--control-token</b>, which needs to be given with every request to the control server (<i>token=foo</i>).</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Demonize the server into the background.</dd> 
<dt><b>--debug</b></dt> 
<dd>Show low level debugging information.</dd> 
<dt><b>--dir </b><i>DIR</i></dt> 
<dd>Change to given directory before starting.</dd> 
<dt><b>-e, --environment </b><i>ENVIRONMENT</i></dt> 
<dd>The environment to run the Rack app on. Default <i>development</i>.</dd> 
<dt><b>-I, --include </b><i>PATH</i></dt> 
<dd>Specify <b>$LOAD_PATH</b> directories.</dd> 
<dt><b>-p, --port </b><i>PORT</i></dt> 
<dd>Define the TCP port to bind to. Use <b>-b</b> for more advanced options.</dd> 
<dt><b>--pidfile </b><i>PATH</i></dt> 
<dd>Use the given path as PID file.</dd> 
<dt><b>--preload</b></dt> 
<dd>Preload the application. This loads all the application code prior to forking. Preloading reduces total memory usage of an application and is only available in cluster mode.</dd> 
<dt><b>--prune-bundler</b></dt> 
<dd>Prune out the bundler env if possible.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not log requests internally. Default: <i>true</i>.</dd> 
<dt><b>-v, --log-requests</b></dt> 
<dd>Log requests as they occur.</dd> 
<dt><b>-R, --restart-cmd </b><i>CMD</i></dt> 
<dd>The <b>puma</b> command to run during a hot restart. Default: <i>inferred</i>.</dd> 
<dt><b>-S, --state </b><i>PATH</i></dt> 
<dd>Where to store the state details.</dd> 
<dt><b>-t, --threads </b><i>INT</i></dt> 
<dd>Min:max threads to use. Puma will automatically scale the number of threads, from the minimum until it caps out at the maximum, based on how much traffic is present. Default: <i>0:16</i>.</dd> 
<dt><b>--tcp-mode</b></dt> 
<dd>Run the app in raw TCP mode instead of HTTP mode.</dd> 
<dt><b>--early-hints</b></dt> 
<dd>Enable early hints support.</dd> 
<dt><b>-w, --workers </b><i>COUNT</i></dt> 
<dd>Activate cluster mode and define number of worker processes to create. In this mode workers are forked from a master process. Each child process still has its own thread pool and the <b>-t</b> setting is per worker.</dd> 
<dt><b>--tag </b><i>NAME</i></dt> 
<dd>Additional text to display in process listing.</dd> 
<dt><b>--redirect-stdout </b><i>FILE</i></dt> 
<dd>Redirect <b>STDOUT</b> to a specific file.</dd> 
<dt><b>--redirect-stderr </b><i>FILE</i></dt> 
<dd>Redirect <b>STDERR</b> to a specific file.</dd> 
<dt><b>--[no-]redirect-append</b></dt> 
<dd>Append to redirected files.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples show how to bind TCP or sockets:</p>
<p>Bind Puma to a socket with the -b (or --bind) flag:</p>
<p><b>puma -b tcp://127.0.0.1:9292</b></p>
<p>To use a UNIX Socket instead of TCP:</p>
<p><b>puma -b unix:///var/run/puma.sock</b></p>
<p>To change the permissions of the UNIX socket, add a umask parameter:</p>
<p><b>puma -b 'unix:///var/run/puma.sock?umask=0111'</b></p>
<p>In need of a bit of security use SSL sockets:</p>
<p><b>puma -b 'ssl://127.0.0.1:9292?key=path_to_key&amp;cert=path_to_cert'</b></p>
<p>The following example show how to Create a control server and use <b>pumactl</b>(1) to interact with the control server to restart <b>puma</b>.</p>
<p><b>puma --control-url tcp://127.0.0.1:9293 --control-token foo</b>
<br/>
<b>pumactl --control-url 'tcp://127.0.0.1:9293' --control-token foo restart</b></p> <h2>CONFIGURATION FILE</h2>
<p><b>puma</b> will look for a configuration file at <i>config/puma.rb</i>. If an environment is specified, either via the <b>-e</b> and <b>--environment</b> flags, or through the <i>RACK_ENV</i> or the <i>RAILS_ENV</i> environment variables, it looks for configuration at <i>config/puma/&lt;environment_name&gt;.rb</i>.</p>
<p>The <b>-C</b> flag allows one to pass on a custom configuration location. If the value specified is a dash (<i>-</i>) <b>puma</b> won't look for any configuration file:</p>

<p><b>puma -C &quot;-&quot;</b></p>
 <h2>SEE ALSO</h2>
<p>There is extensive documentation at &lt;https://puma.io/puma/&gt; and &lt;https://github.com/puma/puma&gt;.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
