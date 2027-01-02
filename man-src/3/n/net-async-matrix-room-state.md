---
title: "Net::Async::Matrix::Room::State(3)"
name: "net-async-matrix-room-state"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-matrix-room-state/"
description: "\"Net::Async::Matrix::Room::State\" – represents the state events in a matrix room"
---

<p>&quot;Net::Async::Matrix::Room::State&quot; – represents the state events in a matrix room</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent all of the known state events in a Net::Async::Matrix::Room at some instant in time. These objects are mutable so a &quot;live&quot; state object obtained from a room will change to keep track of newly received state events.</p> <h2>METHODS</h2> <h3>get_event</h3>
<pre>   $event = $state-&gt;get_event( $type, $state_key )
</pre>
<p>Returns a HASH reference containing the raw event stored for the given type name and optional state key.</p> <h3>get_events</h3>
<pre>   $events = $state-&gt;get_events( $type )
</pre>
<p>Returns a multi-level HASH reference mapping all of the known state keys for a given event type name to their raw stored events. Typically this is useful for &quot;m.room.member&quot; events as the state keys will be user IDs.</p> <h2>CONVENIENCE ACCESSORS</h2>
<p>The following accessors all fetch single values out of certain events, as they are commonly used.</p> <h3>name</h3>
<pre>   $name = $state-&gt;name
</pre>
<p>Returns the &quot;name&quot; field of the &quot;m.room.name&quot; event, if it exists.</p> <h3>join_rule</h3>
<pre>   $join_rule = $state-&gt;join_rule
</pre>
<p>Returns the &quot;join_rule&quot; field of the &quot;m.room.join_rules&quot; event, if it exists.</p> <h3>topic</h3>
<pre>   $topic = $state-&gt;topic
</pre>
<p>Returns the &quot;topic&quot; field of the &quot;m.room.topic&quot; event, if it exists.</p> <h3>aliases</h3>
<pre>   @aliases = $state-&gt;aliases
</pre>
<p>Returns a list of the room alias from all the &quot;m.room.aliases&quot; events, in no particular order.</p> <h3>members</h3>
<pre>   @members = $state-&gt;members
</pre>
<p>Returns a list of Member instances representing all of the members of the room from the &quot;m.room.member&quot; events whose membership state is not &quot;leave&quot;.</p> <h3>all_members</h3>
<pre>   @members = $state-&gt;members
</pre>
<p>Similar to &quot;members&quot; but even includes members in &quot;leave&quot; state. This is not normally what you want.</p> <h3>member</h3>
<pre>   $member = $state-&gt;member( $user_id )
</pre>
<p>Returns a Member instance representing a room member of the given user ID, or &quot;undef&quot; if none exists.</p> <h3>member_level</h3>
<pre>   $level = $state-&gt;member_level( $user_id )
</pre>
<p>Returns a number indicating the power level that the given user ID would have according to room state, taken from the &quot;m.room.power_levels&quot; event. This takes into account the &quot;users_default&quot; field, if no specific level exists for the given user ID.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
