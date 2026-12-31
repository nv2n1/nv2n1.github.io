---
title: "tuned-adm(8)"
name: "tuned-adm"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tuned-adm/"
description: "tuned-adm – command line tool for switching between different tuning profiles"
---

<p>tuned-adm – command line tool for switching between different tuning profiles</p> <h2>SYNOPSIS</h2>
<pre><code>tuned-adm [list | active | profile [profile]... | profile_info [profile]... | off | auto_profile | profile_mode | verify [-i | --ignore-missing] | recommend | instance_acquire_devices devices instance | get_instances [plugin] | instance_get_devices instance]</code></pre><h2>DESCRIPTION</h2>
<p>This command line utility allows you to switch between user definable tuning profiles. Several predefined profiles are already included. You can even create your own profile, either based on one of the existing ones by copying it or make a completely new one. The distribution provided profiles are stored in subdirectories below <i>/usr/lib/tuned/profiles/</i> and the user defined profiles in subdirectories below <i>/etc/tuned/profiles/</i>. If there are profiles with the same name in both places, user defined profiles have precedence.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>list</b></dt> 
<dd>List all available profiles.  </dd>
</dl>

<p><b>profiles</b> List all available profiles.</p>
<p><b>plugins</b> List all available plugins.</p>
 <p><b>-v, --verbose</b> List plugin's configuration options and their hints.</p> 
<dl> 
<dt><b>active</b></dt> 
<dd>Show current active profile.  </dd> 
<dt><b>profile </b><i>[PROFILE_NAME]</i><b>...</b></dt> 
<dd>Switches to the given profile. If more than one profile is given, the profiles are merged (in case of conflicting settings, the setting from the last profile is used) and the resulting profile is applied. If no profile is given, then all available profiles are listed. If the profile given is not valid, the command gracefully exits without performing any operation.  </dd> 
<dt><b>profile_info </b><i>[PROFILE_NAME]</i><b>...</b></dt> 
<dd>Show information/description of given profile or current profile if no profile is specified.  </dd> 
<dt><b>verify <i>[-i | --ignore-missing]</i></b></dt> 
<dd>Verifies current profile against system settings. Outputs information whether system settings match current profile or not (e.g. somebody modified a sysfs/sysctl value by hand). Detailed information about what is checked, what value is set and what value is expected can be found in the log. With the <i>-i</i> or <i>--ignore-missing</i> it does not treat missing tuning (tuning unsupported by the platform) as error.  </dd> 
<dt><b>recommend</b></dt> 
<dd>Recommend a profile suitable for your system. Currently only static detection is implemented - it decides according to data in <i>/etc/system-release-cpe</i> and virt-what output. The rules for autodetection are defined in the file <i>/usr/lib/tuned/recommend.d/50-tuned.conf</i>. The default rules recommend profiles targeted to the best performance, or the balanced profile if unsure. <p>The default rules can be overridden by the user by putting a file named <i>recommend.conf</i> into /etc/tuned, or by creating a file in the <i>/etc/tuned/recommend.d</i> directory. The file <i>/etc/tuned/recommend.conf</i> is evaluated first. If no match is found, the files in the <i>/etc/tuned/recommend.d</i> directory are merged with the files in the <i>/usr/lib/tuned/recommend.d</i> directory (if there is a file with the same name in both directories, the one from <i>/etc/tuned/recommend.d</i> is used) and the files are evaluated in alphabetical order. The first matching entry is used.</p>  </dd> 
<dt><b>auto_profile</b></dt> 
<dd>Enable automatic profile selection mode, switch to the recommended profile.  </dd> 
<dt><b>profile_mode</b></dt> 
<dd>Show current profile selection mode.  </dd> 
<dt><b>instance_acquire_devices <i>devices</i> <i>instance</i></b></dt> 
<dd>Move all provided <i>devices</i> under the given plugin <i>instance</i>. The plugin instance is identified using its name from the TuneD profile. <p>The devices are specified using a comma-separated list. When moving a set of CPUs, it is possible to use the cpulist syntax by including the 'cpulist:' prefix. For instance, 'cpulist:0,2-4' will move the devices cpu0, cpu1, cpu2, and cpu4.</p>  </dd> 
<dt><b>get_instances <i>[plugin]</i></b></dt> 
<dd>List active instances of a given plugin or all active instances if no plugin is specified.  </dd> 
<dt><b>instance_get_devices <i>instance</i></b></dt> 
<dd>List devices currently assigned to a given instance.  </dd> 
<dt><b>off</b></dt> 
<dd>Unload tunings.  </dd>
</dl> <h2>FILES</h2>
<pre>/etc/tuned/*
/usr/lib/tuned/*
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/5-tuned-conf/">tuned.conf</a></b>(5) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-sap-hana</b>(7) <b>tuned-profiles-mssql</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;
Jan Kaluža &lt;jkaluza@redhat.com&gt;
Jan Včelák &lt;jvcelak@redhat.com&gt;
Marcela Mašláňová &lt;mmaslano@redhat.com&gt;
Phil Knirsch &lt;pknirsch@redhat.com&gt;</pre>
