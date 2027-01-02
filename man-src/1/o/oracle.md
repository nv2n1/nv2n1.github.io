---
title: "oracle(1)"
name: "oracle"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oracle/"
description: "oracle – server for the SPHINX password manager"
---

<p>oracle – server for the SPHINX password manager</p> <h2>SYNOPSIS</h2>
<pre><code>oracle [init]</code></pre><h2>DESCRIPTION</h2>
<p>The SPHINX protocol only makes sense if the server (called <i>oracle</i>) is located somewhere other than where you type your password. pwdsphinx comes with a server implemented in Python 3, which you can host off-site from your usual desktop or smartphone. For production deployments, <a href="https://github.com/stef/zphinx-zerver"><b>zphinx-zerver</b></a> is recommended over pwdsphinx. zphinx-zerver is a production-grade server implementation written in Zig that offers better reliability for hosting SPHINX services.</p>
<p>The server can be started simply by running oracle. It does not take any parameters.</p> <h2>CONFIGURATION</h2>
<p>The server can be configured using any of the following files:</p>
<ul> <li>/etc/sphinx/config</li> <li>~/.sphinxrc</li> <li>~/.config/sphinx/config</li> <li>./sphinx.cfg</li>
</ul>
<p>Files are parsed in the order listed above, so global settings can be overridden by per-user and per-directory settings.</p>
<p>Configuration is done by editing variables in the [server] section of the configuration file.</p>
<ul> <li>address: Determines on what address the server is listening. The default is localhost: you might want to change that to a specific IP address.</li> <li>port: Sets the port the server is listening on. The default is 2355. Another recommended port value is 443, which is allowed by most firewalls, while 2355 is not.</li> <li>ssl_key, ssl_cert: Required. Have no defaults, and must be set to point at a traditional TLS certificate and secret key file. It is recommended to not use self-signed certs, but CA-signed certs that are recognized widely by browsers and other TLS clients when possible.</li> <li>datadir: The data directory where all the device “secrets” are stored. This defaults to data/ in the current directory. Backup this directory regularly and securely, since the loss of this directory means users lose access to their passwords.</li> <li>verbose: Enables logging to standard output.</li> <li>timeout: Sets the TCP connection timeout. Increase for slow networks, with the caveat that this might lead to easier resource exhaustion, by blocking all workers.</li> <li>max_kids: Sets the maximum number of requests handled in parallel. The timeout config variable makes sure that all handlers are recycled in predictable time.</li> <li>rl_decay: Specifies the number of seconds after which a rate-limit level decays to an easier difficulty. Together with rl_threshold and rl_gracetime, these params are used to configure rate limiting.</li> <li>rl_threshold: Configures the number of failed attempts before increasing the difficulty level</li> <li>rl_gracetime: Sets the number of additional seconds allowed - beyond the max solution time fixed for a certain difficulty - before a rate-limiting puzzle expires.</li> <li>ltsigkey: Sets the path to the long-term signature private key. You can generate one by running oracle init. This will also create a public key and its Base64 encoded variant, which should be published to all potential users so that they can use your oracle in a threshold setup.</li>
</ul> <h2>INITIALIZING AN ORACLE</h2>
<p>Given a configuration, the oracle can generate its own long-term signature key by running:</p>
<dl> 
 
<dd> <pre>oracle init
    </pre> </dd>
</dl>
<p>This stores the private key at the location specified by ltsigkey and outputs the corresponding public key at the same location, with a .pub extension. The public key is also displayed as a Base64-encoded string on standard output.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>The max_kids and timeout settings can be used to control how many requests are served in parallel and how long each request can run. Without careful tuning, an attacker could launch a denial-of-service attack by keeping all max_kids connections busy.</p>
<p>Since the server only knows about failed authorizations for management operations (not incorrect master passwords for get requests), brute-force attempts can only be mitigated via rate limiting. Adjusting rl_* parameters allows you to make puzzles more difficult. On devices with less than 1GB RAM, you can increase the difficulty enough that they cannot solve the puzzles.</p>
<p>Rate limiting in general should not be noticeable, unless dozens of get requests are made to the same record. At the highest difficulty level, solving should take around 20–40 seconds, depending on CPU performance.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1), getpwd(1)</p>
