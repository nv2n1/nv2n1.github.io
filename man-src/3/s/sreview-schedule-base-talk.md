---
title: "SReview::Schedule::Base::Talk(3)"
name: "sreview-schedule-base-talk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-base-talk/"
description: "SReview::Schedule::Base::Talk"
---

<p>SReview::Schedule::Base::Talk</p> <h2>DESCRIPTION</h2>
<p>A class to hold a talk.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>event_object</dt> 
<dd>The &quot;SReview::Schedule::Base::Event&quot; (or subclass) object that this talk is associated with. Required at construction time; weak reference.</dd> 
<dt>room</dt> 
<dd>The room object associated with this talk. <p>The default implementation of &quot;_load_room&quot; just calls &quot;/event_object-&quot;root_object-&gt;room_type&gt; to get the room type, then creates a new object of that type with the &quot;event_object&quot; parameter set to the value of &quot;/event_object&quot;</p> </dd> 
<dt>slug</dt> 
<dd>The slug (representation of the name in a syntax that doesn't make a URL look fugly) of the talk. <p>The default implementation of &quot;_load_slug&quot; takes the first 40 characters of the output of the Mojo::Util::slugify method on the &quot;title&quot; attribute.</p> </dd> 
<dt>starttime</dt> 
<dd>The time at which the talk is scheduled to start, as a DateTime. <p>The default implementation of &quot;_load_starttime&quot; returns the current time, which is probably wrong.</p> </dd> 
<dt>endtime</dt> 
<dd>The time at which the talk is scheduled to end, as a DateTime. <p>The default implementation of &quot;_load_endtime&quot; takes &quot;starttime&quot; and adds the value of &quot;length&quot;. This allows schedule parsers for formats that provide a start time and length but no end time to only supply a method to get the length of the talk and rely on this default implementation to calculate the expected end time.</p> </dd> 
<dt>length</dt> 
<dd>The length of the talk, as a DateTime::Duration. Not required if a non-default implementation of &quot;_load_endtime&quot; is provided, but defaults to a value of one hour regardless.</dd> 
<dt>title</dt> 
<dd>The title of the talk. <p>The default &quot;_load_title&quot; implementation returns the empty string. This is almost certainly incorrect.</p> </dd> 
<dt>upstreamid</dt> 
<dd>A unique, unchanging ID used by the schedule for this talk. If not set, uses the value of &quot;slug&quot;, but that is not guaranteed to be unchanging. Ideally it is something more stable.</dd> 
<dt>subtitle</dt> 
<dd>The subtitle of the talk.</dd> 
<dt>track</dt> 
<dd>Returns a track object of the type as set in &quot;track_type&quot; in SReview::Schedule::Base::Event for the track that this talk is part of.</dd> 
<dt>description</dt> 
<dd>A longer description of the talk. Optional.</dd> 
<dt>flags</dt> 
<dd>A hash ref of default flags to set on the talk.</dd> 
<dt>speakers</dt> 
<dd>Returns an array of SReview::Schedule::Base::Speaker (or subclass) objects representing the speakers of the talk.</dd> 
<dt>filtered</dt> 
<dd>Boolean. If true, the talk will not be added to the schedule. If the talk is <i>already</i> added to the schedule and it is still in the &quot;waiting_for_files&quot; state, it will be moved to the &quot;ignored&quot; state, instead.</dd> 
<dt>extra_data</dt> 
<dd>Any extra data that should be stored with the talk. Can be used later in credits slides or other templates, as required.</dd>
</dl>
