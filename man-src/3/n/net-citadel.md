---
title: "Net::Citadel(3)"
name: "net-citadel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-citadel/"
description: "Net::Citadel – Citadel.org protocol coverage"
---

<p>Net::Citadel – Citadel.org protocol coverage</p> <h2>VERSION</h2>
<p>Version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Citadel;
  my $c = new Net::Citadel (host =&gt; 'citadel.example.org');
  $c-&gt;login ('Administrator', 'goodpassword');
  my @floors = $c-&gt;floors;
  eval {
     $c-&gt;assert_floor ('Level 6 (Management)');
  }; warn $@ if $@;
  $c-&gt;retract_floor ('Level 6 (Management)');
  $c-&gt;logout;</code></pre><h2>DESCRIPTION</h2>
<p>Citadel is a &quot;turnkey open-source solution for email and collaboration&quot; (this is as far as marketing can go :-). The main component is the <i>citadel server</i>. To communicate with it you can use either a web interface, or - if you have to automate things - with a protocol</p>

<pre>   L&lt;http://www.citadel.org/doku.php?id=documentation:appproto:start&gt;
</pre>
<p>This package tries to do a bit of abstraction (more could be done) and handles some of the protocol handling. The basic idea is that the application using the package deals with Citadel's objects: rooms, floors, users.</p> <h2>CONSTANTS</h2> <h3>Configuration</h3>
<dl> 
<dt>CITADEL_PORT</dt> 
<dd>The constant $CITADEL_PORT is equal to 504, which is the IANA standard Citadel port.</dd>
</dl> <h3>Result Codes</h3>
<dl> 
<dt>LISTING_FOLLOWS</dt> 
<dd>The result code $LISTING_FOLLOWS is equal to 100 and is used by the Citadel server to indicate that after the server response, the server will output a listing of some sort.</dd> 
<dt>CIT_OK</dt> 
<dd>The result code $CIT_OK is equal to 200 and is used by the Citadel server to indicate that the requested operation succeeded.</dd> 
<dt>MORE_DATA</dt> 
<dd>The result code $MORE_DATA is equal to 300 and is used by the Citadel server to indicate that the requested operation succeeded but that another command is required to complete it.</dd> 
<dt>SEND_LISTING</dt> 
<dd>The result code $SEND_LISTING is equal to 400 and is used by the Citadel server to indicate that the requested operation is progressing and it is now expecting zero or more lines of text.</dd> 
<dt>ERROR</dt> 
<dd>The result code $ERROR is equal to 500 and is used by the Citadel server to indicate that the requested operation failed. The second and third digits of the error code and/or the error message following it describes why.</dd> 
<dt>BINARY_FOLLOWS</dt> 
<dd>The result code $BINARY_FOLLOWS is equal to 600 and is used by the Citadel server to indicate that after this line, read &quot;n&quot; bytes. (&lt;Cn&gt; follows after a blank)</dd> 
<dt>SEND_BINARY</dt> 
<dd>The result code $SEND_BINARY is equal to 700 and is used by the Citadel server to indicate that &quot;n&quot; bytes of binary data can now be sent. (&quot;n&quot; follows after a blank.</dd> 
<dt>START_CHAT_MODE</dt> 
<dd>The result code $START_CHAT_MODE is equal to 800 and is used by the Citadel server to indicate that the system is in chat mode now. Every line sent will be broadcasted.</dd> 
<dt>ASYNC_MSG</dt> 
<dd>The result code $ASYC_MSG is equal to 900 and is used by the Citadel server to indicate that there is a page waiting that needs to be fetched.</dd>
</dl> <h3>Room Access</h3>
<dl> 
<dt>PUBLIC</dt> 
<dd>The room access code $PUBLIC is equal to 0 and is used to indicate that a room is to have public access.</dd> 
<dt>PRIVATE</dt> 
<dd>The room access code $PRIVATE is equal to 1 and is used to indicate that a room is to have private access.</dd> 
<dt>PRIVATE_PASSWORD</dt> 
<dd>The room access code $PRIVATE_PASSWORD is equal to 2 and is used to indicate that a room is to have private access using a password.</dd> 
<dt>PRIVATE_INVITATION</dt> 
<dd>The room access code $PRIVATE_INVITATION is equal to 3 and is used to indicate that a room is to have private access by invitation.</dd> 
<dt>PERSONAL</dt> 
<dd>The room access code $PERSONAL is equal to 4 and is used to indicate that a room is to be a private mailbox only for a particular user.</dd>
</dl> <h3>User related</h3>
<dl> 
<dt>DELETED_USER</dt> 
<dd>The room access code $DELETED_USER is equal to 0.</dd> 
<dt>NEW_USER</dt> 
<dd>The User related constant $NEW_USER is equal to 1.</dd> 
<dt>PROBLEM_USER</dt> 
<dd>The User related constant $PROBLEM_USER is equal to 2.</dd> 
<dt>LOCAL_USER</dt> 
<dd>The User related constant $LOCAL_USER is equal to 3.</dd> 
<dt>NETWORK_USER</dt> 
<dd>The User related constant $NETWORK_USER is equal to 4.</dd> 
<dt>PREFERRED_USER</dt> 
<dd>The User related constant $PREFERRED_USER is equal to 5.</dd> 
<dt>AIDE_USER</dt> 
<dd>The User related constant $AIDE user is equal to 6.</dd>
</dl> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p>&quot;$c = new Net::Citadel (host =&quot; $ctdl_host)&gt;</p>
<p>The constructor creates a handle to the citadel server (and creates the TCP connection). It uses the following named parameters:</p>
<dl> 
<dt><i>host</i> (default: &quot;localhost&quot;)</dt> 
<dd>The hostname (or IP address) where the citadel server is running. Defaults to &quot;localhost&quot;.</dd> 
<dt><i>port</i> (default: $CITADEL_PORT)</dt> 
<dd>The port where the citadel server is running. Defaults to the standard Citadel port number 504.</dd>
</dl>
<p>The constructor will croak if no connection can be established.</p> <h3>Methods</h3>
<p><i>Authentication</i></p>
<dl> 
<dt><i>login</i></dt> 
<dd><i>$c</i><i></i>-&gt;login (<i></i><i>$user</i><i></i>, <i></i><i>$pwd</i><i></i>) <p>Logs in this user, or will croak if that fails.</p> </dd> 
<dt><i>logout</i></dt> 
<dd><i>$c</i><i></i>-&gt;logout <p>Well, logs out the current user.</p> </dd>
</dl>
<p><i>Floors</i></p>
<dl> 
<dt><i>floors</i></dt> 
<dd><i>@floors</i><i></i> = <i></i><i>$c</i><i></i>-&gt;floors <p>Retrieves a list (ARRAY) of known floors. Each entry is a hash reference with the name, the number of rooms in that floor and the index as ID. The index within the array is also the ID of the floor.</p> </dd> 
<dt><i>assert_floor</i></dt> 
<dd><i>$c</i><i></i>-&gt;assert_floor (<i></i><i>$floor_name</i><i></i>) <p>Creates the floor with the name provided, or if it already exists simply returns. This only croaks if there are insufficient privileges.</p> </dd> 
<dt><i>retract_floor</i></dt> 
<dd><i>$c</i><i></i>-&gt;retract_floor (<i></i><i>$floor_name</i><i></i>) <p>Retracts a floor with this name. croaks if that fails because of insufficient privileges. Does not croak if the floor did not exist.</p> <p><b>NOTE</b>: Citadel server (v7.20) seems to have the bug that you cannot delete an empty floor without restarting the server. Not much I can do here about that.</p> </dd> 
<dt><i>rooms</i></dt> 
<dd><i>@rooms</i><i></i> = <i></i><i>$c</i><i></i>-&gt;rooms (<i></i><i>$floor_name</i><i></i>) <p>Retrieves the rooms on that given floor.</p> </dd>
</dl>
<p><i>Rooms</i></p>
<dl> 
<dt><i>assert_room</i></dt> 
<dd><i>$c</i><i></i>-&gt;assert_room (<i></i><i>$floor_name</i><i></i>, <i></i><i>$room_name</i><i></i>, [ <i></i><i>$room_attributes</i><i></i> ]) <p>Creates the room on the given floor. If the room already exists there, nothing else happens. If the floor does not exist, it will complain.</p> <p>The optional room attributes are provided as hash with the following fields</p> </dd>
</dl> <dl> 
<dt>&quot;access&quot; (default: &quot;PUBLIC&quot;)</dt> 
<dd>One of the constants &quot;PUBLIC&quot;, &quot;PRIVATE&quot;, &quot;PRIVATE_PASSWORD&quot;, &quot;PRIVATE_INVITATION&quot; or &quot;PERSONAL&quot;.</dd> 
<dt>&quot;password&quot; (default: empty)</dt> 
 
<dt>&quot;default_view&quot; (default: empty)</dt> 

</dl> 
<dl> 
<dt><i>retract_room</i></dt> 
<dd><i>$c</i><i></i>-&gt;retract_room (<i></i><i>$floor_name</i><i></i>, <i></i><i>$room_name</i><i></i>) <p><b>NOTE</b>: Not implemented yet.</p> </dd>
</dl>
<p><i>Users</i></p>
<dl> 
<dt><i>create_user</i></dt> 
<dd><i>$c</i><i></i>-&gt;create_user (<i></i><i>$username</i><i></i>, <i></i><i>$password</i><i></i>) <p>Tries to create a user with name and password. Fails if this user already exists (or some other reason).</p> </dd> 
<dt><i>change_user</i></dt> 
<dd><i>$c</i><i></i>-&gt;change_user (<i></i><i>$user_name</i><i></i>, <i></i><i>$aspect</i><i></i> =&gt; <i></i><i>$value</i><i></i>) <p>Changes certain aspects of a user. Currently understood aspects are</p> </dd>
</dl> <dl> 
<dt>&quot;password&quot; (string)</dt> 
 
<dt>&quot;access_level&quot; (0..6, constants available)</dt> 

</dl> 
<dl> 
<dt><i>remove_user</i></dt> 
<dd><i>$c</i><i></i>-&gt;remove_user (<i></i><i>$name</i><i></i>) <p>Removes the user (actually sets level to &quot;DELETED_USER&quot;).</p> </dd>
</dl>
<p><i>Miscellaneous</i></p>
<dl> 
<dt><i>citadel_echo</i></dt> 
<dd><i>$c</i><i></i>-&gt;citadel_echo (<i></i><i>$string</i><i></i>) <p>Tests a connection to the Citadel server by sending a message string to it and then checking to see if that same string is echoed back.</p> </dd> 
<dt><i>citadel_info</i></dt> 
<dd>$info_aref = <i>$c</i><i></i>-&gt;<b>citadel_info()</b> <p>Sends the &quot;INFO&quot; command to the Citadel server and returns the lines it receives from that as a reference to an array. An example of getting and then displaying the server information lines the following:</p>  <pre> my $c = new Net::Citadel (host =&gt; $host_name);
 my $info_aref = $c-&gt;citadel_info;
 foreach $line (@{$info_aref}) {
    print $line;
 }
    </pre> <p>For more details about the server information lines that are returned, see the &quot;INFO&quot; entry at &lt;http://www.citadel.org/doku.php/documentation:appproto:connection&gt;.</p> </dd> 
<dt><i>citadel_mrtg</i></dt> 
<dd>%mrtg_hash = <i>$c</i><i></i>-&gt;citadel_mrtg($type) <p>Sends the &quot;MRTG&quot; command to the Citadel server. It expects a type of either &quot;users&quot; or &quot;messages&quot; to be passed to it and returns a hash containing the information from the server.</p> </dd>
</dl> <dl> 
<dt>ActiveUsers Number of active users on the system. Only returned for type &quot;users&quot;.</dt> 
 
<dt>ConnectedUsers</dt> 
<dd>Number of connected users on the system. Only returned for type &quot;users&quot;.</dd> 
<dt>HighMsg</dt> 
<dd>Highest message number on the system. Only returned for type &quot;messages&quot;.</dd> 
<dt>SystemUptime</dt> 
<dd>The uptime for the system formatted as days, hours, minutes.</dd> 
<dt>SystemName</dt> 
<dd>Human readable name of the Citadel system.</dd>
</dl> 
<dl> 
<dt><i>citadel_time</i></dt> 
<dd><i>$t</i><i></i> = <i></i><i>$c</i><i></i>-&gt;citadel_time <p>Gets the current system time and time zone offset from UTC in UNIX timestamp format from the Citadel server.</p> <p>&quot;TODO&quot;: Rewrite function to return the unpacked parameters as a hash upon success.</p> </dd>
</dl> <h2>TODOs</h2>
<p>- Decent GUI using Mason + AJAX</p> <h2>SEE ALSO</h2>
<pre>   L&lt;http://www.citadel.org/doku.php?id=documentation:appproto:app_proto&gt;
</pre> <h2>AUTHORS</h2>
<p>Robert Barta, &lt;drrho@cpan.org&gt; Robert James Clay, &lt;jame@rocasa.us&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007-2008 by Robert Barta Copyright (C) 2012-2018 by Robert James Clay</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
