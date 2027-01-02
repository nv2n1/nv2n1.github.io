---
title: "unicorn(1)"
name: "unicorn"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unicorn/"
description: "unicorn – a rackup-like command to launch the Unicorn HTTP server"
---

<p>unicorn – a rackup-like command to launch the Unicorn HTTP server</p> <h2>SYNOPSIS</h2>
<pre><code>unicorn [-c CONFIG_FILE] [-E RACK_ENV] [-D] [RACKUP_FILE]</code></pre><h2>DESCRIPTION</h2>
<p>A rackup(1)-like command to launch Rack applications using Unicorn. It is expected to be started in your application root (APP_ROOT), but the &quot;working_directory&quot; directive may be used in the CONFIG_FILE.</p>
<p>While unicorn takes a myriad of command-line options for compatibility with <a href="/docs/linux/man/1-ruby/">ruby</a>(1) and rackup(1), it is recommended to stick to the few command-line options specified in the SYNOPSIS and use the CONFIG_FILE as much as possible.</p> <h2>RACKUP FILE</h2>
<p>This defaults to &quot;config.ru&quot; in APP_ROOT. It should be the same file used by rackup(1) and other Rack launchers, it uses the <i>Rack::Builder</i> DSL.</p>
<p>Embedded command-line options are mostly parsed for compatibility with rackup(1) but strongly discouraged.</p> <h2>UNICORN OPTIONS</h2>
<dl> 
<dt><b>-c, --config-file CONFIG_FILE</b></dt> 
<dd>Path to the Unicorn-specific config file. The config file is implemented as a Ruby DSL, so Ruby code may executed. See the RDoc/ri for the <i>Unicorn::Configurator</i> class for the full list of directives available from the DSL. Using an absolute path for for CONFIG_FILE is recommended as it makes multiple instances of Unicorn easily distinguishable when viewing <a href="/docs/linux/man/1-ps/">ps</a>(1) output.</dd>
</dl>

<dl> 
<dt><b>-D, --daemonize</b></dt> 
<dd>Run daemonized in the background. The process is detached from the controlling terminal and stdin is redirected to &quot;/dev/null&quot;. Unlike many common UNIX daemons, we do not chdir to &quot;/&quot; upon daemonization to allow more control over the startup/upgrade process. Unless specified in the CONFIG_FILE, stderr and stdout will also be redirected to &quot;/dev/null&quot;.</dd>
</dl>

<dl> 
<dt><b>-E, --env RACK_ENV</b></dt> 
<dd>Run under the given RACK_ENV. See the RACK ENVIRONMENT section for more details.</dd>
</dl>

<dl> 
<dt><b>-l, --listen ADDRESS</b></dt> 
<dd>Listens on a given ADDRESS. ADDRESS may be in the form of HOST:PORT or PATH, HOST:PORT is taken to mean a TCP socket and PATH is meant to be a path to a UNIX domain socket. Defaults to &quot;0.0.0.0:8080&quot; (all addresses on TCP port 8080) For production deployments, specifying the &quot;listen&quot; directive in CONFIG_FILE is recommended as it allows fine-tuning of socket options.</dd>
</dl>

<dl> 
<dt><b>-N, --no-default-middleware</b></dt> 
<dd>Disables loading middleware implied by RACK_ENV. This bypasses the configuration documented in the RACK ENVIRONMENT section, but still allows RACK_ENV to be used for application/framework-specific purposes.</dd>
</dl>
 <h2>RACKUP COMPATIBILITY OPTIONS</h2>
<dl> 
<dt><b>-o, --host HOST</b></dt> 
<dd>Listen on a TCP socket belonging to HOST, default is &quot;0.0.0.0&quot; (all addresses). If specified multiple times on the command-line, only the last-specified value takes effect. This option only exists for compatibility with the rackup(1) command, use of &quot;-l&quot;/&quot;--listen&quot; switch is recommended instead.</dd>
</dl>

<dl> 
<dt><b>-p, --port PORT</b></dt> 
<dd>Listen on the specified TCP PORT, default is 8080. If specified multiple times on the command-line, only the last-specified value takes effect. This option only exists for compatibility with the rackup(1) command, use of &quot;-l&quot;/&quot;--listen&quot; switch is recommended instead.</dd>
</dl>

<dl> 
<dt><b>-s, --server SERVER</b></dt> 
<dd>No-op, this exists only for compatibility with rackup(1).</dd>
</dl>
 <h2>RUBY OPTIONS</h2>
<dl> 
<dt><b>-e, --eval LINE</b></dt> 
<dd>Evaluate a LINE of Ruby code. This evaluation happens immediately as the command-line is being parsed.</dd>
</dl>

<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Turn on debug mode, the $DEBUG variable is set to true.</dd>
</dl>

<dl> 
<dt><b>-w, --warn</b></dt> 
<dd>Turn on verbose warnings, the $VERBOSE variable is set to true.</dd>
</dl>

