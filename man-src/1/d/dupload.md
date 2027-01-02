---
title: "dupload(1)"
name: "dupload"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dupload/"
description: "dupload – Debian package upload tool"
---

<p>dupload – Debian package upload tool</p> <h2>SYNOPSIS</h2>
<pre><code>dupload [options...] [changes-file|directory...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dupload</b> is a tool that enables people maintaining Debian packages to easily upload them to a Debian repository.</p>
<p><b>dupload</b> checks each non-option argument to find readable files or directories. It parses the files as <i>.changes</i> files, or tries to find such files in the given directories.</p>
<p><b>dupload</b> will warn if the name of the file does not end with <i>.changes</i>. Further processing is done changing into the directories of the changes files.</p>
<p><b>dupload</b> tests the available checksums and size for each file listed in the <i>.changes</i> file, and fails if it finds a mismatch. If all this goes well, <b>dupload</b> checks if there is an <i>.upload</i> file with the basename of the <i>.changes</i> file. If the file to be uploaded is recorded to have already been uploaded to the specified host, it is skipped.</p>
<p>After the list of files to upload is finished, <b>dupload</b> tries to connect to the server and upload. Each successfully uploaded file is recorded in the <i>.upload</i> log file.</p>
<p>If all files of a package are processed, the <i>.changes</i> file is mailed to the announcement address specified in the configuration file, see the Announcement section for more details.</p> <h3>Upload methods</h3>
<p>The default transfer method is <b>ftp</b>. Alternative methods are <b>http</b>, <b>https</b>, <b>scp</b>/SSH, <b>scpb</b>/SSH, <b>rsync</b>/SSH and <b>copy</b>.</p>
<p>If you are using an upload queue, use <b>ftp</b> because it is fast. If you are using an authenticated host, <b>always</b> use <b>https</b>, or one of <b>scp</b> or <b>rsync</b> via SSH, because <b>ftp</b> transmits the password in clear text.</p>
<dl> 
<dt><b>ftp</b></dt> 
<dd>If no login (username) is defined in the configuration file, <b>anonymous</b> is used. The password is derived from your login name and your hostname, which is common for anonymous FTP logins. For anonymous logins only, you can provide the &quot;password&quot; in the configuration file. <p>For logins other than <b>anonymous</b>, you are asked for the password. For security reasons there is no way to supply it via the command-line or the environment.</p> </dd> 
<dt><b>http</b> (since 2.9.9) / <b>https</b> (since 2.9.9)</dt> 
<dd>There is no default login nor password. If you specify a login, a password will be fetched from <b>passwordcmd</b> or if that is not defined via the Secret Service interface, otherwise it will be prompted.</dd> 
<dt><b>scp</b> (since 1.8) / <b>scpb</b> (since 1.17)</dt> 
<dd>The default login is delegated to SSH and its own configuration. <p>The <b>scp</b>/SSH method only works properly if no password is required (see <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)). When you use <b>scp</b>, it is recommended to set the &quot;method&quot; keyword to <b>scpb</b>, which will transfer all files in a batch.</p> </dd> 
<dt><b>rsync</b> (since 2.4.1)</dt> 
<dd>The default login is delegated to SSH and its own configuration.</dd> 
<dt><b>copy</b> (since 2.9.0)</dt> 
<dd>The <b>copy</b> method works by simply copying the files to another directory in the local filesystem.</dd>
</dl> <h3>Announcement</h3>
<p>If the host has been configured to send announcement mails, the <i>.changes</i> file will be sent to the specified addresses.</p>
<p>The contents of all the following files are prepended to the announcement mail body, if present:</p>
<dl> 
<dt><i>package</i><b>.announce</b></dt> 
 
<dt><i>package</i><b>_</b><i>upstream-version</i><b>.announce</b></dt> 
 
<dt><i>package</i><b>_</b><i>upstream-version</i><b>-</b><i>revision</i><b>.announce</b></dt> 

