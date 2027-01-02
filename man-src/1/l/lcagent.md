---
title: "lcagent(1)"
name: "lcagent"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcagent/"
description: "lcagent – the Librecast multicast agent"
---

<p>lcagent – the Librecast multicast agent</p> <h2>SYNOPSIS</h2>
<pre><code>lcagent [-dflv] [--bpslimit limit] [--expires seconds] [--overhead packets] [command [argument ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>lcagent</b> is the Librecast multicast agent.</p>
<p>In server mode <b>lcagent</b> can be configured to listen on Librecast Channels (multicast groups) and execute programs in response to packet data received on those Channels.</p>
<p>Packets must be accompanied by an authorized token and signed by the matching key or they will be silently dropped.</p>
<p>Data is encoded with RaptorQ using Librecast's <i>liblcrq</i> library to provide forward error correction in the event of packet loss.</p>
<p>Any data received in addition to the required token will be piped to <i>stdin</i> of the configured commands after they are executed. Multiple commands can be executed sequentially.</p>
<p><b>lcagent</b> can be used to send and receive data over multicast and to pipe data between programs on one computer and as many receivers as the multicast network can support simultaneously.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debug mode to print additional debugging information.</dd> 
<dt><b>--bpslimit</b> <b><i>rate[KMGT]</i></b></dt> 
<dd>When sending, this option limits the sending speed to <i>rate</i>. Rate is a number in bits per second (bps) and can be followed by a capital letter representing SI units. eg. 100M limits the sending rate to 100 megabits per second (Mbps).</dd> 
<dt><b>--expires</b> <b><i>seconds</i></b></dt> 
<dd>For the <i>sign</i> command, this sets the validity of the token in seconds.</dd> 
<dt><b>-f</b>, <b>--follow</b></dt> 
<dd>In <b>recv</b> mode, do not stop after first data object received. Keep blocking and receiving data until interrupted. eg. ^C is pressed or SIGINT is received by the process.</dd> 
<dt><b>-l</b>, <b>--loopback</b></dt> 
<dd>Enable multicast loopback when sending. This will allow packets to be received by the same host that sent them. By default multicast packets are not received on the sending host.</dd> 
<dt><b>--overhead</b> <b><i>packets</i></b></dt> 
<dd>When sending, this option sets the number of additional repair packets sent to aid with recovery of lost packets with RaptorQ encoding. Default: 5</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print more verbose output.</dd>
</dl> <h2>COMMANDS</h2> <h3>exec</h3>
<p><b>lcagent</b> exec [<i>options</i>] channel [<i>data</i>] [<i>-</i>]</p>
<p>The <b>exec</b> command executes the commands configured for <i>channel</i> locally, without requiring data to be received over the network.</p>
<p>This is a good way to test the configured commands that will be executed before making them accessible on the network.</p>
<p>The <i>nojoin</i> configuration directive can be used to ensure that a channel is not network-executable, by preventing <b>lcagent</b> from joining the associated Librecast channel. See <b>lcagentrc</b>(1).</p> <h3>help</h3>
<p><b>lcagent</b> help</p>
<p>Print some (possibly) helpful instructions for <b>lcagent</b>.</p> <h3>key</h3>
<p><b>lcagent</b> key [<i>options</i>] add|del <i>key</i></p>
<p>Add or delete a key from the authorized_keys file. Packets that do not include a token signed by a key in the authorized_keys file are silently dropped.</p> <h3>recv</h3>
<p><b>lcagent</b> recv [<i>options</i>] channel</p>
<p>Block and wait for data to be received on <i>channel</i>, where <i>channel</i> is a string that will be hashed to create a Librecast channel.</p>
<p>Data received will be written to <i>stdout</i>. If expecting binary data, be sure to redirect <i>stdout</i> somewhere appropriate.</p>
<p>By default, once EOF is received from the sender, the program will exit. This behaviour can be changed by specifying the <i>--follow</i> option.</p> <h3>reload</h3>
<p><b>lcagent</b> reload [<i>options</i>]</p>
<p>Reload the <b>lcagent</b> configuration. Sends a SIGHUP to the daemon process. Has no effect unless <b>lcagent</b> has been started using the <i>start</i> command. Service files should simply send SIGHUP to the process.</p> <h3>send</h3>
<p><b>lcagent</b> send [<i>options</i>] <i>channel</i> [<i>payload</i>] [-]</p>
<p>Send data to <i>channel</i>, where <i>channel</i> is a string that will be hashed to create a Librecast channel.</p>
<p>If <i>payload</i> is specified, this string will be sent as data to the channel. If no payload is specified, an NULL (empty) payload of zero bytes will be sent to the channel.</p>
<p>A hyphen (<i>-</i>) at the end of the command indicates that the payload should instead be read from <i>stdin</i>.</p> <h3>server</h3>
<p><b>lcagent</b> [<i>server</i>] [<i>options</i>]</p>
<p>Starting lcagent with no command starts it in server mode. The <i>.lcagentrc</i> file will be parsed and <b>lcagent</b> will join the configured channels and wait for data, executing the configured commands when packets are received on one of the configured channels and writing any payload data to <i>stdin</i> of the command when executing it.</p>
<p>See <b>lcagentrc</b>(1) for details of the runtime control (configuration) file.</p> <h3>sign</h3>
<p><b>lcagent</b> sign [<i>options</i>] [<b>--expires</b> <i>seconds</i>] <i>bearer_key</i> <i>channel</i></p>
<p>Create and sign a token for the given <i>bearer_key</i> and <i>channel</i> and write to disk. The resulting token will be written to a file in the user's state directory, and the file pathname will be printed. If the token is copied to the state directory of the bearer it will be used when sending to <i>channel</i>.</p>
<p>A signed token means that packets sent by the bearer will be accepted by any receivers on <i>channel</i> which have the signer's key added to their <i>authorized_keys</i> file. Tokens enable delegation of authority, which is important for scaling. Using pre-signed tokens allows, say, a host to issue tokens for virtual machines it creates without the need to add individual keys for every machine to all receivers on the network.</p>
<p>In the absence of a signed token, packets will be sent with a self-signed token, requiring that all receivers have the sender's key installed in their <i>authorized_keys</i> file.</p>
<p>If the <i>expires</i> option is supplied, this will be the validity in seconds of the generated token. A value of zero (0) means that the token will never expire. By default tokens do not expire.</p> <h3>start</h3>
<p><b>lcagent</b> start [<i>options</i>]</p>
<p>Start <b>lcagent</b> in server mode and fork it as a daemon.</p>
<p>Not intended for use with daemon supervising programs. If you are running <b>lcagent</b> as a service, just start <b>lcagent</b> with no command and let the init system or daemon supervisor handle forking and pidfiles. If you are NOT running <b>lcagent</b> as a service and want it to daemonize, use this command.</p> <h3>stop</h3>
<p><b>lcagent</b> stop [<i>options</i>]</p>
<p>Stop the <b>lcagent</b> daemon. Has no effect unless <b>lcagent</b> has been started using the <i>start</i> command. Sends SIGINT to the running daemon process.</p> <h3>version</h3>
<p><b>lcagent</b> version</p>
<p>Print the version of <b>lcagent</b> and exit.</p> <h3>whoami</h3>
<p><b>lcagent</b> whoami [<i>options</i>]</p>
<p>Print the active key to <i>stdout</i> and exit. This key can be added to the <i>authorized_keys</i> file of another host with:</p>
<p><b>lcagent</b> key add <i>key</i></p> <h2>EXIT STATUS</h2>
<p><b>lcagent</b> exits with status 0 (EXIT_SUCCESS) if the command was successful, or 1 (EXIT_FAILURE) if an error occurred.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Set to the path of the user’s home directory.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.lcagentrc</i></dt> 
<dd>This is the runtime control file for <b>lcagent.</b> This is where global settings, channels and commands are defined that affect the runtime operation of the program. See <b>lcagentrc</b>(5) for more information.</dd> 
<dt><i>~/.local/state/lcagent/authorized_keys</i></dt> 
<dd>This file contains the keys which are authorized to issue tokens which will be accepted by the program when receiving data. One key is stored per line. It can be managed with the <b>lcagent</b> key command.</dd>
</dl> <h2>SECURITY</h2>
<p>Authenticity of data received is established by checking that each packet received contains a token signed by an authority with their public key installed in the <i>authorized_keys</i> file. If the token is valid, the packet must be signed by the bearer key contained in the token.</p>
<p>Cryptographic signatures use the Ed25519ph algorithm provided by the libsodium library.</p>
<p>Data can be encrypted using the <i>seed</i> configuration directive in <i>.lcagentrc</i>. See <b>lcagentrc(5).</b></p>
<p>The symmetric encryption key is generated from <i>seed</i> using BLAKE2b.</p>
<p>Symmetric encryption uses the XSalsa20 stream cipher from libsodium using a Poly1305 MAC for authentication and random nonce.</p>
<p>If an encryption seed is used, the permissions for the rcfile must not be world readable or lcagent will refuse to run and print an error.</p> <h2>AUTHOR</h2>
<p><b>lcagent</b> was written by Brett Sheffield &lt;bacs@librecast.net&gt; and released under the terms of the GPL-2 or (at your option) GPL-3.</p>
<p><i>https://librecast.net/lcagent.html</i></p> <h2>BUGS</h2>
<p>If you find one, email <i>bugs@librecast.net</i> or raise an issue in our online bug tracker at: <i>https://bugs.librecast.net/lcagent</i></p> <h2>SEE ALSO</h2>
<p><b>lcagentrc</b>(1), <b>lcsync</b>(1), <b>librecast</b>(7)</p>
