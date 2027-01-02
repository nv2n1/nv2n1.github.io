---
title: "reportbug(1)"
name: "reportbug"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reportbug/"
description: "reportbug – reports a bug to a debbugs server"
---

<p>reportbug – reports a bug to a debbugs server</p> <h2>SYNOPSIS</h2>
<pre><code>reportbug [options] &lt;package | pseudo-package | absolute-pathname&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>reportbug</b> is primarily designed to report bugs in the Debian distribution; by default, it creates an email to the Debian bug tracking system at <i>submit@bugs.debian.org</i> with information about the bug you've found, and makes a carbon copy of the report for you as well.</p>
<p>Using the <b>--bts</b> option, you can also report bugs to other servers that use the Debian bug tracking system, <b>debbugs</b>.</p>
<p>You may specify either a package name or a filename; if you use a filename, it must either be an absolute filename (so beginning with a <b>/</b>) or if you want <b>reportbug</b> to search the system for a filename, see the <b>--filename</b> and <b>--path</b> options below. If installed, also <b>dlocate</b> is used to identify the filename location and thus the package containing it.</p>
<p>You can also specify a <b>pseudo-package</b>; these are used in the Debian bug tracking system to track issues that are not related to one specific package. Run <b>reportbug</b> without any arguments, then enter <b>other</b> at the package prompt, to see a list of the most commonly-used <b>pseudo-packages</b>.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`<b>--</b>'). A summary of options are included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of <b>reportbug</b> and exit.</dd> 
<dt><b>-A FILENAME, --attach=FILENAME</b></dt> 
<dd>Attach a file to the bug report; both text and binary files are acceptable; this option can be specified multiple times to attach several files. This routine will create a MIME attachment with the file included; in some cases (usually text files), it is probably better to use <b>-i/--include</b> option. (Please note that Debian's bug tracking system has limited support for MIME attachments.) <p>This option supports also globbing (i.e. names with wildcards, like file.*) but remember to include them between single quotes (the previous example becomes: 'file.*') else the shell would expand it before calling reportbug leading to an error.</p> <p>Be aware that when using an external MUA to send the message (such as mutt), the attachment feature is not reliable and no file might be attached at all: the MUA feature to attach files should be used instead (so from within the MUA).</p> </dd> 
<dt><b>--archive</b></dt> 
<dd>Also show archived bugs when browsing bugs.</dd> 
<dt><b>-b, --no-query-bts</b></dt> 
<dd>Don't check the Debian bug tracking system to see if this problem has already been reported; useful for offline use or if you're <b>really</b> sure it's a bug.</dd> 
<dt><b>--query-bts</b></dt> 
<dd>Check the Debian bug tracking system to see if this problem has already been reported (default).</dd> 
<dt><b>-B SYSTEM, --bts=SYSTEM</b></dt> 
<dd>Instead of the Debian bug server (or the bug server specified in <b>/etc/reportbug.conf</b>), use the server specified by <b>SYSTEM</b>. Use --bts=help to obtain the list of valid values. Note that if your <b>$HOME/.reportbugrc</b> or <b>/etc/reportbug.conf</b> include an smtphost setting that is specific to your default bug server and not a generic smarthost, you may need to override this using --smtphost=&lt;host&gt; to be able to report a bug directly to <b>SYSTEM</b>.</dd> 
<dt><b>--body=BODY</b></dt> 
<dd>Use the specified <i>BODY</i> string as the body of the message. The body text will be wrapped at 70 columns, and the normal <b>reportbug</b> headers and footers will be added as appropriate. The editor prompt and any &quot;special&quot; prompting will be bypassed.</dd> 
<dt><b>--body-file=BODYFILE, --bodyfile=BODYFILE</b></dt> 
<dd>The contents of the (assumed to be) text file <i>BODYFILE</i> will be used as the message body. This file is assumed to be properly formatted (i.e. reasonable line lengths, etc.). The usual headers and footers will be added, and the editor step and &quot;special&quot; prompts will be skipped. (<i>BODYFILE</i> may also be a named pipe; using a device special file may lead to unusual results.)</dd> 
<dt><b>-c, --no-config-files</b></dt> 
<dd>Omit configuration files from the bug report without asking. By default, you are asked if you want to include them; in some cases, doing so may cause sensitive information to be sent via email.</dd> 
<dt><b>-C CLASS, --class=CLASS</b></dt> 
<dd>Specify report class for GNATS BTSes.</dd> 
<dt><b>--configure</b></dt> 
<dd>Rerun the <b>reportbug</b> first time configuration routine, and write a new <b>$HOME/.reportbugrc</b> file. This will erase any pre-existing settings in the file; however, a backup will be written as <b>$HOME/.reportbugrc~</b>. Reportbug will exit after rewriting its configuration file, hence this option cannot usefully be combined with many other options.</dd> 
<dt><b>--check-available</b></dt> 
<dd>Check for newer releases of the package in Debian package lists (default). In <b>advanced</b> and <b>expert</b> mode, check <b>https://ftp-master.debian.org/new.html</b> too.</dd> 
<dt><b>--no-check-available</b></dt> 
<dd>Do not check for newer releases of the package at <b>packages.debian.org</b>.</dd> 
<dt><b>--debconf</b></dt> 
<dd>Include debconf settings in your report.</dd> 
<dt><b>--no-debconf</b></dt> 
<dd>Do not include debconf settings from your report.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Don't send a real bug report to Debian; send it to yourself instead. This is primarily used for testing by the maintainer.</dd> 
<dt><b>--test</b></dt> 
<dd>Operate in test mode (maintainer use only).</dd> 
<dt><b>--draftpath=DRAFTPATH</b></dt> 
<dd>Save the draft (for example, when exiting and saving the report without reporting it) into <i>DRAFTPATH</i> directory (default /tmp).</dd> 
<dt><b>-e EDITOR, --editor=EDITOR</b></dt> 
<dd>Specify the editor to use, overriding any <b>EDITOR</b> or <b>VISUAL</b> environment variable setting.</dd> 
<dt><b>--email=ADDRESS</b></dt> 
<dd>Set the email address your report should appear to be sent from (i.e. the address that appears in the <b>From</b> header). This should be the actual Internet email address on its own (i.e. without a real name or comment part, like <b>foo@example.com</b>). This setting will override the <b>EMAIL</b> and <b>DEBEMAIL</b> environment variables, but not <b>REPORTBUGEMAIL</b>.</dd> 
<dt><b>--envelope-from</b></dt> 
<dd>Specify the Envelope From mail header (also known as Return-path); by default it's the From address but it can be selected a different one in case the MTA doesn't canonicalize local users to public addresses. This can be set to the empty string if the MTA does not allow setting the Envelope From.  </dd> 
<dt><b>--mbox-reader-cmd=MBOX_READER_CMD</b></dt> 
<dd>Specify a command to open the bug reports mbox file. You can use <b>%s</b> to substitute the mbox file to be used, and <b>%%</b> to insert a literal percent sign. If no <b>%s</b> is specified, the mbox file name is supplied at the end of the argument list.</dd> 
<dt><b>-f FILENAME, --filename=FILENAME</b></dt> 
<dd>Report a bug in the package containing <i>FILENAME</i> so you don't have to figure out what package the file belongs to. The path will be searched for an exact path for <i>FILENAME</i> before attempting to broaden the search to all files. If <b>dlocate</b> is installed, <i>FILENAME</i> is actually a regular expression.</dd> 
<dt><b>--from-buildd=BUILDD_FORMAT</b></dt> 
<dd>This options is a shortcut for buildd admins to report bugs from buildd log; the option expects a value in the format of <i>$source_$version</i> where <i>$source</i> is the source package the bug will be reported against and <i>$version</i> is its version.</dd> 
<dt><b>--path</b></dt> 
<dd>If the <b>-f/--filename</b> option is also specified, only search the path for the specified <i>FILENAME</i>. Specifying an absolute path with the <b>-f/--filename</b> option (i.e. one beginning with a <b>/</b>) overrides this behavior.</dd> 
<dt><b>-g, --gnupg, --gpg</b></dt> 
<dd>Attach a digital signature to the bug report using <b>GnuPG</b> (the GNU Privacy Guard). (This argument will be ignored if you are using an MUA to edit and send your report.)</dd> 
<dt><b>-G, --gnus</b></dt> 
<dd>Use the Gnus mail and news reader to send your report, rather than using the editor.</dd> 
<dt><b>-H HEADER, --header=HEADER</b></dt> 
<dd>Add a custom RFC2822 header to your email. Do not use this option if you want to submit the report using your MUA, because custom headers cannot be passed from reportbug to the MUA reliably. To send a carbon copy of the report to another recipient using <i>X-Debbugs-CC</i>, please see the <b>--list-cc</b> option.</dd> 
<dt><b>-i FILE, --include=FILE</b></dt> 
<dd>Include the specified <i>FILE</i> as part of the body of the message to be edited. Can be used multiple times to add multiple files; text-only please! From a suggestion by Michael Alan Dorman in the <b>bug</b> mailing list. (See also the <b>-A/--attach</b> option.)</dd> 
<dt><b>-I, --no-check-installed</b></dt> 
<dd>Do not check whether the package is installed before filing a report. This is generally only useful when filing a report on a package you know is not installed on your system.</dd> 
<dt><b>--check-installed</b></dt> 
<dd>Check if the specified package is installed when filing reports. (This is the default behavior of <b>reportbug</b>.)</dd> 
<dt><b>-j JUSTIFICATION, --justification=JUSTIFICATION</b></dt> 
<dd>Bugs in Debian that have <b>serious</b>, <b>grave</b>, or <b>critical</b> severities must meet certain criteria to be classified as such. This option allows you to specify the justification for a release-critical bug, instead of being prompted for it.</dd> 
<dt><b>-k, --kudos</b></dt> 
<dd>Send appreciative email to the recorded maintainer address, rather than filing a bug report. (You can also send kudos to <i>packagename@packages.debian.org</i>, for packages in the Debian archive; however, this option uses the Maintainer address from the control file, so it works with other package sources too.)</dd> 
<dt><b>-K KEYID, --keyid=KEYID</b></dt> 
<dd>Private key to use for PGP/GnuPG signatures. If not specified, the first key in the secret keyring that matches your email address will be used.</dd> 
<dt><b>--latest-first</b></dt> 
<dd>Display the bug reports list sorted and with the latest reports at the top.</dd> 
<dt><b>--license</b></dt> 
<dd>Show <b>reportbug</b>'s copyright and license information on standard output.</dd> 
<dt><b>--list-cc=ADDRESS</b></dt> 
<dd>Send a carbon copy of the report to the specified list after a report number is assigned; this is the equivalent to the option <i>-P 'X-Debbugs-CC: ADDRESS'</i>. This option will only work as intended with <b>debbugs</b> systems.</dd> 
<dt><b>--list-cc-me</b></dt> 
<dd>Send a carbon copy of the report to your automatically detected email address after a report number is assigned. This sets an <i>X-Debbugs-CC</i> pseudo-header specifying that address. This option will only work as intended with <b>debbugs</b> systems. See the documentation for the <i>--email</i> option and the <i>ENVIRONMENT</i> section for information on how reportbug detects your email address.</dd> 
<dt><b>-m, --maintonly</b></dt> 
<dd>Only send the bug to the package maintainer; the bug tracking system will not send a copy to the bug report distribution lists.</dd> 
<dt><b>--max-attachment-size=MAX_ATTACHMENT_SIZE</b></dt> 
<dd>Specify the maximum size any attachment file can have (this also include the file for --body-file option). If an attachment file is too big, there could be problems in delivering the email (and also to compose it), so we set a limit to attachment size. By default this is 10 megabytes.</dd> 
<dt><b>--mirror=MIRRORS</b></dt> 
<dd>Add a BTS mirror.</dd> 
<dt><b>--mode=MODE</b></dt> 
<dd>Set the operating mode for <b>reportbug</b>. <b>reportbug</b> currently has four operating modes: <b>novice</b> (the default), <b>standard</b>, <b>advanced</b>, and <b>expert</b>. <p><b>novice</b> mode is designed to minimize prompting about things that &quot;ordinary users&quot; would be unlikely to know or care about, shifting the triage burden onto the maintainer. Checking for new versions is only done for the stable distribution in this mode. It is currently the default mode.</p> <p><b>standard</b> mode includes a relatively large number of prompts and tries to encourage users to not file frivolous or duplicate bug reports.</p> <p><b>advanced</b> mode is like <b>standard</b> mode, but may include shortcuts suitable for more advanced users of Debian, without being as close to the metal (and potential flamage) as <b>expert</b> mode. (Currently, the only differences from <b>standard</b> mode are that it assumes familiarity with the &quot;new&quot; queue; it allows the reporting of bugs on &quot;dependency&quot; packages; and it does not prompt where to insert the report text in the editor.)</p> <p><b>expert</b> mode is designed to minimize prompts that are designed to discourage frivolous or unnecessary bug reports, &quot;severity inflation,&quot; and the like. In <b>expert</b> mode, <b>reportbug</b> assumes the user is thoroughly familiar with Debian policies. In practice, this means that reporters are no longer required to justify setting a high severity on a bug report, and certain automated cleanups of the message are bypassed. Individuals who do not regularly contribute to the Debian project are <i>highly</i> discouraged from using expert mode, as it can lead to flamage from maintainers when used improperly.</p> </dd> 
<dt><b>-M, --mutt</b></dt> 
<dd>Instead of spawning an editor to revise the bug report, use the <b>mutt</b> mail reader to edit and send it.</dd> 
<dt><b>--mta=MTA</b></dt> 
<dd>Specify an alternate <i>MTA</i>, instead of <b>/usr/sbin/sendmail</b> (the default). Any <b>smtphost</b> setting will override this one.</dd> 
<dt><b>--mua=MUA</b></dt> 
<dd>Instead of spawning an editor to revise the bug report, use the specified <i>MUA</i> (mail user agent) to edit and send it. <b>--mutt</b> and <b>--nmh</b> options are processed.</dd> 
<dt><b>-n, --mh, --nmh</b></dt> 
<dd>Instead of spawning an editor to revise the bug report, use the <b>comp</b> command (part of the <b>nmh</b> and <b>mh</b> mail systems) to edit and send it.</dd> 
<dt><b>-N BUGNUMBER, --bugnumber BUGNUMBER</b></dt> 
<dd>Run <b>reportbug</b> against the specified bug report, useful when following-up a bug and its number is already known.</dd> 
<dt><b>--no-bug-script</b></dt> 
<dd>Do not execute the bug script (if present); this option can be useful together with --template to suppress every interactive action, since some bug scripts can ask questions.</dd> 
<dt><b>--no-cc-menu</b></dt> 
<dd>Don't display the menu to enter additional addresses (CC).</dd> 
<dt><b>--no-tags-menu</b></dt> 
<dd>Don't display the menu to enter additional tags.</dd> 
<dt><b>-o FILE, --output=FILE</b></dt> 
<dd>Instead of sending an email, redirect it to the specified filename. <p>The output file is a full dump of the email message, so it contains both headers and mail body. If you want to use it as a template to create a new bug report, see the --resume-saved option.</p> </dd> 
<dt><b>-O, --offline</b></dt> 
<dd>Disable all external queries. Currently has the same effect as <b>--no-check-available --no-query-bts</b>.</dd> 
<dt><b>-p, --print</b></dt> 
<dd>Instead of sending an email, print the bug report to standard output, so you can redirect it to a file or pipe it to another program. <p>This option only outputs a template for a bug report (but, differently from <b>--template</b> it's more interactive); you will need to fill in the long description.</p> </dd> 
<dt><b>--paranoid</b></dt> 
<dd>Show the contents of the message before it is sent, including all headers. Automatically disabled if in template mode.</dd> 
<dt><b>--no-paranoid</b></dt> 
<dd>Don't show the full contents of the message before it is sent (default).</dd> 
<dt><b>--pgp</b></dt> 
<dd>Attach a digital signature to the bug report using <b>PGP</b> (Pretty Good Privacy). Please note, however, that the Debian project is phasing out the use of <b>PGP</b> in favor of <b>GnuPG</b>. (This argument will be ignored if using an MUA to edit and send your report.)</dd> 
<dt><b>--proxy=PROXY, --http_proxy=PROXY</b></dt> 
<dd>Specify the WWW proxy server to use to handle the query of the bug tracking system. You should only need this parameter if you are behind a firewall. The <i>PROXY</i> argument should be formatted as a valid HTTP URL, including (if necessary) a port number; for example, <b>http://192.168.1.1:3128/</b>.</dd> 
<dt><b>-P PSEUDO-HEADER, --pseudo-header=PSEUDO-HEADER</b></dt> 
<dd>Add a custom pseudo-header to your report; for example, to add the <i>mytag</i> usertag for the user <i>humberto@example.com</i> to the bug, you could use <i>-P 'User: humberto@example.com' -P 'Usertags:</i> <i>mytag'</i>.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress diagnostic messages to standard error.</dd> 
<dt><b>-Q, --query-only</b></dt> 
<dd>Do not submit a bug report; just query the BTS. Option ignored if you specify <b>--no-bts-query</b>.</dd> 
<dt><b>--query-source</b></dt> 
<dd>Query on all binary packages built by the same source, not just the binary package specified.</dd> 
<dt><b>--no-query-source</b></dt> 
<dd>Only query on the binary package specified on the command line.</dd> 
<dt><b>--realname=NAME</b></dt> 
<dd>Set the real name (human-readable name) to use for your report.</dd> 
<dt><b>--report-quiet</b></dt> 
<dd>Register the bug in the bug tracking system, but don't send a report to the package maintainer or anyone else. Don't do this unless you're the maintainer of the package in question, or you really know what you are doing.</dd> 
<dt><b>--reply-to=ADDRESS, --replyto=ADDRESS</b></dt> 
<dd>Set the <b>Reply-To</b> address header in your report.</dd> 
<dt><b>-r TEMPFILE, --resume-saved=TEMPFILE</b></dt> 
<dd>Use this to resume an unsent report previously saved by reportbug. Note that attachments stored in <i>TEMPFILE</i> are ignored; if you want to attach any files you need to do that again.</dd> 
<dt><b>-s SUBJECT, --subject=SUBJECT</b></dt> 
<dd>Set the subject of the bug report (i.e. a brief explanation of the problem, less than 60 characters). If you do not specify this switch, you will be prompted for a subject.</dd> 
<dt><b>--security-team</b></dt> 
<dd>If the 'security' tag is set, this option will explicitly specify to send the report only to the Debian Security Team, as this is an undisclosed vulnerability.</dd> 
<dt><b>--no-security-team</b></dt> 
<dd>If the 'security' tag is set, this option will explicitly specify to not send the report only to the Debian Security Team, as this is not an undisclosed vulnerability.</dd> 
<dt><b>-S SEVERITY, --severity=SEVERITY</b></dt> 
<dd>Specify a severity level, from <b>critical</b>, <b>grave</b>, <b>serious</b>, <b>important</b>, <b>normal</b>, <b>minor</b>, and <b>wishlist</b>.</dd> 
<dt><b>--smtphost=HOST[:PORT]</b></dt> 
<dd>Use the mail transport agent (MTA) at <b>HOST</b> to send your report, instead of your local <b>/usr/sbin/sendmail</b> program. This should generally be your ISP's outgoing mail server; you can also use 'localhost' if you have a working mail server running on your machine. If the <b>PORT</b> is omitted, the standard port for SMTP, port 25, is used.</dd> 
<dt><b>--timeout=SECONDS</b></dt> 
<dd>Specify the network timeout, the number of seconds to wait for a resource to respond. If nothing is specified, a default timeout of 1 minute is selected. <p>In case of a network error, there are chances it's due to a too low timeout: try passing the --timeout option with a higher value than default.</p> </dd> 
<dt><b>--tls</b></dt> 
<dd>If using SMTP, use Transport Layer Security (TLS) encryption to secure the connection to the mail server. Some SMTP servers may require this option. Note that this option is ignored if you connect to your SMTP server via port 465, which already implies using SSL/TLS.</dd> 
<dt><b>--smtpuser=USERNAME</b></dt> 
<dd>If using SMTP, use the specified <i>USERNAME</i> for authentication.</dd> 
<dt><b>--smtppasswd=PASSWORD</b></dt> 
<dd>If using SMTP, use the specified <i>PASSWORD</i> for authentication. If the password isn't specified on the command line or in the configuration file, a prompt will be displayed asking for it. <p>Use of this option is insecure on multiuser systems. Instead, you should set this option in <b>$HOME/.reportbugrc</b> and ensure it is only readable by your user (e.g. with <b>chmod 600</b> <b>$HOME/.reportbugrc</b>).</p> </dd> 
<dt><b>--src, --source</b></dt> 
<dd>Specify to report the bug against the source package, and not the binary package (default behaviour). In order for this option to work, you have to populate the relevant 'deb-src' lines in /etc/apt/sources.list so that apt cache will know about source packages too. <p>You can also specify the package name with a 'src:' prefix instead of using this option if you already know the name of the source package.</p> </dd> 
<dt><b>-t TYPE, --type=TYPE</b></dt> 
<dd>Specify the type of report to be submitted; currently accepts either <b>gnats</b> or <b>debbugs</b>.</dd> 
<dt><b>-T TAG, --tag=TAG</b></dt> 
<dd>Specify a tag to be filed on this report, for example <b>--tag=patch</b>. Multiple tags can be specified using multiple <b>-T/--tag</b> arguments. <p>Alternatively, you can specify the 'tag' <b>none</b> to bypass the tags prompt without specifying any tags; this will also ignore any tags specified on the command line.</p> </dd> 
<dt><b>--template</b></dt> 
<dd>Output a template report to standard output. Differently from <b>-p/--print</b>, it tries to be not interactive, and presents a template without user's input. You may need to combine it with --no-bug-script if you want to avoid all user interaction.</dd> 
<dt><b>-u INTERFACE, --interface=INTERFACE, --ui=INTERFACE</b></dt> 
<dd>Specify the user interface to use. Valid options are <b>text</b>, <b>urwid</b>, and <b>gtk</b>; default is taken from the <b>reportbug</b> configuration files.</dd> 
<dt><b>-v, --verify</b></dt> 
<dd>Verify the integrity of the package (if installed) using <b>debsums</b> before reporting.</dd> 
<dt><b>--no-verify</b></dt> 
<dd>Do not verify the integrity of the package with <b>debsums</b>.</dd> 
<dt><b>-V VERSION, --package-version=VERSION</b></dt> 
<dd>Specify the version of the package the problem was found in. This is probably most useful if you are reporting a bug in a package that is not installable or installed on a different system.</dd> 
<dt><b>-x, --no-cc</b></dt> 
<dd>Don't send a blind carbon copy (BCC) of the bug report to the submitter (i.e. yourself).</dd> 
<dt><b>-z, --no-compress</b></dt> 
<dd>Don't compress configuration files by removing comments and blank lines.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>reportbug lynx-ssl</b></dt> 
<dd>Report a bug in the lynx-ssl package.</dd> 
<dt><b>reportbug --path --filename=ls</b></dt> 
<dd>Report a bug in the installed package that includes a program in your path called <b>ls</b>.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>From version 0.22 on, <b>reportbug</b> has supported a simple run control file syntax. Commands are read from <b>/etc/reportbug.conf</b> and <b>$HOME/.reportbugrc</b> with commands in the latter overriding those in the former.</p>
<p>Commands are not case sensitive, and currently take 0 or 1 argument; arguments containing whitespace must be enclosed in quotes.</p>
<p>Any line starting with <b>#</b> is taken to be a comment and will be ignored.</p>
<p>Generally, options corresponding to the long options for <b>reportbug</b> are supported, without leading <b>--</b> sequences. See <b>reportbug.conf(5)</b> for all acceptable options and detailed information.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>VISUAL</b></dt> 
<dd>Editor to use for editing your bug report.</dd> 
<dt><b>EDITOR</b></dt> 
<dd>Editor to use for editing the bug report (overridden by <b>VISUAL</b>).</dd> 
<dt><b>REPORTBUGEMAIL, DEBEMAIL, EMAIL</b></dt> 
<dd>Email address to use as your from address (in this order). If no environment variable exists, the default is taken from your user name and <b>/etc/mailname</b>.</dd> 
<dt><b>DEBFULLNAME, DEBNAME, NAME</b></dt> 
<dd>Real name to use; default is taken from <b>/etc/passwd</b>.</dd> 
<dt><b>REPLYTO</b></dt> 
<dd>Address for <b>Reply-To</b> header in outgoing mail.</dd> 
<dt><b>MAILCC</b></dt> 
<dd>Use the specified CC address on your email. Note you can also use the <b>-H</b> option for this (and for Bcc's too).</dd> 
<dt><b>MAILBCC</b></dt> 
<dd>Use the specified BCC address, instead of your email address. (CC and BCC based on suggestions from Herbert Thielen in the <b>bug</b> wishlist).</dd> 
<dt><b>http_proxy</b></dt> 
<dd>Provides the address of a proxy server to handle the BTS query. This should be a valid <b>http</b> URL for a proxy server, including any required port number (simply specifying a hostname, or omitting a port other than 80, WILL NOT WORK).</dd>
</dl> <h2>NOTES</h2>
<p><b>reportbug</b> should probably be compatible with other bug tracking systems, like <b>bugzilla</b> (used by the GNOME and Mozilla projects) and <b>jitterbug</b> (used by Samba, AbiSource and FreeCiv) but it isn't.</p> <h2>SEE ALSO</h2>
<p>reportbug.conf(5), <i>https://www.debian.org/Bugs/Developer#tags</i> for available tags, querybts(1)</p> <h2>AUTHOR</h2>
<p>Chris Lawrence &lt;lawrencc@debian.org&gt;, Sandro Tosi &lt;morph@debian.org&gt;.</p>
