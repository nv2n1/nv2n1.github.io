---
title: "SReview::Schedule::Base::Event(3)"
name: "sreview-schedule-base-event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-base-event/"
description: "SReview::Schedule::Base::Event"
---

<p>SReview::Schedule::Base::Event</p> <h2>DESCRIPTION</h2>
<p>A class to hold an event</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>root_object</dt> 
<dd>The SReview::Schedule::Base (or subclass) object that this event is from.</dd> 
<dt>talks</dt> 
<dd>An array of SReview::Schedule::Base::Talk (or subclass) object(s) that are found in this event.</dd> 
<dt>timezone</dt> 
<dd>The timezone in which this event takes place, as a DateTime::TimeZone. Note that a coercion is in place to convert it from a string representation.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 67:</dt> 
<dd>=over without closing =back</dd>
</dl>
