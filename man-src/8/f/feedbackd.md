---
title: "feedbackd(8)"
name: "feedbackd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-feedbackd/"
description: "feedbackd – A daemon to provide feedback on events"
---

<p>feedbackd - A daemon to provide feedback on events</p> <h2>SYNOPSIS</h2>
<pre><code>feedbackd [OPTIONS...]</code></pre><h3>DESCRIPTION</h3><p>Feedbackd is a daemon that runs in the users session to trigger event feedback such as playing a sound, trigger a haptic motor or blink a LED.</p><p>The feedback triggered by a given event is determined by the feedback theme in use (see feedback-themes(5)). Events are submitted via a DBus API.</p><p>Any feedback triggered by a client via an event will be stopped latest when the client disconnects from DBus. This makes sure all feedbacks get canceled if the app that triggered it crashes.</p><p>For details refer to the event and feedback theme specs at &lt;https://gitlab.freedesktop.org/agx/feedbackd/&gt;.</p><p>Feedbackd reloads the feedback theme on SIGHUP (i.e. pkill -HUP feedbackd).</p><h3>Options</h3><dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>print help and exit</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>print verbose information</dd> 
<dt><b><b>-r</b>, <b>--replace</b></b></dt> 
<dd>replace a running instance</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>print version and exit</dd>
</dl><h3>Configuration</h3><p>These gsettings are used by feedbackd:</p><dl> 
<dt>•</dt> 
<dd><i>org.gnome.desktop.sound</i></dd>
</dl><dl> 
<dt>•</dt> 
<dd><i>sound-theme</i>: The sound theme used for sound events</dd>
</dl><dl> 
<dt>•</dt> 
<dd><i>org.sigxcpu.feedbackd</i></dd>
</dl><ul> <li><i>profile</i>: The current overall feedback profile. Valid values are <i>full</i>, <i>quiet</i> and <i>silent</i>.</li> <li><i>allow-important</i>: List of apps that can override the global feedback level (useful for e.g. allowing the alarm clock to also emit sound when device is in silent mode).</li> <li><i>prefer-flash</i>: Prefer camera flash over status LED</li> <li><i>theme</i>: The feedback theme to use. This can be used to override the feedback theme picked by feedbackd based on device information.</li> <li><i>max-haptic-strength</i>: Limits th maximum strength used for the haptic motor <i>[0.0, 1.0]</i>.</li>
</ul><dl> 
<dt>•</dt> 
<dd><i>org.sigxcpu.feedbackd.application</i></dd>
</dl><dl> 
<dt>•</dt> 

</dl><dl> 
<dt><b><i>profile</i>: Per application profile levels. Valid values are</b></dt> 
<dd><i>full</i>, <i>quiet</i> and <i>silent</i>.</dd>
</dl><h3>See also</h3><pre><code>fbcli(1) fbd-theme-validate(1) feedback-themes(5) gsettings(1)</code></pre>
