---
title: "dnf5-automatic(8)"
name: "dnf5-automatic"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-automatic/"
description: "dnf5-automatic – Automatic Command"
---

<p>dnf5-automatic – Automatic Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 automatic [options]</code></pre><h2>DESCRIPTION</h2>
<p>Alternative CLI to <b>dnf upgrade</b> with specific facilities to make it suitable to be executed automatically and regularly from systemd timers, cron jobs and similar.</p>
<p>The operation of the tool is controlled by configuration files. Default values are set from <b>/usr/share/dnf5/dnf5-plugins/automatic.conf</b> config file. Host-specific overrides from <b>/etc/dnf/automatic.conf</b> are then applied.</p>
<p>The tool synchronizes package metadata as needed and then checks for updates available for the given system and then either exits, downloads the packages or downloads and applies the updates. The outcome of the operation is then reported by a selected mechanism, for instance via the standard output, email or MOTD messages.</p>
<p>The systemd timer unit <b>dnf5-automatic.timer</b> will behave as the configuration file specifies (see below) with regard to whether to download and apply updates.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--timer</b></b></dt> 
<dd> <pre>Apply random delay before execution.</pre>  </dd>
</dl><p>The following options can be used to override values from the configuration file.</p> <dl> 
<dt><b><b>--downloadupdates</b></b></dt> 
<dd> <pre>Automatically download updated packages.</pre>  </dd> 
<dt><b><b>--no-downloadupdates</b></b></dt> 
<dd> <pre>Do not automatically download updated packages.</pre>  </dd> 
<dt><b><b>--installupdates</b></b></dt> 
<dd> <pre>Automatically install downloaded updates (implies --downloadupdates).</pre>  </dd> 
<dt><b><b>--no-installupdates</b></b></dt> 
<dd> <pre>Do not automatically install downloaded updates.</pre>  </dd>
</dl><h2>RUN DNF5 AUTOMATIC SERVICE</h2>
<p>The service is typically executed using the systemd timer <b>dnf5-automatic.timer</b>. To configure the service, customize the <b>/etc/dnf/automatic.conf</b> file. You can either copy the distribution config file from <b>/usr/share/dnf5/dnf5-plugins/automatic.conf</b> and use it as a baseline, or create your own configuration file from scratch with only the required overrides.</p>
<p>Then enable the timer unit:</p>
<p><b>systemctl enable --now dnf5-automatic.timer</b></p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>The configuration file is separated into topical sections.</p> <h3><b>[commands]</b> section</h3>
<p>Setting the mode of operation of the program.</p> <dl> 
<dt><b><b>apply_updates</b></b></dt> 
<dd>boolean, default: False <p>Whether packages comprising the available updates should be applied by <b>dnf5-automatic.timer</b>, i.e. installed via RPM. Implies <b>download_updates</b>. Note that if this is set to <b>False</b>, downloaded packages will be left in the cache till the next successful DNF transaction.</p> </dd> 
<dt><b><b>download_updates</b></b></dt> 
<dd>boolean, default: True <p>Whether packages comprising the available updates should be downloaded by <b>dnf5-automatic.timer</b>.</p> </dd> 
<dt><b><b>network_online_timeout</b></b></dt> 
<dd>time in seconds, default: 60 <p>Maximal time <b>dnf5 automatic</b> will wait until the system is online. 0 means that network availability detection will be skipped.</p> </dd> 
<dt><b><b>random_sleep</b></b></dt> 
<dd>time in seconds, default: 0 <p>Maximal random delay before downloading (only applied if <b>--timer</b> option was used). Note that, by default, the <b>systemd</b> timers also apply a random delay of up to 1 hour.</p> </dd>
</dl><dl> 
<dt><b><b>upgrade_type</b></b></dt> 
<dd>either one of <b>default</b>, <b>security</b>, <b>distro-sync</b>, default: <b>default</b> <p>What kind of upgrades to look at. <b>default</b> signals looking for all available updates, <b>security</b> only those with an issued security advisory, <b>distro-sync</b> synchronizes packages to the latest available versions in the enabled repositories (similar to <b>dnf5 distro-sync</b>).</p> </dd> 
<dt><b><b>reboot</b></b></dt> 
<dd>either one of <b>never</b>, <b>when-changed</b>, <b>when-needed</b>, default: <b>never</b> <p>When the system should reboot following upgrades. <b>never</b> does not reboot the system. <b>when-changed</b> triggers a reboot after any upgrade. <b>when-needed</b> triggers a reboot only when rebooting is necessary to apply changes, such as when systemd or the kernel is upgraded.</p> </dd> 
<dt><b><b>reboot_command</b></b></dt> 
<dd>string, default: <b>shutdown -r +5 'Rebooting after applying package updates'</b> <p>Specify the command to run to trigger a reboot of the system. For example, to skip the 5-minute delay and wall message, use <b>shutdown -r</b></p> </dd>
</dl><h3><b>[emitters]</b> section</h3>
<p>Choosing how the results should be reported.</p> <dl> 
<dt><b><b>emit_via</b></b></dt> 
<dd>list, default: <b>stdio</b> <p>List of emitters to report the results through. Available emitters are <b>stdio</b> to print the result to standard output, <b>command</b> to send the result to a custom command, <b>command_email</b> to send an email using a command, <b>email</b> to send the report via email using SMTP server (see <b>[email]</b> section for requirements), and <b>motd</b> sends the result to <i>/etc/motd.d/dnf5-automatic</i> file.</p> </dd> 
<dt><b><b>system_name</b></b></dt> 
<dd>string, default: hostname of the given system <p>How the system is called in the reports.</p> </dd> 
<dt><b><b>emit_no_updates</b></b></dt> 
<dd>boolean, default: False <p>Whether to emit a message when nothing interesting happened - the operation succeeded and no packages were available/installed.</p> </dd>
</dl><h3><b>[command]</b> section</h3>
<p>The command emitter configuration. Variables usable in format string arguments are <b>body</b> with the message body.</p> <dl> 
<dt><b><b>command_format</b></b></dt> 
<dd>format string, default: <b>cat</b> <p>The shell command to execute.</p> </dd> 
<dt><b><b>stdin_format</b></b></dt> 
<dd>format string, default: <b>{body}</b> <p>The data to pass to the command on stdin.</p> </dd>
</dl><h3><b>[command_email]</b> section</h3>
<p>The command email emitter configuration. Variables usable in format string arguments are <b>body</b> with message body, <b>subject</b> with email subject, <b>email_from</b> with the &quot;From:&quot; address and <b>email_to</b> with a space-separated list of recipients.</p> <dl> 
<dt><b><b>command_format</b></b></dt> 
<dd>format string, default: <b>mail -Ssendwait -s {subject} -r {email_from} {email_to}</b> <p>The shell command to execute.</p> </dd> 
<dt><b><b>email_from</b></b></dt> 
<dd>string, default: <b>root</b> <p>Message's &quot;From:&quot; address.</p> </dd> 
<dt><b><b>email_to</b></b></dt> 
<dd>list, default: <b>root</b> <p>List of recipients of the message.</p> </dd> 
<dt><b><b>stdin_format</b></b></dt> 
<dd>format string, default: <b>{body}</b> <p>The data to pass to the command on stdin.</p> </dd>
</dl><h3><b>[email]</b> section</h3>
<p>The email emitter configuration. This emitter sends messages directly via an SMTP server using <b>libcurl</b>. It requires <b>libcurl</b> with SMTP protocol support. Some distributions ship a minimal variant of libcurl without SMTP support. On Fedora, this can be resolved by running <b>dnf5 swap libcurl-minimal libcurl</b>. Alternatively, use the <b>command_email</b> emitter which does not require SMTP support in libcurl. Credentials for the SMTP server are read from the <b>~/.netrc</b> file.</p> <dl> 
<dt><b><b>email_from</b></b></dt> 
<dd>string, default: <b>root</b> <p>Message's &quot;From:&quot; address.</p> </dd> 
<dt><b><b>email_to</b></b></dt> 
<dd>list, default: <b>root</b> <p>List of recipients of the message.</p> </dd> 
<dt><b><b>email_host</b></b></dt> 
<dd>string, default: <b>localhost</b> <p>Hostname of the SMTP server used to send the message.</p> </dd> 
<dt><b><b>email_port</b></b></dt> 
<dd>integer, default: <b>25</b> <p>Port number to connect to at the SMTP server.</p> </dd> 
<dt><b><b>email_tls</b></b></dt> 
<dd>either one of <b>no</b>, <b>yes</b>, <b>starttls</b>, default: <b>no</b> <p>Whether to use TLS, STARTTLS or no encryption to connect to the SMTP server.</p> </dd>
</dl><h3><b>[base]</b> section</h3>
<p>Can be used to override settings from DNF's main configuration file. See <b>dnf5.conf(5)</b>.</p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
