---
title: "borg2-placeholders(1)"
name: "borg2-placeholders"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-placeholders/"
description: "borg-placeholders – Details regarding placeholders"
---

<p>borg-placeholders - Details regarding placeholders</p> <h2>DESCRIPTION</h2>
<p>Repository URLs, the archive name arguments (<b>NAME</b>, <b>OLDNAME</b>, <b>NEWNAME</b>, <b>ARCHIVE1</b>, <b>ARCHIVE2</b>), <b>-a</b> / <b>--match-archives</b>, <b>--comment</b> and <b>BORG_REMOTE_PATH</b> values support these placeholders:</p> <dl> 
<dt><b>{hostname}</b></dt> 
<dd>The (short) hostname of the machine.</dd> 
<dt><b>{fqdn}</b></dt> 
<dd>The full name of the machine.</dd> 
<dt><b>{reverse-fqdn}</b></dt> 
<dd>The full name of the machine in reverse domain name notation.</dd> 
<dt><b>{now}</b></dt> 
<dd>The current local date and time, by default in ISO-8601 format. You can also supply your own format string &lt;https://docs.python.org/3.11/library/datetime.html#strftime-and-strptime-behavior&gt;, e.g. {now:%Y-%m-%d_%H:%M:%S}</dd> 
<dt><b>{utcnow}</b></dt> 
<dd>The current UTC date and time, by default in ISO-8601 format. You can also supply your own format string &lt;https://docs.python.org/3.11/library/datetime.html#strftime-and-strptime-behavior&gt;, e.g. {utcnow:%Y-%m-%d_%H:%M:%S}</dd> 
<dt><b>{unixtime}</b></dt> 
<dd>The current time as a UNIX timestamp, i.e. whole seconds since the epoch, e.g.: 1735732800</dd> 
<dt><b>{user}</b></dt> 
<dd>The user name (or UID, if no name is available) of the user running borg.</dd> 
<dt><b>{pid}</b></dt> 
<dd>The current process ID.</dd> 
<dt><b>{uuid4}</b></dt> 
<dd>A random UUID (version 4), freshly generated each time placeholders are replaced.</dd> 
<dt><b>{borgversion}</b></dt> 
<dd>The version of borg, e.g.: 1.0.8rc1</dd> 
<dt><b>{borgmajor}</b></dt> 
<dd>The version of borg, only the major version, e.g.: 1</dd> 
<dt><b>{borgminor}</b></dt> 
<dd>The version of borg, only major and minor version, e.g.: 1.0</dd> 
<dt><b>{borgpatch}</b></dt> 
<dd>The version of borg, only major, minor and patch version, e.g.: 1.0.8</dd>
</dl><p>If literal curly braces need to be used, double them for escaping:</p> 
<pre>borg create --repo /path/to/repo {{literal_text}}
</pre>
<p>Examples:</p> 
<pre>borg create --repo /path/to/repo {hostname}-{user}-{utcnow} ...
borg create --repo /path/to/repo {hostname}-{now:%Y-%m-%d_%H:%M:%S%z} ...
borg prune -a 'sh:{hostname}-*' ...
</pre>
<p><b>Note:</b></p> <p>systemd uses a difficult, non-standard syntax for command lines in unit files (refer to the <i><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a>(5)</i> manual page).</p><p>When invoking borg from unit files, pay particular attention to escaping, especially when using the now/utcnow placeholders, since systemd performs its own %-based variable replacement even in quoted text. To avoid interference from systemd, double all percent signs (<b>{hostname}-{now:%Y-%m-%d_%H:%M:%S}</b> becomes <b>{hostname}-{now:%%Y-%%m-%%d_%%H:%%M:%%S}</b>).</p>
<h2>Author</h2>
<p>The Borg Collective</p>
