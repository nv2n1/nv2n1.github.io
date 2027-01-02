---
title: "sysconftool(7)"
name: "sysconftool"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sysconftool/"
description: "sysconftool – format of configuration files installed by sysconftool"
---

<p>sysconftool – format of configuration files installed by sysconftool</p> <h2>SYNOPSIS</h2>
<pre><code>   #
   ##VERSION: $Id$
   ##NAME: configname1:configname1version
   #
   # Description
   SETTING1=VALUE1
   ##NAME: configname2:configname2version
   #
   # Description
   SETTING2=VALUE2
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the format of configuration files installed by <b></b><b>sysconftool</b>(1)[1]. This format is flexible enough to accommodate any kind of application configuration file format. <b>sysconftool</b> makes four assumptions about the configuration file:</p>

<p>1.It is a plain text file.</p>

<p>2.Lines that begin with a single '#' character are comments that contain a description of the following configuration setting.</p>

<p>3.Lines that do not begin with the '#' character contain the configuration setting described by the previous comment lines.</p>

<p>4.Configuration settings are self contained, and completely independent, changing one configuration setting never requires that another, different, configuration setting must be changed too (perhaps any logical conflicts are automatically resolved by the application in a safe, fallback, manner)</p>
<p>The additional information used by <b>sysconftool</b> is encoded as specially-formatted comment lines that begin with two '#' characters.</p> <h2>FILENAMES</h2>
<p>An application installs a default configuration file as &quot;filename.dist&quot;, when the actual name of the configuration file is really &quot;filename&quot;. If there is no existing filename, <b>sysconftool</b> simply copies filename.dist to filename, and calls it a day. Otherwise, <b>sysconftool</b> copies the existing filename to filename.bak and creates a new filename based on the contents of both files.</p>
<p><b>sysconftool</b> is designed to solve a common problem with application configuration. New versions of applications often include additional functionality that requires new configuration settings. Without the new configuration settings the application will not work, so new configuration files should be installed during the upgrade. However, when that happens, any changes to the existing configuration settings are lost. <b>sysconftool</b> is designed to solve this dillemma, and merge old configuration settings with new ones. <b>sysconftool</b> is designed in a fail-safe way. Whenever there's a doubt as to what's The Right Thing To Do, <b>sysconftool</b> will use the configuration settings from the new file, that are supposedly known to be good, and leave it up to a physical being to sort out any conflicts and make any manual decisions.</p> <h2>FILE VERSIONING</h2>
<p>The following line should appear at the beginning of filename.dist:</p>
 <pre>   ##VERSION: <i>version</i></pre> <p>This doesn't have to be the very first line in filename.dist, but it should appear somewhere within the first twenty lines, right before the first configuration setting. &quot;version&quot; should be some kind of an identifier for this particular version of the configuration files. All that <b>sysconftool</b> cares about is that any change to the default configuration, in filename.dist, results in a different <i>version</i>. An excellent way to do this is to simply use the $Id$ RCS/CVS version identification strings, and have this little detail taken care of automatically.</p>
<p>New revisions of an application should not necessarily have a new configuration file <i>version</i>. If the default application configuration settings have not changed from the previous release, <i>version</i> can remain the same. <i>version</i> is copied from filename.dist to filename.</p>
<p>If there's an existing filename, and it includes the same <i>version</i> identifier, <b>sysconftool</b> silently skips over this configuration file, and doesn't do anything, assuming that this configuration file has already been installed. Therefore, running <b>sysconftool</b> more than once (accidentally) will not break anything.</p>
<p>If there's an existing filename, but it's <i>version</i> is different, <b>sysconftool</b> backs it up to filename.bak, then creates a new filename. If there's an existing filename, but it doesn't contain a recognizable &quot;##VERSION: <i>version</i>&quot; line, <b>sysconftool</b> assumes that the previous version of the application did not use the <b>sysconftool</b> tool. That's not a problem. filename is copied to filename.bak, and filename.dist gets installed as the new filename, allowing <b>sysconftool</b> to work with the next version of this configuration file.</p> <h2>CONFIGURATION SETTING VERSIONING</h2>
<p>Each configuration setting uses the following format in the configuration file:</p>
 <pre>   ##NAME: <i>name</i>:<i>revision</i>
   #
   # <i>description</i>
   <i>setting</i></pre> <p><b>sysconftool</b> looks for a line that begins with &quot;##NAME&quot;. This line gives the name and the revision of the following setting. <i>name</i> must be unique within its configuration file (the same <i>name</i> can be used by different configuration files, <b>sysconftool</b> works with one file at a time). <i>revision</i> is used by <b>sysconftool</b> to decide when the configuration setting can be safely carried over from an older configuration file, and when it is better to reinstall the default setting from the new configuration file.</p>
