---

title: "razor-check(1)"
name: "razor-check"
section: "1"
letter: "r"
url: "/docs/linux/man/1-razor-check/"
description: "\"razor-check\" – Razor Filtering Agent"
---

<p>&quot;razor-check&quot; – Razor Filtering Agent</p> <h2>SYNOPSIS</h2>
<pre><code>    razor-check [options]  [ mail1 [ mail2 .. ] ]
    $ cat mbox | razor-check
    $ razor-check ./mbox
    $ razor-check -d mbox mail.1 mail.2 mail.3</code></pre><h2>DESCRIPTION</h2>
<p>&quot;razor-check&quot; checks a mail against the distributed Razor Catalogue by communicating with a Razor Catalogue Server. It should be invoked before the mail is delivered or processed by a human. &quot;razor-check&quot; terminates with exit value 0 if the signature for the mail is catalogued on the server (spam) or 1 if the mail is not catalogued by the server (not a spam). &quot;razor-check&quot; should be invoked against every incoming mail by mail processors (like procmail) or MTAs (like sendmail). An alternate method would be to call &quot;razor-check&quot; from cron, at regular intervals, to identify and mark spam in queued mailboxes.</p>
<p>If &quot;razor-check&quot; is passed more than one mail, it will check each against the database, printing out the serial number of every mail considered to be spam. &quot;razor-check&quot; supports mbox-formatted files with 1 or more mails in them as well as files containing a single RFC 822 (non-mbox) mail. More than one file may be present on the command line, can be either a non-mbox or mbox in any order. However, more than one non-mbox mail cannot be read from stdin.</p> <h2>USAGE</h2>
<p>&quot;razor-check&quot; is usually run by piping the contents of the mail to it, or by providing the name of the file that contains the mail message to be checked as the last argument. &quot;razor-check&quot; takes the following arguments:</p>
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
<dd>Specify file to log to instead of what is in the configuration file. The default is &quot;&lt;razorhome&gt;/razor-agent.log&quot;.</dd> 
<dt>&quot;-rs=razor.server.com&quot;</dt> 
<dd>Use this Razor Catalogue Server instead of reading &quot;servers.catalogue.lst&quot;.</dd> 
<dt>&quot;-H&quot;</dt> 
<dd>Compute and print the signature of the mail contents and exit. If &quot;-e=integer&quot; is not specified, all supported engines will be used.</dd> 
<dt>&quot;-S=string&quot;</dt> 
<dd>Accept a list of pre-computed (with &quot;-H&quot;) signatures on the command line, instead of computing one from mail content. Signatures can be submitted in hex or base64, but base64 is preferred. Requires &quot;-e=integer&quot;. Usage: <p>&quot;razor-report -e 1 -S a8a3d545adb73f9733675571ffeaf10cba87745b&quot;</p> </dd> 
<dt>&quot;-e=integer&quot;</dt> 
<dd>Specify engine used to create signatures. Must be 1, 2, 3, or 4 in this version. Engine 1, or &quot;-e=1&quot;, is used for Razor 1.x signatures. Used only with &quot;-S=string&quot; or &quot;-H&quot;.</dd> 
<dt>&quot;-ep4=string&quot;</dt> 
<dd>String used by engine 4 when computing signatures. Published by the Razor Catalogue Servers and updated very frequently. Used only when &quot;-e=4&quot;.</dd>
</dl> <h2>RECIPES</h2>
<p>&quot;razor-check&quot; is usually invoked from <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1). Here are some common ways of using it with procmail:</p>
<dl> 
<dt>To change the &quot;Subject&quot; header if mail is spam:</dt> 
<dd> <pre>    :0 Wc
    | razor-check
    :0 Waf
    | formail -i &quot;Subject: Razor Warning: SPAM/UBE/UCE&quot;
    </pre> </dd> 
<dt>To add a &quot;X-Razor2-Warning&quot; header to spam:</dt> 
<dd> <pre>    :0 Wc
    | razor-check
    :0 Waf
    | formail -A &quot;X-Razor2-Warning: SPAM.&quot;
    </pre> </dd> 
<dt>To file spam in a mailbox</dt> 
<dd> <pre>    :0 Wc
    | razor-check
    :0 Wa
    /home/foo/Mail/razor-caught
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Vipul Ved Prakash &lt;mail@vipul.net&gt;, and Chad Norwood &lt;chad@samo.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>razor-agents</b>(1), <b><a href="/docs/linux/man/5-razor-agent-conf/">razor-agent.conf</a></b>(5), <b><a href="/docs/linux/man/1-razor-admin/">razor-admin</a></b>(1), <b><a href="/docs/linux/man/1-razor-report/">razor-report</a></b>(1), <b><a href="/docs/linux/man/1-razor-revoke/">razor-revoke</a></b>(1), <b><a href="/docs/linux/man/5-razor-whitelist/">razor-whitelist</a></b>(5)</p> <h2>LICENSE</h2>
<p>This is free software, distributed under the Artistic License 2.0.</p>
