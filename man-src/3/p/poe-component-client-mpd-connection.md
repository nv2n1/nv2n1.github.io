---
title: "POE::Component::Client::MPD::Connection(3)"
name: "poe-component-client-mpd-connection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-connection/"
description: "POE::Component::Client::MPD::Connection – module handling the tcp connection with mpd"
---

<p>POE::Component::Client::MPD::Connection – module handling the tcp connection with mpd</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>DESCRIPTION</h2>
<p>This module will spawn a poe session responsible for low-level communication with mpd. It is written as a POE::Component::Client::TCP, which is taking care of everything needed.</p>
<p>Note that you're <b>not</b> supposed to use this class directly: it's one of the helper class for POE::Component::Client::MPD.</p> <h2>ATTRIBUTES</h2> <h3>host</h3>
<p>The hostname of the mpd server. Mandatory, no default.</p> <h3>port</h3>
<p>The port of the mpd server. Mandatory, no default.</p> <h3>id</h3>
<p>The POE session id of the peer to dialog with. Mandatory, no default.</p> <h3>max_retries</h3>
<p>How much time to attempt reconnection before giving up. Defaults to 5.</p> <h3>retry_wait</h3>
<p>How much time to wait (in seconds) before attempting socket reconnection. Defaults to 2.</p> <h2>METHODS</h2> <h3>my $id = POE::Component::Client::MPD::Connection-&gt;spawn( \%params );</h3>
<p>This method will create a POE::Component::Client::TCP session responsible for low-level communication with mpd.</p>
<p>It will return the poe id of the session newly created.</p> <h2>PUBLIC EVENTS ACCEPTED</h2> <h3>disconnect( )</h3>
<p>Request the pococm-connection to be shutdown. This does <b>not</b> shut down the MPD server. No argument.</p> <h3>send( $message )</h3>
<p>Request pococm-conn to send the $message over the wires. Note that this request is a POE::Component::Client::MPD::Message object properly filled up, and that the _commands() attribute should <b>not</b> be newline terminated.</p> <h2>PUBLIC EVENTS FIRED</h2>
<p>The following events are fired from the spawned session.</p> <h3>mpd_connected( $version )</h3>
<p>Fired when the session is connected to a mpd server. This event isn't fired when the socket connection takes place, but when the session has checked that remote peer is a real mpd server. $version is the advertised mpd server version.</p> <h3>mpd_connect_error_fatal( $errstr )</h3>
<p>Fired when the session encounters a fatal error. This happens either when the session is connected to a server which happens to be something else than a mpd server, or if there was more than &quot;max_retries&quot; (see spawn() params) connection retries in a row. $errstr will contain the problem encountered. No retries will be done.</p> <h3>mpd_connect_error_retriable( $errstr )</h3>
<p>Fired when the session has troubles connecting to the server. $errstr will point the faulty syscall that failed. Re-connection will be tried after $retry_wait seconds (see spawn() params).</p> <h3>mpd_data( $msg )</h3>
<p>Fired when $msg has been sent over the wires, and mpd server has answered with success. The actual output should be looked up in &quot;$msg-&quot;_data&gt;.</p> <h3>mpd_disconnected( )</h3>
<p>Fired when the socket has been disconnected for whatever reason. Note that this event is <b>not</b> fired in the case of a programmed shutdown (see disconnect() event above). A reconnection will be automatically re-tried after $retry_wait (see spawn() params).</p> <h3>mpd_error( $msg, $errstr )</h3>
<p>Fired when $msg has been sent over the wires, and mpd server has answered with the error message $errstr.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
