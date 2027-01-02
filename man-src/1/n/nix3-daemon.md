---
title: "nix3-daemon(1)"
name: "nix3-daemon"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-daemon/"
description: "nix daemon – daemon to perform store operations on behalf of non-root clients"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix daemon - daemon to perform store operations on behalf of non-root clients</p> <h2>Synopsis</h2>
<pre><code>nix daemon [option…]</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Run the daemon:</dd>
</dl>

<pre># nix daemon
</pre>
<dl> 
<dt>•</dt> 
<dd>Run the daemon and listen on standard I/O instead of binding to a UNIX socket:</dd>
</dl>

<pre># nix daemon --stdio
</pre>
<dl> 
<dt>•</dt> 
<dd>Run the daemon and force all connections to be trusted:</dd>
</dl>

<pre># nix daemon --force-trusted
</pre>
<dl> 
<dt>•</dt> 
<dd>Run the daemon and force all connections to be untrusted:</dd>
</dl>

<pre># nix daemon --force-untrusted
</pre>
<dl> 
<dt>•</dt> 
<dd>Run the daemon, listen on standard I/O, and force all connections to use Nix’s default trust:</dd>
</dl>

<pre># nix daemon --stdio --default-trust
</pre> <h2>Description</h2>
<p>This command runs the Nix daemon, which is a required component in multi-user Nix installations. It runs build tasks and other operations on the Nix store on behalf of non-root users. Usually you don’t run the daemon directly; instead it’s managed by a service management framework such as systemd on Linux, or launchctl on Darwin.</p>
<p>Note that this daemon does not fork into the background.</p> <h2>Systemd socket activation</h2>
<p>nix daemon supports systemd socket-based activation using the nix-daemon.socket unit in the Nix distribution. It supports listening on multiple addresses; for example, the following stanza in nix-daemon.socket makes the daemon listen on two Unix domain sockets:</p>

<pre>[Socket]
ListenStream=/nix/var/nix/daemon-socket/socket
ListenStream=/nix/var/nix/daemon-socket/socket-2
</pre> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--default-trust</dd>
<dd>Use Nix’s default trust.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--force-trusted</dd>
<dd>Force the daemon to trust connecting clients.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--force-untrusted</dd>
<dd>Force the daemon to not trust connecting clients. The connection is processed by the receiving daemon before forwarding commands.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--process-ops</dd>
<dd>Forces the daemon to process received commands itself rather than forwarding the commands straight to the remote store.</dd></dl>

<pre>      This is useful for the `mounted-ssh://` store where some actions need to be performed on the remote end but as connected user, and not as the user of the underlying daemon on the remote end.
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--stdio</dd>
<dd>Attach to standard I/O, instead of using UNIX socket(s).</dd></dl> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
