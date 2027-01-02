---
title: "SReview::Schedule::Base(3)"
name: "sreview-schedule-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-base/"
description: "SReview::Schedule::Base"
---

<p>SReview::Schedule::Base</p> <h2>DESCRIPTION</h2>
<p>Base class for all schedule parsers.</p>
<p>The &quot;SReview::Schedule&quot; API is used by sreview-import in order to parse schedules. sreview-import will load the desired schedule parsing class, and ask it for a list of events and talks within those events.</p>
<p>SReview::Schedule is a pull-through API; that is, you get a toplevel class, which you can ask for a list of events. Each event must be a subclass of the &quot;SReview::Schedule::Base::Event&quot;, which can be asked for a list of talks (as &quot;SReview::Schedule::Base::Talk&quot; or subclasses of that). These can then in turn be asked for the room, the speakers, the start time, etc.</p>
<p>All attributes of a schedule or a talk are implemented as lazy attributes; that is, they don't have a value until a request is made for their data. The method that implements fetching the data for a method should usually be defined the subclass, as a method called &quot;_load_&quot;<i>attribute</i>; e.g., to load the &quot;events&quot; attribute in the &quot;SReview::Schedule::Base&quot; class, the &quot;_load_events&quot; method should be overridden in the subclass.</p>
<p>Most attributes have a default implementation of the &quot;_load_*&quot; method that returns &quot;undef&quot; or an empty array, so if your schedule format does not implement fetching the requested data, you can leave out the relevant &quot;_load_*&quot; method and everything will work just fine.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>url</dt> 
<dd><i>Required</i> at class construction time; the only attribute so required. The URL where the schedule can be found.</dd> 
<dt>timezone</dt> 
<dd>Not a lazy attribute by default (can be overridden by a subclass though). The timezone in which the event takes place. Can optionally be set at construction time.</dd> 
<dt>_raw</dt> 
<dd>Internal attribute. If read, transparently downloads (and caches), then returns, the raw schedule data from the given &quot;url&quot;.</dd> 
<dt>speaker_type</dt> 
<dd>The class name of the subclass to be used when creating an object to hold a speaker. Default load implementation returns &quot;SReview::Schedule::Base::Speaker&quot;, but can be overridden to anything.</dd> 
<dt>room_type</dt> 
<dd>The class name of the subclass to be used when creating an object to hold a room. Default load implementation returns &quot;SReview::Schedule::Base::Room&quot;, but can be overridden to anything.</dd> 
<dt>track_type</dt> 
<dd>The class name of the subclass to be used when creating an object to hold a track. Default load implementation returns &quot;SReview::Schedule::Base::Track&quot;, but can be overridden to anything.</dd> 
<dt>talk_type</dt> 
<dd>The class name of the subclass to be used when creating an object to hold a talk. Default load implementation returns &quot;SReview::Schedule::Base::Talk&quot;, but can be overridden to anything.</dd> 
<dt>event_type</dt> 
<dd>The class name of the subclass to be used when creating an object to hold an event. Default load implementation returns &quot;SReview::Schedule::Base::Event&quot;, but can be overridden to anything.</dd> 
<dt>events</dt> 
<dd>Must return the events found in the schedule. For the purpose of SReview, an &quot;event&quot; is a set of &quot;talks&quot; that should be grouped together. For instance, &quot;FOSDEM 2025&quot; is an event; the &quot;FOSDEM 2025 opening talk&quot; is a talk. <p>Should return an array of &quot;SReview::Schedule::Base::Event&quot; objects (or a subclass of them).</p> </dd>
</dl>