<p>One or more comment lines - lines that begin with the '#' character - may follow &quot;##NAME&quot;. The first line that does not begin with '#' is considered to be the first line that contains the value of the configuration setting, which lasts. The value can be spread over multiple lines. The configuration setting is considered to last until either the end of the file, or until the first following line that begins with another &quot;##NAME&quot;.</p>
<p>Aside from that, <b>sysconftool</b> does not care how the configuration setting is represented. It can be &quot;NAME=VALUE&quot;, it can be &quot;NAME: VALUE&quot;, or &quot;NAME&lt;tab&gt;VALUE&quot;, it can even be a base64-encoded binary object, and it can always have leading or trailing blank lines. <b>sysconftool</b> merely looks at which lines begin with the '#' comment character. After the '##NAME:' line, <b>sysconftool</b> looks ahead until the first line that does not begin with '#', and that's the first line of the configuration setting. Then, <b>sysconftool</b> looks ahead until the next line that starts with a &quot;##NAME:&quot;, which marks the end of this configuration setting.</p>
<p>For this reason it is important that all commented description lines that follow '##NAME:' must begin with the '#' character. If a blank line follows the line with '##NAME:' it is assumed to be the start of the corresponding configuration setting. For example, this is correct:</p>
 <pre>   ##NAME: flag1:0
   #
   #
   # This is the first configuration flag
   #
   flag1=1</pre> <p>This is not correct:</p>
 <pre>   ##NAME: flag1:0
   #
   # This is the first configuration flag
   #
   flag1=1</pre> <h2>CONFIGURATION FILE CREATION</h2>
<p>A new configuration file, &quot;filename&quot;, is created from its previous version, &quot;filename.bak&quot; and the new default configuration file, &quot;filename.dist&quot;, using the following, simple, two-step process.</p>

<p>1.<b>sysconftool</b> begins with filename.dist in hand. This makes sure that <b>sysconftool</b> begins with a good, known, default configuration file.</p>

<p>2.<b>sysconftool</b> then takes each configuration setting in filename.dist, then searches filename.bak. If it finds a configuration setting that has an identical &quot;<i>name</i>&quot; and &quot;<i>version</i>&quot;, then the corresponding configuration setting value is taken from filename.bak, replacing the default in filename.dist. After all configuration settings in filename.dist are looked up (and potentially replaced), what's left becomes the new filename.</p> <h2>THE END RESULT</h2>
<p>The above process is a logical description. The actual technical implementation is slightly different (for example, filename is not backed up to filename.bak until the new configuration file has been already created), but is logically equivalent to this process. This process carries a number of consequences that must be considered.</p>
<p>If a new application revision needs a new configuration setting, it will get a new <i>name</i> and <i>version</i>. Since filename.dist is used as a starting point for the new configuration file, the new configuration file will include the new configuration setting. When a configuration setting is removed, it will disappear from the new configuration file for the same exact reason.</p> <h2>CONFIGURATION SETTING VERSION</h2>
<p><b>sysconftool</b> looks at both <i>name</i> and <i>version</i>. A configuration setting with the same <i>name</i> but different <i>version</i>s are seen by <b>sysconftool</b> as completely different settings. The existence of <i>version</i> allows a finer-grained control of configuration upgrades, as described below.</p>
<p><b>sysconftool</b> copies setting values with the same <i>name</i> and <i>version</i> from the old configuration file to the new configuration file. However, the associated descriptive comments are not copied, and are taken from the new filename.dist. Therefore, if a new version of the configuration file contains an updated or an embellished description of a particular setting, it will be included in the new configuration file, but the existing configuration value will be preserved! Generally, if a configuration setting does not change its meaning or function, its <i>name</i> and <i>version</i> should remain the same. Its comments can be edited to fix a typo, or revised in a more substantive fashion. <i>Name</i> and <i>version</i> should only be changed if there's a functional change in the configuration setting.</p>
<p>What to do with <i>name</i> and <i>version</i> after a functional change depends on the nature and the magnitude of the change. The nature and the magnitude of the change must be considered not only with respect to the most recent revision of the application, but to all the previous revisions as well. When in doubt, go based upon the largest change in magnitude, in order to guarantee a functional default setting, from filename.dist, and leave it up to a living being to manually figure it out.</p>
<p>If only the default value of a setting should be changed for new application installation, but the existing installations can continue to use the existing value of the setting, both the <i>name</i> and <i>version</i> should be left alone. Existing configuration settings will be preserved, and new installations will get the new default. The descriptive comment of this setting can be updated too (see above).</p>
<p>This should be done only as long as <i>ALL</i> previous values of this configuration setting will ALWAYS be valid in the new application revision. If some possible values of this configuration setting will no longer be valid, <i>version</i> should be changed. <b>sysconftool</b> does not care how <i>name</i> and <i>version</i> are formatted. Both are opaque labels. The only requirements is for the label to be different. The difference between changing <i>version</i> and changing both <i>name</i> and <i>version</i> is this:</p>
<p>If there's an old configuration setting with the same <i>name</i> but different <i>version</i>, <b>sysconftool</b> will still use the new, safe, default value from filename.dist, however <b>sysconftool</b> will also append an additional comment, on its own accord, reminding the reader that this configuration value has been reset, and the reader should consider whether to manually restore the configuration value from the old configuration.</p> <h2>MISCELLANEA</h2>
<p>When <b>sysconftool</b> decides to keep an existing setting, with the same <i>name</i> and <i>value</i>, it will also insert a short comment to that effect, reminding the reader to check the default in filename.dist.</p> <h2>SEE ALSO</h2>
<p><b></b><b>sysconftool</b>(1)[1].</p> <h2>AUTHORS</h2>
<p><b>S. Varshavchik.</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>sysconftool</b>(1)</dd>
</dl>
<p>https://www.courier-mta.org/sysconftool/sysconftool.1.html</p>
