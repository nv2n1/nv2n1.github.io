---
title: "Net::Async::Matrix::Room(3)"
name: "net-async-matrix-room"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-matrix-room/"
description: "\"Net::Async::Matrix::Room\" – a single Matrix room"
---

<p>&quot;Net::Async::Matrix::Room&quot; – a single Matrix room</p> <h2>DESCRIPTION</h2>
<p>An instances in this class are used by Net::Async::Matrix to represent a single Matrix room.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or &quot;CODE&quot; references in parameters:</p> <h3>on_synced_state</h3>
<p>Invoked after the initial sync of the room has been completed as far as the state.</p> <h3>on_message $member, $content, $event</h3> <h3>on_back_message $member, $content, $event</h3>
<p>Invoked on receipt of a new message from the given member, either &quot;live&quot; from the event stream, or from backward pagination.</p> <h3>on_membership $member, $event, $subject_member, %changes</h3> <h3>on_back_membership $member, $event, $subject_member, %changes</h3>
<p>Invoked on receipt of a membership change event for the given member, either &quot;live&quot; from the event stream, or from backward pagination. %changes will be a key/value list of state field names that were changed, whose values are 2-element ARRAY references containing the before/after values of those fields.</p>

<pre> on_membership:      $field_name =&gt; [ $old_value, $new_value ]
 on_back_membership: $field_name =&gt; [ $new_value, $old_value ]
</pre>
<p>Note carefully that the second value in each array gives the &quot;updated&quot; value, in the direction of the change - that is, for &quot;on_membership&quot; it gives the new value after the change but for &quot;on_back_message&quot; it gives the old value before. Fields whose values did not change are not present in the %changes list; the values of these can be inspected on the $member object.</p>
<p>It is unspecified what values the $member object has for fields present in the change list - client code should not rely on these fields.</p>
<p>In most cases when users change their own membership status (such as normal join or leave), the $member and $subject_member parameters refer to the same object. In other cases, such as invites or kicks, the $member parameter refers to the member performing the change, and the $subject_member refers to member that the change is about.</p> <h3>on_state_changed $member, $event, %changes</h3> <h3>on_back_state_changed $member, $event, %changes</h3>
<p>Invoked on receipt of a change of room state (such as name or topic).</p>
<p>In the special case of room aliases, because they are considered &quot;state&quot; but are stored per-homeserver, the changes value will consist of three fields; the old and new values <i>from that home server</i>, and a list of the known aliases from all the other servers:</p>

<pre> on_state_changed:      aliases =&gt; [ $old, $new, $other ]
 on_back_state_changed: aliases =&gt; [ $new, $old, $other ]