<dl> 
<dt><b>-I, --include PATH</b></dt> 
<dd>specify $LOAD_PATH. PATH will be prepended to $LOAD_PATH. The ':' character may be used to delimit multiple directories. This directive may be used more than once. Modifications to $LOAD_PATH take place immediately and in the order they were specified on the command-line.</dd>
</dl>

<dl> 
<dt><b>-r, --require LIBRARY</b></dt> 
<dd>require a specified LIBRARY before executing the application. The &quot;require&quot; statement will be executed immediately and in the order they were specified on the command-line.</dd>
</dl>
 <h2>SIGNALS</h2>
<p>The following UNIX signals may be sent to the master process:</p>
<dl> 
<dt>•</dt> 
<dd>HUP - reload config file, app, and gracefully restart all workers</dd> 
<dt>•</dt> 
<dd>INT/TERM - quick shutdown, kills all workers immediately</dd> 
<dt>•</dt> 
<dd>QUIT - graceful shutdown, waits for workers to finish their current request before finishing.</dd> 
<dt>•</dt> 
<dd>USR1 - reopen all logs owned by the master and all workers See Unicorn::Util.reopen_logs for what is considered a log.</dd> 
<dt>•</dt> 
<dd>USR2 - reexecute the running binary. A separate QUIT should be sent to the original process once the child is verified to be up and running.</dd> 
<dt>•</dt> 
<dd>WINCH - gracefully stops workers but keep the master running. This will only work for daemonized processes.</dd> 
<dt>•</dt> 
<dd>TTIN - increment the number of worker processes by one</dd> 
<dt>•</dt> 
<dd>TTOU - decrement the number of worker processes by one</dd>
</dl>
<p>See the SIGNALS (https://yhbt.net/unicorn/SIGNALS.html) document for full description of all signals used by Unicorn.</p> <h2>RACK ENVIRONMENT</h2>
<p>Accepted values of RACK_ENV and the middleware they automatically load (outside of RACKUP_FILE) are exactly as those in rackup(1):</p>
<dl> 
<dt>•</dt> 
<dd>development - loads Rack::CommonLogger, Rack::ShowExceptions, and <br/> Rack::Lint middleware</dd> 
<dt>•</dt> 
<dd>deployment - loads Rack::CommonLogger middleware</dd> 
<dt>•</dt> 
<dd>none - loads no middleware at all, relying entirely on RACKUP_FILE</dd>
</dl>
<p>All unrecognized values for RACK_ENV are assumed to be &quot;none&quot;. Production deployments are strongly encouraged to use &quot;deployment&quot; or &quot;none&quot; for maximum performance.</p>
<p>As of Unicorn 0.94.0, RACK_ENV is exported as a process-wide environment variable as well. While not current a part of the Rack specification as of Rack 1.0.1, this has become a de facto standard in the Rack world.</p>
<p>Note the Rack::ContentLength middleware is also loaded by &quot;deployment&quot; and &quot;development&quot;, but no other values of RACK_ENV. If needed, they must be individually specified in the RACKUP_FILE, some frameworks do not require them.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The RACK_ENV variable is set by the aforementioned -E switch. All application or library-specific environment variables (e.g. TMPDIR) may always be set in the Unicorn CONFIG_FILE in addition to the spawning shell. When transparently upgrading Unicorn, all environment variables set in the old master process are inherited by the new master process. Unicorn only uses (and will overwrite) the UNICORN_FD environment variable internally when doing transparent upgrades.</p>
<p>UNICORN_FD is a comma-delimited list of one or more file descriptors used to implement USR2 upgrades. Init systems may bind listen sockets itself and spawn unicorn with UNICORN_FD set to the file descriptor numbers of the listen socket(s).</p>
<p>As of unicorn 5.0, LISTEN_PID and LISTEN_FDS are used for socket activation as documented in the <a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a>(3) manpage. Users relying on this feature do not need to specify a listen socket in the unicorn config file.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><i>Rack::Builder</i> ri/RDoc</dd> 
<dt>•</dt> 
<dd><i>Unicorn::Configurator</i> ri/RDoc <a href="https://yhbt.net/unicorn/Unicorn/Configurator.html">https://yhbt.net/unicorn/Unicorn/Configurator.html</a></dd> 
<dt>•</dt> 
<dd>unicorn RDoc <a href="https://yhbt.net/unicorn/">https://yhbt.net/unicorn/</a></dd> 
<dt>•</dt> 
<dd>Rack RDoc <a href="https://www.rubydoc.info/github/rack/rack/">https://www.rubydoc.info/github/rack/rack/</a></dd> 
<dt>•</dt> 
<dd>Rackup HowTo <a href="https://github.com/rack/rack/wiki/(tutorial)-rackup-howto">https://github.com/rack/rack/wiki/(tutorial)-rackup-howto</a></dd>
</dl> <h2>AUTHORS</h2>
<p>The Unicorn Community &lt;unicorn-public@yhbt.net&gt;.</p>