</dl>
<p>Where <i>upstream-version</i> and <i>revision</i> are to be replaced with actual version numbers. For example, if your package is called <b>foobar</b>, has upstream version 3.14, and Debian revision 2:</p>
<ul> <li>If you only want the announcement to be made with only ONE upload, you name it <i>foobar_3.14-2.announce</i>.</li> <li>If you want it to be made with every upload of a particular upstream version, name it <i>foobar_3.14.announce</i>.</li> <li>If you want it made with <b>every</b> upload of a given package, name it <i>foobar.announce</i>.</li>
</ul>
<p>By default, the announcement addresses are unset because dinstall sends mails instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--to</b> <i>nickname</i></dt> 
<dd>Upload to <i>nickname</i>'d host. <i>nickname</i> is the key for doing lookups in the config file. You can use the <b>default_host</b> configuration option to specify a host without <b>--to</b>.</dd> 
<dt><b>-c</b>, <b>--configfile</b> <i>filename</i></dt> 
<dd>Read the file <i>filename</i> as a configuration file, in addition to the global configuration file.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Upload regardless of the transfers logged as already completed.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Keep going, skipping packages whose checksums does not match.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Be quiet, i.e., suppress normal output and progress bars.</dd> 
<dt><b>-d</b>, <b>--debug</b> [<i>level</i>]</dt> 
<dd>Enable more verbose output from the <b>ftp</b>, <b>scp</b> and <b>scpb</b> methods. <p>For <b>scp</b> and <b>scpb</b> (since 2.10.2) a <b>-v</b> per <i>level</i> is passed to the <b>scp</b> command.</p> </dd> 
<dt><b>--no</b></dt> 
<dd>Dry run, no files are changed, no upload is attempted, only tell what we would do.</dd> 
<dt><b>--nostats</b></dt> 
<dd>Suppress printing download statistics. <p>Since version 2.10.2.</p> </dd> 
<dt><b>--mta</b> <i>pathname</i></dt> 
<dd>Use <i>pathname</i> as the sendmail compatible MTA. The MTA specified must support the <b>-f</b> option to set the envelope sender address, and the <b>-F</b> option to set the sender's full name. The default is <i>/usr/sbin/sendmail</i>. <p>Since version 2.9.8.</p> </dd> 
<dt><b>--nomail</b></dt> 
<dd>Suppress announcement for this run. You can send it later by just calling dupload again w/o this option. Note that this option is by default implied for all hosts with the <b>dinstall_runs</b> option set to 1.</dd> 
<dt><b>--mailonly</b></dt> 
<dd>Acts as if <b>--no</b> has been specified, but sends the announcements, unconditionally.</dd> 
<dt><b>--noarchive</b></dt> 
<dd>Adds an <b>X-No-Archive: yes</b> header so that the announcement will not be archived. You can use the per-host <b>archive</b> option in the configuration file.</dd> 
<dt><b>--skip-hooks</b> <i>hook</i>[,...]</dt> 
<dd>Skip running the comma-separated list of hooks. The hook names can be the filename or the absolute pathname for the hook command, excluding any argument. This option can be specified multiple times. <p>Since version 2.11.0.</p> </dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Print the &quot;database&quot; as read from the config files and exit. If a host is specified via option <b>--to</b>, only this host's entry is displayed.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints the program usage message and exits.</dd> 
<dt><b>-V</b>, <b>--Version</b></dt> 
<dd>Prints version and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dupload.conf</i></dt> 
 
<dt><i>~/.dupload.conf</i></dt> 
 
<dt><b>--configfile</b> <i>config-file</i></dt> 
<dd>The configuration files are loaded if available in the order listed, overriding previous files.</dd> 
<dt><i>package</i><b>.announce</b></dt> 
 
<dt><i>package</i><b>_</b><i>upstream-version</i><b>.announce</b></dt> 
 
<dt><i>package</i><b>_</b><i>upstream-version</i><b>-</b><i>revision</i><b>.announce</b></dt> 
<dd>If present, they will all be read to prepend to the announcement mail.</dd> 
<dt><i>.changes</i></dt> 
 
<dt><i>.dsc</i></dt> 
 
<dt><i>.orig.tar.*</i></dt> 
 
<dt><i>.debian.tar.*</i></dt> 
 
<dt><i>.diff.*</i></dt> 
 
<dt><i>.deb</i></dt> 
<dd>The <i>.changes</i> file to upload and all of its referenced files.</dd> 
<dt><i>package</i><b>_</b><i>version</i><b>_</b><i>arch</i>.upload</dt> 
<dd>The file where <b>dupload</b> writes the upload log.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DUPLOAD_SKIP_HOOKS</b></dt> 
<dd>A comma-separated list of hooks to skip running. The <b>--skip-hooks</b> option overrides this setting. <p>Since version 2.11.0.</p> </dd>
</dl> <h2>BUGS</h2>
<p><b>dupload</b> is tested on <b>Debian</b> systems only. It should not require too much effort to make it run under others systems, though.</p> <h2>SEE ALSO</h2>
<p><b>dupload.conf</b>(5)</p>
