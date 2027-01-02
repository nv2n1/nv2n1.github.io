---
title: "gdnsd-plugin-extfile(8)"
name: "gdnsd-plugin-extfile"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-extfile/"
description: "gdnsd-plugin-extfile – gdnsd plugin for importing monitor data via file"
---

<p>gdnsd-plugin-extfile – gdnsd plugin for importing monitor data via file</p> <h2>SYNOPSIS</h2>
<p>Example service_types config:</p><pre><code>  service_types =&gt; {
    ext1 =&gt; {
      plugin =&gt; "extfile",
      file =&gt; "/var/tmp/ext1data", # required
      direct =&gt; true, # default false
      def_down =&gt; false, # default false
      def_ttl =&gt; 600, # default max (limited by zonefile RRs)
    }
    ext2 =&gt; {
      plugin =&gt; "extfile",
      file =&gt; "ext2data", # def dir: /var/lib/gdnsd/extfile/
    },
  }</code></pre><p>Example plugin config using these service_types:</p><pre><code>  plugins =&gt; {
    multifo =&gt; {
      www1 =&gt; {
        service_types =&gt; ext2,
        lb01 =&gt; 192.0.2.200,
        lb02 =&gt; 192.0.2.201,
        lb03 =&gt; 192.0.2.202,
      }
      www2 =&gt; {
        service_types =&gt; [ ext1, http_status ],
        lb01 =&gt; 192.0.2.203,
        lb02 =&gt; 192.0.2.204,
        lb03 =&gt; 192.0.2.205,
      }
    },
    weighted =&gt; {
      wwwcn =&gt; {
        service_types =&gt; ext1,
        lb01 = [ lb01.example.com., 99 ],
        lb02 = [ lb02.example.com., 15 ],
        lb03 = [ lb03, 1 ],
      }
      wwwz =&gt; {
        service_types =&gt; ext1,
        lb01 =&gt; [ 192.0.2.203, 10 ],
        lb02 =&gt; [ 192.0.2.204, 15 ],
        lb03 =&gt; [ 192.0.2.205, 20 ],
      }
    }
  }</code></pre><p>Example extfile data defining the resource + service_types specified above:</p><pre><code>  /var/tmp/ext1data:
    192.0.2.203 =&gt; UP/300
    192.0.2.204 =&gt; DOWN/242
    192.0.2.205 =&gt; DOWN/102
    lb01.example.com. =&gt; UP/60
    lb02.example.com. =&gt; UP/30
    lb03 =&gt; UP/45
  /var/lib/gdnsd/extfile/ext2data:
    192.0.2.200 =&gt; DOWN
    192.0.2.201 =&gt; UP
    192.0.2.202 =&gt; UP</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-extfile</b> is a monitor plugin that imports monitor results from an external file (which is probably populated by some script/tool from some other monitoring software).</p> <h2>MODES</h2>
<p>An extfile service_type can operate in one of two basic modes:</p>
<dl> 
<dt>Monitor Mode (default)</dt> 
<dd>In monitor mode, the standard parameter &quot;interval&quot; is used as a repeating timer. At each interval, the file is loaded for state updates (but any direct TTL values in the file are ignored). <p>The updates from the file are fed into the standard core monitoring system by the same mechanisms as normal monitoring plugins (e.g. http_status). This means they will be subject to the standard anti-flap measures via the standard threshold parameters (&quot;up_thresh&quot;, &quot;down_thresh&quot;, &quot;ok_thresh&quot;) before affecting the final status seen by resolution plugins.</p> <p>This mode is appropriate if the updates being processed are relatively-raw updates from individual monitor checks.</p> </dd> 
<dt>Direct Mode</dt> 
<dd>In direct mode, the standard parameter &quot;interval&quot; is used only as a <b>hint</b> to the filesystem-watching code to try to check for updates no less often than the supplied interval. However in many cases (especially e.g. Linux with inotify() support) updates to the file may be picked up much sooner, perhaps nearly instantly. <p>There will be a short (~1 second) settling delay after detecting any update in order to coalesce any rapid-fire updates into a single transaction.</p> <p>The results contained in the file (state and/or TTL per-resource) are applied directly as final monitoring results and made immediately available to resolution plugins for decision-making.</p> <p>This mode is appropriate if the updates are from processed monitoring results that have already been through e.g. anti-flap measures before reaching gdnsd.</p> </dd>
</dl> <h2>FILE FORMAT</h2>
<p>The file is formatted using the same &quot;vscf&quot; language that's used for the main config file and the geoip nets databases. The expected data format is a simple key-value hash at the top level, where the keys are the monitored IP address or CNAME values from the monitor plugins and the values are of the form form &quot;state[/ttl]&quot;, where state is either &quot;UP&quot; or &quot;DOWN&quot; and the optional ttl is an integer ttl value. TTL values are only used for &quot;direct&quot;-mode service_types; the TTL is calculated in the normal fashion based on intervals and thresholds for &quot;monitor&quot;-mode.</p> <h2>CONFIGURATION - PER-SERVICE-TYPE</h2>
<p>The universal, plugin-neutral service_type parameters all apply in their usual sense: &quot;up_thresh&quot;, &quot;ok_thresh&quot;, &quot;down_thresh&quot;, and &quot;interval&quot; (keeping in mind the notes above about how each mode uses &quot;interval&quot;). &quot;timeout&quot; is ignored. extfile-specific parameters:</p>
<dl> 
<dt><b>direct</b></dt> 
<dd>Boolean, default false. Sets the monitoring mode to &quot;direct&quot; if true, otherwise mode defaults to &quot;monitor&quot;.</dd> 
<dt><b>file</b></dt> 
<dd>String filename, required. This sets the name of the file to load results from. If the pathname is not absolute, it will be considered relative to <i>/var/lib/gdnsd/extfile/</i>.</dd> 
<dt><b>def_ttl</b></dt> 
<dd>Integer TTL, default is max (which will be limited by zonefile RR TTL values). In &quot;direct&quot; mode this will be set as the monitored TTL if no optional TTL is supplied in the file data for a given resource. It is ignored in &quot;monitor&quot; mode.</dd> 
<dt><b>def_down</b></dt> 
<dd>Boolean, default false. This sets the default disposition of configured resources which are missing from the file data (which will generate warnings). If true, these resources behave as if the file data marked them &quot;DOWN&quot;, otherwise they default to &quot;UP&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
