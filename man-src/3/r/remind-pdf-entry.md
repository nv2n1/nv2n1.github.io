---
title: "Remind::PDF::Entry(3)"
name: "remind-pdf-entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remind-pdf-entry/"
description: "Remind::PDF::Entry – Representation of one calendar entry"
---

<p>Remind::PDF::Entry – Representation of one calendar entry</p> <h2>DESCRIPTION</h2>
<p>&quot;Remind::PDF::Entry&quot; and its subclasses represent one calendar entry. They can be normal reminder-type entries or SPECIAL reminders.</p> <h2>CLASS METHODS</h2> <h3>Remind::PDF::Entry-&gt;new_from_hash($hash)</h3>
<p>Create and return a new &quot;Remind::PDF::Entry&quot; based on one reminder's worth of data from &quot;remind -p&quot;. Returns a &quot;Remind::PDF::Entry&quot; object, or in the case of SPECIAL reminders, a subclass of &quot;Remind::PDF::Entry&quot;.</p> <h2>INSTANCE METHODS</h2> <h3>render($pdf, $cr, $settings, $so_far, $day, $col, $height)</h3>
<p>Render a single entry. $pdf is the parent &quot;Remind::PDF&quot; object. $cr is a Cairo drawing context and $settings is the usual settings hash. $so_far is the Y-coordinate at which to start drawing. $day is the month day and $col is the calendar column. $height is the height of the calendar box.</p>
<p>If $height is zero, then nothing should actually be drawn, but the height of the calendar entry should be computed.</p>
<p>Returns the height of the calendar entry.</p>
