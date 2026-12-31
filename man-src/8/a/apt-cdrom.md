---
title: "apt-cdrom(8)"
name: "apt-cdrom"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-cdrom/"
description: "apt-cdrom – APT CD-ROM management utility"
---

<p>apt-cdrom – APT CD-ROM management utility</p> <h2>SYNOPSIS</h2>
<pre><code>apt-cdrom [-rmfan] [-d=cdrom_mount_point] [-o=config_string] [-c=config_file] {add | ident | {-v | --version} | {-h | --help}}</code></pre><h2>DESCRIPTION</h2>
<p><b>apt-cdrom</b> is used to add a new CD-ROM to APT's list of available sources. <b>apt-cdrom</b> takes care of determining the structure of the disc as well as correcting for several possible mis-burns and verifying the index files.</p>
<p>It is necessary to use <b>apt-cdrom</b> to add CDs to the APT system; it cannot be done by hand. Furthermore each disc in a multi-CD set must be inserted and scanned separately to account for possible mis-burns.</p>
<p>Unless the <b>-h</b>, or <b>--help</b> option is given, one of the commands below must be present.</p>
<p><b>add</b></p>
<p>add is used to add a new disc to the source list. It will unmount the CD-ROM device, prompt for a disc to be inserted and then proceed to scan it and copy the index files. If the disc does not have a proper .disk directory you will be prompted for a descriptive title.</p><p>APT uses a CD-ROM ID to track which disc is currently in the drive and maintains a database of these IDs in /var/lib/apt/cdroms.list</p> <p><b>ident</b></p>
<p>A debugging tool to report the identity of the current disc as well as the stored file name</p> <h2>OPTIONS</h2>
<p>All command line options may be set using the configuration file, the descriptions indicate the configuration option to set. For boolean options you can override the config file by using something like <b>-f-</b>,<b>--no-f</b>, <b>-f=no</b> or several other variations.</p>
<p><b>--no-auto-detect</b>, <b>--cdrom</b></p>
<p>Do not try to auto-detect the CD-ROM path. Usually combined with the <b>--cdrom</b> option. Configuration Item: Acquire::cdrom::AutoDetect.</p>
<p><b>-d</b>, <b>--cdrom</b></p>
<p>Mount point; specify the location to mount the CD-ROM. This mount point must be listed in /etc/fstab and properly configured. Configuration Item: Acquire::cdrom::mount.</p>
<p><b>-r</b>, <b>--rename</b></p>
<p>Rename a disc; change the label of a disc or override the disc's given label. This option will cause <b>apt-cdrom</b> to prompt for a new label. Configuration Item: APT::CDROM::Rename.</p>
<p><b>-m</b>, <b>--no-mount</b></p>
<p>No mounting; prevent <b>apt-cdrom</b> from mounting and unmounting the mount point. Configuration Item: APT::CDROM::NoMount.</p>
<p><b>-f</b>, <b>--fast</b></p>
<p>Fast Copy; Assume the package files are valid and do not check every package. This option should be used only if <b>apt-cdrom</b> has been run on this disc before and did not detect any errors. Configuration Item: APT::CDROM::Fast.</p>
<p><b>-a</b>, <b>--thorough</b></p>
<p>Thorough Package Scan; This option may be needed with some old Debian 1.1/1.2 discs that have Package files in strange places. It takes much longer to scan the CD but will pick them all up.</p>
<p><b>-n</b>, <b>--just-print</b>, <b>--recon</b>, <b>--no-act</b></p>
<p>No Changes; Do not change the <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) file and do not write index files. Everything is still checked however. Configuration Item: APT::CDROM::NoAct.</p>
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
<p><b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5)</p> <h2>DIAGNOSTICS</h2>
<p><b>apt-cdrom</b> returns zero on normal operation, decimal 100 on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
