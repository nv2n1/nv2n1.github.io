---
title: "wireplumber(1)"
name: "wireplumber"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wireplumber/"
description: "wireplumber – PipeWire Session Manager"
---

<p>wireplumber – PipeWire Session Manager</p> <h2>SYNOPSIS</h2>
<pre><code>wireplumber [-c|--config-file=FILE] [-p|--profile=PROFILE] [-v|--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>wireplumber</b> is the WirePlumber daemon, a modular session and policy manager for PipeWire. By itself it does nothing except load the components listed in the selected profile; all the actual management logic — bringing up devices, linking streams, granting permissions to clients — is implemented in those components.</p>
<p>It is normally started as a systemd user service rather than by hand:</p> 
<pre>$ systemctl --user status wireplumber
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-c</b>, <b>--config-file</b>=<i>FILE</i></dt> 
<dd>Use <i>FILE</i> as the main configuration file instead of <b>wireplumber.conf</b>. The corresponding <b>FILE.d/</b> fragment directory is loaded as well.</dd> 
<dt><b>-p</b>, <b>--profile</b>=<i>PROFILE</i></dt> 
<dd>Load <i>PROFILE</i> instead of the default <b>main</b> profile. This is how a second instance is started with only part of the functionality; see Running multiple instances.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version and exit.</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>WIREPLUMBER_DEBUG</b></dt> 
<dd>Sets the log level and per-topic log levels. See Debug Logging.</dd> 
<dt><b>WIREPLUMBER_CONFIG_DIR</b></dt> 
<dd>Overrides the directory that is searched first for configuration files.</dd> 
<dt><b>WIREPLUMBER_DATA_DIR</b></dt> 
<dd>Overrides the directory that is searched first for data files, such as scripts.</dd> 
<dt><b>WIREPLUMBER_MODULE_DIR</b></dt> 
<dd>Overrides the directory that is searched first for modules.</dd>
</dl><p>See Locations of WirePlumber's files for the full search order of each of these.</p> <h2>FILES</h2>
<p>Configuration files are looked up in the following directories, listed here from the highest to the lowest priority:</p> <dl> 
<dt><b><i>$XDG_CONFIG_HOME</i><b>/wireplumber/</b></b></dt> 
<dd>User configuration; <b>~/.config/wireplumber/</b> unless <i>$XDG_CONFIG_HOME</i> is set.</dd> 
<dt><b><i>$XDG_CONFIG_DIRS</i><b>/wireplumber/</b></b></dt> 
<dd>Host-specific configuration; <b>/etc/xdg/wireplumber/</b> unless <i>$XDG_CONFIG_DIRS</i> is set.</dd> 
<dt><b><b>/etc/wireplumber/</b></b></dt> 
<dd>Host-specific configuration, in the compile-time <i>$sysconfdir</i>.</dd> 
<dt><b><i>$XDG_DATA_DIRS</i><b>/wireplumber/</b></b></dt> 
<dd>Distribution-provided configuration; <b>/usr/local/share/wireplumber/</b> and <b>/usr/share/wireplumber/</b> unless <i>$XDG_DATA_DIRS</i> is set.</dd> 
<dt><b><b>/usr/share/wireplumber/</b></b></dt> 
<dd>Configuration that ships with WirePlumber, in the compile-time <i>$datadir</i>.</dd>
</dl><p>In each of these directories, <b>wireplumber.conf</b> is the main configuration file and <b>wireplumber.conf.d/*.conf</b> are fragments that are merged into it. Only the first <b>wireplumber.conf</b> that is found is loaded, but fragments are loaded from <i>all</i> the directories, in reverse order of priority, so that a fragment in a higher priority directory overrides the ones below it.</p>
<p>Scripts and other data files are looked up in a <b>scripts</b> subdirectory of the following directories, again from the highest to the lowest priority:</p> <dl> 
<dt><b><i>$XDG_DATA_HOME</i><b>/wireplumber/</b></b></dt> 
<dd>User-provided scripts; <b>~/.local/share/wireplumber/</b> unless <i>$XDG_DATA_HOME</i> is set.</dd> 
<dt><b><i>$XDG_DATA_DIRS</i><b>/wireplumber/</b></b></dt> 
<dd>Host-specific scripts; <b>/usr/local/share/wireplumber/</b> and <b>/usr/share/wireplumber/</b> unless <i>$XDG_DATA_DIRS</i> is set.</dd> 
<dt><b><b>/usr/share/wireplumber/</b></b></dt> 
<dd>The scripts that ship with WirePlumber, in the compile-time <i>$datadir</i>.</dd>
</dl><p>The remaining locations are not searched in any order:</p> <dl> 
<dt><b><b>/usr/lib/wireplumber-0.5/</b></b></dt> 
<dd>WirePlumber modules, in the compile-time <i>$libdir</i>. On multiarch systems this is <b>/usr/lib/</b><i>&lt;arch-triplet&gt;</i><b>/wireplumber-0.5/</b>. PipeWire and SPA modules are loaded from PipeWire's own module directories instead.</dd> 
<dt><b><i>$XDG_STATE_HOME</i><b>/wireplumber/</b></b></dt> 
<dd>Saved state: default nodes, device profiles and routes, stream properties and settings that were changed at runtime. This is <b>~/.local/state/wireplumber/</b> unless <i>$XDG_STATE_HOME</i> is set.</dd>
</dl><h2>EXIT STATUS</h2>
<p>Exit codes follow the conventions of <b><a href="/docs/linux/man/3-sysexits-h/">sysexits.h</a></b>(3head):</p> <dl> 
<dt><b>0</b> (<i>EX_OK</i>)</dt> 
<dd>Success.</dd> 
<dt><b>64</b> (<i>EX_USAGE</i>)</dt> 
<dd>Command line usage error.</dd> 
<dt><b>69</b> (<i>EX_UNAVAILABLE</i>)</dt> 
<dd>A required service was unavailable; typically WirePlumber could not connect to PipeWire.</dd> 
<dt><b>70</b> (<i>EX_SOFTWARE</i>)</dt> 
<dd>Internal software error.</dd> 
<dt><b>78</b> (<i>EX_CONFIG</i>)</dt> 
<dd>Configuration error.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>wpctl</b>(1), <b>wpexec</b>(1), <b><a href="/docs/linux/man/1-pipewire/">pipewire</a></b>(1), <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a></b>(1), <b><a href="/docs/linux/man/1-pw-dump/">pw-dump</a></b>(1), <b><a href="/docs/linux/man/3-sysexits-h/">sysexits.h</a></b>(3head)</p>
<p>WirePlumber Documentation: &lt;https://pipewire.pages.freedesktop.org/wireplumber/&gt;</p> <h2>Author</h2>
<p>The WirePlumber Developers</p> <h2>Copyright</h2>
<p>2020-2025, Collabora &amp; contributors</p>
