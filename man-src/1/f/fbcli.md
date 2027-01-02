---
title: "fbcli(1)"
name: "fbcli"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbcli/"
description: "fbcli – Emit events to feedbackd"
---

<p>fbcli - Emit events to feedbackd</p> <h2>SYNOPSIS</h2>
<pre><code>fbcli [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>fbcli</b> can be used to submit events to <b>feedbackd</b> to trigger audio, visual or haptic feedback.</p> <h3>OPTIONS</h3> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>print help and exit</dd> 
<dt><b><b>-E=EVENT</b>, <b>--event=EVENT</b></b></dt> 
<dd>Submit the given event to <b>feedbackd</b>. Valid events are listes in the event naming spec at &lt;https://gitlab.freedesktop.org/agx/feedbackd/-/blob/main/doc/Event-naming-spec-0.0.0.md&gt;</dd> 
<dt><b><b>-I</b>, <b>--important</b></b></dt> 
<dd>Whether to set the important hint</dd> 
<dt><b><b>-t=TIMEOUT</b>, <b>--timeout=TIMEOUT</b></b></dt> 
<dd>The timeout in seconds after which feedback for the given event should be stopped.</dd> 
<dt><b><b>-P=PROFILE</b>, <b>--profile=PROFILE</b></b></dt> 
<dd>The feedback profile (<b>full</b>, <b>quiet</b>, <b>silent</b>) to use for the given event. If no event is specified then the global feedback profile is changed.</dd> 
<dt><b><b>-w=TIMEOUT</b>, <b>--watch=TIMEOUT</b></b></dt> 
<dd>Maximum timeout to wait for the feedback for the given event to end and <b>fbcli</b> to exit.</dd> 
<dt><b><b>-A=APP_ID</b>, <b>--app-id=APP_ID</b></b></dt> 
<dd>Override the used application id</dd> 
<dt><b><b>-S=SOUND_FILE</b>, <b>--sound-file=SOUND_FILE</b></b></dt> 
<dd>Override the sound effect used with the given file. This only has an effect when a sound event would be triggered by this event at the current level.</dd>
</dl><h3>See also</h3>
<p><b>feedbackd(8)</b> <b>fbd-theme-validate(1)</b> <b>feedback-themes(5)</b></p>
