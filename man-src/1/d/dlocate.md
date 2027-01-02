---
title: "dlocate(1)"
name: "dlocate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlocate/"
description: "dlocate – view debian package information"
---

<p>dlocate – view debian package information</p> <h2>SYNOPSIS</h2>
<pre><code>dlocate [option...] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>dlocate</b> is a fast alternative to dpkg for queries like &quot;dpkg -L&quot; and &quot;dpkg -S&quot;.</p> <h2>COMMANDS</h2>
<dl> 
<dt><i>pattern</i>...</dt> 
<dd>List all records where either the package name or the filename matches <i>pattern</i>. <p>Note that dlocate uses GNU grep, so normal regexp metacharacters need to be taken into account or avoided by using the <b>-F</b> (Fixed String) grep option.</p> <p>For example, to search for &quot;/usr/bin/[&quot;, you might try:</p>  <pre>  dlocate '/usr/bin/\['
    </pre> <p>or</p>  <pre>  dlocate -F '/usr/bin/['
    </pre> </dd> 
<dt><b>-S</b> <i>filename</i>...</dt> 
<dd>List all records where only the filename matches the <i>filename</i> pattern. <p>Note that dlocate uses GNU grep, so normal regexp metacharacters need to be taken into account. Fixed String searches are incompatible with <b>-S</b>.</p> <p>For example, to search for &quot;/usr/bin/[&quot;, you need to type:</p>  <pre>  dlocate  '/usr/bin/\['
    </pre> </dd> 
<dt><b>-l</b> <i>package</i>...</dt> 
<dd>Regexp-enhanced emulation of &quot;dpkg -l&quot;. Shows all packages which match <i>package</i>. <p>Internally this uses grep on a file containing the reformatted output of &quot;dpkg -l&quot; (four fields separated by tabs; status, package-name, installed version, short description) so it will return packages whose version or short description matches, too.</p> <p>Various flavours of regular expression are supported. For example, Extended Regexp:</p>  <pre>  dlocate -l '^..[[:space:]]libc6'
    </pre> <p>or Perl Regexp:</p>  <pre>  dlocate -P -l '^..\slibc6'
    </pre> <p>Both of these will list all the packages whose names start with &quot;libc6&quot;.</p> <p>Note that because of the difference between regular expressions and dpkg's shell-style pattern matching, the output from &quot;dlocate -l&quot; is occasionally different to the output from &quot;dpkg -l&quot;.</p> <p>This is not a bug, regular expressions are far more flexible than shell pattern matching. This is the way dlocate is supposed to run, but it may require some knowledge of regular expressions to get the output you want.</p> </dd> 
<dt><b>-k</b></dt> 
<dd>List package names of installed kernels and all related packages.</dd> 
<dt><b>-K</b></dt> 
<dd>Detailed list of installed kernels and all related packages.</dd> 
<dt><b>-L</b> <i>package</i>...</dt> 
<dd>List all files in <i>package</i>. <p>The output order is preserved from the one used by <b>dpkg-query</b>, which preserves the order from the <b>.deb</b> archive, where symlinks are provided at the end to guarantee they point to already unpacked entries in the filesystem.</p> </dd> 
<dt><b>-s</b> <i>package</i>...</dt> 
<dd>Print status of <i>package</i>.</dd> 
<dt><b>--ls</b> <i>package</i>...</dt> 
<dd>&quot;ls -ldF&quot; of all files in <i>package</i>.</dd> 
<dt><b>--lsconf</b> <i>package</i>...</dt> 
<dd>&quot;ls -ldF&quot; of conffiles in <i>package</i>.</dd> 
<dt><b>--conf</b> <i>package</i>...</dt> 
<dd>List conffiles in <i>package</i>.</dd> 
<dt><b>--du</b> <i>package</i>...</dt> 
<dd>&quot;du -sck&quot; of all files in <i>package</i>.</dd> 
<dt><b>--md5sum</b> <i>package</i>...</dt> 
<dd>List md5sums (if any) of <i>package</i>.</dd> 
<dt><b>--md5check</b> <i>package</i>...</dt> 
<dd>Check md5sums (if any) of <i>package</i>.</dd> 
<dt><b>--man</b> <i>package</i>...</dt> 
<dd>List man pages (if any) in <i>package</i>.</dd> 
<dt><b>--lsman</b> <i>package</i>...</dt> 
<dd>List full path/filenames of man pages (if any) in <i>package</i>.</dd> 
<dt><b>--lsbin</b> <i>package</i>...</dt> 
<dd>List full path/filenames of executable files (if any) in <i>package</i>.</dd> 
<dt><b>--lsdir</b> <i>package</i>...</dt> 
<dd>List only the directories in <i>package</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--filename-only</b></dt> 
<dd>Only output file names when searching for files, not the package name prefix, that is the &quot;<i>package-name</i>: &quot; prefix gets omitted.</dd> 
<dt><b>--package-only</b></dt> 
<dd>Only output package names when searching for files, not the file name suffix, that is the &quot;: <i>filename</i>&quot; suffix gets omitted.</dd> 
<dt><b>-w</b>, <b>--word-regexp</b></dt> 
<dd>Select only those lines containing matches that form whole words. The test is that the matching substring must either be at the beginning of the line, or preceded by a non-word constituent character. Similarly, it must be either at the end of the line or followed by a non-word constituent character. Word-constituent characters are letters, digits, and the underscore.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Ignore case distinctions in the <i>pattern</i>.</dd> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>Interpret <i>pattern</i> as an extended regular expression. This is the default.</dd> 
<dt><b>-F</b>, <b>--fixed-strings</b></dt> 
<dd>Interpret <i>pattern</i> as a list of fixed strings, separated by newlines, any of which is to be matched.</dd> 
<dt><b>-G</b>, <b>--basic-regexp</b></dt> 
<dd>Interpret <i>pattern</i> as a basic regular expression.</dd> 
<dt><b>-P</b>, <b>--perl-regexp</b></dt> 
<dd>Interpret <i>pattern</i> as a Perl regular expression. This is considered to be highly experimental within GNU grep and may warn of unimplemented features.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display dlocate's version number and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b>, <b>--debug</b></dt> 
<dd>Produce verbose debugging output.</dd> 
<dt><b>-c</b>, <b>--columns</b>[<b>=</b><i>columns</i>]</dt> 
<dd>Set <i>columns</i> width to override the <b>dlocate</b> default of using the entire terminal line width. Any value for <i>columns</i> less than 80 will be increased to 80.</dd> 
<dt><b>-C</b>, <b>--color</b></dt> 
<dd>Colorize <b>-l</b> or <b>-s</b> output (requires supercat to be installed).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/default/dlocate</i></dt> 
<dd>Configuration file with default options. Currently the only option is to enable/disable gzip compression of <i>/var/lib/dlocate/dlocatedb</i>.</dd> 
<dt><i>/var/lib/dlocate/dlocatedb</i></dt> 
<dd>Plain text listing of all files belonging to all packages (optionally compressed).</dd> 
<dt><i>/var/lib/dlocate/dpkg-list</i></dt> 
<dd>Listing of all packages known to dpkg. <p>See <b>update-dlocatedb</b>(8) for details.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>To find which package &quot;/usr/bin/[&quot; belongs to:</p>

<pre>  dlocate '/usr/bin/\['
</pre>
<p>To view all man pages contained within the dpkg package:</p>

<pre>  man $(dlocate -man dpkg)
</pre>
<p>To purge kernel version 2.6.28.7 and all related module packages:</p>

<pre>  dlocate -k | grep -- -2.6.28.7 | xargs apt-get purge
</pre>
<p>To check the md5sums of the dlocate package:</p>

<pre>  dlocate --md5check dlocate
</pre>
<p>To use dpkg-repack to make a backup copy of all installed mythtv packages just before upgrading them:</p>

<pre>  dlocate -l mythtv | awk '/^.i/ {print $2}' | xargs dpkg-repack
  # dlocate -l mythtv | awk '/^.i/ {print $2}' | xargs dpkg-repack
  dpkg-deb: building package `libmythtv-perl' in `./libmythtv-perl_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv' in `./mythtv_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-backend' in `./mythtv-backend_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-common' in `./mythtv-common_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-database' in `./mythtv-database_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-doc' in `./mythtv-doc_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-frontend' in `./mythtv-frontend_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-perl' in `./mythtv-perl_0.21.svn20090414-0.0_amd64.deb'.
  dpkg-deb: building package `mythtv-status' in `./mythtv-status_0.9.0-5_amd64.deb'.
  dpkg-deb: building package `mythtv-themes' in `./mythtv-themes_0.21-0.0_amd64.deb'.
  dpkg-deb: building package `mythtvfs' in `./mythtvfs_0.5.2-2_amd64.deb'.
  dpkg-deb: building package `python-mythtv' in `./python-mythtv_0.21.svn20090414-0.0_amd64.deb'.
</pre> <h2>NOTES</h2>
<p><b>dlocate</b> does not update its databases (see FILES section) automatically after new or upgraded packages have been installed with <b>dpkg</b> or <b>apt-get</b> etc.</p>
<p>A daily cron job is run to perform the update. Or the root user can run <b>update-dlocatedb</b> at any time to force an update.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>Sets the number of columns <b>dlocate</b> should use when displaying formatted text. Currently only used by <b>-l</b>. Values lower than 80 are increased to 80.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b>update-dlocatedb</b>(8), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-grep-dctrl/">grep-dctrl</a></b>(1).</p>
