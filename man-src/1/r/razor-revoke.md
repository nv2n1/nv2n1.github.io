---

title: "razor-revoke(1)"
name: "razor-revoke"
section: "1"
letter: "r"
url: "/docs/linux/man/1-razor-revoke/"
description: "\"razor-revoke\" – Razor Revoking Agent"
---

<p>&quot;razor-revoke&quot; – Razor Revoking Agent</p> <h2>SYNOPSIS</h2>
<pre><code>    razor-revoke [options]  file_with_mail_in_rfc822_format
    $ cat mail | razor-revoke
    $ razor-revoke ./mail 
    $ razor-revoke -d ./mail</code></pre><h2>DESCRIPTION</h2>
<p>&quot;razor-revoke&quot; is the Razor Revoking Agent which is used for reporting messages as NOT spam to a Razor Nomination Server. For instance, it can be invoked if a check incorrectly marked a message as spam or after a message was incorrectly reported as spam. &quot;razor-revoke&quot; should be generally called from a MUA, although there are no restrictions on invoking it from the command-line. &quot;razor-revoke&quot; is a filter, which means that spam messages should be piped through it. By default, &quot;razor-revoke&quot; backgrounds and detaches itself from the control terminal at start-up.</p>
<p>If &quot;razor-revoke&quot; is passed more than one mail, it will revoke each against the database. Please use this with caution, we don't want the database to have inaccurate information. &quot;razor-revoke&quot; supports mbox-formatted files with 1 or more mails in them as well as files containing a single RFC 822 (non-mbox) mail. More than one file may be present on the command line, can be either a non-mbox or mbox in any order. However, more than one non-mbox mail cannot be read from stdin.</p>
<p>Both <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1) and &quot;razor-revoke&quot; require user authentication to work, see <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1). This allows the Razor Nomination Server to keep track of how many messages a user reports and revokes. The more messages a user correctly reports and/or correctly revokes, the more trust the user earns. Likewise, when messages are incorrectly reported or revoked, the trust goes down for that user. Highly trusted users will have the most affect on the Razor database.</p>
<p>Note that even after a successful revoke, a mail might still be considered spam in the Razor Catalogue. For instance, this can occur if more trusted users consider the mail spam than not spam.</p> <h2>USAGE</h2>
<p>&quot;razor-revoke&quot; takes following arguments:</p>
<dl> 
<dt>&quot;-h&quot;</dt> 
<dd>Print a usage message and exit.</dd> 
<dt>&quot;-v&quot;</dt> 
<dd>Print the version number and exit.</dd> 
<dt>&quot;-d | --verbose&quot;</dt> 
<dd>Print debugging information.</dd> 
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
<dt>&quot;-M | --mbox&quot;</dt> 
<dd>Accept a mailbox name on the command line and revoke every mail in the mailbox against the database. If in foreground, &quot;-f&quot;, &quot;razor-revoke&quot; will print out the mail number of every mail that was accepted by the Catalogue server.  <pre> C&lt;razor-revoke -f -M ~/Mail/incorrectly-marked-spam&gt;
    </pre> </dd> 
<dt>&quot;-i=filename&quot;</dt> 
<dd>Used identity from filename instead of reading &lt;razorhome&gt;/identity.</dd> 
<dt>&quot;-a&quot;</dt> 
<dd>Authenticate only. If authenticated, exit 0; if not, exit 1.</dd> 
<dt>&quot;-f&quot;</dt> 
<dd>Stay in foreground, do not detach and run in background.</dd>
</dl> <h2>INTEGRATION WITH MUTT</h2>
<p>Add the following line to &quot;mutt.conf&quot;</p>

<pre>     macro index R &quot;|/usr/bin/razor-revoke&quot;
</pre>
<p>Then press R on the spam message in &quot;mutt&quot; to report it with &quot;razor-revoke&quot;. Since &quot;razor-revoke&quot; forks, the control will return immediately.</p> <h2>AUTHORS</h2>
<p>Vipul Ved Prakash &lt;mail@vipul.net&gt;, and Chad Norwood &lt;chad@samo.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>razor-agents</b>(1), <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5), <b><a href="/docs/linux/man/1-razor-check/">razor-check</a></b>(1), <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1), <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1), <b><a href="/docs/linux/man/5-razor-whitelist/">razor-whitelist</a></b>(5)</p> <h2>LICENSE</h2>
<p>This is free software, distributed under the Artistic License 2.0.</p>
