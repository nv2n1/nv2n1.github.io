---
title: "SReview::Schedule::Base::Speaker(3)"
name: "sreview-schedule-base-speaker"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-base-speaker/"
description: "SReview::Schedule::Base::Speaker"
---

<p>SReview::Schedule::Base::Speaker</p> <h2>DESCRIPTION</h2>
<p>A class to hold a speaker.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>talk_object</dt> 
<dd>The &quot;SReview::Schedule::Base::Talk&quot; object that this speaker is associated with. This is a weak reference. Required at construction time.</dd> 
<dt>name</dt> 
<dd>The name of the speaker, as it appears on the schedule. No &quot;load&quot; method is implemented here, that must be done by the subclass.</dd> 
<dt>email</dt> 
<dd>The email address of the speaker. If set, sreview-notify can send emails to the speaker.</dd> 
<dt>upstreamid</dt> 
<dd>The unique, unchanging ID of the speaker in the schedule. If not set, &quot;sreview-import&quot; cannot be idempotent and every time the schedule parser is run, more speakers are added to the database.</dd>
</dl>
