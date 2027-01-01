---
title: "POE::Component::IRC::Plugin::DCC(3)"
name: "poe-component-irc-plugin-dcc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-dcc/"
description: "POE::Component::IRC::Plugin::DCC – A PoCo-IRC plugin providing support for DCC transfers"
---

<p>POE::Component::IRC::Plugin::DCC – A PoCo-IRC plugin providing support for DCC transfers</p> <h2>SYNOPSIS</h2>
<pre><code> # send a file
 my $file = '/home/user/secret.pdf';
 my $recipient = 'that_guy';
 $irc-&gt;yield(dcc =&gt; $recipient =&gt; SEND =&gt; $file);
 # receive a file
 sub irc_dcc_request {
     my ($user, $type, $port, $cookie, $file, $size, $addr) = @_[ARG0..$#_];
     return if $type ne 'SEND';
     my $irc = $_[SENDER]-&gt;get_heap();
     my $nick = (split /!/, $user)[0];
     print "$nick wants to send me '$file' ($size bytes) from $addr:$port\n");
     $irc-&gt;yield(dcc_accept =&gt; $cookie);
 }</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides the IRC commands needed to make use of DCC. It is used internally by POE::Component::IRC so there's no need to add it manually.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes no arguments.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;dccports&quot;</h3>
