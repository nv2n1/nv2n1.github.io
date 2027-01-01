---
title: "pipewire-pulse-module-alsa-source(7)"
name: "pipewire-pulse-module-alsa-source"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pipewire-pulse-module-alsa-source/"
description: "pipewire-pulse-module-alsa-source – ALSA Source"
---

<p>pipewire-pulse-module-alsa-source – ALSA Source</p> <h2>MODULE NAME</h2>
<p>module-alsa-source</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>name: name of the source, to be prefixed</li> <li>source_name: name for the source</li> <li>source_properties: properties for the source</li> <li>namereg_fail: when false attempt to synthesise new source_name if it is already taken</li> <li>device: ALSA device</li> <li>device_id: ALSA card index</li> <li>format: sample format</li> <li>rate: sample rate</li> <li>alternate_rate: alternate sample rate</li> <li>channels: number of channels</li> <li>channel_map: channel map</li> <li>fragments: number of fragments</li> <li>fragment_size: fragment size</li> <li>mmap: enable memory mapping?</li> <li>tsched: enable system timer based scheduling mode?</li> <li>tsched_buffer_size: buffer size when using timer based scheduling</li> <li>tsched_buffer_watermark: lower fill watermark</li> <li>control: name of mixer control, or name and index separated by a comma</li> <li>rewind_safeguard: number of bytes that cannot be rewound</li> <li>deferred_volume: Synchronize software and hardware volume changes to avoid momentary jumps?</li> <li>deferred_volume_safety_margin: usec adjustment depending on volume direction</li> <li>deferred_volume_extra_delay: usec adjustment to HW volume changes</li> <li>fixed_latency_range: disable latency range changes on underrun?</li>
</ul>
