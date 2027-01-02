---
title: "kw-pomodoro(1)"
name: "kw-pomodoro"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-pomodoro/"
description: "kw-pomodoro – Create and manage Pomodoro timers -"
---

<p>kw-pomodoro - Create and manage Pomodoro timers -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (p | pomodoro) (-t | --set-timer) &lt;time&gt;(h | m | s) [(-g | --tag) &lt;tag&gt; [(-d | --description) &lt;desc&gt;] [--verbose]]
kw (p | pomodoro) (-c | --check-timer) [--verbose]
kw (p | pomodoro) (-s | --show-tags) [--verbose]
kw (p | pomodoro) (--repeat-previous) [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>This feature provides a way for kernel developers to manage their time through the Pomodoro technique.</p>
<p>One helpful feature associated with timers is the <b>--tag | -g</b> option since it allows users to associate a simple tag to their timebox. Later, users can generate a report that will display their focus time per tag. Users can register a tag by simply use <b>kw pomodoro --tag &lt;name&gt;</b>. The maximum length for this tag is 32 characters. Optionally, users can provide an extra level of details by associating a description to a specific tag by using <b>--description | -d</b>. It is recommended to use this option with the same tag and update the description every time you work on a specific task; with that, kw can generate a fine-grained report within a set of descriptions shown nested to a particular tag.</p>
<p>Naturally, users might forget the tag name that they registered for a specific task. For trying to help with this task, users can use <b>kw pomodoro --show-tags</b> to show all tags registered; the output also provides the tag ID.</p>
<p><b>Note:</b></p> <p>It is highly recommended to use tags and descriptions with a timebox.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-t &lt;time&gt;(h | m | s), --set-timer &lt;time&gt;(h | m | s):</b></dt> 
<dd>This option expects an integer <i>&lt;time&gt;</i> that indicates the timer for the Pomodoro timebox. It is <b>mandatory</b> to add a suffix that indicates the time unit, which can be <b>h</b> (hour), <b>m</b> (minutes), or <b>s</b> (seconds).</dd> 
<dt><b>-g &lt;tag&gt;, --tag &lt;tag&gt;:</b></dt> 
<dd>Associate a tag to the timebox. If <i>&lt;tag&gt;</i> is an integer, kw will try to match it with an existent tag ID and translate it to the corresponding tag name. This option needs to be used in conjunction with <b>--set-timer</b></dd> 
<dt><b>-d &lt;desc&gt;, --description &lt;desc&gt;:</b></dt> 
<dd>This option allows for more descriptive text associated with the timer. The max length is 512 characters and this option needs to be used in conjunction with <b>--tag</b> and <b>--set-timer</b>.</dd> 
<dt><b>-c, --check-timer:</b></dt> 
<dd>This option shows information associated of each active Pomodoro timebox.</dd> 
<dt><b>-s, --show-tags:</b></dt> 
<dd>This option shows all the registered tags.</dd> 
<dt><b>--repeat-previous:</b></dt> 
<dd>This option repeats the last Pomodoro session with the same tag name and description, if applicable.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Display commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>Create a Pomodoro timebox of 10 minutes without tags:</p> 
<pre>kw pomodoro --set-timer 10m
</pre>
<p>Show active Pomodoro timeboxes:</p> 
<pre>kw pomodoro --check-timer
</pre>
<p>Show all registered tags:</p> 
<pre>kw pomodoro --show-tags
</pre>
<p>Create a Pomodoro timebox of 1 hour with tag name 'kernel-dev' and description 'amd-gfx patch reviews':</p> 
<pre>kw pomodoro --set-timer 1h --tag 'kernel-dev' --description 'amd-gfx patch reviews'
</pre>
<p>To repeat that last Pomodoro session:</p> 
<pre>kw pomodoro --repeat-previous
</pre>
<p>Create a Pomodoro timebox of 99 seconds with tag name corresponding to the tag of ID 42:</p> 
<pre>kw pomodoro --set-timer 99s --tag 'kernel-dev
</pre>
