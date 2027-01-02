---
title: "galileorc(5)"
name: "galileorc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-galileorc/"
description: "galileorc – configuration files for the galileo Fitbit synchronization utility"
---

<p>galileorc – configuration files for the galileo Fitbit synchronization utility</p>
 <h2>DESCRIPTION</h2>
<p>The <b>galileorc</b> file is used to provide default settings to the <b>galileo</b>(1) utility. Any settings that would normally be passed as command-line arguments to galileo can, instead, be present in this configuration file to prevent having to repeat them again and again.</p>
<p>Settings provided in the configuration files can be overridden by run-time command-line switches. See <b>galileo</b>(1)</p>
 <h2>FILES</h2>
<p>The following files will be read if present. Later one override previous settings and settings provided on the command-line override settings defined in configuration files.</p>
<ul> <li><i>/etc/galileo/config</i></li> <li><i>$XDG_CONFIG_HOME/galileo/config</i> (The <b>XDG_CONFIG_HOME</b> environment variable default to <i>~/.config</i> if not defined)</li> <li><i>~/.galileorc</i></li> <li>any file specified with the <b>-c</b> command-line switch  </li>
</ul> <h2>SYNTAX</h2>
<p>The settings file is defined in <i>YAML</i> format. Blank lines and comments (from the first hash character '#' to the end of the line) are ignored.</p>
<p>The configuration file is parsed as a dictionary of settings, which means that each setting is defined using a keyword followed by a colon character. For single-value settings (the majority), the value follows the colon, for example:</p>

<pre>do-upload: true</pre>
<p>For settings of type <i>list</i> (such as the tracker ID inclusion and exclusion lists), the values appear with an indentation on subsequent lines and prefixed with a dash, for example:</p>

<pre>include:
  - '123456789ABC'
  - '9876543210AB'</pre>
 <h2>SETTINGS</h2>
<p>The following settings can be added to the configuration files - not all options have to be specified; any that are not mentioned will leave the defaults in effect. See <b>galileo</b>(1) for details about the default values.</p>
<dl> 
<dt><b>logging</b></dt> 
<dd>controls the amount of progress output. Can be <b>verbose</b> to display progress during synchronization, <b>debug</b> for more detailed information useful for diagnosing problems, or <b>quiet</b> to display only a warning and error messages.</dd> 
<dt><b>syslog</b></dt> 
<dd>setting this to <b>true</b> will send all logging output to the syslog facility. Due to the rate-limiting of some syslog servers, this option might not work in combination with the debug log level.</dd> 
<dt><b>include</b></dt> 
<dd>the list of tracker IDs to synchronize. If this is specified then only trackers from this list will be synchronised.</dd> 
<dt><b>exclude</b></dt> 
<dd>the list of tracker IDs not to synchronize.</dd> 
<dt><b>force-sync</b></dt> 
<dd>setting this to <b>true</b> causes trackers to be synchronized even if they report that they already have been synchronized recently.</dd> 
<dt><b>daemon-period</b></dt> 
<dd>this defines, in milliseconds, the period at which a synchronisation attempt will be performed when galileo is run in <b>daemon</b> mode.</dd> 
<dt><b>keep-dumps</b></dt> 
<dd>setting this to <b>true</b> causes galileo to save the data retrieved from trackers to the directory specified in <b>dump-dir</b>.</dd> 
<dt><b>dump-dir</b></dt> 
<dd>the directory used for saving tracker data if the <b>keep-dumps</b> option is set.</dd> 
<dt><b>do-upload</b></dt> 
<dd>setting this to <b>false</b> will prevent galileo from sending tracker data to the Fitbit web service.</dd> 
<dt><b>fitbit-server</b></dt> 
<dd>this setting allow to specify the name of the server to connect to when performing the synchronization.</dd> 
<dt><b>https-only</b></dt> 
<dd>setting this to <b>false</b> will allow galileo to fallback to unencrypted HTTP if HTTPS fails for sending tracker data to the Fitbit web service.</dd> 
<dt><b>hardcoded-ui</b></dt> 
<dd>This is a structured section that includes the answers needed during the pairing/firmware update process.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following is an example configuration file:</p>

<pre>daemon-period: 60000
keep-dumps: false
do-upload: true
dump-dir: ~/.galileo-tracker-data
logging: verbose
force-sync: false
https-only: false
include:
  - '123456789ABC'
  - '9876543210AB'
exclude:
  - 'AABBCCDDEEFF'
  - '881144BB1234'</pre>
 <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;<b>http://www.yaml.org</b>&gt;</dt> 
<dd>The official YAML homepage, with more background information on the YAML file format.</dd> 
<dt><b>galileo</b>(1)</dt> 
<dd>The <b>galileo</b> utility which uses these configuration files for default settings.</dd> 
<dt>&lt;<b>https://bitbucket.org/benallard/galileo</b>&gt;</dt> 
<dd>The <b>galileo</b> homepage where additional information is available.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written and maintained by Benoît Allard, with contributions from other authors.</p>
 <h2>BUGS</h2>
<p>Tracker IDs which consist of only numbers must be surrounded with single quotes (as in the <i>EXAMPLE</i> section above). It's probably a good idea to always quote tracker IDs to avoid possible confusion.</p>
<p>Please report additional bugs to &lt;<b>https://bitbucket.org/benallard/galileo/issues</b>&gt;.</p>
