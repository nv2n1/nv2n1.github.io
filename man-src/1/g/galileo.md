---
title: "galileo(1)"
name: "galileo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-galileo/"
description: "galileo – synchronize Fitbit devices"
---

<p>galileo – synchronize Fitbit devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>galileo [-h] [-c FILENAME] [--dump-dir DIR] [--daemon-period PERIOD] [-I ID[ ID ... ] ] [-X ID[ ID ... ] ] [-v|-d|-q] [--force|--no-force] [--dump|--no-dump] [--upload|--no-upload] [--https-only|--no-https-only] [-s SERVERNAME] [--log-size SIZE] [--syslog|--no-syslog] [sync|daemon|version]</code></pre><h2>DESCRIPTION</h2>
<p>Synchronize Fitbit wearable fitness tracker devices with the Fitbit web service. Visit &lt; <b>https://www.fitbit.com</b> &gt;, or use a Fitbit-compatible app in order to browse your data.</p>
 <h2>MODES</h2>
<dl> 
<dt><b>sync</b></dt> 
<dd>Perform the synchronization of all found trackers, then exit. This is the default mode if none is specified.</dd> 
<dt><b>daemon</b></dt> 
<dd>Periodically perform synchronization of all found trackers. <b>galileo</b> will periodically perform synchronization until the daemon is killed. The period can be controlled via the <b>--daemon-period</b> option.</dd> 
<dt><b>version</b></dt> 
<dd>Display the <b>galileo</b> version and exit.</dd> 
<dt><b>interactive</b></dt> 
<dd>This spawn an interactive shell to allow sending arbitrary commands to the dongle and the tracker. This is meant to allow experimenting with new commands, or different command orders. To be used by experts only.</dd> 
<dt><b>pair</b></dt> 
<dd>This mode, in an experimental state, allow you to link your tracker with your Fitbit online account. This is needed before being able to use any new tracker. In order to use this mode, you need an account in the Fitbit online platform, and a tracker. The parameters for this mode are taken from the <b>hardcoded-ui</b> section of the <b>galileorc</b>(5) file.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show command-line usage and exit.</dd> 
<dt><b>-c <i>RCCONFIGNAME</i></b>, <b>--config <i>RCCONFIGNAME</i></b></dt> 
<dd>use <i>RCCONFIGNAME</i> as extra configuration file in order to allow overriding of settings.  </dd>
</dl>
<p>The remaining options are first read from configuration file, and can be overridden by using command line switches. For this reason, positive and negative versions are available (<b>--foo</b> and <b>--no-foo</b>). Please see <b>galileorc</b>(5) for more information about the configuration files.</p>
 <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>display general information on progress during synchronization.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>as <b>--verbose</b>, but also shows internal activity useful for diagnosing problems.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>show no output except for errors and a summary. This is the default if no other logging options are specified.</dd> 
<dt><b>--syslog</b></dt> 
<dd>send logging output to the syslog facility. Due to the rate-limiting of some syslog servers, this option might not work in combination with the debug log level.</dd> 
<dt><b>--no-syslog</b></dt> 
<dd>send logging output to stderr.</dd>
</dl> <h3>Synchronization control options:</h3>
<dl> 
<dt><b>-I</b> <i>ID</i> [<i>ID</i> ...], <b>--include</b> <i>ID</i> [<i>ID</i> ...]</dt> 
<dd>list of tracker IDs to synchronize (if not set, all found trackers are synchronized).</dd> 
<dt><b>-X</b> <i>ID</i> [<i>ID</i> ...], <b>--exclude</b> <i>ID</i> [<i>ID</i> ...]</dt> 
<dd>list of tracker IDs to avoid synchronizing (no trackers are excluded by default).</dd> 
<dt><b>--force</b></dt> 
<dd>a tracker will not be synchronized with the Fitbit web service if it reports that it was recently synchronized. This option overrides that behavior.</dd> 
<dt><b>--no-force</b></dt> 
<dd>if the configuration file includes the <b>force-sync</b> option to always force synchronization, this option will restore the default behaviour.</dd> 
<dt><b>--daemon-period</b><i> PERIOD</i></dt> 
<dd>set the time to wait between synchronizations when running in <b>daemon</b> mode. The period is specified in milliseconds and defaults to 15000 (15 seconds).</dd>
</dl> <h3>Tracker data saving options:</h3>
<dl> 
<dt><b>--dump</b></dt> 
<dd>save a copy of the tracker data. Tracker data is stored under a tracker-specific subdirectory of a directory that is set using the <b>--dump-dir</b> option. This is the default behavior.</dd> 
<dt><b>--no-dump</b></dt> 
<dd>disables the saving of tracker data.</dd> 
<dt><b>--dump-dir</b><i> DIR</i></dt> 
<dd>the directory used to store the tracker dumps (defaults to <b>~/.galileo</b>).</dd>
</dl> <h3>Data transfer options:</h3>
<dl> 
<dt><b>--upload</b></dt> 
<dd>synchronize tracker data with the Fitbit web service. This is the default.</dd> 
<dt><b>--no-upload</b></dt> 
<dd>prevent the uploading of tracker data to the Fitbit web service. Data is not deleted from trackers until it is acknowledged by the fitbit server so this will not result in data loss.</dd> 
<dt><b>--https-only</b></dt> 
<dd>data sent to the Fitbit web service will be transferred via a secure connection using HTTPS. This is the default.</dd> 
<dt><b>--no-https-only</b></dt> 
<dd>if HTTPS connection is not possible, this will allow the fallback to HTTP. This should only be required if problems with encryption libraries prevent data transfer without this option.</dd> 
<dt><b>-s <i>SERVERNAME</i></b>, <b>--fitbit-server <i>SERVERNAME</i></b></dt> 
<dd>the server to connect to when performing the synchronization (default to <b>api.fitbit.com</b>).</dd> 
<dt><b>--log-size</b><i> SIZE</i></dt> 
<dd>indicate the amount of communication that should be displayed in case of errors. Galileo will keep in memory the last <i>SIZE</i> communications to help debugging if an error happen. This is particularly useful in case of hard-to-reproduce issues, where it is too late to collect debug information. Default to 10. Set to 0 to disable this functionality.  </dd>
</dl> <h2>REQUIREMENTS</h2>
<p>An original Fitbit Bluetooth-LE USB synchronization dongle is required.</p>
<p>The Fitbit tracker must already be registered to your Fitbit account (see the BUGS section).</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/galileo/config</i>, <i>$XDG_CONFIG_HOME/galileo/config</i>, <i>~/.galileorc</i></dt> 
<dd>The configuration files used for default settings. See <b>galileorc</b>(5) for further details about those files  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;<b>http://www.fitbit.com</b>&gt;</dt> 
<dd>The Fitbit web service where synchronized tracker data may be viewed.</dd> 
<dt>&lt;<b>https://bitbucket.org/benallard/galileo</b>&gt;</dt> 
<dd>The <b>galileo</b> homepage where additional information is available.</dd> 
<dt><b>galileorc</b>(5)</dt> 
<dd>The format of the configuration file providing default settings.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written and maintained by Benoît Allard, with contributions from other authors.</p>
 <h2>BUGS</h2>
<p>There are no current facilities to make use of the data stored with the <b>--dump</b> command.</p>
<p>Please report additional bugs to &lt;<b>https://bitbucket.org/benallard/galileo/issues</b>&gt;</p>
