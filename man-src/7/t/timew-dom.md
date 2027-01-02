---
title: "timew-dom(7)"
name: "timew-dom"
section: "7"
letter: "t"
url: "/docs/linux/man/7-timew-dom/"
description: "timew-dom – Timewarrior DOM"
---

<p>timew-dom – Timewarrior DOM</p>  <h2>DESCRIPTION</h2>
<p>All DOM references start with dom, there are 4 subreferences that can be accessed:</p>

<p>•dom.tracked, all intervals</p>

<p>•dom.active, active time tracking</p>

<p>•dom.tags, all tags</p>

<p>•dom.rc, configuration settings</p><p>All intervals</p>
<p>dom.tracked is a reference to all intervals of the database query result. When using this reference, filtering by range and tags can be applied.</p> <pre>dom.tracked.count           Count of all intervals in the query result
dom.tracked.ids             Ids of all intervals in the query result
dom.tracked.tags            Tags of all intervals in the query result
dom.tracked.tags.count      Count of all tags in the query result
dom.tracked.tags.&lt;n&gt;        N-th Tag of all tags in the query result</pre> <p>dom.tracked.&lt;n&gt; is a reference to the n-th interval of the database query result. Depending on the filtering applied, the n-th interval is not necessarily the one with ID @n!</p>
 <pre>dom.tracked.&lt;n&gt;.tags        All tags of the n-th interval
dom.tracked.&lt;n&gt;.tags.count  Count of tags of the n-th interval
dom.tracked.&lt;n&gt;.tags.&lt;m&gt;    N-th interval, m-th tag
dom.tracked.&lt;n&gt;.start       N-th interval, start time (ISO Extended date)
dom.tracked.&lt;n&gt;.end         N-th interval, end time (ISO Extended date, blank if open)
dom.tracked.&lt;n&gt;.duration    N-th interval, duration (ISO Duration)
dom.tracked.&lt;n&gt;.json        N-th interval, as JSON</pre> <p>Active time tracking</p>
<p>dom.active is a reference to the latest interval in active time tracking. It is invalid when no time is tracked.</p> <pre>dom.active                  '1' if there is active tracking, otherwise '0'
dom.active.tags             All tags of the active tracking
dom.active.tags.count       Count of tags
dom.active.tags.&lt;n&gt;         N-th tag
dom.active.start            Start timestamp (ISO Extended date)
dom.active.duration         Elapsed (ISO Period)
dom.active.json             Interval as JSON</pre> <p>All tags</p>
<p>dom.tags is a reference to all tags in the database.</p> <pre>dom.tags                    All tags
dom.tags.count              Count of all tags
dom.tags.1                  N-th tag</pre> <p>Without filtering applied, dom.tracked.tags refers to the same set of tags as dom.tags.</p> <p>Configuration settings</p>
<p>dom.rc is a reference to all Timewarrior configuration settings. As there are no restrictions for the configuration keys, all those references are valid by design.</p> <pre>dom.rc.&lt;name&gt;              Configuration setting &lt;name&gt;</pre>
