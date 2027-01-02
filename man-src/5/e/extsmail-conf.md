---
title: "extsmail.conf(5)"
name: "extsmail-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-extsmail-conf/"
description: "extsmail.conf – configure robust sending of e-mail to external commands"
---

<p><code>extsmail.conf</code> – configure robust sending of e-mail to external commands</p> <h2>DESCRIPTION</h2>
<p><code>extsmail.conf</code> is used to configure extsmail(1) and extsmaild(1). It consists of one or more <i>key = value</i> pairs. The following variables are defined:</p>
<dl> 
<dt>spool_dir</dt> 
<dd>Sets the location of the spool directory used by extsmail(1) and extsmaild(1). This is the only variable which must be set in every configuration file.</dd> 
<dt>notify_failure_interval</dt> 
<dd>Specifies how often notifications of unsuccessful deliveries should be made. If unspecified, or set to 0, notifications will never be made. Times are specified as a number followed by <i>d</i> (days), <i>h</i> (hours), <i>m</i> (minutes), or <i>s</i> (seconds).</dd> 
<dt>notify_failure_cmd</dt> 
<dd>The shell command to be executed when <i>notify_failure_interval</i> seconds / minutes / hours / days have elapsed since the last fully successful send cycle. If the string <i>${TIME}</i> exists in the command, it is replaced with a pretty printed string detailing how much time has elapsed since the last fully successfully send cycle. The resulting string is then passed to <a href="/docs/linux/man/3-system/">system</a>(3). Note that no security checking is (or can be) done on the command, so this option should be used with caution if a single configuration file serves multiple users. Please check the warnings that come with <a href="/docs/linux/man/3-system/">system</a>(3).</dd> 
<dt>notify_success_cmd</dt> 
<dd>The shell command to be executed when 1 or more messages have been successfully sent. If the string <i>${SUCCESSES}</i> exists in the command, it is replaced with a string representing the number of successfully sent messages. The same warnings that apply to <i>notify_failure_cmd</i> also apply to this command.</dd>
</dl> <h2>FILES</h2>
<p>The <i>extsmail</i> configuration file is searched for, in order, in the following locations:</p>

<dl> 
<dt>~/.extsmail/conf</dt> 
<dd>Per-user <i>extsmail</i> configuration.  </dd> 
<dt>/etc/extsmail/conf</dt> 
<dd>System-wide <i>extsmail</i> configuration.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The simplest configuration file looks as follows:</p> <pre>spool_dir = &quot;~/somewhere&quot;</pre> <p>A more complex configuration which uses a notification framework to inform the user of mail sending and failure looks as follows:</p> <pre>spool_dir = &quot;~/somewhere&quot;
notify_failure_interval = 30m
notify_failure_cmd = &quot;notify-send -a extsmaild -c email
  -i mail-send -u critical 'extsmaild: ${TIME} since a fully
  successful send cycle'&quot;
notify_success_cmd = &quot;notify-send -a extsmaild -c email
  -i mail-send -u low 'extsmaild: ${SUCCESSES} messages
  successfully sent'&quot;</pre> <h2>SEE ALSO</h2>
<p>extsmail(1), extsmail.externals(5), extsmaild(1)</p> <h2>AUTHORS</h2>
<p>Laurence Tratt ⟨http://tratt.net/laurie/⟩</p>
