---
title: "feedback-themes(5)"
name: "feedback-themes"
section: "5"
letter: "f"
url: "/docs/linux/man/5-feedback-themes/"
description: "feedback-themes – Theme configuration for feedbackd"
---

<p>feedback-themes - Theme configuration for feedbackd</p> <h2>DESCRIPTION</h2>
<p>The feedback provided to the user for an event is determined by the currently active feedback theme.</p>
<p>Each theme consists of up to three profile sections named <i>full</i>, <i>quiet</i> and <i>silent</i> containing event names and their associated feedback. They can reference another theme via the <i>parent-name</i> element to avoid repetition. If an event received by the daemon is not present in the currently active theme or its parent theme it will be ignored.</p>
<p>Each event maps to at most one feedback in each profile. The events in the theme are named according to the Event Naming Specifiaction &lt;https://gitlab.freedesktop.org/agx/feedbackd/-/blob/main/doc/Event-naming-spec-0.0.0.md&gt;.</p>
<p>There are two types of themes: <i>custom</i> themes and <i>device</i> themes. They both use the same format but have different purpose. Custom themes are meant to tweak feebackd's output to the user's needs while device themes are meant to cater for hardware differences. Feedback themes use a JSON format that can be validated with <b>fbd-theme-validate(1)</b>.</p>
<p>For details on how to create or modify feedback themes see <b>feedbackd's documentation</b> at &lt;https://gitlab.freedesktop.org/agx/feedbackd#feedback-theme&gt;.</p> <h2>Feedback types</h2>
<p>To build a theme you can use several different feedback types:</p> <ul> <li><i>Sound</i>: Plays a sound from the installed sound theme</li> <li><i>VibraRumble</i>: A single rumble using the haptic motor</li> <li><i>VibraPeriodic</i>: A periodic rumble using the haptic motor</li> <li><i>VibraPattern</i>: A pattern specifying the rumbling of the haptic motor</li> <li><i>Led</i>: A LED blinking in a periodic pattern</li>
</ul><h3>Sound feedback</h3>
<p>Sound feedbacks specify an event name from a XDG sound theme. Sound themes are described in the <b>Sound theme spec</b> at &lt;https://freedesktop.org/wiki/Specifications/sound-theme-spec/&gt;</p> <ul> <li><i>event-name</i>: The sound event name to use.</li> <li><i>media-role</i>: The media role to set played audio stream. Defaults to <i>event</i>.</li>
</ul><p><i>Sound</i> feedback is usually used in the <i>full</i> profile section of the theme only.</p> <h3>VibraRumble feedback</h3>
<p>The <i>VibraRumble</i> feedback uses a single property</p> <ul> <li><i>count</i>: The number of rumbles.</li> <li><i>pause</i>: The pause between each rumble in ms.</li> <li><i>duration</i>: The duration of the rumble in ms.</li> <li><i>mangitude</i>: The relative magnitude of the rumble (<b>[0, 1]</b>).</li>
</ul><p><i>VibraRumble</i> feedback is usually used in the <i>quiet</i> profile section of the theme only.</p> <h3>VibraPattern feedback</h3>
<p>The <i>VibraPattern</i> feedback has these properties</p> <ul> <li><i>magnitudes</i>: The relative magnitude of each rumble <b>[0, 1]</b> as array of doubles.</li> <li><i>durations</i>: The durations of each rumble in ms as array of unsigned integers.</li>
</ul><p>Both arrays must have the same length. <i>VibraPattern</i> feedback is usually used in the <i>quiet</i> profile section of the the theme only.</p> <h3>Led feedback</h3>
<p>The <i>Led</i> feedback type uses two properties to specify the way a LED blinks.</p> <ul> <li><i>color</i>: This specifies the color a LED should blink with. It supports the fixed color names <i>red</i>, <i>green</i>, <i>blue</i> and <i>white</i> as well as values in the RGB HEX format (<i>#RRGGBB</i>) where <i>RR</i>, <i>GG</i> and <i>BB</i> are two digit hex value between <i>00</i> and <i>FF</i> specifying the value of each component. E.g. <i>#00FFFF</i> corresponds to cyan color.</li> <li><i>frequency</i>: The LEDs blinkinig frequency in mHz.</li>
</ul><p><i>Led</i> feedback is usually used in the <i>silent</i> profile section of the theme only.</p> <h3>See also</h3>
<p><b>feedbackd(8)</b> <b>fbcli(1)</b> <b>fbd-theme-validate(1)</b></p>
