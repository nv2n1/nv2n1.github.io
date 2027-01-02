---
title: "SReview::Schedule::Base::Room(3)"
name: "sreview-schedule-base-room"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-base-room/"
description: "SReview::Schedule::Base::Room"
---

<p>SReview::Schedule::Base::Room</p> <h2>DESCRIPTION</h2>
<p>A class to hold a room.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>event_object</dt> 
<dd>The &quot;SReview::Schedule::Base::Event&quot; (or subclass) object that this room is part of. Required at construction time; this is a weak reference.</dd> 
<dt>name</dt> 
<dd>The name of the room.</dd> 
<dt>altname</dt> 
<dd>An alternative name for the room. This is the name of the room by which sreview-detect will assign video files to rooms.</dd> 
<dt>outputname</dt> 
<dd>The output name for the room. This is the name of the room as used by sreview-transcode and sreview-upload, i.e., the directory in which files are stored in the output system.</dd>
</dl>