<p>Sets the TCP ports that can be used for DCC sends. Takes one argument, an arrayref containing the port numbers.</p> <h3>&quot;nataddr&quot;</h3>
<p>Sets the public NAT address to be used for DCC sends.</p> <h3>&quot;dcc_info&quot;</h3>
<p>Takes one argument, a DCC connection id (see below). Returns a hash of information about the connection. The keys are: <b>'nick'</b>, <b>'type'</b>, <b>'port'</b>, <b>'file'</b>, <b>'size'</b>, <b>'done,'</b>, and <b>'peeraddr'</b>.</p> <h2>COMMANDS</h2>
<p>The plugin responds to the following POE::Component::IRC commands.</p> <h3>&quot;dcc&quot;</h3>
<p>Send a DCC SEND or CHAT request to another person. Takes at least two arguments: the nickname of the person to send the request to and the type of DCC request (SEND or CHAT). For SEND requests, be sure to add a third argument for the filename you want to send. Optionally, you can add a fourth argument for the DCC transfer blocksize, but the default of 1024 should usually be fine. The fifth (and optional) argument is the request timeout value in seconds (default: 300).</p>
<p>Incidentally, you can send other weird nonstandard kinds of DCCs too; just put something besides 'SEND' or 'CHAT' (say, 'FOO') in the type field, and you'll get back &quot;irc_dcc_foo&quot; events (with the same arguments as &quot;irc_dcc_chat&quot;) when data arrives on its DCC connection.</p>
<p>If you are behind a firewall or Network Address Translation, you may want to consult POE::Component::IRC's &quot;connect&quot; for some parameters that are useful with this command.</p> <h3>&quot;dcc_accept&quot;</h3>
<p>Accepts an incoming DCC connection from another host. First argument: the magic cookie from an &quot;irc_dcc_request&quot; event. In the case of a DCC GET, the second argument can optionally specify a new name for the destination file of the DCC transfer, instead of using the sender's name for it. (See the &quot;irc_dcc_request&quot; section below for more details.)</p> <h3>&quot;dcc_resume&quot;</h3>
<p>Resumes a DCC SEND file transfer. First argument: the magic cookie from an &quot;irc_dcc_request&quot; event. An optional second argument provides the name of the file to which you want to write.</p> <h3>&quot;dcc_chat&quot;</h3>
<p>Sends lines of data to the person on the other side of a DCC CHAT connection. The first argument should be the wheel id of the connection which you got from an &quot;irc_dcc_start&quot; event, followed by all the data you wish to send (it'll be separated with newlines for you).</p> <h3>&quot;dcc_close&quot;</h3>
<p>Terminates a DCC SEND or GET connection prematurely, and causes DCC CHAT connections to close gracefully. Takes one argument: the wheel id of the connection which you got from an &quot;irc_dcc_start&quot; (or similar) event.</p> <h2>OUTPUT EVENTS</h2> <h3>&quot;irc_dcc_request&quot;</h3>
<p><b>Note:</b> This event is actually emitted by POE::Filter::IRC::Compat, but documented here to keep all the DCC documentation in one place. In case you were wondering.</p>
<p>You receive this event when another IRC client sends you a DCC (e.g. SEND or CHAT) request out of the blue. You can examine the request and decide whether or not to accept it (with &quot;dcc_accept&quot;) here. In the case of DCC SENDs, you can also request to resume the file with &quot;dcc_resume&quot;.</p>
<p><b>Note:</b> DCC doesn't provide a way to explicitly reject requests, so if you don't intend to accept one, just ignore it or send a NOTICE or PRIVMSG to the peer explaining why you're not going to accept.</p>
<ul> <li>&quot;ARG0&quot;: the peer's nick!user@host</li> <li>&quot;ARG1&quot;: the DCC type (e.g. 'CHAT' or 'SEND')</li> <li>&quot;ARG2&quot;: the port which the peer is listening on</li> <li>&quot;ARG3&quot;: this connection's &quot;magic cookie&quot;</li> <li>&quot;ARG4&quot;: the file name (SEND only)</li> <li>&quot;ARG5&quot;: the file size (SEND only)</li> <li>&quot;ARG6&quot;: the IP address which the peer is listening on</li>
</ul> <h3>&quot;irc_dcc_start&quot;</h3>
<p>This event notifies you that a DCC connection has been successfully established.</p>
<ul> <li>&quot;ARG0&quot;: the connection's wheel id</li> <li>&quot;ARG1&quot;: the peer's nickname</li> <li>&quot;ARG2&quot;: the DCC type</li> <li>&quot;ARG3&quot;: the port number</li> <li>&quot;ARG4&quot;: the file name (SEND/GET only)</li> <li>&quot;ARG5&quot;: the file size (SEND/GET only)</li> <li>&quot;ARG6&quot;: the peer's IP address</li>
</ul> <h3>&quot;irc_dcc_chat&quot;</h3>
<p>Notifies you that one line of text has been received from the client on the other end of a DCC CHAT connection.</p>
<ul> <li>&quot;ARG0&quot;: the connection's wheel id</li> <li>&quot;ARG1&quot;: the peer's nickname</li> <li>&quot;ARG2&quot;: the port number</li> <li>&quot;ARG3&quot;: the text they sent</li> <li>&quot;ARG4&quot;: the peer's IP address</li>
</ul> <h3>&quot;irc_dcc_get&quot;</h3>
<p>Notifies you that another block of data has been successfully transferred from the client on the other end of your DCC GET connection.</p>
<ul> <li>&quot;ARG0&quot;: the connection's wheel id</li> <li>&quot;ARG1&quot;: the peer's nickname</li> <li>&quot;ARG2&quot;: the port number</li> <li>&quot;ARG3&quot;: the file name</li> <li>&quot;ARG4&quot;: the file size</li> <li>&quot;ARG5&quot;: transferred file size</li> <li>&quot;ARG6&quot;: the peer's IP address</li>
</ul> <h3>&quot;irc_dcc_send&quot;</h3>
<p>Notifies you that another block of data has been successfully transferred from you to the client on the other end of a DCC SEND connection.</p>
<ul> <li>&quot;ARG0&quot;: the connection's wheel id</li> <li>&quot;ARG1&quot;: the peer's nickname</li> <li>&quot;ARG2&quot;: the port number</li> <li>&quot;ARG3&quot;: the file name</li> <li>&quot;ARG4&quot;: the file size</li> <li>&quot;ARG5&quot;: transferred file size</li> <li>&quot;ARG6&quot;: the peer's IP address</li>
</ul> <h3>&quot;irc_dcc_done&quot;</h3>
<p>You receive this event when a DCC connection terminates normally. Abnormal terminations are reported by &quot;irc_dcc_error&quot;.</p>
<ul> <li>&quot;ARG0&quot;: the connection's wheel id</li> <li>&quot;ARG1&quot;: the peer's nickname</li> <li>&quot;ARG2&quot;: the DCC type</li> <li>&quot;ARG3&quot;: the port number</li> <li>&quot;ARG4&quot;: the filename (SEND/GET only)</li> <li>&quot;ARG5&quot;: file size (SEND/GET only)</li> <li>&quot;ARG6&quot;: transferred file size (SEND/GET only)</li> <li>&quot;ARG7&quot;: the peer's IP address</li>
</ul> <h3>&quot;irc_dcc_error&quot;</h3>
<p>You get this event whenever a DCC connection or connection attempt terminates unexpectedly or suffers some fatal error. Some of the following values might be undefined depending the stage at which the connection/attempt failed.</p>
<ul> <li>&quot;ARG0&quot;: the connection's wheel id</li> <li>&quot;ARG1&quot;: the error string</li> <li>&quot;ARG2&quot;: the peer's nickname</li> <li>&quot;ARG3&quot;: the DCC type</li> <li>&quot;ARG4&quot;: the port number</li> <li>&quot;ARG5&quot;: the file name</li> <li>&quot;ARG6&quot;: file size in bytes</li> <li>&quot;ARG7&quot;: transferred file size in bytes</li> <li>&quot;ARG8&quot;: the peer's IP address</li>
</ul> <h2>AUTHOR</h2>
<p>Dennis '&quot;fimmtiu&quot;' Taylor and Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
