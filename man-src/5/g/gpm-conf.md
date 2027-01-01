---
title: "gpm.conf(5)"
name: "gpm-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gpm-conf/"
description: "gpm.conf – startup configuration file for gpm"
---

<p><code>gpm.conf</code> – startup configuration file for gpm</p> <h2>DESCRIPTION</h2>
<p><code>gpm.conf</code> specifies options to be passed to the <code>gpm</code> daemon at start time. It is parsed by the init script, rather than by <code>gpm</code> itself. It comprises variable assignments in Bourne shell syntax: <i>variable</i>=<i>value</i> (with no extra spaces; to embed spaces or other shell metacharacters in values, use quotes as in shell scripting). Blank lines and lines beginning with a hash (&quot;<b>#</b>&quot;) are ignored.</p>
<p>Settings are implemented by setting flags on the <code>gpm</code> command line; these are documented in <a href="/docs/linux/man/8-gpm/">gpm</a>(8). The following variable names are specified:</p>
<dl> 
<dt>device</dt> 
<dd>Specifies the device file for your primary mouse. This sets <code>-m</code>.</dd> 
<dt>type</dt> 
<dd>Specifies the protocol for your primary mouse. This sets <code>-t</code>.</dd> 
<dt>device2, type2</dt> 
<dd>The same as <var>device</var> and <var>type</var>, but for your secondary mouse. These set <code>-m</code> and <code>-t</code> after passing <code>-M</code>. If either of these are defined, both must be.</dd> 
<dt>responsiveness</dt> 
<dd>Specifies the responsiveness for your primary mouse. This sets <code>-r</code>.</dd> 
<dt>sample_rate</dt> 
<dd>Specifies the sample rate for your primary mouse. This sets <code>-s</code>.</dd> 
<dt>repeat_type</dt> 
<dd>Enables the <code>gpm</code> repeater and sets the repeater protocol, using the <code>-R</code> flag. Repeat type <var>none</var> or an empty value will disable the repeater.</dd> 
<dt>append</dt> 
<dd>Any options specified here are appended to the <code>gpm</code> command line. If you use multiple options, you will need to enclose the value in quotes (&quot;&quot;).</dd>
</dl> <h2>EXAMPLES</h2>
<p>A simple <code>gpm.conf</code> file for a PS/2 mouse whose protocol should be autodetected, and which should be repeated in /dev/gpmdata as a serial Microsoft Intellimouse:</p> <pre># Sample gpm.conf

device=/dev/psaux
type=autops2
repeat_type=ms3</pre> <p>This will cause the daemon to be started as <code>gpm</code> <code>-m</code> <var>/dev/psaux</var> <code>-t</code> <var>autops2</var> <code>-Rms3</code>.</p> <h2>FILES</h2>
<p>/etc/gpm.conf</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-gpm/">gpm</a>(8), <a href="/docs/linux/man/8-dpkg-reconfigure/">dpkg-reconfigure</a>(8). <code>dpkg-reconfigure</code> <var>gpm</var> can be used to generate and update the <code>gpm.conf</code> file automatically.</p>
