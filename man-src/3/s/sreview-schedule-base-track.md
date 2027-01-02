---
title: "SReview::Schedule::Base::Track(3)"
name: "sreview-schedule-base-track"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-base-track/"
description: "SReview::Schedule::Base::Track"
---

<p>SReview::Schedule::Base::Track</p> <h2>DESCRIPTION</h2>
<p>A class to hold a track.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>talk_object</dt> 
<dd>The talk object associated with this track. This is a weak reference to a &quot;SReview::Schedule::Base::Talk&quot; object (or subclass). Must be specified at construction time.</dd> 
<dt>name</dt> 
<dd>The name of the track.</dd> 
<dt>email</dt> 
<dd>An email address associated with the track. If set, then &quot;sreview-notify&quot; will Cc this email address when sending out emails.</dd> 
<dt>upstreamid</dt> 
<dd>A unique, unchanging ID used by the schedule. If not set, it uses a slug version of the &quot;name&quot; attribute, which is not unchanging and therefore not idempotent. If set, sreview-import will use this to recognize existing tracks and update them rather than creating new ones.</dd>
</dl>
