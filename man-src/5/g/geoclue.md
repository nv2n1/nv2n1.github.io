---
title: "geoclue(5)"
name: "geoclue"
section: "5"
letter: "g"
url: "/docs/linux/man/5-geoclue/"
description: "geoclue.conf – geoclue configuration parameters"
---

<p>geoclue.conf – geoclue configuration parameters</p> <h2>SYNOPSIS</h2>
<pre><code>Main configuration file: /etc/geoclue/geoclue.conf
Overwriting parameters files: /etc/geoclue/conf.d</code></pre><h2>DESCRIPTION</h2><p>The main GeoClue configuration file 'geoclue.conf' specifies parameters that control the operation of geoclue. Parameters can be overwritten by placing configuration files in conf.d directory and applied in alphabetic order. Thus, a configuration file '90-config.conf' will overwrite parameters specified in another configuration file '50-config.conf' in the conf.d directory.</p>
<p>All configurations settings below are mandatory and the defaults are what you see before you edit them in geoclue.conf. If you want to keep the default values around, copy and comment out the appropriate line(s) before changing them.</p>
<p>Missing 'enable' key for a particular source in the main configuration file causes that source to be enabled by default. Adding 'enable' key setting to any further config file can overwrite this default.</p> <h2>AGENT CONFIGURATION OPTIONS</h2>
<p><b><i>[agent]</i></b> <i>is used to begin the agent configuration.</i></p>
<dl> 
<dt><b>whitelist</b></dt> 
<dd>Whitelist of desktop IDs (without .desktop part) of all agents we recognise, separated by a ';'.</dd> 
 
<dd><b>whitelist=geoclue-demo-agent;gnome-shell;io.elementary.desktop.agent-geoclue2</b></dd> 
<dt><b>[network-nmea]</b></dt> 
<dd>Network NMEA source configuration options</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Fetch location from NMEA sources on local network?</dd> 
 
<dd><b><b>nmea-socket=/var/run/gps-share.sock</b></b> <br/> Use a nmea unix socket as the data source. If not set, unix socket will not be used.</dd> 
<dt><b>[3g]</b></dt> 
<dd>3G source configuration options</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Enable 3G source</dd> 
<dt><b>[cdma]</b></dt> 
<dd>CDMA source configuration options</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Enable CDMA source</dd> 
<dt><b>[modem-gps]</b></dt> 
<dd>Modem GPS source configuration options</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Enable Modem-GPS source</dd> 
<dt><b>[wifi]</b></dt> 
<dd>WiFi source configuration options</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Enable WiFi source</dd> 
 
<dd><b>url=<i>https://location.services.mozilla.com/v1/geolocate?key=YOUR_KEY</i></b> <br/> URL to the WiFi geolocation service. If not set, defaults to Mozilla's Location Service with a hardcoded key. To use a custom key, uncomment this URL while changing YOUR_KEY to your MLS API key.</dd> 
 
<dd><b>submit-data=false</b> Submit data to Mozilla Location Service <br/> If set to true, geoclue will automatically submit network data to Mozilla each time it gets a GPS lock.</dd> 
 
<dd><b>submission-url=<i>https://location.services.mozilla.com/v2/geosubmit?key=YOUR_KEY</i></b> <br/> URL to submission API of Mozilla Location Service</dd> 
 
<dd><b>submission-nick=geoclue</b> <br/> A nickname to submit network data with. If empty, omitted from the submission. Otherwise, must be 2 to 32 characters long. Defaults to &quot;geoclue&quot;.</dd> 
<dt><b>[compass]</b></dt> 
<dd>Compass configuration options</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Enable Compass</dd> 
<dt><b>[static-source]</b></dt> 
<dd>Static source configuration options. <br/> This source reads location from &quot;geolocation&quot; file in /etc. While this file is constantly monitored for changes during geoclue operation, and the reported static location is updated accordingly, this source isn't meant for inputting a dynamically changing location to geoclue (please use the Network NMEA source for that).</dd> 
 
<dd><b><b>enable=true</b></b> <br/> Enable the static source. <br/> If you make use of this source, you probably should disable other location sources in geoclue.conf so they won't override the configured static location.</dd>
</dl> <h2>APPLICATION CONFIGURATION OPTIONS</h2>
<p>Having an entry here for an application with <b>allowed=true</b> means that geoclue will not ask agent to authorize the application. This is to ensure that applications with built-in authorization mechanism (e.g web browsers) do not have to be bound to agents.</p>
<p>If your application is denied access to location information and your operating system doesn't provide any mechanism to change that, it is likely a bug in your operation system (or geoclue). The solution is to report the issue with all details, rather than adding your application to this list.</p>
<dl> 
<dt>Format:</dt> 

</dl>
<p><b>[random-app]</b>
<br/>
Desktop ID of application without .desktop part</p><p><b>allowed=true|false</b> <br/> Allowed access to location information?</p>
<p><b>system=true|false</b> <br/> Is application a system component?</p>
<p><b>users=</b> <br/> List of UIDs of all users for which this application is allowed location info access, separate by ';'. Keep it empty for allowing it for all users.</p> <dl> 
<dt>Examples:</dt> 

</dl>
<p><b>[gnome-datetime-panel]</b>
<br/>
allowed=true
<br/>
system=true
<br/>
users=</p><p><b>[gnome-color-panel]</b> <br/> allowed=true <br/> system=true <br/> users=</p>
<p><b>[org.gnome.Shell]</b> <br/> allowed=true <br/> system=true <br/> users=</p>
<p><b>[io.elementary.desktop.agent-geoclue2]</b> <br/> allowed=true <br/> system=true <br/> users=</p>
<p><b>[epiphany]</b> <br/> allowed=true <br/> system=false <br/> users=</p>
<p><b>[firefox]</b> <br/> allowed=true <br/> system=false <br/> users= <br/>
</p> <h2>STATIC LOCATION FILE</h2> <h3>Basic format:</h3>
<p>The static location file in /etc (used by the static source) is a text file consisting of the following:</p>
<dl> 
<dt>1</dt> 
<dd>Latitude (floating point number; positive values mean north, negative south)</dd> 
<dt>2</dt> 
<dd>Longitude (floating point number; positive values mean east, negative west)</dd> 
<dt>3</dt> 
<dd>Altitude (floating point number; in meters)</dd> 
<dt>4</dt> 
<dd>Accuracy radius (floating point number; in meters)</dd>
</dl><p>These values need to be separated by newline characters.</p> <h3>Additional format information:</h3>
<dl> 
<dt>•</dt> 
<dd>The '#' character starts a comment, which continues until the end of the current line.</dd> 
<dt>•</dt> 
<dd>Leading and trailing white-space on each line is ignored.</dd> 
<dt>•</dt> 
<dd>Empty lines (or containing just white-space or a comment) are ignored.</dd>
</dl> <h3>Example:</h3>
<pre># Example static location file for a machine inside Statue of Liberty torch
40.6893129   # latitude
-74.0445531  # longitude
96           # altitude
1.83         # accuracy radius (the diameter of the torch is 12 feet)
</pre> <h3>Notes:</h3>
<p>For extra security, the static location file can be made readable just by the geoclue user:</p>
<pre># chown geoclue /etc/geolocation
# chmod 600 /etc/geolocation
</pre> <h2>CLIENT LIST</h2>
<p>Sending SIGUSR1 to a running geoclue process prints the current list of clients to the log.</p> <h2>AUTHOR</h2>
<pre>Sachin Chand</pre>
