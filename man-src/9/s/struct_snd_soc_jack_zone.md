---
title: "struct_snd_soc_jack_zone(9)"
name: "struct_snd_soc_jack_zone"
section: "9"
letter: "s"
url: "/docs/linux/man/9-struct_snd_soc_jack_zone/"
description: "struct_snd_soc_jack_zone - Describes voltage zones of jack detection"
---

struct_snd_soc_jack_zone - Describes voltage zones of jack detection

<h2>Synopsis</h2>

<pre><code>struct snd_soc_jack_zone {
    unsigned int min_mv;
    unsigned int max_mv;
    unsigned int jack_type;
    unsigned int debounce_time;
    struct list_head list;
};</code></pre>

<h2>Members</h2>

min_mv
<dl><dd>start voltage in mv</dd></dl>
 

 max_mv
<dl><dd>end voltage in mv</dd></dl>
 

 jack_type
<dl><dd>type of jack that is expected for this voltage</dd></dl>
 

 debounce_time
<dl><dd>debounce_time for jack, codec driver should wait for this duration before reading the adc for voltages</dd></dl>
 

 list
<dl><dd>internal list entry</dd></dl>

<h2>Copyright</h2>


