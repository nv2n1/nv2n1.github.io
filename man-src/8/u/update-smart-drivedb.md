---
title: "update-smart-drivedb(8)"
name: "update-smart-drivedb"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-smart-drivedb/"
description: "update-smart-drivedb – update smartmontools drive database"
---

<p>update-smart-drivedb – update smartmontools drive database</p>
 <h2>SYNOPSIS</h2>
<pre><code>update-smart-drivedb [OPTIONS] [DESTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>[This man page is generated for the Linux version of smartmontools. It does not contain info specific to other platforms.]</p>
<p><b>update-smart-drivedb</b> updates <b>/var/lib/smartmontools/drivedb/drivedb.h</b> or <i>DESTFILE</i> from branches/RELEASE_7_5_DRIVEDB of smartmontools SVN repository.</p>
<p>The tools used for downloading are either <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), or <b><a href="/docs/linux/man/1-svn/">svn</a></b>(1).</p>
<p>The downloaded file is verified with OpenPGP/GPG key ID 721042C5. The public key block is included in the script.</p>
<p>The old file is kept if the downloaded file is identical (ignoring the differences in Id string) otherwise it is moved to <b>drivedb.h.old</b>.</p>
<p>The old file is also kept if the downloaded file reports an older version on the same branch. This could be overridden with the '--force' option. If the branch version differs, the file is always updated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s SMARTCTL, --smartctl SMARTCTL</b></dt> 
<dd>Use the <b><a href="/docs/linux/man/8-smartctl/">smartctl</a></b>(8) executable at path SMARTCTL for drive database syntax check. The form '-s -' disables the syntax check. The default is <b>/usr/sbin/smartctl</b>.</dd> 
<dt><b>-t [DIR/]TOOL, --tool [DIR/]TOOL</b></dt> 
<dd>Use TOOL for download. TOOL is one of: <i>curl wget lynx</i> <i>svn</i>. The default is the first one found in PATH. If a DIR is also specified, the plain TOOL name must begin with any of the above names.</dd> 
<dt><b>-u LOCATION, --url-of LOCATION</b></dt> 
<dd>Use URL of LOCATION for download. LOCATION is one of: <br/> <i>github</i> (GitHub mirror of SVN repository), <br/> <i>sf</i> (Sourceforge code browser), <br/> <i>svn</i> (SVN repository), <br/> <i>svni</i> (SVN repository via HTTP instead of HTTPS), <br/> <i>trac</i> (Trac code browser). <br/> The default is <i>svn</i>.</dd> 
<dt><b>--url URL</b></dt> 
<dd>Download from URL. A valid OpenPGP/GPG signature with '.raw.asc' extension must also exist unless '--no-verify' is also specified.</dd> 
<dt><b>--file FILE</b></dt> 
<dd>Copy from local FILE. A valid OpenPGP/GPG signature 'FILE.raw.asc' must also exist unless '--no-verify' is also specified.</dd> 
<dt><b>--install</b></dt> 
<dd>Copy from originally installed drive database file. This is the same as: <br/> '--no-verify --file /usr/share/smartmontools/drivedb.h'</dd> 
<dt><b>--trunk</b></dt> 
<dd>Download from SVN trunk. This requires '--no-verify' because the trunk versions are not signed.</dd> 
<dt><b>--branch X.Y</b></dt> 
<dd>Download from branches/RELEASE_<b>X</b>_<b>Y</b>_DRIVEDB. This also selects the OpenPGP/GPG key for older branches (5.40 to 6.6: Key ID DFD22559).</dd> 
<dt><b>--cacert FILE</b></dt> 
<dd>Use CA certificates from FILE to verify the peer.</dd> 
<dt><b>--capath DIR</b></dt> 
<dd>Use CA certificate files from DIR to verify the peer.</dd> 
<dt><b>--insecure</b></dt> 
<dd>Don't abort download if certificate verification fails. This option is also required if a HTTP URL is selected with '-u' option.</dd> 
<dt><b>--no-verify</b></dt> 
<dd>Don't verify signature with GnuPG.</dd> 
<dt><b>--force</b></dt> 
<dd>Allow downgrades. By default, the database is not replaced with an older version of the same branch.</dd> 
<dt><b>--export-key</b></dt> 
<dd>Print the OpenPGP/GPG public key block.</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Print download commands only.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress info messages.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help text.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Regular update:</p>
<pre># update-smart-drivedb
/var/lib/smartmontools/drivedb/drivedb.h 7.2/5225 updated to 7.2/5237
</pre>
<p>Revert to previous version:</p>
<pre># update-smart-drivedb --force \
  --file /var/lib/smartmontools/drivedb/drivedb.h.old
/var/lib/smartmontools/drivedb/drivedb.h 7.2/5237 downgraded to 7.2/5225
</pre>
<p>Download the database from SVN trunk to current directory:</p>
<pre>$ update-smart-drivedb --trunk --no-verify -s - -u trac drivedb-trunk.h
drivedb-trunk.h 7.3/5254 newly installed (NOT VERIFIED)
</pre>
 <h2>EXIT STATUS</h2>
<p>The exit status is 0 if the database has been successfully updated or is already up to date. If an error occurs the exit status is 1.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/sbin/update-smart-drivedb</b></dt> 
<dd>full path of this script.</dd> 
<dt><b>/usr/sbin/smartctl</b></dt> 
<dd>used to check syntax of new drive database.</dd> 
<dt><b>/usr/share/smartmontools/drivedb.h</b></dt> 
<dd>originally installed drive database.</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h</b></dt> 
<dd>current drive database.</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h.raw</b></dt> 
<dd>current drive database with unexpanded SVN Id string.</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h.raw.asc</b></dt> 
<dd>signature file.</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h.*old*</b></dt> 
<dd>previous files.</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h.*error*</b></dt> 
<dd>new files if rejected due to errors.</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h.lastcheck</b></dt> 
<dd>empty file created if downloaded file was identical.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>Christian Franke</b>. <br/> This manual page was originally written by <b>Hannes von Haugwitz &lt;hannes@vonhaugwitz.com&gt;</b>.</p>
 <h2>REPORTING BUGS</h2>
<p>To submit a bug report, create a ticket in smartmontools wiki: <br/> &lt;<b>https://www.smartmontools.org/</b>&gt;. <br/> Alternatively send the info to the smartmontools support mailing list: <br/> &lt;<b>https://listi.jpberlin.de/mailman/listinfo/smartmontools-support</b><b>&gt;.</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-smartctl/">smartctl</a></b>(8), <b><a href="/docs/linux/man/8-smartd/">smartd</a></b>(8).</p>
 <h2>PACKAGE VERSION</h2>
<p>smartmontools-7.5 2025-04-30 r5714 <br/> $Id: update-smart-drivedb.8.in 5605 2024-03-29 17:12:50Z chrfranke $</p>
