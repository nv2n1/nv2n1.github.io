---
title: "ClamAV::Client(3)"
name: "clamav-client"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clamav-client/"
description: "ClamAV::Client – A client class for the ClamAV \"clamd\" virus scanner daemon"
---

<p>ClamAV::Client – A client class for the ClamAV &quot;clamd&quot; virus scanner daemon</p> <h2>VERSION</h2>
<p>0.11</p> <h2>SYNOPSIS</h2>
<h3>Creating a scanner client</h3><pre><code>    use ClamAV::Client;
    # Try using socket options from clamd.conf, or use default socket:
    my $scanner = ClamAV::Client-&gt;new();
    # Use a local Unix domain socket:
    my $scanner = ClamAV::Client-&gt;new(
        socket_name     =&gt; '/var/run/clamav/clamd.ctl'
    );
    
    # Use a TCP socket:
    my $scanner = ClamAV::Client-&gt;new(
        socket_host     =&gt; '127.0.0.1',
        socket_port     =&gt; 3310
    );
    
    die("ClamAV daemon not alive")
        if not defined($scanner) or not $scanner-&gt;ping();</code></pre><h3>Daemon maintenance</h3><pre><code>    my $version = $scanner-&gt;version;
                            # Retrieve the ClamAV version string.
    
    $scanner-&gt;reload();     # Reload the malware pattern database.
    
    $scanner-&gt;quit();       # Terminates the ClamAV daemon.
    $scanner-&gt;shutdown();   # Likewise.</code></pre><h3>Path scanning (lazy)</h3><pre><code>    # Scan a single file or a whole directory structure,
    # and stop at the first infected file:
    my ($path, $result) = $scanner-&gt;scan_path($path);
    my ($path, $result) = $scanner-&gt;scan_path(
        $path, ClamAV::Client::SCAN_MODE_NORMAL );
    my ($path, $result) = $scanner-&gt;scan_path(
        $path, ClamAV::Client::SCAN_MODE_RAW );</code></pre><h3>Path scanning (complete)</h3><pre><code>    # Scan a single file or a whole directory structure,
    # and scan all files without stopping at the first infected one:
    my %results = $scanner-&gt;scan_path_complete($path);
    while (my ($path, $result) = each %results) { ... }</code></pre><h3>Other scanning methods</h3><pre><code>    # Scan a stream, i.e. read from an I/O handle:
    my $result = $scanner-&gt;scan_stream($handle);
    
    # Scan a scalar value:
    my $result = $scanner-&gt;scan_scalar(\$value);</code></pre><h2>DESCRIPTION</h2>
<p><b>ClamAV::Client</b> is a class acting as a client for a ClamAV &quot;clamd&quot; virus scanner daemon. The daemon may run locally or on a remote system as <b>ClamAV::Client</b> can use both Unix domain sockets and TCP/IP sockets. The full functionality of the &quot;clamd&quot; client/server protocol is supported.</p> <h3>Constructor</h3>
<p>The following constructor is provided:</p>
<dl> 
<dt><b>new(%options)</b>: RETURNS ClamAV::Client</dt> 
<dd>Creates a new &quot;ClamAV::Client&quot; object. If <i>no</i> socket options are specified, first the socket options from the local &quot;clamd.conf&quot; configuration file are tried, then the Unix domain socket &quot;/var/run/clamav/clamd.ctl&quot; is tried, then finally the TCP/IP socket at 127.0.0.1 on port 3310 is tried. If either Unix domain or TCP/IP socket options are explicitly specified, only these are used. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>socket_name</b></dt> 
<dd>A scalar containing the absolute name of the local Unix domain socket. Defaults to <b>'/var/run/clamav/clamd.ctl'</b>.</dd> 
<dt><b>socket_host</b></dt> 
<dd>A scalar containing the name or IP address of the TCP/IP socket. Defaults to <b>'127.0.0.1'</b>.</dd> 
<dt><b>socket_port</b></dt> 
<dd>A scalar containing the port number of the TCP/IP socket. Defaults to <b>3310</b>.</dd>
</dl>  <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<p><i>Daemon maintenance</i></p>
<dl> 
<dt><b>ping</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Returns <b>true</b> ('PONG') if the ClamAV daemon is alive. Throws a ClamAV::Client::Error exception otherwise.</dd> 
<dt><b>version</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Returns the version string of the ClamAV daemon.</dd> 
<dt><b>reload</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Instructs the ClamAV daemon to reload its malware database. Returns <b>true</b> if the reloading succeeds, or throws a ClamAV::Client::Error exception otherwise.</dd> 
<dt><b>quit</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
 
<dt><b>shutdown</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Terminates the ClamAV daemon. Returns <b>true</b> if the termination succeeds, or throws a ClamAV::Client::Error exception otherwise.</dd> 
<dt><b>scan_path($path)</b>: RETURNS SCALAR, SCALAR; THROWS ClamAV::Client::Error</dt> 
 
<dt><b>scan_path($path, </b><b>$scan_mode</b><b>)</b>: RETURNS SCALAR, SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Scans a single file or a whole directory structure, and stops at the first infected file found. The specified path must be absolute. A scan mode may be specified: a mode of <b>ClamAV::Client::SCAN_MODE_NORMAL</b> (which is the default) causes a normal scan (&quot;SCAN&quot;) with archive support enabled, a mode of <b>ClamAV::Client::SCAN_MODE_RAW</b> causes a raw scan with archive support disabled. <p>If an infected file is found, returns a list consisting of the path of the file and the name of the malware signature that matched the file. Otherwise, returns the originally specified path and <b>undef</b>.</p> </dd> 
<dt><b>scan_path_complete($path)</b>: RETURNS HASH; THROWS ClamAV::Client::Error</dt> 
<dd>Scans a single file or a whole directory structure <i>completely</i>, not stopping at the first infected file found. The specified path must be absolute. Only the normal, non-raw mode is supported for complete scans by ClamAV. <p>Returns a hash with a list of infected files found, with the file paths as the keys and the matched malware signature names as the values.</p> </dd> 
<dt><b>scan_stream($handle)</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Scans a stream, that is, reads from an I/O handle. If the stream is found to be infected, returns the name of the matching malware signature, <b>undef</b> otherwise.</dd> 
<dt><b>scan_scalar(\$value)</b>: RETURNS SCALAR; THROWS ClamAV::Client::Error</dt> 
<dd>Scans the value referenced by the given scalarref. If the value is found to be infected, returns the name of the matching malware signature, <b>undef</b> otherwise.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The clamd and clamav man-pages.</p> <h2>AVAILABILITY and SUPPORT</h2>
<p>The latest version of ClamAV::Client is available on CPAN and at &lt;http://www.mehnle.net/software/clamav-client&gt;.</p>
<p>Support is usually (but not guaranteed to be) given by the author, Julian Mehnle &lt;julian@mehnle.net&gt;.</p> <h2>AUTHOR and LICENSE</h2>
<p>ClamAV::Client is Copyright (C) 2004-2005 Julian Mehnle &lt;julian@mehnle.net&gt;.</p>
<p>ClamAV::Client is free software. You may use, modify, and distribute it under the same terms as Perl itself, i.e. under the GNU GPL or the Artistic License.</p>