</pre>
<p>This allows a client to detect deletions and additions by comparing the before and after lists, while still having access to the full set of before or after aliases, should it require it.</p> <h3>on_presence $member, %changes</h3>
<p>Invoked when a member of the room changes membership or presence state. The $member object will already be in the new state. %changes will be a key/value list of state fields names that were changed, and references to 2-element ARRAYs containing the old and new values for this field.</p> <h3>on_typing $member, $is_typing</h3>
<p>Invoked on receipt of a typing notification change, when the given member either starts or stops typing.</p> <h3>on_members_typing @members</h3>
<p>Invoked on receipt of a typing notification change to give the full set of currently-typing members. This is invoked after the individual &quot;on_typing&quot; events.</p> <h3>on_read_receipt $member, $event_id, $content</h3>
<p>Invoked on receipt of a &quot;m.read&quot; type of receipt message.</p> <h2>METHODS</h2> <h3>await_synced</h3>
<pre>   $f = $room-&gt;await_synced
</pre>
<p>Returns a Future stored within the room that will complete (with no value) once the room initial state sync has been completed. This completes just <i>before</i> the &quot;on_synced_state&quot; event.</p> <h3>live_state</h3>
<pre>   $state = $room-&gt;live_state
</pre>
<p>Returns a Net::Async::Matrix::Room::State instance representing the current live-tracking state of the room.</p>
<p>This instance will mutate and change as new state events are received.</p> <h3>room_id</h3>
<pre>   $id = $room-&gt;room_id
</pre>
<p>Returns the opaque room ID string for the room. Usually this would not be required, except for long-term persistence uniqueness purposes, or for inclusion in direct protocol URLs.</p> <h3>name</h3>
<pre>   $name = $room-&gt;name
</pre>
<p>Returns the room name, if defined, otherwise the opaque room ID.</p> <h3>set_name</h3>
<pre>   $room-&gt;set_name( $name )-&gt;get
</pre>
<p>Requests to set a new room name.</p> <h3>aliases</h3>
<pre>   @aliases = $room-&gt;aliases
</pre>
<p>Returns a list of all the known room alias names taken from the &quot;m.room.alias&quot; events. Note that these are simply names <i>claimed</i> to have aliases from the alias events; a client ought to still check that these are valid before presenting them to the user as such, or in other ways relying on their values.</p> <h3>join_rule</h3>
<pre>   $rule = $room-&gt;join_rule
</pre>
<p>Returns the current &quot;join_rule&quot; for the room; a string giving the type of access new members may get:</p>
<ul> <li>public <p>Any user may join without further permission</p> </li> <li>invite <p>Users may only join if explicitly invited</p> </li> <li>knock <p>Any user may send a knock message to request access; may only join if invited</p> </li> <li>private <p>No new users may join the room</p> </li>
</ul> <h3>topic</h3>
<pre>   $topic = $room-&gt;topic
</pre>
<p>Returns the room topic, if defined</p> <h3>set_topic</h3>
<pre>   $room-&gt;set_topic( $topic )-&gt;get
</pre>
<p>Requests to set a new room topic.</p> <h3>levels</h3>
<pre>   %levels = $room-&gt;levels
</pre>
<p>Returns a key/value list of the room levels; that is, the member power level required to perform each of the named actions.</p> <h3>change_levels</h3>
<pre>   $room-&gt;change_levels( %levels )-&gt;get
</pre>
<p>Performs a room levels change, submitting new values for the given keys while leaving other keys unchanged.</p> <h3>members</h3>
<pre>   @members = $room-&gt;members
</pre>
<p>Returns a list of member structs containing the currently known members of the room, in no particular order. This list will include users who are not yet members of the room, but simply have been invited.</p> <h3>joined_members</h3>
<pre>   @members = $room-&gt;joined_members
</pre>
<p>Returns the subset of &quot;all_members&quot; who actually in the &quot;join&quot; state - i.e. are not invitees, or have left.</p> <h3>member_level</h3>
<pre>   $level = $room-&gt;member_level( $user_id )
</pre>
<p>Returns the current cached value for the power level of the given user ID, or the default value if no specific value exists for the given ID.</p> <h3>change_member_levels</h3>
<pre>   $room-&gt;change_member_levels( %levels )-&gt;get
</pre>
<p>Performs a member power level change, submitting new values for user IDs to the home server. As there is no server API to make individual mutations, this is done by taking the currently cached values, applying the changes given by the %levels key/value list, and submitting the resulting whole as the new value for the &quot;m.room.power_levels&quot; room state.</p>
<p>The %levels key/value list should provide new values for keys giving user IDs, or the special user ID of &quot;default&quot; to change the overall default value for users not otherwise mentioned. Setting the special value of &quot;undef&quot; for a user ID will remove that ID from the set, reverting them to the default.</p> <h3>leave</h3>
<pre>   $room-&gt;leave-&gt;get
</pre>
<p>Requests to leave the room. After this completes, the user will no longer be a member of the room.</p> <h3>invite</h3>
<pre>   $room-&gt;invite( $user_id )-&gt;get
</pre>
<p>Sends an invitation for the user with the given User ID to join the room.</p> <h3>kick</h3>
<pre>   $room-&gt;kick( $user_id, $reason )-&gt;get
</pre>
<p>Requests to remove the user with the given User ID from the room.</p>
<p>Optionally, a textual description reason can also be provided.</p> <h3>send_message</h3>
<pre>   $event_id = $room-&gt;send_message( %args )-&gt;get
</pre>
<p>Sends a new message to the room. Requires a &quot;type&quot; named argument giving the message type. Depending on the type, further keys will be required that specify the message contents:</p>
<dl> 
<dt>m.text, m.emote, m.notice</dt> 
<dd>Require &quot;body&quot;</dd> 
<dt>m.image, m.audio, m.video, m.file</dt> 
<dd>Require &quot;url&quot;</dd> 
<dt>m.location</dt> 
<dd>Require &quot;geo_uri&quot;</dd>
</dl>
<p>If an additional argument called &quot;txn_id&quot; is provided, this is used as the transaction ID for the message, which is then sent as a &quot;PUT&quot; request instead of a &quot;POST&quot;.</p>

<pre>   $event_id = $room-&gt;send_message( $text )-&gt;get
</pre>
<p>A convenient shortcut to sending an &quot;text&quot; message with a body string and no additional content.</p> <h3>paginate_messages</h3>
<pre>   $room-&gt;paginate_messages( limit =&gt; $n )-&gt;get
</pre>
<p>Requests more messages of back-pagination history.</p>
<p>There is no need to maintain a reference on the returned &quot;Future&quot;; it will be adopted by the room object.</p> <h3>typing_start</h3>
<pre>   $room-&gt;typing_start
</pre>
<p>Sends a typing notification that the user is currently typing in this room. This notification will periodically be re-sent as required by the protocol until the &quot;typing_stop&quot; method is called.</p> <h3>typing_stop</h3>
<pre>   $room-&gt;typing_stop
</pre>
<p>Sends a typing notification that the user is no longer typing in this room. This method also cancels the repeating re-send behaviour created by &quot;typing_start&quot;.</p> <h3>send_read_receipt</h3>
<pre>   $room-&gt;send_read_receipt( event_id =&gt; $event_id, ... )-&gt;get
</pre>
<p>Sends a &quot;m.read&quot; receipt to the given room for the given event ID.</p> <h2>MEMBERSHIP STRUCTURES</h2>
<p>Parameters documented as $member receive a membership struct, which supports the following methods:</p> <h3>$user = $member-&gt;user</h3>
<p>User object of the member.</p> <h3>$displayname = $member-&gt;displayname</h3>
<p>Profile displayname of the user.</p> <h3>$membership = $member-&gt;membership</h3>
<p>Membership state. One of &quot;invite&quot; or &quot;join&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
