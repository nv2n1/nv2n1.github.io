---

title: "razor-report(1)"
name: "razor-report"
section: "1"
letter: "r"
url: "/docs/linux/man/1-razor-report/"
description: "\"razor-report\" – Razor Reporting Agent"
---

<p>&quot;razor-report&quot; – Razor Reporting Agent</p> <h2>SYNOPSIS</h2>
<pre><code>    razor-report [options]  file_with_mail_in_rfc822_format
    $ cat mail | razor-report
    $ razor-report ./mail 
    $ razor-report -d ./mail</code></pre><h2>DESCRIPTION</h2>
<p>&quot;razor-report&quot; is the Razor Reporting Agent which is used for reporting spam messages to a Razor Nomination Server. &quot;razor-report&quot; should be generally called from a MUA, although there are no restrictions on invoking it from the command-line. &quot;razor-report&quot; is a filter, which means that spam messages should be piped through it. By default, &quot;razor-report&quot; backgrounds and detaches itself from the control terminal at start-up.</p>
<p>If &quot;razor-report&quot; is passed more than one mail, it will report each against the database. Please use this with caution, we don't want the database filled up with mails incorrectly identified as spam. &quot;razor-report&quot; supports mbox-formatted files with 1 or more mails in them as well as files containing a single RFC 822 (non-mbox) mail. More than one file may be present on the command line, can be either a non-mbox or mbox in any order.</p>
<p>However, more than one non-mbox mail cannot be read from stdin. Both &quot;razor-report&quot; and <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1) require user authentication to work, see <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1). This allows the Razor Nomination Server to keep track of how many messages a user reports and revokes. The more messages a user correctly reports and/or correctly revokes, the more trust the user earns. Likewise, when messages are incorrectly reported or revoked, the trust goes down for that user. Highly trusted users will have the most affect on the Razor Catalogue.</p> <h2>USAGE</h2>
<p>&quot;razor-report&quot; takes following arguments:</p>
<dl> 
<dt>&quot;-h&quot;</dt> 
<dd>Print a usage message and exit.</dd> 
<dt>&quot;-v&quot;</dt> 
<dd>Print the version number and exit.</dd> 
<dt>&quot;-d | --verbose&quot;</dt> 
<dd>Print debugging information to stdout.</dd> 
<dt>&quot;-debuglevel=n | -dl=n&quot;</dt> 
<dd>Set debug level to 'n'. Default is 3 without &quot;-d&quot; option, 9 with.</dd> 
<dt>&quot;-whitelist=file&quot;</dt> 
<dd>Specify file to use for whitelisting. Overrides 'whitelist' option in &quot;razor-agent.conf&quot;.</dd> 
<dt>&quot;-s&quot;</dt> 
<dd>Simulate a check. Do everything except talk to the server.</dd> 
<dt>&quot;-conf=filename&quot;</dt> 
<dd>Specifies an alternate configuration file. If not specified, it is computed, see <b>razor-agents</b>(1) manpage for details. See <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5) manpage for various configuration options. The default is &quot;&lt;razorhome&gt;/razor-agent.conf&quot;.</dd> 
<dt>&quot;-home=dir&quot;</dt> 
<dd>Specify razorhome directory. This is where the configuration file, logfiles, identities, and server files live. If not specified, it is computed, see <b>razor-agents</b>(1) manpage for details.</dd> 
<dt>&quot;-logfile=file&quot;</dt> 
<dd>Specify file to log to instead of whats in configuration file. The default is &quot;&lt;razorhome&gt;/razor-agent.log&quot;.</dd> 
<dt>&quot;-ident=filename&quot;</dt> 
<dd>Specify an identify file to use for authenticating with Razor Servers. If not specified, &quot;&lt;razorhome&gt;/identity-&lt;user&gt;&quot; is used.</dd> 
<dt>&quot;-rs=razor.server.com&quot;</dt> 
<dd>Use this Razor Nomination Server instead of reading &quot;servers.nomination.lst&quot;.</dd> 
<dt>&quot;-H&quot;</dt> 
<dd>Compute and print the signature of the mail contents and exit. If &quot;-e=integer&quot; is not specified, all supported engines will be used.</dd> 
<dt>&quot;-S=string&quot;</dt> 
<dd>Accept a list of pre-computed (with &quot;-H&quot;) signatures on the command line, instead of computing one from mail content. Signatures can be submitted in hex or base64, but base64 is preferred. Requires &quot;-e=integer&quot;. Usage: <p>razor-report -e 1 -S a8a3d545adb73f9733675571ffeaf10cba87745b</p> </dd> 
<dt>&quot;-e=integer&quot;</dt> 
<dd>Specify engine used to create signatures. Must be 1, 2, 3, or 4 in this version. Engine 1, or &quot;-e=1&quot;, is used for Razor 1.x signatures. Used only with &quot;-S=string&quot; or &quot;-H&quot;.</dd> 
<dt>&quot;-ep4=string&quot;</dt> 
<dd>String used by engine 4 when computing signatures. Published by the Razor Nomination Servers and updated very frequently. Used only when &quot;-e=4&quot;.</dd> 
<dt>&quot;-i=filename&quot;</dt> 
<dd>Use identity from filename instead of reading &lt;razorhome&gt;/identity. Razor Servers compute trust for each unique identity. Razor Agents figure out the identity by a 2 step process. First, check if identity is specified via cmd-line (-i=file). If not there, then look in &lt;razorhome&gt; for identity file. If &lt;razorhome&gt; has no identity file, authentication will fail - you cannot report or revoke. See <b>razor-agents.conf</b>(5) for more on &lt;razorhome&gt;. ---fixme----</dd> 
<dt>&quot;-a&quot;</dt> 
<dd>Authenticate only. If authenticated, exit 0; if not, exit 1.</dd> 
<dt>&quot;-f&quot;</dt> 
<dd>Stay in foreground, do not detach and run in background.</dd>
</dl> <h2>INTEGRATION WITH MUTT</h2>
<p>Add the following line to &quot;mutt.conf&quot;</p>

<pre>     macro index S &quot;|/usr/bin/razor-report&quot;
</pre>
<p>Then press S on the spam message in &quot;mutt&quot; to report it with &quot;razor-report&quot;. Since &quot;razor-report&quot; forks, the control will return immediately.</p> <h2>AUTHORS</h2>
<p>Vipul Ved Prakash &lt;mail@vipul.net&gt;, and Chad Norwood &lt;chad@samo.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>razor-agents</b>(1), <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5), <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1), <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1), <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1), <b><a href="/docs/linux/man/5-razor-whitelist/">razor-whitelist</a></b>(5)</p> <h2>LICENSE</h2>
<p>This is free software, distributed under the Artistic License 2.0.</p>
