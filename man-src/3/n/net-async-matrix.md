---
title: "Net::Async::Matrix(3)"
name: "net-async-matrix"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-matrix/"
description: "\"Net::Async::Matrix\" – use Matrix with IO::Async"
---

<p>&quot;Net::Async::Matrix&quot; – use Matrix with IO::Async</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::Async::Matrix;
 use IO::Async::Loop;
 my $loop = IO::Async::Loop-&gt;new;
 my $matrix = Net::Async::Matrix-&gt;new(
    server =&gt; "my.home.server",
 );
 $loop-&gt;add( $matrix );
 $matrix-&gt;login(
    user_id  =&gt; '@my-user:home.server',
    password =&gt; 'SeKr1t',
 )-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p><i>Matrix</i> is an new open standard for interoperable Instant Messaging and VoIP, providing pragmatic HTTP APIs and open source reference implementations for creating and running your own real-time communication infrastructure.</p>
<p>This module allows an program to interact with a Matrix homeserver as a connected user client.</p>
<p>&lt;http://matrix.org/&gt;</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or &quot;CODE&quot; references in parameters:</p> <h3>on_log $message</h3>
<p>A request to write a debugging log message. This is provided temporarily for development and debugging purposes, but will at some point be removed when the code has reached a certain level of stability.</p> <h3>on_presence $user, %changes</h3>
<p>Invoked on receipt of a user presence change event from the homeserver. %changes will map user state field names to 2-element ARRAY references, each containing the old and new values of that field.</p> <h3>on_room_new $room</h3>
<p>Invoked when a new room first becomes known about.</p>
<p>Passed an instance of Net::Async::Matrix::Room.</p> <h3>on_room_del $room</h3>
<p>Invoked when the user has now left a room.</p> <h3>on_invite $event</h3>
<p>Invoked on receipt of a room invite. The $event will contain the plain Matrix event as received; with at least the keys &quot;inviter&quot; and &quot;room_id&quot;.</p> <h3>on_unknown_event $event</h3>
<p>Invoked on receipt of any sort of event from the event stream, that is not recognised by any of the other code. This can be used to handle new kinds of incoming events.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;. In addition, &quot;CODE&quot; references for event handlers using the event names listed above can also be given.</p> <h3>server =&gt; STRING</h3>
<p>Hostname and port number to contact the homeserver at. Given in the form</p>

<pre> $hostname:$port
</pre>
<p>This string will be interpolated directly into HTTP request URLs.</p> <h3>SSL =&gt; BOOL</h3>
<p>Whether to use SSL/TLS to communicate with the homeserver. Defaults false.</p> <h3>SSL_* =&gt; ...</h3>
<p>Any other parameters whose names begin &quot;SSL_&quot; will be stored for passing to the HTTP user agent. See IO::Socket::SSL for more detail.</p> <h3>path_prefix =&gt; STRING</h3>
<p>Optional. Gives the path prefix to find the Matrix client API at. Normally this should not need modification.</p> <h3>on_room_member, on_room_message =&gt; CODE</h3>
<p>Optional. Sets default event handlers on new room objects.</p> <h3>enable_events =&gt; BOOL</h3>
<p>Optional. Normally enabled, but if set to a defined-but-false value (i.e. 0 or empty string) the event stream will be disabled. This will cause none of the incoming event handlers to be invoked, because the server will not be polled for events.</p>
<p>This may be useful in simple send-only cases where the client has no interest in receiveing any events, and wishes to reduce the load on the homeserver.</p> <h3>longpoll_timeout =&gt; NUM</h3>
<p>Optional. Timeout in seconds for the &quot;/events&quot; longpoll operation. Defaults to 30 seconds if not supplied.</p> <h3>first_sync_limit =&gt; NUM</h3>
<p>Optional. Number of events per room to fetch on the first &quot;/sync&quot; request on startup. Defaults to the server's builtin value if not defined, which is likely to be 10.</p> <h2>METHODS</h2>
<p>The following methods documented with a trailing call to &quot;-&gt;get&quot; return Future instances.</p> <h3>login</h3>
<pre>   $matrix-&gt;login( %params )-&gt;get
</pre>
<p>Performs the necessary steps required to authenticate with the configured Home Server, actually obtain an access token and starting the event stream (unless disabled by the &quot;enable_events&quot; option being false). The returned &quot;Future&quot; will eventually yield the $matrix object itself, so it can be easily chained.</p>
<p>There are various methods of logging in supported by Matrix; the following sets of arguments determine which is used:</p>
<dl> 
<dt>user_id, password</dt> 
<dd>Log in via the &quot;m.login.password&quot; method.</dd> 
<dt>user_id, access_token</dt> 
<dd>Directly sets the &quot;user_id&quot; and &quot;access_token&quot; fields, bypassing the usual login semantics. This presumes you already have an existing access token to re-use, obtained by some other mechanism. This exists largely for testing purposes.</dd>
</dl> <h3>register</h3>
<pre>   $matrix-&gt;register( %params )-&gt;get
</pre>
<p>Performs the necessary steps required to create a new account on the configured Home Server.</p> <h3>sync</h3>
<pre>   $matrix-&gt;sync( %params )-&gt;get
</pre>
<p>Performs a single &quot;/sync&quot; request on the server, returning the raw results directly.</p>
<p>Takes the following named parameters</p>
<dl> 
<dt>since =&gt; STRING</dt> 
<dd>Optional. Sync token from the previous request.</dd>
</dl> <h3>start</h3>
<pre>   $f = $matrix-&gt;start
</pre>
<p>Performs the initial sync on the server, and starts the event stream to begin receiving events.</p>
<p>While this method does return a &quot;Future&quot; it is not required that the caller keep track of this; the object itself will store it. It will complete when the initial sync has fininshed, and the event stream has started.</p>
<p>If the initial sync has already been requested, this method simply returns the future it returned the last time, ensuring that you can await the client starting up simply by calling it; it will not start a second time.</p> <h3>stop</h3>
<pre>   $matrix-&gt;stop
</pre>
<p>Stops the event stream. After calling this you will need to use &quot;start&quot; again to continue receiving events.</p> <h3>myself</h3>
<pre>   $user = $matrix-&gt;myself
</pre>
<p>Returns the user object representing the connected user.</p> <h3>user</h3>
<pre>   $user = $matrix-&gt;user( $user_id )
</pre>
<p>Returns the user object representing a user of the given ID, if defined, or &quot;undef&quot;.</p> <h3>get_displayname</h3> <h3>set_displayname</h3>
<pre>   $name = $matrix-&gt;get_displayname-&gt;get
   $matrix-&gt;set_displayname( $name )-&gt;get
