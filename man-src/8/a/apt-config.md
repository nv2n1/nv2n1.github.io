---
title: "apt-config(8)"
name: "apt-config"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-config/"
description: "apt-config – APT Configuration Query program"
---

<p>apt-config – APT Configuration Query program</p> <h2>SYNOPSIS</h2>
<pre><code>apt-config [--empty] [--format '%f "%v";%n'] [-o=config_string] [-c=config_file] {shell | dump | {-v | --version} | {-h | --help}}</code></pre><h2>DESCRIPTION</h2>
<p><b>apt-config</b> is an internal program used by various portions of the APT suite to provide consistent configurability. It accesses the main configuration file /etc/apt/apt.conf in a manner that is easy to use for scripted applications.</p>
<p>Unless the <b>-h</b>, or <b>--help</b> option is given, one of the commands below must be present.</p>
<p><b>shell</b></p>
<p>shell is used to access the configuration information from a shell script. It is given pairs of arguments, the first being a shell variable and the second the configuration value to query. As output it lists shell assignment commands for each value present. In a shell script it should be used as follows:</p> <pre>OPTS=&quot;-f&quot;
RES=`apt-config shell OPTS MyApp::options`
eval $RES</pre>
<p>This will set the shell environment variable $OPTS to the value of MyApp::options with a default of <b>-f</b>.</p><p>The configuration item may be postfixed with a /[fdbi]. f returns file names, d returns directories, b returns true or false and i returns an integer. Each of the returns is normalized and verified internally.</p> <p><b>dump</b></p>
<p>Just show the contents of the configuration space.</p> <h2>OPTIONS</h2>
<p>All command line options may be set using the configuration file, the descriptions indicate the configuration option to set. For boolean options you can override the config file by using something like <b>-f-</b>,<b>--no-f</b>, <b>-f=no</b> or several other variations.</p>
<p><b>--empty</b></p>
<p>Include options which have an empty value. This is the default, so use --no-empty to remove them from the output.</p>
<p><b>--format '</b><b></b><i>%f &quot;%v&quot;;%n</i><b>'</b></p>
<p>Defines the output of each config option. %t will be replaced with its individual name, %f with its full hierarchical name and %v with its value. Use uppercase letters and special characters in the value will be encoded to ensure that it can e.g. be safely used in a quoted-string as defined by RFC822. Additionally %n will be replaced by a newline, and %N by a tab. A % can be printed by using %%.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show a short usage summary.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the program version.</p>
<p><b>--audit</b></p>
<p>Show audit (and notice) messages. This overrides the quiet option, but only for notice messages, not progress ones.</p>
<p><b>-c</b>, <b>--config-file</b></p>
<p>Configuration File; Specify a configuration file to use. The program will read the default configuration file and then this configuration file. If configuration settings need to be set before the default configuration files are parsed specify a file with the <b>APT_CONFIG</b> environment variable. See <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for syntax information.</p>
<p><b>-o</b>, <b>--option</b></p>
<p>Set a Configuration Option; This will set an arbitrary configuration option. The syntax is <b>-o Foo::Bar=bar</b>. <b>-o</b> and <b>--option</b> can be used multiple times to set different options.</p>
<p><b>--cli-version</b></p>
<p>Requests a specific CLI version. This is a pattern that takes a MAJOR.MINOR version. You may omit the MINOR version, in which case the latest supported minor level will be used.</p><p>Version tracks are presented as follows: The version 3.2 has equivalent versions 0.32, 1.22, and 2.12, implementing new features for their specified major versions.</p>
<p>A special case is the X.9 version pattern: A version like 2.9 is followed by 3.0, but 2.10 follows directly on 2.8; given that we use odd version numbers as development series (2.9 is the 3.0 development series).</p>
<p>This feature has been introduced in APT 3.1.10, and replaces the binary-specific configuration. You may use the <b>APT::Version</b> to similar effect on older binaries, for example, use <b>-o APT::Version=2</b> to make <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) behave like the 2.x series.</p>
<p>The default value is the current APT version for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and 0.(10 * major + minor) for the classic commands. The 0.X series is soft-deprecated and the other commands will roll over to the 2.x series in the future.</p> <p><b>--no-color</b>, <b>--color</b></p>
<p>Turn colors on or off. Colors are on by default on supported terminals for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and can also be disabled using the <b>NO_COLOR</b> or <b>APT_NO_COLOR</b> environment variables, or further configured by the <b>APT::Color</b> configuration option and scope, see <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for information on that.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5)</p> <h2>DIAGNOSTICS</h2>
<p><b>apt-config</b> returns zero on normal operation, decimal 100 on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
