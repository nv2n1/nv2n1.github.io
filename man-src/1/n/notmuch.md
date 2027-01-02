---
title: "notmuch(1)"
name: "notmuch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch/"
description: "notmuch – thread-based email index, search, and tagging"
---

<p>notmuch – thread-based email index, search, and tagging</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch [option ...] command [arg ...]</code></pre><h2>DESCRIPTION</h2>
<p>Notmuch is a command-line based program for indexing, searching, reading, and tagging large collections of email messages.</p>
<p>This page describes how to get started using notmuch from the command line, and gives a brief overview of the commands available. For more information on e.g. <b>notmuch show</b> consult the notmuch-show man page, also accessible via <b>notmuch help</b> <b>show</b></p>
<p>The quickest way to get started with Notmuch is to simply invoke the <b>notmuch</b> command with no arguments, which will interactively guide you through the process of indexing your mail.</p> <h2>NOTE</h2>
<p>While the command-line program <b>notmuch</b> provides powerful functionality, it does not provide the most convenient interface for that functionality. More sophisticated interfaces are expected to be built on top of either the command-line interface, or more likely, on top of the notmuch library interface. See &lt;https://notmuchmail.org&gt; for more about alternate interfaces to notmuch. The emacs-based interface to notmuch (available under <b>emacs/</b> in the Notmuch source distribution) is probably the most widely used at this time.</p> <h2>OPTIONS</h2>
<p>Supported global options for <b>notmuch</b> include</p> <dl> 
<dt><b>--help [command-name]</b></dt> 
<dd>Print a synopsis of available commands and exit. With an optional command name, show the man page for that subcommand.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print the installed version of notmuch, and exit.</dd>
</dl><dl> 
<dt><b>--config=FILE</b></dt> 
<dd>Specify the configuration file to use. This overrides any configuration file specified by <b>NOTMUCH_CONFIG</b>. The empty string is a permitted and sometimes useful value of <i>FILE</i>, which tells <b>notmuch</b> to use only configuration metadata from the database.</dd>
</dl><dl> 
<dt><b>--uuid=HEX</b></dt> 
<dd>Enforce that the database UUID (a unique identifier which persists until e.g. the database is compacted) is HEX; exit with an error if it is not. This is useful to detect rollover in modification counts on messages. You can find this UUID using e.g. <b>notmuch</b> <b>count --lastmod</b></dd>
</dl><p>All global options except <b>--config</b> can also be specified after the command. For example, <b>notmuch subcommand --uuid=HEX</b> is equivalent to <b>notmuch --uuid=HEX subcommand</b>.</p> <h2>COMMANDS</h2> <h3>SETUP</h3>
<p>The <b>notmuch setup</b> command is used to configure Notmuch for first use, (or to reconfigure it later).</p>
<p>The setup command will prompt for your full name, your primary email address, any alternate email addresses you use, and the directory containing your email archives. Your answers will be written to a configuration file in <b>NOTMUCH_CONFIG</b> (if set) or ${HOME}/.notmuch-config . This configuration file will be created with descriptive comments, making it easy to edit by hand later to change the configuration. Or you can run <b>notmuch setup</b> again to change the configuration.</p>
<p>The mail directory you specify can contain any number of sub-directories and should primarily contain only files with individual email messages (eg. maildir or mh archives are perfect). If there are other, non-email files (such as indexes maintained by other email programs) then notmuch will do its best to detect those and ignore them.</p>
<p>Mail storage that uses mbox format, (where one mbox file contains many messages), will not work with notmuch. If that's how your mail is currently stored, it is recommended you first convert it to maildir format with a utility such as <b>mb2md(1) &lt;https://manpages.debian.org/mb2md.1.html&gt;</b> before running <b>notmuch setup</b>.</p>
<p>Invoking <b>notmuch</b> with no command argument will run <b>setup</b> if the setup command has not previously been completed.</p> <h3>OTHER COMMANDS</h3>
<p>Several of the notmuch commands accept search terms with a common syntax. See notmuch-search-terms for more details on the supported syntax.</p>
<p>The notmuch-search, notmuch-show, notmuch-address and notmuch-count commands are used to query the email database.</p>
<p>The notmuch-reply command is useful for preparing a template for an email reply.</p>
<p>The notmuch-tag command is the only command available for manipulating database contents.</p>
<p>The notmuch-dump and notmuch-restore commands can be used to create a textual dump of email tags for backup purposes, and to restore from that dump.</p>
<p>The notmuch-config command can be used to get or set settings in the notmuch configuration file.</p> <h3>EXTERNAL COMMANDS</h3>
<p>If the given command is not known to notmuch, notmuch tries to execute the external <b>notmuch-&lt;subcommand&gt;</b> in <b>PATH</b> instead. This allows users to have their own notmuch related tools to be run via the notmuch command. By design, this does not allow notmuch's own commands to be overridden using external commands. The environment variable <b>NOTMUCH_CONFIG</b> will be set according to <b>--config</b>, if the latter is present.</p> <h3>OPTION SYNTAX</h3>
<p>All options accepting an argument can be used with '=' or ':' as a separator. Except for boolean options (which would be ambiguous), a space can also be used as a separator. The following are all equivalent:</p> 
<pre>notmuch --config=alt-config config get user.name
notmuch --config:alt-config config get user.name
notmuch --config alt-config config get user.name
</pre>
<h2>DUPLICATE MESSAGE FILES</h2>
<p>Notmuch considers the <i>Message-ID</i> to be the primary identifier of message. Per <b>RFC 5322</b> &lt;https://datatracker.ietf.org/doc/html/rfc5322.html&gt; the <i>Message-ID</i> is supposed to be globally unique, but this fails in two distinct ways. When you receive copies of a message via a mechanism like <i>Cc</i> or via a mailing list, the copies are typically interchangeable. In the case of some broken mail sending software, the same <i>Message-ID</i> is used for completely unrelated messages. The options <b>search --duplicate</b> and <b>show</b> <b>--duplicate</b> options provide the user with control over which message file is displayed. Front ends will need to provide their own interface, see e.g. the Emacs front-end Dealing with duplicates.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be used to control the behavior of notmuch.</p> <dl> 
<dt><b>NOTMUCH_CONFIG</b></dt> 
<dd>Specifies the location of the notmuch configuration file. See notmuch-config for details.</dd>
</dl><dl> 
<dt><b>NOTMUCH_DATABASE</b></dt> 
<dd>Specifies the location of the notmuch database. See notmuch-config for details.</dd>
</dl><dl> 
<dt><b>NOTMUCH_PROFILE</b></dt> 
<dd>Selects among notmuch configurations. See notmuch-config for details.</dd>
</dl><dl> 
<dt><b>NOTMUCH_TALLOC_REPORT</b></dt> 
<dd>Location to write a talloc memory usage report. See <b>talloc_enable_leak_report_full</b> in <b><a href="/docs/linux/man/3-talloc/">talloc</a>(3) &lt;https://manpages.debian.org/talloc.3.html&gt;</b> for more information.</dd>
</dl><dl> 
<dt><b>NOTMUCH_DEBUG_QUERY</b></dt> 
<dd>If set to a non-empty value, the notmuch library will print (to stderr) Xapian queries it constructs.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch-address, notmuch-compact, notmuch-config, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-properties, notmuch-reindex, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p>
<p>The notmuch website: <b>https://notmuchmail.org</b></p> <h2>CONTACT</h2>
<p>Feel free to send questions, comments, or kudos to the notmuch mailing list &lt;&lt;notmuch@notmuchmail.org&gt;&gt; . Subscription is not required before posting, but is available from the notmuchmail.org website.</p>
<p>Real-time interaction with the Notmuch community is available via IRC (server: irc.libera.chat, channel: #notmuch).</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
