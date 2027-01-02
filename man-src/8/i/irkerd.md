---
title: "irkerd(8)"
name: "irkerd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-irkerd/"
description: "irkerd – relay for shipping notifications to IRC servers"
---

<p>irkerd – relay for shipping notifications to IRC servers</p> <h2>SYNOPSIS</h2>
<pre><code>irkerd [-c ca-file] [-d debuglevel] [-e cert-file] [-l logfile] [-H host] [-n nick] [-p password] [-P password-file] [-i IRC-URL] [-t timeout] [-V] [-h] [message text]</code></pre><h2>DESCRIPTION</h2>
<p>irkerd is a specialized write-only IRC client intended to be used for shipping notification messages to IRC channels. The use case in mind when it was designed was broadcasting notifications from commit hooks in version-control systems.</p>
<p>The main advantage of relaying through this daemon over individual scripted sends from applications is that it can maintain connection state for multiple channels, rather than producing obnoxious join/leave channel spam on every message.</p>
<p>irkerd is a socket server that listens on for UDP or TCP packets on port 6659 for textual request lines containing JSON objects and terminated by a newline. Each JSON object must have two members: &quot;to&quot; specifying a destination or destination list, and &quot;privmsg&quot; specifying the message text. Examples:</p>
 <pre>{&quot;to&quot;:&quot;irc://chat.freenode.net/git-ciabot&quot;, &quot;privmsg&quot;:&quot;Hello, world!&quot;}
{&quot;to&quot;:[&quot;irc://chat.freenode.net/#git-ciabot&quot;,&quot;irc://chat.freenode.net/#gpsd&quot;],&quot;privmsg&quot;:&quot;Multichannel test&quot;}
{&quot;to&quot;:&quot;irc://chat.hypothetical.net:6668/git-ciabot&quot;, &quot;privmsg&quot;:&quot;Hello, world!&quot;}
{&quot;to&quot;:&quot;ircs://chat.hypothetical.net/git-private?key=topsecret&quot;, &quot;privmsg&quot;:&quot;Keyed channel test&quot;}
{&quot;to&quot;:&quot;ircs://:topsecret@chat.example.net/git-private&quot;, &quot;privmsg&quot;:&quot;Password-protected server test&quot;}</pre> <p>If the channel part of the URL does not have one of the prefix characters “#”, “&amp;”, or “+”, a “#” will be prepended to it before shipping - <i>unless</i> the channel part has the suffix &quot;,isnick&quot; (which is unconditionally removed).</p>
<p>The host part of the URL may have a port-number suffix separated by a colon, as shown in the third example; otherwise irkerd sends plaintext messages to the default 6667 IRC port of each server, and SSL/TLS messages to 6697.</p>
<p>The password for password-protected servers can be set using the usual “[{username}:{password}@]{host}:{port}” defined in RFC 3986, as shown in the fifth example. Non-empty URL usernames override the default “irker” username.</p>
<p>When the “to” URL uses the “ircs” scheme (as shown in the fourth and fifth examples), the connection to the IRC server is made via SSL/TLS (vs. a plaintext connection with the “irc” scheme). To connect via SSL/TLS with Python 2.x, you need to explicitly declare the certificate authority file used to verify server certificates. For example, “-c /etc/ssl/certs/ca-certificates.crt”. In Python 3.2 and later, you can still set this option to declare a custom CA file, but irkerd; if you don't set it irkerd will use OpenSSL's default file (using Python's “ssl.SSLContext.set_default_verify_paths”). In Python 3.2 and later, “ssl.match_hostname” is used to ensure the server certificate belongs to the intended host, as well as being signed by a trusted CA.</p>
<p>To join password-protected (mode +k) channels, the channel part of the URL may be followed with a query-string indicating the channel key, of the form “?secret” or “?key=secret”, where “secret” is the channel key.</p>
<p>An empty message is legal and will cause irkerd to join or maintain a connection to the target channels without actually emitting a message. This may be useful for advertising that an instance is up and running, or for joining a channel to log its traffic.</p> <h2>OPTIONS</h2>
<p>irkerd takes the following options:</p>
<p>-d</p>
<p>Takes a following value, setting the debugging level from it; possible values are 'critical', 'error', 'warning', 'info', 'debug'. This option will generally only be of interest to developers, as the logs are designed to help trace irkerd's internal state. These tracing logs are independent of the traffic logs controlled by “-l”.</p><p>Logging will be to standard error (if irkerd is running in the foreground) or to “/dev/syslog” with facility &quot;daemon&quot; (if irkerd is running in the background). The background-ness of irkerd is determined by comparing the process group id with the process group associated with the terminal attached to stdout (with non-matches for background processes). We assume you aren't running irkerd in Windows or another OS that doesn't support “os.getpgrp” or “tcgetpgrp”. We assume that if stdout is attached to a TTY associated with the same process group as irkerd, you do intend to log to stderr and not syslog.</p> <p>-e</p>
<p>Takes a following filename in pem format and uses it to authenticate to the IRC server. You must be connecting to the IRC server over SSL for this to function properly. This is commonly known as “CertFP.”</p>
<p>-e</p>
<p>Takes a following filename in pem format and uses it to authenticate to the IRC server. You must be connecting to the IRC server over SSL for this to function properly. This is commonly known as “CertFP.”</p>
<p>-l</p>
<p>Takes a following filename, logs traffic to that file. Each log line consists of three |-separated fields; a numeric timestamp in Unix time, the FQDN of the sending server, and the message data.</p>
<p>-H</p>
<p>Takes a following hostname, and binds to that address when listening for messages. irkerd binds to localhost by default, but you may want to use your host's public address to listen on a local network. Listening on a public interface is not recommended, as it makes spamming IRC channels very easy.</p>
<p>-n</p>
<p>Takes a following value, setting the nick to be used. If the nick contains a numeric format element (such as %03d) it is used to generate suffixed fallback names in the event of a nick collision.</p>
<p>-p</p>
<p>Takes a following value, setting a nickserv password to be used. If given, this password is shipped to authenticate the nick on receipt of a welcome message.</p>
<p>-P</p>
<p>Liuke p, but the argument is interpreted as a filename from which to read the password</p>
<p>-t</p>
<p>Takes a following value, setting the connection timeout for server-socket opens.</p>
<p>-i</p>
<p>Immediate mode, to be run in foreground. Takes a following following value interpreted as a channel URL. May take a second argument giving a message string; if the second argument is absent the message is read from standard input (and may contain newlines). Sends the message, then quits.</p>
<p>-V</p>
<p>Write the program version to stdout and terminate.</p>
<p>-h</p>
<p>Print usage instructions and terminate.</p> <h2>LIMITATIONS</h2>
<p>Requests via UDP optimizes for lowest latency and network load by avoiding TCP connection setup time; the cost is that delivery is not reliable in the face of packet loss.</p>
<p>An irkerd instance with a publicly-accessible request socket could complicate blocking of IRC spam by making it easy for spammers to submit while hiding their IP addresses; the better way to deploy, then, is on places like project-hosting sites where the irkerd socket can be visible from commit-hook code but not exposed to the outside world. Priming your firewall with blocklists of IP addresses known to spew spam is always a good idea.</p>
<p>The absence of any option to set the service port is deliberate. If you think you need to do that, you have a problem better solved at your firewall.</p>
<p>IRC has a message length limit of 510 bytes; generate your privmsg attribute values with appropriate care.</p>
<p>IRC ignores any text after an embedded newline. Be aware that irkerd will turn payload strings with embedded newlines into multiple IRC sends to avoid having message data discarded.</p>
<p>Due to a bug in Python URL parsing, IRC urls with both a # and a key part may fail unexpectedly. The workaround is to remove the #.</p> <h2>SEE ALSO</h2>
<p><b>irkerhook</b>(1),</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond &lt;esr@snark.thyrsus.com&gt;. See the project page at <b>http://www.catb.org/~esr/irker</b> for updates and other resources, including an installable repository hook script.</p>
