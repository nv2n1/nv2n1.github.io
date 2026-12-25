---

title: "doveadm-config(1)"
name: "doveadm-config"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-config/"
description: "doveconf – Dovecot's configuration dumping utility"
---

<p><b>doveconf</b> - Dovecot's configuration dumping utility</p> <h2>SYNOPSIS</h2>
<p>doveconf [-aCdFInPNUwx] [-c config-file] [-f filter]</p><p>doveconf [-n] [-c config-file] section_name ...</p><p>doveconf [-h] [-c config-file] [-f filter] setting_name ...</p><h2>DESCRIPTION</h2>
<p><b>doveconf</b> reads and parses Dovecot's configuration files and converts them into a simpler format used by the rest of Dovecot.</p>
<p>All standalone programs, such as <a href="/docs/linux/man/1-dovecot/">dovecot</a>(1), will first get their settings by executing doveconf, unless they can get the settings by connecting to the config UNIX socket.</p>
<p>For system administrators, <b>doveconf</b> is mainly useful for inspecting the current configuration in an easy human readable format, checking individual settings, and comparing configured values against their defaults.</p>
<p>It can also be used to inspect configuration @groups by querying them directly.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p> <p>Show all settings with their currently configured values.</p> 

<p><b>-C</b></p> <p>TODO (check full config).</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Read configuration from the given <i>config-file</i>. By default <i>/etc/dovecot/dovecot.conf</i> will be used.</p> 

<p><b>-d</b></p> <p>Show the setting's default value instead of the one currently configured.</p>
<p>This can also be used to show the contents of default setting groups by querying the group name directly, for example:</p>
<p><b>doveconf -d @mailbox_defaults/english</b></p> 

<p><b>-F</b></p> <p>Show the configuration in a filter-based format, which is how Dovecot internally accesses it. This can be useful for debugging why configuration is not working as expected.</p>
<p>The settings are grouped into different &quot;structs&quot;, which are all accessed independently. A new struct is started in the output as <b># struct_name</b>.</p>
<p>Next is the list of filters, which begin with <b>:FILTER</b> followed by the filter in the event filter syntax. An empty filter matches everything. The filters are processed from end to beginning. The settings are taken from the first matching filter (i.e. the last in the output). Since not all filters have all settings defined, the processing continues until all settings have been found.</p>
<p>Named list filter such as <b>protocols = imap pop3</b> are shown as <b>protocol/imap=yes</b> and <b>protocol/pop3=yes # stop list</b>. The &quot;stop list&quot; means that the value is not modified by any following filters that match. If the setting was defined as <b>protocols { imap=yes, pop3=yes }</b>, the &quot;stop list&quot; would be missing, because this setting is only adding the protocols, not replacing the list.</p>
<p>Settings groups are included in <b>:INCLUDE</b> lines. The includes are processed last, after all filters have been applied, so all settings inside the groups can be overridden.</p> 

<p><b>-f</b> <i>filter</i></p> <p>Show the matching configuration for the specified <i>filter</i> condition. The <i>filter</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple filter conditions the <b>-f</b> option can be supplied multiple times.</p>
<p>Possible names for the <i>filter</i> are:</p> <p><b>protocol</b> : The protocol, e.g. imap or pop3</p>  <p><b>local_name</b> : The local hostname for TLS SNI matching, e.g. mail.example.com.</p>
<p>This matches filters which were configured like:</p> <p><b>local_name mail.example.com { # special settings }</b></p> 
 <p><b>local</b> : The local hostname or IP address.</p>
<p>This matches filters which were configured like:</p> <p><b>local 1.2.3.0/24 { # special settings }</b></p> 
 <p><b>remote</b> : The client's hostname or IP address.</p>
<p>This matches filters which were configured like:</p> <p><b>remote 1.2.3.0/24 { # special settings }</b></p> 

<p><b>-h</b></p> <p>Hide the setting's name, show only the setting's value.</p> 

<p><b>-I</b></p> <p>TODO (dump config import).</p> 

<p><b>-n</b></p> <p>Show only settings with non-default values. This is the default behavior when no other parameters are given.</p> 

<p><b>-N</b></p> <p>Show settings with non-default values and explicitly set default values.</p> 

<p><b>-s</b></p> <p>Show also hidden settings. The hidden settings should not be changed normally.</p> 

<p><b>-P</b></p> <p>Show passwords and other sensitive values.</p> 

<p><b>-U</b></p> <p>Ignore all unknown settings in config file.</p> 

<p><b>-w</b></p> <p>TODO (hide obsolete warnings).</p> 

<p><b>-x</b></p> <p>Expand configuration variables (e.g. <b>$ENV:foo</b>) and show file contents (from e.g. <b>ssl_server_key_password = &lt;/etc/ssl/password.txt</b>).</p> 

<p><i>section_name</i></p> <p>Show only the current configuration of one or more specified sections.</p> 

<p><i>setting_name</i></p> <p>Show only the setting of one or more <i>setting_name</i>(s) with the currently configured value. You can show a setting inside a section using <b>/</b> as the section separator, e.g. <b>service/imap/executable</b>.</p> 
 <h2>EXAMPLE</h2>
<p>Show only settings with non-default values (default behavior):</p>
 <pre>doveconf -n</pre> <p>Show all settings with their default values:</p>
 <pre>doveconf -ad</pre> <p>Show the contents of a default settings group:</p>
 <pre>doveconf -d @mailbox_defaults/english</pre> <p>When Dovecot was configured to use different settings for some networks/subnets it is possible to show which settings will be applied for a specific connection.</p>
 <pre>doveconf -f local=10.0.0.110 -f remote=10.11.1.2 -f protocol=pop3 -n</pre> <p>Ask <b>doveconf</b> for a global setting:</p>
 <pre>doveconf mail_plugins</pre>  <pre>mail_plugins = quota</pre> <p>Ask <b>doveconf</b> for a protocol specific setting. Uses the <b>-h</b> option, in order to hide the setting's name:</p>
 <pre>doveconf -h -f protocol=imap login_greeting</pre>  <pre>Dovecot ready.</pre> <p>Dump a whole configuration section:</p>
 <pre>doveconf service</pre>  <pre>service imap {
  ...
}
service pop3 {
  ...
}</pre> <p>Or dump only the imap service:</p>
 <pre>doveconf service/imap</pre>  <pre>service imap {
  ...
}</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
