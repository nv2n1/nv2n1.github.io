---
title: "sreview-import(1)"
name: "sreview-import"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-import/"
description: "sreview-import – Import an event schedule from an event's upstream"
---

<p>sreview-import – Import an event schedule from an event's upstream</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-import</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sreview-import&quot; instantiates a &quot;schedule_format&quot; schedule parser, and makes sure that first, all events and talks in the parsed schedule exist in the SReview database, and second, that all events and talks which exist in the SReview database for a found event but which do <i>not</i> exist in the parsed schedule are marked as &quot;ignored&quot;. Parsers are implemented as classes under the &quot;SReview::Schedule::&quot; namespace; e.g., the SReview::Schedule::Penta class implements the &quot;penta&quot; parser.</p>
<p>The location of the event schedule is to be passed to the schedule parser using the relevant option of that parser; most support the &quot;url&quot; option for a URL.</p> <h2>CONFIGURATION</h2>
<p>&quot;sreview-import&quot; considers the following configuration values:</p>
<dl> 
<dt>dbistring</dt> 
<dd>The DBI string used to connect to the database. Required.</dd> 
<dt>schedule_format</dt> 
<dd>The format of the schedule. Required. Must be implemented as a subclass of &quot;SReview::Schedule::Base&quot;.</dd> 
<dt>schedule_options</dt> 
<dd>Any options to be provided to the parser. Should be a hash; which keys are supported depends on the relevant parser. See the parser's documentation for details (e.g., SReview::Schedule::Penta for the &quot;penta&quot; parser.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 39:</dt> 
<dd>=over without closing =back</dd>
</dl>
