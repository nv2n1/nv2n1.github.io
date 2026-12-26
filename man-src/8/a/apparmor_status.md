---
title: "apparmor_status(8)"
name: "apparmor_status"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apparmor_status/"
description: "aa-status – display various information about the current AppArmor policy."
---

<p>aa-status – display various information about the current AppArmor policy.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-status [option]</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-status</b> will report various aspects of the current state of AppArmor confinement. By default, it displays the same information as if the <i>--verbose</i> argument were given. A sample of what this looks like is:</p>

<pre>  apparmor module is loaded.
  110 profiles are loaded.
  102 profiles are in enforce mode.
  8 profiles are in complain mode.
  Out of 129 processes running:
  13 processes have profiles defined.
  8 processes have profiles in enforce mode.
  5 processes have profiles in complain mode.
</pre>
<p>Other argument options are provided to report individual aspects, to support being used in scripts.</p> <h2>OPTIONS</h2>
<p><b>aa-status</b> accepts only one argument at a time out of:</p>
<dl> 
<dt>--enabled</dt> 
<dd>returns error code if AppArmor is not enabled.</dd> 
<dt>--profiled</dt> 
<dd>displays the number of loaded AppArmor policies.</dd> 
<dt>--enforced</dt> 
<dd>displays the number of loaded enforcing AppArmor policies.</dd> 
<dt>--complaining</dt> 
<dd>displays the number of loaded non-enforcing AppArmor policies.</dd> 
<dt>--kill</dt> 
<dd>displays the number of loaded enforcing AppArmor policies that will kill tasks on policy violations.</dd> 
<dt>--prompt</dt> 
<dd>displays the number of loaded enforcing AppArmor policies, with fallback to userspace mediation.</dd> 
<dt>--special-unconfined</dt> 
<dd>displays the number of loaded non-enforcing AppArmor policies that are in the special unconfined mode.</dd> 
<dt>--process-mixed displays the number of processes confined by profile stacks with profiles in different modes.</dt> 
 
<dt>--verbose</dt> 
<dd>displays multiple data points about loaded AppArmor policy set (the default action if no arguments are given).</dd> 
<dt>--json</dt> 
<dd>displays multiple data points about loaded AppArmor policy set in a JSON format, fit for machine consumption.</dd> 
<dt>--pretty-json</dt> 
<dd>same as --json, formatted to be readable by humans as well as by machines.</dd> 
<dt>--show</dt> 
<dd>what data sets to show information about. Currently <i>processes</i>, <i>profiles</i>, <i>all</i> for both processes and profiles. The default is <i>all</i>.</dd> 
<dt>--count</dt> 
<dd>display only counts for selected information.</dd> 
<dt>--filter.mode=filter</dt> 
<dd>Allows specifying a posix regular expression filter that will be applied against the displayed processes and profiles apparmor profile mode, reducing the output.</dd> 
<dt>--filter.profiles=filter</dt> 
<dd>Allows specifying a posix regular expression filter that will be applied against the displayed processes and profiles confining profile, reducing the output.</dd> 
<dt>--filter.pid=filter</dt> 
<dd>Allows specifying a posix regular expression filter that will be applied against the displayed processes, so that only processes pids matching the expression will be displayed.</dd> 
<dt>--filter.exe=filter</dt> 
<dd>Allows specifying a posix regular expression filter that will be applied against the displayed processes, so that only processes executable name matching the expression will be displayed.</dd> 
<dt>--help</dt> 
<dd>displays a short usage statement.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Upon exiting, <b>aa-status</b> will set its exit status to the following values:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>if apparmor is enabled and policy is loaded.</dd> 
<dt><b>1</b></dt> 
<dd>if apparmor is not enabled/loaded.</dd> 
<dt><b>2</b></dt> 
<dd>if apparmor is enabled but no policy is loaded.</dd> 
<dt><b>3</b></dt> 
<dd>if the apparmor control files aren't available under /sys/kernel/security/.</dd> 
<dt><b>4</b></dt> 
<dd>if the user running the script doesn't have enough privileges to read the apparmor control files.</dd> 
<dt><b>42</b></dt> 
<dd>if an internal error occurred.</dd>
</dl> <h2>BUGS</h2>
<p><b>aa-status</b> must be run as root to read the state of the loaded policy from the apparmor module. It uses the /proc filesystem to determine which processes are confined and so is susceptible to race conditions.</p>
<p>If you find any additional bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), and &lt;https://wiki.apparmor.net&gt;.</p>
