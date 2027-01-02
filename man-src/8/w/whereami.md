---
title: "whereami(8)"
name: "whereami"
section: "8"
letter: "w"
url: "/docs/linux/man/8-whereami/"
description: "whereami – non-interatively ascertain the location of the computer and reconfigure the system appropriately."
---

<p>whereami – non-interatively ascertain the location of the computer and reconfigure the system appropriately.</p>
 <h2>SYNOPSIS</h2>
<pre><code>whereami [--debug ] [--scriptdebug ] [--syslog ] [--noactions ] [--nolocking ] [--mapping ] [--basedir directory ] [--statedir directory ] [--from location_list ] [--run_from calling_program_tag ] [location_list]</code></pre><h2>DESCRIPTION</h2>
<p>`whereami' provides a configurable and extensible framework for automatic location-detection and reconfiguration of computers, typically laptops.</p> <h3>Detection</h3>
<p>Detection is handled through the use of various network and hardware probing tools. These tools have been wrapped in small shell scripts to interface them to whereami, but the end-user with different requirements may wish to extend these in some situations.</p>
<p><b>whereami</b> processes the file /etc/whereami/detect.conf performing the tests specified in there in order to decide which location the computer is currently located at.</p>
<p>For full detail on the discovery process, you should read the detect.conf (5) manpage.</p> <h3>Configuration</h3>
<p>Configuration is handled through standard shell scripting. A variety of small utility scripts are provided and the author is always willing to accept more.</p>
<p>The file /etc/whereami/whereami.conf is parsed and a script built containing the actions specified there which are associated with the locations found during the detection phase. Actions may be configured for when leaving, remaining, or arriving at a location.</p>
<p>Once the script has been built, it is run to effect the necessary changes to the system configuration.</p> <h2>OPTIONS</h2>
<p>This program follows the modern command-line syntax preceding each option with a double dash (`--'). Short form options are also available, but are not documented (RTFC :-)</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Run in debugging mode. A verbose output is provided and the resulting script is output to the screen and not executed.</dd> 
<dt><b>--scriptdebug</b></dt> 
<dd>Run in script debugging mode. Each script supplied with `whereami' will `set -o xtrace' if the environment variable `DEBUGWHEREAMI' is set to non-blank. This parameter will set that variable. The script which is built by whereami will also respond to the environment variable.</dd> 
<dt><b>--syslog</b></dt> 
<dd>Output some logging information to syslog. The 'user' facility is used for this, and it provides an insight into which locations whereami has chosen, and why.</dd> 
 
<dd>In combination with <b>--scriptdebug</b> above, this can be very useful for debugging your configuration. Also note that the default installation turns this on for apm and init actions.</dd> 
<dt><b>--noactions</b></dt> 
<dd>Just do the detection and print the location name. Don't build and run the script from whereami.conf.</dd> 
 
<dd>You might do this if you wanted to use <b>whereami</b>'s detection, but use something else for configuration. Perhaps you could achieve the same end with a very simple whereami.conf, but there should always be two ways to do anything :-).</dd> 
<dt><b>--nolocking</b></dt> 
<dd><b>whereami</b> won't normally let two copies of whereami run at the same time. Use this option if you can come up with a scenario where you should allow this to happen!</dd> 
<dt><b>--mapping</b></dt> 
<dd>This will persuade <b>whereami</b> to do only the detection stage, and output a list of the detected locations, suitable for use as a mapping script with ifupdown.</dd> 
<dt><b>--hint </b><i>locations</i> <i></i></dt> 
<dd>Provides some hints to the detection process. The locations set by this parameter (a comma-delimited list) may be referenced by rules in your detect.conf.</dd> 
<dt><b>--basedir </b><i>directory</i> <i></i></dt> 
<dd>Specifies the base directory which will contain both the detect.conf and whereami.conf. The default is `/etc/whereami' which should be right for normal use.</dd> 
<dt><b>--statedir </b><i>directory</i> <i></i></dt> 
<dd>Specifies the state directory in which <b>whereami</b> will write files indicating the current and previous locations (iam , iwas) and the script which is run for this environment (whereiam.sh).</dd> 
<dt><b>--from </b><i>location_list</i> <i></i></dt> 
<dd>Overrides <b>whereami</b>'s knowledge of where you have come from. The <i>location_list</i> will be a comma-separated list of the locations which you are leaving.</dd> 
 
<dd>Normally `<b>whereami</b>' maintains a history of locations, so that it knows where you have come from (and what might consequently have to be de-configured) as well as knowing that your location has changed.</dd> 
<dt><b>--run_from </b><i>calling_program_tag</i> <i></i></dt> 
<dd>This provides a mechanism for calling software, such as init scripts, pcmcia startup or apm events, to pass some of that source information to <b>whereami</b>, where it is promptly ignored, at present.</dd> 
 
<dd>I have a possibly misguided idea that this might be useful somehow, but I can't think of any application of it at this point!</dd> 
<dt><b>location_list</b></dt> 
<dd>Overrides <b>whereami</b>'s testing of where you are. The <i>location_list</i> will be a comma-separated list of the locations which you are now at.</dd> 
 
<dd>You might use this if you wished to bypass the detection phase, using some other package to handle that.</dd>
</dl> <h2>SEE ALSO</h2>
<p>detect.conf (5), whereami.conf (5)</p>
<p>There is some further documentation in HTML available in /usr/share/doc/whereami/manual</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/whereami/detect.conf</b></dt> 
<dd>Defines the process of detection.</dd> 
<dt><b>/etc/whereami/whereami.conf</b></dt> 
<dd>Defines the actions performed as a result of entering, leaving, or remaining within a particular location.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p>This man page only documents the current perl version of whereami. For backward compatibility with people's setups, it is possible to configure your system to run the older shell-script, which is currently undocumented.</p>
<p>If you wish to switch from the shell script to the new perl program you will need to create an appropriate `detect.conf' file to define your location detection parameters. Your existing whereami.conf file should be compatible with this version. Once you have created a detect.conf file in /etc/whereami you should run `<b>dpkg-reconfigure whereami</b>' and respond to the questions.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew McMillan &lt;debian@mcmillan.net.nz&gt; for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL version 2.</p>
