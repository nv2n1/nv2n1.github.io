---
title: "unicorn_rails(1)"
name: "unicorn_rails"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unicorn_rails/"
description: "unicorn_rails – unicorn launcher for Rails 1.x and 2.x users"
---

<p>unicorn_rails – unicorn launcher for Rails 1.x and 2.x users</p> <h2>SYNOPSIS</h2>
<pre><code>unicorn_rails [-c CONFIG_FILE] [-E RAILS_ENV] [-D] [RACKUP_FILE]</code></pre><h2>DESCRIPTION</h2>
<p>A rackup(1)-like command to launch ancient Rails (2.x and earlier) applications using Unicorn. Rails 3 (and later) support Rack natively, so users are encouraged to use unicorn(1) instead of unicorn_rails(1).</p>
<p>It is expected to be started in your Rails application root (RAILS_ROOT), but the &quot;working_directory&quot; directive may be used in the CONFIG_FILE.</p>
<p>The outward interface resembles rackup(1), the internals and default middleware loading is designed like the script/server command distributed with Rails.</p>
<p>While Unicorn takes a myriad of command-line options for compatibility with <a href="/docs/linux/man/1-ruby/">ruby</a>(1) and rackup(1), it is recommended to stick to the few command-line options specified in the SYNOPSIS and use the CONFIG_FILE as much as possible.</p> <h2>UNICORN OPTIONS</h2>
<dl> 
<dt><b>-c, --config-file CONFIG_FILE</b></dt> 
<dd>Path to the Unicorn-specific config file. The config file is implemented as a Ruby DSL, so Ruby code may executed. See the RDoc/ri for the <i>Unicorn::Configurator</i> class for the full list of directives available from the DSL. Using an absolute path for for CONFIG_FILE is recommended as it makes multiple instances of Unicorn easily distinguishable when viewing <a href="/docs/linux/man/1-ps/">ps</a>(1) output.</dd>
</dl>

<dl> 
<dt><b>-D, --daemonize</b></dt> 
<dd>Run daemonized in the background. The process is detached from the controlling terminal and stdin is redirected to &quot;/dev/null&quot;. Unlike many common UNIX daemons, we do not chdir to &quot;/&quot; upon daemonization to allow more control over the startup/upgrade process. Unless specified in the CONFIG_FILE, stderr and stdout will also be redirected to &quot;/dev/null&quot;. Daemonization will <i>skip</i> loading of the <i>Rails::Rack::LogTailer</i> middleware under Rails &gt;= 2.3.x. By default, unicorn_rails(1) will create a PID file in <i>&quot;RAILS_ROOT/tmp/pids/unicorn.pid&quot;</i>. You may override this by specifying the &quot;pid&quot; directive to override this Unicorn config file.</dd>
</dl>

<dl> 
<dt><b>-E, --env RAILS_ENV</b></dt> 
<dd>Run under the given RAILS_ENV. This sets the RAILS_ENV environment variable. Acceptable values are exactly those you expect in your Rails application, typically &quot;development&quot; or &quot;production&quot;.</dd>
</dl>

<dl> 
<dt><b>-l, --listen ADDRESS</b></dt> 
<dd>Listens on a given ADDRESS. ADDRESS may be in the form of HOST:PORT or PATH, HOST:PORT is taken to mean a TCP socket and PATH is meant to be a path to a UNIX domain socket. Defaults to &quot;0.0.0.0:8080&quot; (all addresses on TCP port 8080). For production deployments, specifying the &quot;listen&quot; directive in CONFIG_FILE is recommended as it allows fine-tuning of socket options.</dd>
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
<dt><b>--path PATH</b></dt> 
<dd>Mounts the Rails application at the given PATH (instead of &quot;/&quot;). This is equivalent to setting the RAILS_RELATIVE_URL_ROOT environment variable. This is only supported under Rails 2.3 or later at the moment.</dd>
</dl>
 <h2>RUBY OPTIONS</h2>
<dl> 
<dt><b>-e, --eval LINE</b></dt> 
<dd>Evaluate a LINE of Ruby code. This evaluation happens immediately as the command-line is being parsed.</dd>
</dl>

<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Turn on debug mode, the $DEBUG variable is set to true. For Rails &gt;= 2.3.x, this loads the <i>Rails::Rack::Debugger</i> middleware.</dd>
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
 <h2>RACKUP FILE</h2>
<p>This defaults to &quot;config.ru&quot; in RAILS_ROOT. It should be the same file used by rackup(1) and other Rack launchers, it uses the <i>Rack::Builder</i> DSL. Unlike many other Rack applications, RACKUP_FILE is completely <i>optional</i> for Rails, but may be used to disable some of the default middleware for performance.</p>
<p>Embedded command-line options are mostly parsed for compatibility with rackup(1) but strongly discouraged.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The RAILS_ENV variable is set by the aforementioned -E switch. The RAILS_RELATIVE_URL_ROOT is set by the aforementioned --path switch. Either of these variables may also be set in the shell or the Unicorn CONFIG_FILE. All application or library-specific environment variables (e.g. TMPDIR, RAILS_ASSET_ID) may always be set in the Unicorn CONFIG_FILE in addition to the spawning shell. When transparently upgrading Unicorn, all environment variables set in the old master process are inherited by the new master process. Unicorn only uses (and will overwrite) the UNICORN_FD environment variable internally when doing transparent upgrades.</p> <h2>SIGNALS</h2>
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
<p>See the SIGNALS (https://yhbt.net/unicorn/SIGNALS.html) document for full description of all signals used by Unicorn.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>unicorn(1)</dd> 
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