</pre>
<p>Accessor and mutator for the user account's &quot;display name&quot; profile field.</p> <h3>get_presence</h3> <h3>set_presence</h3>
<pre>   ( $presence, $msg ) = $matrix-&gt;get_presence-&gt;get
   $matrix-&gt;set_presence( $presence, $msg )-&gt;get
</pre>
<p>Accessor and mutator for the user's current presence state and optional status message string.</p> <h3>create_room</h3>
<pre>   ( $room, $room_alias ) = $matrix-&gt;create_room( $alias_localpart )-&gt;get
</pre>
<p>Requests the creation of a new room and associates a new alias with the given localpart on the server. The returned &quot;Future&quot; will return an instance of Net::Async::Matrix::Room and a string containing the full alias that was created.</p> <h3>join_room</h3>
<pre>   $room = $matrix-&gt;join_room( $room_alias_or_id )-&gt;get
</pre>
<p>Requests to join an existing room with the given alias name or plain room ID. If this room is already known by the $matrix object, this method simply returns it.</p> <h3>add_alias</h3> <h3>delete_alias</h3>
<pre>   $matrix-&gt;add_alias( $alias, $room_id )-&gt;get
   $matrix-&gt;delete_alias( $alias )-&gt;get
</pre>
<p>Performs a directory server request to create the given room alias name, to point at the room ID, or to remove it again.</p>
<p>Note that this is likely only to be supported for alias names scoped within the homeserver the client is connected to, and that additionally some form of permissions system may be in effect on the server to limit access to the directory server.</p> <h3>upload</h3>
<pre>   $content_uri = $matrix-&gt;upload( %params )-&gt;get
</pre>
<p>Performs a post to the server's media content repository, to upload a new piece of content, returning the content URI that points to it.</p>
<p>The content can be specified in any of three ways, with the following three mutually-exclusive arguments:</p>
<dl> 
<dt>content =&gt; STRING</dt> 
<dd>Gives the content directly as an immediate scalar value.</dd> 
<dt>file =&gt; STRING</dt> 
<dd>Gives the path to a readable file on the filesystem containing the content.</dd> 
<dt>fh =&gt; IO</dt> 
<dd>Gives an opened IO handle the content can be read from.</dd>
</dl>
<p>The following additional arguments are also recognised:</p>
<dl> 
<dt>content_type =&gt; STRING</dt> 
<dd>Gives the MIME type of the content data.</dd> 
<dt>content_length =&gt; INT</dt> 
<dd>Optional. If the content is being delivered from an opened filehandle (via the &quot;fh&quot; argument), this gives the total length in bytes. This is required in cases such as reading from pipes, when the length of the content isn't immediately available such as by &quot;stat()&quot;ing the filehandle.</dd>
</dl> <h3>convert_mxc_url</h3>
<pre>   $url = $matrix-&gt;convert_mxc_url( $mxc )
</pre>
<p>Given a plain string or URI instance containing a Matrix media URL (in the &quot;mxc:&quot; scheme), returns an &quot;http:&quot; or &quot;https:&quot; URL in the form of an URI instance pointing at the media repository on the user's local homeserver where it can be downloaded from.</p> <h2>USER STRUCTURES</h2>
<p>Parameters documented as $user receive a user struct, which supports the following methods:</p> <h3>$user_id = $user-&gt;user_id</h3>
<p>User ID of the user.</p> <h3>$displayname = $user-&gt;displayname</h3>
<p>Profile displayname of the user.</p> <h3>$presence = $user-&gt;presence</h3>
<p>Presence state. One of &quot;offline&quot;, &quot;unavailable&quot; or &quot;online&quot;.</p> <h3>$last_active = $user-&gt;last_active</h3>
<p>Epoch time that the user was last active.</p> <h2>SUBCLASSING METHODS</h2>
<p>The following methods are not normally required by users of this class, but are provided for the convenience of subclasses to override.</p> <h3>$room = $matrix-&gt;make_room( %params )</h3>
<p>Returns a new instance of Net::Async::Matrix::Room.</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://matrix.org/&gt; - matrix.org home page</li> <li>&lt;https://github.com/matrix-org&gt; - matrix.org on github</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
