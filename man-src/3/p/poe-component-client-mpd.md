---
title: "POE::Component::Client::MPD(3)"
name: "poe-component-client-mpd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd/"
description: "POE::Component::Client::MPD – full-blown poe-aware mpd client library"
---

<p>POE::Component::Client::MPD – full-blown poe-aware mpd client library</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>SYNOPSIS</h2>
<pre><code>    use POE qw{ Component::Client::MPD };
    POE::Component::Client::MPD-&gt;spawn( {
        host           =&gt; 'localhost',
        port           =&gt; 6600,
        password       =&gt; 's3kr3t',  # mpd password
        alias          =&gt; 'mpd',     # poe alias
        status_msgs_to =&gt; 'myapp',   # session to send status info to
    } );
    # ... later on ...
    $_[KERNEL]-&gt;post( mpd =&gt; 'next' );</code></pre><h2>DESCRIPTION</h2>
<p>POCOCM gives a clear message-passing interface (sitting on top of POE) for talking to and controlling MPD (Music Player Daemon) servers. A connection to the MPD server is established as soon as a new POCOCM object is created.</p>
<p>Commands are then sent to the server as messages are passed.</p> <h2>ATTRIBUTES</h2> <h3>host</h3>
<p>The hostname where MPD is running. Defaults to environment var &quot;MPD_HOST&quot;, then to 'localhost'. Note that &quot;MPD_HOST&quot; can be of the form &quot;password@host:port&quot; (each of &quot;password@&quot; or &quot;:port&quot; can be omitted).</p> <h3>port</h3>
<p>The port that MPD server listens to. Defaults to environment var &quot;MPD_PORT&quot;, then to parsed &quot;MPD_HOST&quot; (cf above), then to 6600.</p> <h3>password</h3>
<p>The password to access special MPD functions. Defaults to environment var &quot;MPD_PASSWORD&quot;, then to parsed &quot;MPD_HOST&quot; (cf above), then to empty string.</p> <h3>alias</h3>
<p>A string to alias the newly created POE session. Defaults to &quot;mpd&quot;.</p> <h3>status_msgs_to</h3>
<p>A session (name or id) to whom to send connection status to. Optional, although recommended. No default. When this is done, pococm will send *additional* events to the session, such as: &quot;mpd_connected&quot; when pococm is connected, &quot;mpd_disconnected&quot; when pococm is disconnected, etc. You thus need to register some handlers for those events.</p> <h2>METHODS</h2> <h3>my $id = POE::Component::Client::MPD-&gt;spawn( \%params );</h3>
<p>This method will create a POE session responsible for communicating with mpd. It will return the poe id of the session newly created. You can tune it by passing some arguments as a hash reference. See the attributes for allowed values.</p> <h2>PUBLIC EVENTS ACCEPTED</h2> <h3>MPD-related events</h3>
<p>The goal of a POCOCM session is to drive a remote MPD server. This can be achieved by a lot of events. Due to their sheer number, they have been regrouped logically in modules.</p>
<p>However, note that to use those events, you need to send them to the POCOCM session that you created with spawn() (see above). Indeed, the logical split is only internal: you are to use the same peer.</p>
<p>For a list of public events that update and/or query MPD, see embedded pod in:</p>
<ul> <li>POE::Component::Client::MPD::Commands for general commands</li> <li>POE::Component::Client::MPD::Playlist for playlist-related commands. Those events begin with &quot;pl.&quot;.</li> <li>POE::Component::Client::MPD::Collection for collection- related commands. Those events begin with &quot;coll.&quot;.</li>
</ul> <h3>disconnect( )</h3>
<p>Request the POCOCM to be shutdown. Leave mpd running. Generally sent when one wants to exit her program.</p> <h2>EVENTS FIRED</h2>
<p>A POCOCM session will fire events, either to answer an incoming event, or to inform about some changes regarding the remote MPD server.</p> <h3>Answer events</h3>
<p>For each incoming event received by the POCOCM session, it will fire back one of the following answers:</p>
<dl> 
<dt>•</dt> 
<dd>mpd_result( $msg, $answer ) <p>Indicates a success. $msg is a POE::Component::Client::MPD::Message object with the original request, to identify the issued command (see POE::Component::Client::MPD::Message pod for more information). Its status() attribute is true, further confirming success.</p> <p>$answer is what has been answered by the MPD server. Depending on the command, it can be either:</p> </dd>
</dl> <ul> <li>&quot;undef&quot;: commands &quot;play&quot;, etc.</li> <li>an Audio::MPD::Common::Stats object: command &quot;stats&quot;</li> <li>an Audio::MPD::Common::Status object: command &quot;status&quot;</li> <li>an Audio::MPD::Common::Item object: commands &quot;song&quot;, etc.</li> <li>an array reference: commands &quot;coll.files&quot;, etc.</li> <li>etc.</li>
</ul> <p>Refer to the documentation of each event to know what type of answer you can expect.</p> <dl> 
<dt>•</dt> 
<dd>mpd_error( $msg, $errstr ) <p>Indicates a failure. $msg is a POE::Component::Client::MPD::Message object with the original request, to identify the issued command (see POE::Component::Client::MPD::Message pod for more information). Its status() attribute is false, further confirming failure.</p> <p>$errstr is what the error message as returned been answered by the MPD server.</p> </dd>
</dl> <h3>Auto-generated events</h3>
<p>If you supplied the &quot;status_msgs_to&quot; attribute, the following events are fired to this peer by pococm:</p>
<ul> <li>mpd_connect_error( $reason ) <p>Called when pococm-conn could not connect to a mpd server. It can be either retriable, or fatal. Check $reason for more information.</p> </li> <li>mpd_connected( ) <p>Called when pococm-conn made sure we're talking to a mpd server.</p> </li> <li>mpd_disconnected( ) <p>Called when pococm-conn has been disconnected from mpd server.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>You can find more information on the mpd project on its homepage at &lt;http://www.musicpd.org&gt;, or its wiki &lt;http://mpd.wikia.com&gt;. You may want to have a look at Audio::MPD, a non-POE aware module to access MPD.</p>
<p>You can look for information on this module at:</p>
<ul> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/POE-Component-Client-MPD&gt;</p> </li> <li>See open / report bugs <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=POE-Component-Client-MPD&gt;</p> </li> <li>Mailing-list (same as Audio::MPD) <p>&lt;http://groups.google.com/group/audio-mpd&gt;</p> </li> <li>Git repository <p>&lt;http://github.com/jquelin/poe-component-client-mpd&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/POE-Component-Client-MPD&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/POE-Component-Client-MPD&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
