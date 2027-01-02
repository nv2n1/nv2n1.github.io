---
title: "debsums(1)"
name: "debsums"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsums/"
description: "debsums – check the MD5 sums of installed Debian packages"
---

<p>debsums – check the MD5 sums of installed Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code>debsums [options] [package|deb] ...</code></pre><h2>DESCRIPTION</h2>
<p>Verify installed Debian package files against MD5 checksum lists from /var/lib/dpkg/info/*.md5sums.</p>
<p><b>debsums</b> can generate checksum lists from deb archives for packages that don't include one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Also check configuration files (normally excluded).</dd> 
<dt><b>-e</b>, <b>--config</b></dt> 
<dd><b>Only</b> check configuration files.</dd> 
<dt><b>-c</b>, <b>--changed</b></dt> 
<dd>Report changed file list to stdout (implies <b>-s</b>).</dd> 
<dt><b>-l</b>, <b>--list-missing</b></dt> 
<dd>List packages (or debs) which don't have an MD5 sums file.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Only report errors.</dd> 
<dt><b>-m</b>, <b>--md5sums</b>=<i>file</i></dt> 
<dd>Read list of deb checksums from <i>file</i>.</dd> 
<dt><b>-r</b>, <b>--root</b>=<i>dir</i></dt> 
<dd>Root directory to check (default /).</dd> 
<dt><b>-d</b>, <b>--admindir</b>=<i>dir</i></dt> 
<dd>dpkg admin directory (default /var/lib/dpkg).</dd> 
<dt><b>-p</b>, <b>--deb-path</b>=<i>dir</i>[:<i>dir</i>...]</dt> 
<dd>Directories in which to look for debs derived from the package name (default is the current directory).</dd>
<dd>A useful value is /var/cache/apt/archives when using <b>apt-get autoclean</b> or not clearing the cache at all. The command:</dd><dd>apt-get --reinstall -d install `debsums -l`</dd>
<dd>may be used to populate the cache with any debs not already in the cache.</dd> 
 
<dd><b>Note:</b> This doesn't work for CD-ROM and other local sources as packages are not copied to /var/cache. Simple <b>file</b> sources (all debs in a single directory) should be added to the <b>-p</b> list.</dd></dl>
<dl> 
<dt><b>-g</b>, <b>--generate</b>=[<b>missing</b>|<b>all</b>][,<b>nocheck</b>]</dt> 
<dd>Generate MD5 sums from deb contents. If the argument is a package name rather than a deb archive, the program will look for a deb named <i>package</i>_<i>version</i>_<i>arch</i>.deb in the directories given by the <b>-p</b> option.</dd>
</dl> <dl> 
<dt><b>missing</b></dt> 
<dd>Generate MD5 sums from the deb for packages which don't provide one.</dd> 
<dt><b>all</b></dt> 
<dd>Ignore the on disk sums and use the one supplied in the deb, or generated from it if none exists.</dd> 
<dt><b>nocheck</b></dt> 
<dd>The extracted/generated sums are not checked against the installed package.</dd>
<dd>For backward compatibility, the short option <b>-g</b> is equivalent to <b>--generate=missing</b>.</dd></dl>
<dl> 
<dt><b>--no-locale-purge</b></dt> 
<dd>Report missing locale files even if localepurge is configured.</dd> 
<dt><b>--no-prelink</b></dt> 
<dd>Report changed ELF files even if prelink is configured.</dd> 
<dt><b>--ignore-permissions</b></dt> 
<dd>Treat permission errors as warnings when running as non-root.</dd> 
<dt><b>--ignore-obsolete</b></dt> 
<dd>Ignore obsolete conffiles.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print help and version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>debsums</b> returns <b>0</b> on success, or a combination* of the following values on error:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>A specified package or archive name was not installed, invalid or the installed version did not match the given archive.</dd> 
<dt><b>2</b></dt> 
<dd>Changed or missing package files, or checksum mismatch on an archive.</dd> 
<dt><b>255</b></dt> 
<dd>Invalid option.</dd>
</dl>
<p>*If both of the first two conditions are true, the exit status will be <b>3</b>.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>debsums foo bar</dt> 
<dd>Check the sums for installed packages <b>foo</b> and <b>bar</b>.</dd> 
<dt>debsums foo.deb bar.deb</dt> 
<dd>As above, using checksums from (or generated from) the archives.</dd> 
<dt>debsums -l</dt> 
<dd>List installed packages with no checksums.</dd> 
<dt>debsums -ca</dt> 
<dd>List changed package files from all installed packages with checksums.</dd> 
<dt>debsums -ce</dt> 
<dd>List changed configuration files.</dd> 
<dt>debsums -cagp /var/cache/apt/archives</dt> 
<dd>As above, using sums from cached debs where available.</dd> 
<dt>apt-get install --reinstall $(dpkg -S $(debsums -c) | cut -d : -f 1 | sort -u)</dt> 
<dd>Reinstalls packages with changed files.</dd>
</dl> <h2>RESULTS</h2>
<dl> 
<dt>OK</dt> 
<dd>The file's MD5 sum is good.</dd> 
<dt>FAILED</dt> 
<dd>The file's MD5 sum does not match.</dd> 
<dt>REPLACED</dt> 
<dd>The file has been replaced by a file from a different package.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1),</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Directory for extracting information and contents from package archives (/tmp by default).</dd>
</dl> <h2>CAVEATS</h2>
<p>While in general the program may be run as a normal user, some packages contain files which are not globally readable so cannot be checked. Privileges are of course also required when generating sums with the <b>keep</b> option set.</p>
<p>Files which have been replaced by another package may be erroneously reported as changed.</p>
<p><b>debsums</b> is intended primarily as a way of determining what installed files have been locally modified by the administrator or damaged by media errors and is of limited use as a security tool.</p>
<p>If you are looking for an integrity checker that can run from safe media, do integrity checks on checksum databases and can be easily configured to run periodically to warn the admin of changes see other tools such as: <b>aide</b>, <b>integrit</b>, <b>samhain</b>, or <b>tripwire</b>.</p> <h2>AUTHOR</h2>
<p>Written by Brendan O'Dea &lt;bod@debian.org&gt;. <br/> Based on a program by Christoph Lameter &lt;clameter@debian.org&gt; and Petr Cech &lt;cech@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 Brendan O'Dea &lt;bod@debian.org&gt; <br/> This is free software, licensed under the terms of the GNU General Public License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
