---
title: "lei-security(7)"
name: "lei-security"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lei-security/"
description: "lei – security information"
---

<p>lei – security information</p> <h2>SYNOPSIS</h2>
<p>lei(1) is intended for use with both publicly-archived and "private" mail in personal mailboxes. This document is intended to give an overview of security implications and lower^Wmanage user expectations.</p><h2>DESCRIPTION</h2>
<p>lei expects to be run as a regular user on a Unix-like system. It expects a case-sensitive filesystem with standard Unix permissions support.</p>
<p>It does not use POSIX ACLs, extended attributes, nor any other security-related functions which require non-standard Perl modules.</p>
<p>There is preliminary support for &quot;virtual users&quot;, but it is incomplete and undocumented.</p> <h2>INTERNAL FILES</h2>
<p>lei runs with a umask of 077 to prevent other users on the system from accessing each other's mail.</p>
<p>The git storage and Xapian databases are located at &quot;$XDG_DATA_HOME/lei/store&quot; (typically &quot;~/.local/share/lei/store&quot;). Any personal mail imported will reside here, so this should be on an encrypted filesystem or block device.</p>
<p>&quot;$XDG_RUNTIME_DIR/lei&quot; (typically &quot;/run/user/$UID/lei&quot; or &quot;/tmp/lei-$UID&quot;) contain the socket used to access the lei daemon. It must only be accessible to the owner (mode 0700).</p>
<p>&quot;$XDG_CACHE_HOME/lei&quot; (typically &quot;~/.cache/lei&quot;) will contain IMAP and Maildir folder names which could leak sensitive information as well as git repository names.</p>
<p>&quot;$XDG_DATA_HOME/lei/saved-searches&quot; (typically &quot;~/.local/share/lei/saved-searches&quot;) will contain aforementioned folder names as well as (removable) search history.</p>
<p>The configuration for lei resides at &quot;$XDG_CONFIG_HOME/lei/config&quot; (typically &quot;~/.config/lei/config&quot;). It may contain sensitive pathnames and hostnames in the config if a user chooses to configure them.</p>
<p>lei itself will never write credentials to the filesystem. However, <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) may be configured to do so. lei will only read &quot;~/.netrc&quot; if &quot;--netrc&quot; is used (and it will never write to &quot;~/.netrc&quot;).</p>
<p>&quot;$XDG_CACHE_HOME/public-inbox&quot; (typically &quot;~/.cache/public-inbox&quot;) can contain data and Inline::C-built modules which can be shared with public-facing <b>public-inbox-daemon</b>(8) instances; so no private data should be in &quot;public-inbox&quot; paths.</p> <h2>EXTERNAL FILES</h2>
<p>Locations set by <b>lei-add-external</b>(1) can be shared with public-facing <b>public-inbox-daemon</b>(8) processes. They may reside on shared storage and may be made world-readable to other users on the local system.</p> <h2>CORE DUMPS</h2>
<p>In case any process crashes, a core dumps may contain passwords or contents of sensitive messages. Please report these so they can be fixed (see &quot;CONTACT&quot;).</p> <h2>NETWORK ACCESS</h2>
<p>lei currently uses the <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) and <b><a href="/docs/linux/man/1-git/">git</a></b>(1) executables in $PATH for HTTP and HTTPS network access. Interactive authentication for HTTP and HTTPS is not-yet-supported since all currently supported HTTP/HTTPS sources are PublicInbox::WWW instances.</p>
<p>The Mail::IMAPClient library is used for IMAP and IMAPS. Net::NNTP (standard library) is used for NNTP and NNTPS.</p>
<p>Mail::IMAPClient and Net::NNTP will use IO::Socket::SSL for TLS if available. In turn, IO::Socket::SSL uses the widely-installed OpenSSL library.</p>
<p>STARTTLS will be attempted if advertised by the server unless IMAPS or NNTPS are used. &quot;-c imap.starttls=0&quot; and &quot;-c nntp.startls=0&quot; may be used to disable STARTTLS.</p>
<p>IO::Socket::Socks will be used if &quot;-c imap.proxy&quot; or &quot;-c nntp.proxy&quot; point to a &quot;socks5h://$HOST:$PORT&quot; address (common for Tor).</p>
<p>The &quot;--netrc&quot; switch may be passed to curl and used for NNTP/IMAP access (via Net::Netrc).</p> <h2>CREDENTIAL DATA</h2>
<p>lei uses <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) to prompt users for IMAP and NNTP usernames and passwords. These passwords are not encrypted in memory and get transferred across processes via anonymous UNIX sockets and pipes. They may be exposed via syscall tracing tools (e.g. <b><a href="/docs/linux/man/1-strace/">strace</a></b>(1)), kernel and hardware bugs/attacks.</p>
<p>While credentials are not written to the filesystem by default, it is possible for them to end up on disk if processes are swapped out. Use of an encrypted swap partition is recommended.</p> <h2>AUTHENTICATION METHODS</h2>
<p>LOGIN (username + password) is known to work over IMAP(S), as does AUTH=ANONYMOUS (which is used by <b>public-inbox-imapd</b>(1) as part of our test suite). AUTHINFO may work for NNTP, but is untested. Testers will be needed for other authentication methods.</p> <h2>DENIAL-OF-SERVICE VECTORS</h2>
<p>lei uses the same MIME parsing library as <b>public-inbox-mda</b>(1) with limits header sizes, parts, nesting and boundary limits similar to those found in SpamAssassin and postfix.</p>
<p>Email address parsing is handled by Email::Address::XS if available, but may fall back to regular expressions which favor speed and predictable execution times over correctness.</p> <h2>ENCRYPTED EMAILS</h2>
<p>Not yet supported, but it should eventually be possible to configure decryption and indexing of encrypted messages and attachments. When supported, decrypted terms will be stored in Xapian DBs under &quot;$XDG_DATA_HOME/lei/store&quot;.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-overview</b>(7), <b>lei</b>(1)</p>
