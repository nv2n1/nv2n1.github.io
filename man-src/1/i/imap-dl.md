---
title: "imap-dl(1)"
name: "imap-dl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imap-dl/"
description: "imap-dl – fetch messages from an IMAP inbox into a maildir"
---

<p>imap-dl -- fetch messages from an IMAP inbox into a maildir</p> <h2>SYNOPSIS</h2>
<pre><code>imap-dl [-v|--verbose] configfile...</code></pre><h2>DESCRIPTION</h2>
<p><b>imap-dl</b> tries to retrieve all messages from an IMAP inbox and put them in a maildir.</p>
<p>If you use getmail to reach an IMAP server as though it were POP (retrieving from the server, storing it in a maildir and optionally deleting), you can point this script to the getmail configfile and it should do the same thing. While the minimal configuration file matches the syntax for common getmail configurations, some other options might be specific to <b>imap-dl</b>.</p>
<p><b>imap-dl</b> tries to ensure that the configuration file is of the expected type, and otherwise it will terminate with an error. It should never lose e-mail messages.</p>
<p>If there's any interest in supporting other similarly simple use cases for fetching messages from an IMAP account into a maildir, patches are welcome.</p> <h2>OPTIONS</h2>
<p><b>-v</b> or <b>--verbose</b> causes <b>imap-dl</b> to print more details about what it is doing.</p> <h2>CONFIGFILE OPTIONS</h2>
<p><b>imap-dl</b> uses an ini-style configfile, with [Sections] which each have keyword arguments within them. We use the syntax <b>foo.bar</b> here to mean keyword <b>bar</b> in section <b>foo</b>. <b>imap-dl</b> inherits some basic configuration options from <b>getmail</b>, including the following options:</p>
<p><b>retriever.server</b> is the dns name of the mailserver.</p>
<p><b>retriever.authentication</b> is either &quot;basic&quot; (the default, using the IMAP LOGIN verb) or &quot;gssapi&quot; (IMAP AUTHENTICATE with GSSAPI, requires the python3-gssapi module). &quot;kerberos&quot; is an alias for &quot;gssapi&quot;.</p>
<p><b>retriever.username</b> is the username of the IMAP account.</p>
<p><b>retriever.password</b> is the password for the IMAP account when <b>retriever.authentication</b> is set to &quot;basic&quot;.</p>
<p><b>retriever.ssl_ciphers</b> is an OpenSSL cipher string to use instead of the defaults. (The defaults are good; this should be avoided except to work around bugs.)</p>
<p><b>destination.path</b> is the location of the target maildir.</p>
<p><b>options.delete</b> is a boolean, whether to delete the messages that were successfully retreived (default: false).</p>
<p>In addition to parts of the standard <b>getmail</b> configuration, <b>imap-dl</b> supports the following keywords in the configfile:</p>
<p><b>options.on_size_mismatch</b> can be set to <b>error</b>, <b>none</b>, or <b>warn</b>. This governs what to do when the remote IMAP server claims a different size in the message summary list than the actual message retrieval (default: <b>error</b>).</p> <h2>EXAMPLE CONFIGFILE</h2>
<p>This configfile fetches all the mail from the given IMAP account's inbox, and deletes the messages when they are successfully fetched:</p>

<pre>    [retriever]
    server = mail.example.net
    username = foo
    password = sekr1t!
    [destination]
    path = /home/foo/Maildir
    [options]
    delete = True
</pre> <h2>LIMITATIONS</h2>
<p><b>imap-dl</b> is currently deliberately minimal. It is designed to be used by someone who treats their IMAP mailbox like a POP server.</p>
<p>It works with IMAP-over-TLS only, and it just fetches all messages from the default IMAP folder. It does not support all the various features of getmail.</p>
<p><b>imap-dl</b> is deliberately implemented in a modern version of python3, and tries to use just the standard library. It will not be backported to python2.</p>
<p><b>imap-dl</b> uses imaplib, which means that it does synchronous calls to the imap server. A more clever implementation would use asynchronous python to avoid latency/roundtrips.</p>
<p><b>imap-dl</b> does not know how to wait and listen for new mail using IMAP IDLE. This would be a nice additional feature.</p>
<p><b>imap-dl</b> does not yet know how to deliver to an MDA (or to <b>notmuch-insert</b>). This would be a nice thing to be able to do.</p> <h2>SEE ALSO</h2>
<p>https://tools.ietf.org/html/rfc3501, http://pyropus.ca/software/getmail/</p> <h2>AUTHOR</h2>
<p><b>imap-dl</b> and this manpage were written by Daniel Kahn Gillmor, inspired by some functionality from the getmail project.</p>
