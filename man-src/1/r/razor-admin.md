---

title: "razor-admin(1)"
name: "razor-admin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-razor-admin/"
description: "\"razor-admin\" – Razor Registering Agent"
---

<p>&quot;razor-admin&quot; – Razor Registering Agent</p> <h2>SYNOPSIS</h2>
<pre><code>    razor-admin [options]  [ -register | -create | -discover ]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;razor-admin&quot; is the Razor Agent that performs administrative functions, most notably registering (-register)</p> <h2>USAGE</h2>
<p>&quot;razor-admin&quot; must have one of the following arguments:</p>
<dl> 
<dt>&quot;-register&quot;</dt> 
<dd>Registers a new identity, used for authenticating with Razor Nomination Servers. Identities are a user + password pair stored in &quot;&lt;razorhome&gt;/identity-&lt;user&gt;&quot;. The first time &quot;razor-admin -register&quot; exits successfully, a symlink &quot;identity&quot; is created to point to the active &quot;identity-&lt;user&gt;&quot; file. After that, new identities can be created, but in order to use them the symlink &quot;identity&quot; must be changed to point to them. In general, it should be called once from the command line. Exits 0 for success, exits 1 on failure with a human-readable output message. <p>Both <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1) and <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1) require user authentication to work, <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1) does not. This allows the Razor Nomination Server to keep track of how many messages a user reports and revokes. The more messages a user correctly reports and/or correctly revokes, the more trust the user earns. Likewise, when messages are incorrectly reported or revoked, the trust goes down for that user. Highly trusted users will have the most affect on the Razor database.</p> </dd> 
<dt>&quot;-discover&quot;</dt> 
<dd>Force discovery. This will create &quot;server.*.lst&quot; files in &lt;razorhome&gt;.</dd> 
<dt>&quot;-create&quot;</dt> 
<dd>Explicitly creates &quot;razor-agent.conf&quot; file in &lt;razorhome&gt;, as well as &lt;razorhome&gt; if it does not exist. Normally loads &quot;/etc/razor/razor-agent.conf&quot; if it exists, using defaults for anything not found. Does not attempt to register with server, but will do discovery, see &quot;-discover&quot;.</dd>
</dl> <h2>OPTIONS</h2>
<p>&quot;razor-admin&quot; takes following optional arguments:</p>
<dl> 
<dt>&quot;-h&quot;</dt> 
<dd>Print a usage message and exit.</dd> 
<dt>&quot;-v&quot;</dt> 
<dd>Print the version number and exit.</dd> 
<dt>&quot;-d | --verbose&quot;</dt> 
<dd>Print debugging information.</dd> 
<dt>&quot;-debuglevel=n | -dl=n&quot;</dt> 
<dd>Set debug level to 'n'. Default is 3 without &quot;-d&quot; option, 9 with.</dd> 
<dt>&quot;-s&quot;</dt> 
<dd>Simulate a check. Do everything except talk to the server.</dd> 
<dt>&quot;-conf=filename&quot;</dt> 
<dd>Specifies an alternate configuration file. If not specified, it is computed, see <b>razor-agents</b>(1) manpage for details. See <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5) manpage for various configuration options. The default is &quot;&lt;razorhome&gt;/razor-agent.conf&quot;.</dd> 
<dt>&quot;-home=directory&quot;</dt> 
<dd>Specify razorhome directory. This is where the configuration file, logfiles, identities, and server files live. If not specified, it is computed, see <b>razor-agents</b>(1) manpage for details.</dd> 
<dt>&quot;-logfile=file&quot;</dt> 
<dd>Specify file to log to instead of what is in the configuration file. The default is &quot;&lt;razorhome&gt;/razor-agent.log&quot;.</dd> 
<dt>&quot;-ident=filename&quot;</dt> 
<dd>Specify an identify file to use for storing a newly registered identity. If not specified, &quot;&lt;razorhome&gt;/identity-&lt;user&gt;&quot; is used.</dd> 
<dt>&quot;-rs=razor.server.com&quot;</dt> 
<dd>Use this Razor Nomination Server instead of reading &quot;servers.nomination.lst&quot;.</dd> 
<dt>&quot;-user=user@domain.com&quot;</dt> 
<dd>Request to be known as this username. Must be less than 64 chars and may contain A-Z, a-z, 0-9, as well printable chars [ex: - _ @ . + / ]. If not specified, a username will be assigned. Razor users are encouraged to use their email addresses as their username.</dd> 
<dt>&quot;-pass=password&quot;</dt> 
<dd>Request this password. Valid chars are the same as for -user. If not specified, it will be assigned.</dd> 
<dt>&quot;-l&quot;</dt> 
<dd>The identity created during this &quot;razor-admin&quot; becomes the default. Normally, the first identity file created by &quot;razor-admin&quot; is the default one used.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>razor-admin -d -create</dt> 
<dd>With no global razorhome defined (default) in /etc/razor/razor-agents.conf, creates .razor directory in user's home directory. <p>With global razorhome defined in /etc/razor/razor-agents.conf, will try to use that one, will fail if it does not have correct permissions.</p> </dd> 
<dt>razor-admin -register</dt> 
<dd>Registers a new identity, storing it in &lt;lt&gt;razorhome&lt;gt&gt;. User and pass will be server generated. An identity is required for <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1) and <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1).</dd> 
<dt>razor-admin -register -user me@a.com</dt> 
<dd>Attempts to register a new identity using the user name 'me\@a.com'. Will fail if user is already taken.</dd> 
<dt>razor-admin -d -create -home=/home/me/.razor</dt> 
<dd>Creates .razor directory in user's home directory, which will then be the default home unless specified from cmd-line. Sends debugging information to stdout, and does not talk to any Razor Servers.</dd> 
<dt>razor-admin -d -create -home=/etc/razor</dt> 
<dd>Creates global razorhome, /etc/razor. This is the magic directory that will be consulted if no razorhome is specified on the cmd-line or found in user's home directory.</dd>
</dl> <h2>AUTHORS</h2>
<p>Vipul Ved Prakash &lt;mail@vipul.net&gt;, and Chad Norwood &lt;chad@samo.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>razor-agents</b>(1), <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5), <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1), <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1), <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1), <b><a href="/docs/linux/man/5-razor-whitelist/">razor-whitelist</a></b>(5)</p> <h2>LICENSE</h2>
<p>This is free software, distributed under the Artistic License 2.0.</p>
