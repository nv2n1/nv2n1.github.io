---
title: "uscan(1)"
name: "uscan"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uscan/"
description: "uscan – scan/watch upstream sources for new releases of software"
---

<p>uscan – scan/watch upstream sources for new releases of software</p> <h2>SYNOPSIS</h2>
<pre><code>uscan [options] [path]</code></pre><h2>DESCRIPTION</h2>
<p>For basic usage, <b>uscan</b> is executed without any arguments from the root of the Debianized source tree where you see the <i>debian/</i> directory, or a directory containing multiple source trees.</p>
<p>Unless --watchfile is given, <b>uscan</b> looks recursively for valid source trees starting from the current directory (see the below section &quot;Directory name checking&quot; for details).</p>
<p>For each valid source tree found, typically the following happens:</p>
<ul> <li><b>uscan</b> reads the first entry in <i>debian/changelog</i> to determine the source package name <i>&lt;spkg&gt;</i> and the last upstream version.</li> <li><b>uscan</b> process the watch lines <i>debian/watch</i> from the top to the bottom in a single pass.</li>
</ul> <ul> <li><b>uscan</b> downloads a web page from the specified <i>URL</i> in <i>debian/watch</i>.</li> <li><b>uscan</b> extracts hrefs pointing to the upstream tarball(s) from the web page using the specified <i>matching-pattern</i> in <i>debian/watch</i>.</li> <li><b>uscan</b> downloads the upstream tarball with the highest version newer than the last upstream version.</li> <li><b>uscan</b> saves the downloaded tarball to the parent <b>../</b> directory: <i>../&lt;upkg&gt;-&lt;uversion&gt;.tar.gz</i></li> <li><b>uscan</b> invokes <b>mk-origtargz</b> to create the source tarball: <i>../&lt;spkg&gt;_&lt;oversion&gt;.orig.tar.gz</i></li>
</ul> <dl> 
<dt>•</dt> 
<dd>For a multiple upstream tarball (MUT) package, the secondary upstream tarball will instead be named <i>../&lt;spkg&gt;_&lt;oversion&gt;.orig-&lt;component&gt;.tar.gz</i>.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Repeat until all lines in <i>debian/watch</i> are processed.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>If requested, <b>uscan</b> invokes an update script. This may be <b>uupdate</b> to create the Debianized source tree <i>../&lt;spkg&gt;-&lt;oversion&gt;/*</i> or a custom script.</dd>
</dl>
<p>Please note the following.</p>
<ul> <li>For simplicity, the compression method used in examples is <b>gzip</b> with <b>.gz</b> suffix. Other methods such as <b>xz</b>, <b>bzip2</b>, and <b>lzma</b> with corresponding <b>xz</b>, <b>bz2</b> and <b>lzma</b> suffixes may also be used.</li> <li>Since version 4 of debian/watch, <b>uscan</b> enables handling of multiple upstream tarball (MUT) packages but this is a rare case for Debian packaging. For a single upstream tarball package, there is only one watch line and no <i>../&lt;spkg&gt;_&lt;oversion&gt;.orig-&lt;component&gt;.tar.gz</i>.</li> <li><b>uscan</b> with the <b>--verbose</b> option produces a human readable report of <b>uscan</b>'s execution.</li> <li><b>uscan</b> with the <b>--debug</b> option produces a human readable report of <b>uscan</b>'s execution including internal variable states.</li> <li><b>uscan</b> with the <b>--extra-debug</b> option produces a human readable report of <b>uscan</b>'s execution including internal variable states and remote content during &quot;search&quot; step.</li> <li><b>uscan</b> with the <b>--dehs</b> option produces an upstream package status report in XML format for other programs such as the Debian External Health System.</li> <li>The primary objective of <b>uscan</b> is to help identify if the latest version upstream tarball is used or not; and to download the latest upstream tarball. The ordering of versions is decided by <b>dpkg --compare-versions</b>.</li> <li><b>uscan</b> with the <b>--safe</b> option limits the functionality of <b>uscan</b> to its primary objective. Both the repacking of downloaded files and updating of the source tree are skipped to avoid running unsafe scripts. This also changes the default to <b>--no-download</b> and <b>--skip-signature</b>.</li>
</ul> <h2>FORMAT OF THE WATCH FILE</h2>
<p>The current debian/watch format is described in <b>debian-watch</b>(5) manpage. Old formats <i>(version 1 to 4)</i> are described in <b>debian-watch-4</b>(5) manpage.</p>
<p>To convert a version &lt;= 4 file into the last version, simply use:</p>

<pre>  uscan --update-watchfile
</pre>
<p>and then check the result.</p> <h2>COPYRIGHT FILE EXAMPLES</h2>
<p>Here is an example for the <i>debian/copyright</i> file which initiates automatic repackaging of the upstream tarball into <i>&lt;spkg&gt;_&lt;oversion&gt;.orig.tar.gz</i> (In <i>debian/copyright</i>, the <b>Files-Excluded</b> and <b>Files-Excluded-</b><i>component</i> stanzas are a part of the first paragraph and there is a blank line before the following paragraphs which contain <b>Files</b> and other stanzas.):</p>

<pre>  Format: http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
  Files-Excluded: exclude-this
   exclude-dir
   */exclude-dir
   .*
   */js/jquery.js
  Files: *
  Copyright: ...
  ...
</pre>
<p>Here is another example for the <i>debian/copyright</i> file which initiates automatic repackaging of the multiple upstream tarballs into <i>&lt;spkg&gt;_&lt;oversion&gt;.orig.tar.gz</i> and <i>&lt;spkg&gt;_&lt;oversion&gt;.orig-bar.tar.gz</i>:</p>

<pre>  Format: http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
  Files-Excluded: exclude-this
   exclude-dir
   */exclude-dir
   .*
   */js/jquery.js
  Files-Excluded-bar: exclude-this
   exclude-dir
   */exclude-dir
   .*
   */js/jquery.js
  Files: *
  Copyright: ...
  ...
</pre>
<p>The <i>debian/copyright</i> file may also contain <b>Files-Included</b> and <b>Files-Included-</b><i>component</i> stanzas which include files that were previously excluded. This is useful to exclude most but not all files in a directory:</p>

<pre>  Format: http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
  Files-Excluded: vendor-dir
  Files-Included:
   vendor-dir/directory/to/keep
   vendor-dir/*/file-to-keep
  Files: *
  Copyright: ...
  ...
</pre>
<p>See <b>mk-origtargz</b>(1).</p> <h2>KEYRING FILE EXAMPLES</h2>
<p>Let's assume that the upstream &quot;<b>uscan test key (no secret)</b> <b>&lt;none@debian.org&gt;</b>&quot; signs its package with a secret OpenPGP key and publishes the corresponding public OpenPGP key. This public OpenPGP key can be identified in 3 ways using the hexadecimal form.</p>
<ul> <li>The fingerprint as the 20 byte data calculated from the public OpenPGP key. E. g., '<b>CF21 8F0E 7EAB F584 B7E2 0402 C77E 2D68 7254 3FAF</b>'</li> <li>The long keyid as the last 8 byte data of the fingerprint. E. g., '<b>C77E2D6872543FAF</b>'</li> <li>The short keyid is the last 4 byte data of the fingerprint. E. g., '<b>72543FAF</b>'</li>
</ul>
<p>Considering the existence of the collision attack on the short keyid, the use of the long keyid is recommended for receiving keys from the public key servers. You must verify the downloaded OpenPGP key using its full fingerprint value which you know is the trusted one.</p>
<p>The armored keyring file <i>debian/upstream/signing-key.asc</i> can be created by using the <b>gpg</b> command as follows.</p>

<pre>  $ gpg --recv-keys &quot;C77E2D6872543FAF&quot;
  ...
  $ gpg --finger &quot;C77E2D6872543FAF&quot;
  pub   4096R/72543FAF 2015-09-02
        Key fingerprint = CF21 8F0E 7EAB F584 B7E2  0402 C77E 2D68 7254 3FAF
  uid                  uscan test key (no secret) &lt;none@debian.org&gt;
  sub   4096R/52C6ED39 2015-09-02
  $ cd path/to/&lt;upkg&gt;-&lt;uversion&gt;
  $ mkdir -p debian/upstream
  $ gpg --export --export-options export-minimal --armor \
        'CF21 8F0E 7EAB F584 B7E2  0402 C77E 2D68 7254 3FAF' \
        &gt;debian/upstream/signing-key.asc
</pre>
<p>The binary keyring files, <i>debian/upstream/signing-key.pgp</i> and <i>debian/upstream-signing-key.pgp</i>, are still supported but deprecated.</p>
<p>If a group of developers sign the package, you need to list fingerprints of all of them in the argument for <b>gpg --export ...</b> to make the keyring to contain all OpenPGP keys of them.</p>
<p>Sometimes you may wonder who made a signature file. You can get the public keyid used to create the detached signature file <i>foo-2.0.tar.gz.asc</i> by running <b>gpg</b> as:</p>

<pre>  $ gpg -vv foo-2.0.tar.gz.asc
  gpg: armor: BEGIN PGP SIGNATURE
  gpg: armor header: Version: GnuPG v1
  :signature packet: algo 1, keyid C77E2D6872543FAF
        version 4, created 1445177469, md5len 0, sigclass 0x00
        digest algo 2, begin of digest 7a c7
        hashed subpkt 2 len 4 (sig created 2015-10-18)
        subpkt 16 len 8 (issuer key ID C77E2D6872543FAF)
        data: [4091 bits]
  gpg: assuming signed data in `foo-2.0.tar.gz'
  gpg: Signature made Sun 18 Oct 2015 11:11:09 PM JST using RSA key ID 72543FAF
  ...
</pre> <h2>COMMANDLINE OPTIONS</h2>
<p>For the basic usage, <b>uscan</b> does not require to set these options.</p>
<dl> 
<dt><b>--conffile</b>, <b>--conf-file</b></dt> 
<dd>Add or replace default configuration files (&quot;/etc/devscripts.conf&quot; and &quot;~/.devscripts&quot;). This can only be used as the first option given on the command-line.</dd>
</dl> <dl> 
<dt>replace:</dt> 
<dd> <pre>  uscan --conf-file test.conf --verbose
    </pre> </dd> 
<dt>add:</dt> 
<dd> <pre>  uscan --conf-file +test.conf --verbose
    </pre> <p>If one <b>--conf-file</b> has no &quot;+&quot;, default configuration files are ignored.</p> </dd>
</dl> 
<dl> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Don't read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>--no-verbose</b></dt> 
<dd>Don't report verbose information. (default)</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Report verbose information.</dd> 
<dt><b>--debug</b>, <b>-vv</b></dt> 
<dd>Report verbose information and some internal state values.</dd> 
<dt><b>--extra-debug</b>, <b>-vvv</b></dt> 
<dd>Report verbose information including the downloaded web pages as processed to STDERR for debugging.</dd> 
<dt><b>--dehs</b></dt> 
<dd>Send DEHS style output (XML-type) to STDOUT, while send all other uscan output to STDERR.</dd> 
<dt><b>--no-dehs</b></dt> 
<dd>Use only traditional uscan output format. (default)</dd> 
<dt><b>--download</b>, <b>-d</b></dt> 
<dd>Download the new upstream release. (default)</dd> 
<dt><b>--force-download</b>, <b>-dd</b></dt> 
<dd>Download the new upstream release even if up-to-date. (may not overwrite the local file)</dd> 
<dt><b>--overwrite-download</b>, <b>-ddd</b></dt> 
<dd>Download the new upstream release even if up-to-date. (may overwrite the local file)</dd> 
<dt><b>--no-download</b>, <b>--nodownload</b></dt> 
<dd>Don't download and report information. <p>Previously downloaded tarballs may be used.</p> <p>Change default to <b>--skip-signature</b>.</p> </dd> 
<dt><b>--signature</b></dt> 
<dd>Download signature. (default)</dd> 
<dt><b>--no-signature</b></dt> 
<dd>Don't download signature but verify if already downloaded.</dd> 
<dt><b>--skip-signature</b></dt> 
<dd>Don't bother download signature nor verifying signature.</dd> 
<dt><b>--safe</b>, <b>--report</b></dt> 
<dd>Avoid running unsafe scripts by skipping both the repacking of the downloaded package and the updating of the new source tree. <p>Change default to <b>--no-download</b> and <b>--skip-signature</b>.</p> <p>When the objective of running <b>uscan</b> is to gather the upstream package status under the security conscious environment, please make sure to use this option.</p> </dd> 
<dt><b>--report-status</b></dt> 
<dd>This is equivalent of setting &quot;<b>--verbose --safe</b>&quot;.</dd> 
<dt><b>--download-version</b> <i>version</i></dt> 
<dd>Specify the <i>version</i> which the upstream release must match in order to be considered, rather than using the release with the highest version. (a best effort feature)</dd> 
<dt><b>--download-debversion</b> <i>version</i></dt> 
<dd>Specify the Debian package version to download the corresponding upstream release version. The <b>dversionmangle</b> and <b>uversionmangle</b> rules are considered. (a best effort feature)</dd> 
<dt><b>--download-current-version</b></dt> 
<dd>Download the currently packaged version. (a best effort feature)</dd> 
<dt><b>--check-dirname-level</b> <i>N</i></dt> 
<dd>See the below section &quot;Directory name checking&quot; for an explanation of this option.</dd> 
<dt><b>--check-dirname-regex</b> <i>regex</i></dt> 
<dd>See the below section &quot;Directory name checking&quot; for an explanation of this option.</dd> 
<dt><b>--destdir</b> <i>path</i> Normally, <b>uscan</b> changes its internal current directory to the package's source directory where the <i>debian/</i> is located. Then the destination directory for the downloaded tarball and other files is set to the parent directory <i>../</i> from this internal current directory.</dt> 
<dd>This default destination directory can be overridden by setting <b>--destdir</b> option to a particular <i>path</i>. If this <i>path</i> is a relative path, the destination directory is determined in relative to the internal current directory of <b>uscan</b> execution. If this <i>path</i> is a absolute path, the destination directory is set to <i>path</i> irrespective of the internal current directory of <b>uscan</b> execution. <p>The above is true not only for the simple <b>uscan</b> run in the single source tree but also for the advanced scanning <b>uscan</b> run with subdirectories holding multiple source trees.</p> <p>One exception is when <b>--watchfile</b> and <b>--package</b> are used together. For this case, the internal current directory of <b>uscan</b> execution and the default destination directory are set to the current directory <i>.</i> where <b>uscan</b> is started. The default destination directory can be overridden by setting <b>--destdir</b> option as well.</p> </dd> 
<dt><b>--package</b> <i>package</i></dt> 
<dd>Specify the name of the package to check for rather than examining <i>debian/changelog</i>; this requires the <b>--upstream-version</b> (unless a version is specified in the <i>watch</i> file) and <b>--watchfile</b> options as well. Furthermore, no directory scanning will be done and nothing will be downloaded. This option automatically sets <b>--no-download</b> and <b>--skip-signature</b>; and probably most useful in conjunction with the DEHS system (and <b>--dehs</b>).</dd> 
<dt><b>--upstream-version</b> <i>upstream-version</i></dt> 
<dd>Specify the current upstream version rather than examine <i>debian/watch</i> or <i>debian/changelog</i> to determine it. This is ignored if a directory scan is being performed and more than one <i>debian/watch</i> file is found.</dd> 
<dt><b>--vcs-export-uncompressed</b></dt> 
<dd>Disable compression of tarballs exported from a version control system (Git or Subversion). This takes more space, but saves time if <b>mk-origtargz</b> must repack the tarball to exclude files. It forces repacking of all exported tarballs.</dd> 
<dt><b>--watchfile</b> <i>watchfile</i></dt> 
<dd>Specify the <i>watchfile</i> rather than perform a directory scan to determine it. If this option is used without <b>--package</b>, then <b>uscan</b> must be called from within the Debian package source tree (so that <i>debian/changelog</i> can be found simply by stepping up through the tree). <p>One exception is when <b>--watchfile</b> and <b>--package</b> are used together. <b>uscan</b> can be called from anywhare and the internal current directory of <b>uscan</b> execution and the default destination directory are set to the current directory <i>.</i> where <b>uscan</b> is started.</p> <p>See more in the <b>--destdir</b> explanation.</p> </dd> 
<dt><b>--bare</b></dt> 
<dd>Disable all site specific special case codes to perform URL redirections and page content alterations.</dd> 
<dt><b>--http-header</b></dt> 
<dd>Add specified header in HTTP requests for matching url. This option can be used more than one time, values must be in the form &quot;baseUrl@Name=value. Example:  <pre>  uscan --http-header https://example.org@My-Token=qwertyuiop
    </pre> <p>Security:</p> </dd>
</dl> <dl> 
<dt>The given <i>baseUrl</i> must exactly match the base url before '/'. Examples:</dt> 
<dd> <pre>  |        --http-header value         |           Good for          | Never used |
  +------------------------------------+-----------------------------+------------+
  | https://example.org.com@Hdr=Value  | https://example.org.com/... |            |
  | https://example.org.com/@Hdr=Value |                             |     X      |
  | https://e.com:1879@Hdr=Value       | https://e.com:1879/...      |            |
  | https://e.com:1879/dir@Hdr=Value   | https://e.com:1879/dir/...  |            |
  | https://e.com:1879/dir/@Hdr=Value  |                             |     X      |
    </pre> </dd> 
<dt>It is strongly recommended to not use this feature to pass a secret token over unciphered connection <i>(http://)</i></dt> 
 
<dt>You can use &quot;USCAN_HTTP_HEADER&quot; variable (in &quot;~/.devscripts&quot;) to hide secret token from scripts</dt> 

</dl> 
<dl> 
<dt><b>--no-exclusion</b></dt> 
<dd>Don't automatically exclude files mentioned in <i>debian/copyright</i> field <b>Files-Excluded</b>.</dd> 
<dt><b>--no-symlink</b></dt> 
<dd>Don't rename nor repack upstream tarball.</dd> 
<dt><b>--timeout</b> <i>N</i></dt> 
<dd>Set timeout to <i>N</i> seconds (default 20 seconds).</dd> 
<dt><b>--user-agent</b>, <b>--useragent</b></dt> 
<dd>Override the default user agent header.</dd> 
<dt><b>--help</b></dt> 
<dd>Give brief usage information.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl>
<p><b>uscan</b> also accepts following options and passes them to <b>mk-origtargz</b>:</p>
<dl> 
<dt><b>--symlink</b></dt> 
<dd>Make <b>orig.tar.gz</b> (with the appropriate extension) symlink to the downloaded files. (This is the default behavior.)</dd> 
<dt><b>--copy</b></dt> 
<dd>Instead of symlinking as described above, copy the downloaded files.</dd> 
<dt><b>--rename</b></dt> 
<dd>Instead of symlinking as described above, rename the downloaded files.</dd> 
<dt><b>--repack</b></dt> 
<dd>After having downloaded an lzma tar, xz tar, bzip tar, gz tar, lz tar, zip, jar, xpi, zstd archive, repack it to the specified compression (see <b>--compression</b>). <p>The unzip package must be installed in order to repack zip, jar, and xpi archives, the xz-utils package must be installed to repack lzma or xz tar archives, zstd must be installed to repack zstd archives, and an lzip decompressor such as <b>plzip</b> or <b>lzip</b> must be installed to repack lz tar archives.</p> </dd> 
<dt><b>--compression</b> [ <b>gzip</b> | <b>bzip2</b> | <b>lzma</b> | <b>xz</b> ]</dt> 
<dd>In the case where the upstream sources are repacked (either because <b>--repack</b> option is given or <i>debian/copyright</i> contains the field <b>Files-Excluded</b>), it is possible to control the compression method via the parameter. The default is <b>gzip</b> for normal tarballs, and <b>xz</b> for tarballs generated directly from the git repository.</dd> 
<dt><b>--copyright-file</b> <i>copyright-file</i></dt> 
<dd>Exclude files mentioned in <b>Files-Excluded</b> in the given <i>copyright-file</i>. This is useful when running <b>uscan</b> not within a source package directory.</dd>
</dl> <h2>DEVSCRIPT CONFIGURATION VARIABLES</h2>
<p>For the basic usage, <b>uscan</b> does not require to set these configuration variables.</p>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. These may be overridden by command line options. Environment variable settings are ignored for this purpose. If the first command line option given is <b>--noconf</b>, then these files will not be read. The currently recognized variables are:</p>
<dl> 
<dt><b>USCAN_DOWNLOAD</b></dt> 
<dd>Download or report only:</dd>
</dl> <dl> 
<dt><b>no</b>: equivalent to <b>--no-download</b>, newer upstream files will not be downloaded.</dt> 
 
<dt><b>yes</b>: equivalent to <b>--download</b>, newer upstream files will be downloaded. This is the default behavior.</dt> 
<dd>See also <b>--force-download</b> and <b>--overwrite-download</b>.</dd>
</dl> 
<dl> 
<dt><b>USCAN_SAFE</b></dt> 
<dd>If this is set to <b>yes</b>, then <b>uscan</b> avoids running unsafe scripts by skipping both the repacking of the downloaded package and the updating of the new source tree; this is equivalent to the <b>--safe</b> options; this also sets the default to <b>--no-download</b> and <b>--skip-signature</b>.</dd> 
<dt><b>USCAN_TIMEOUT</b></dt> 
<dd>If set to a number <i>N</i>, then set the timeout to <i>N</i> seconds. This is equivalent to the <b>--timeout</b> option.</dd> 
<dt><b>USCAN_SYMLINK</b></dt> 
<dd>If this is set to no, then a <i>pkg</i>_<i>version</i><b>.orig.tar.{gz|bz2|lzma|xz}</b> symlink will not be made (equivalent to the <b>--no-symlink</b> option). If it is set to <b>yes</b> or <b>symlink</b>, then the symlinks will be made. If it is set to <b>rename</b>, then the files are renamed (equivalent to the <b>--rename</b> option).</dd> 
<dt><b>USCAN_DEHS_OUTPUT</b></dt> 
<dd>If this is set to <b>yes</b>, then DEHS-style output will be used. This is equivalent to the <b>--dehs</b> option.</dd> 
<dt><b>USCAN_VERBOSE</b></dt> 
<dd>If this is set to <b>yes</b>, then verbose output will be given. This is equivalent to the <b>--verbose</b> option.</dd> 
<dt><b>USCAN_USER_AGENT</b></dt> 
<dd>If set, the specified user agent string will be used in place of the default. This is equivalent to the <b>--user-agent</b> option.</dd> 
<dt><b>USCAN_DESTDIR</b></dt> 
<dd>If set, the downloaded files will be placed in this directory. This is equivalent to the <b>--destdir</b> option.</dd> 
<dt><b>USCAN_REPACK</b></dt> 
<dd>If this is set to yes, then after having downloaded a bzip tar, lzma tar, xz tar, zip or zstd archive, uscan will repack it to the specified compression (see <b>--compression</b>). This is equivalent to the <b>--repack</b> option.</dd> 
<dt><b>USCAN_EXCLUSION</b></dt> 
<dd>If this is set to no, files mentioned in the field <b>Files-Excluded</b> of <i>debian/copyright</i> will be ignored and no exclusion of files will be tried. This is equivalent to the <b>--no-exclusion</b> option.</dd> 
<dt><b>USCAN_HTTP_HEADER</b></dt> 
<dd>If set, the specified http header will be used if URL match. This is equivalent to <b>--http-header</b> option.</dd> 
<dt><b>USCAN_VCS_EXPORT_UNCOMPRESSED</b></dt> 
<dd>If this is set to yes, tarballs exported from a version control system will not be compressed. This is equivalent to the <b>--vcs-export-uncompressed</b> option.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status gives some indication of whether a newer version was found or not; one is advised to read the output to determine exactly what happened and whether there were any warnings to be noted.</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Either <b>--help</b> or <b>--version</b> was used, or for some <i>watch</i> file which was examined, a newer upstream version was located.</dd> 
<dt><b>1</b></dt> 
<dd>No newer upstream versions were located for any of the <i>watch</i> files examined.</dd>
</dl> <h2>ADVANCED FEATURES</h2>
<p><b>uscan</b> has many other enhanced features which are skipped in the above section for the simplicity. Let's check their highlights.</p>
<p><b>uscan</b> can be executed with <i>path</i> as its argument to change the starting directory of search from the current directory to <i>path</i> .</p>
<p>If you are not sure what exactly is happening behind the scene, please enable the <b>--verbose</b> option. If this is not enough, enable the <b>--debug</b> option too see all the internal activities.</p>
<p>See &quot;COMMANDLINE OPTIONS&quot; and &quot;DEVSCRIPT CONFIGURATION VARIABLES&quot; for other variations.</p> <h3>Custom script</h3>
<p>After processing other stuff <b>uscan</b> will run <i>script</i> if requested in <i>debian/watch</i>. Otherwise there will be no extra action.</p>
<p>A typical script is uupdate for non-native packages, but a custom script may be used. For compatibility with other tools such as <b>git-buildpackage</b>, it may not be wise to create custom scripts with random behavior. Custom scripts, if created, should behave as if uupdate. For possible use case, see &lt;http://bugs.debian.org/748474&gt; as an example.</p>
<p>For info on how to request this script, please see <b>debian-watch</b>(5) for recommended version 5 format or <b>debian-watch-4</b>(5) for old version 4 format.</p>
<p>See &quot;HISTORY AND UPGRADING&quot; for how <b>uscan</b> invokes a custom <i>script</i> (or uupdate).</p> <h3>URL diversion</h3>
<p>Some popular web sites changed their web page structure causing maintenance problems to the watch file. There are some redirection services created to ease maintenance of the watch file. Currently, <b>uscan</b> makes automatic diversion of URL requests to the following URLs to cope with this situation.</p>
<ul> <li>&lt;http://sf.net&gt;</li> <li>&lt;http://pypi.python.org&gt;</li>
</ul> <h3>Directory name checking</h3>
<p>Similarly to several other scripts in the <b>devscripts</b> package, <b>uscan</b> explores the requested directory trees looking for <i>debian/changelog</i> and <i>debian/watch</i> files. As a safeguard against stray files causing potential problems, and in order to promote efficiency, it will examine the name of the parent directory once it finds the <i>debian/changelog</i> file, and check that the directory name corresponds to the package name. It will only attempt to download newer versions of the package and then perform any requested action if the directory name matches the package name. Precisely how it does this is controlled by two configuration file variables <b>DEVSCRIPTS_CHECK_DIRNAME_LEVEL</b> and <b>DEVSCRIPTS_CHECK_DIRNAME_REGEX</b>, and their corresponding command-line options <b>--check-dirname-level</b> and <b>--check-dirname-regex</b>.</p>
<p><b>DEVSCRIPTS_CHECK_DIRNAME_LEVEL</b> can take the following values:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Never check the directory name.</dd> 
<dt><b>1</b></dt> 
<dd>Only check the directory name if we have had to change directory in our search for <i>debian/changelog</i>, that is, the directory containing <i>debian/changelog</i> is not the directory from which <b>uscan</b> was invoked. This is the default behavior.</dd> 
<dt><b>2</b></dt> 
<dd>Always check the directory name.</dd>
</dl>
<p>The directory name is checked by testing whether the current directory name (as determined by <b><a href="/docs/linux/man/1-pwd/">pwd</a></b>(1)) matches the regex given by the configuration file option <b>DEVSCRIPTS_CHECK_DIRNAME_REGEX</b> or by the command line option <b>--check-dirname-regex</b> <i>regex</i>. Here regex is a Perl regex (see <b>perlre</b>(3perl)), which will be anchored at the beginning and the end. If regex contains a <b>/</b>, then it must match the full directory path. If not, then it must match the full directory name. If regex contains the string <i>package</i>, this will be replaced by the source package name, as determined from the <i>debian/changelog</i>. The default value for the regex is: <i>package</i><b>(-.+)?</b>, thus matching directory names such as <i>package</i> and <i>package</i>-<i>version</i>.</p> <h2>HISTORY AND UPGRADING</h2>
<p>This section briefly describes the backwards-incompatible <i>watch</i> file features which have been added in each <i>watch</i> file version, and the first version of the <b>devscripts</b> package which understood them.</p>
<dl> 
<dt>Pre-version 2</dt> 
<dd>The <i>watch</i> file syntax was significantly different in those days. Don't use it. If you are upgrading from a pre-version 2 <i>watch</i> file, you are advised to read this manpage and to start from scratch.</dd> 
<dt>Version 2</dt> 
<dd><b>devscripts</b> version 2.6.90: The first incarnation of the current style of <i>watch</i> files. This version is also deprecated and will be rejected after the Debian 11 release.</dd> 
<dt>Version 3</dt> 
<dd><b>devscripts</b> version 2.8.12: Introduced the following: correct handling of regex special characters in the path part, directory/path pattern matching, version number in several parts, version number mangling. Later versions have also introduced URL mangling. <p>If you are upgrading from version 2, the key incompatibility is if you have multiple groups in the pattern part; whereas only the first one would be used in version 2, they will all be used in version 3. To avoid this behavior, change the non-version-number groups to be <b>(?:</b> <i> ...</i> <b>)</b> instead of a plain <b>(</b> <i> ... </i> <b>)</b> group.</p> </dd>
</dl> <ul> <li><b>uscan</b> invokes the custom <i>script</i> as &quot;<i>script</i> <b>--upstream-version</b> <i>version</i> <b>../</b><i>spkg</i><b>_</b><i>version</i><b>.orig.tar.gz</b>&quot;.</li> <li><b>uscan</b> invokes the standard <b>uupdate</b> as &quot;<b>uupdate</b> <b>--no-symlink</b> <b>--upstream-version</b> <i>version</i> <b>../</b><i>spkg</i><b>_</b><i>version</i><b>.orig.tar.gz</b>&quot;.</li>
</ul> 
<dl> 
<dt>Version 4</dt> 
<dd><b>devscripts</b> version 2.15.10: The first incarnation of <i>watch</i> files supporting multiple upstream tarballs. <p>The syntax of the watch file is relaxed to allow more spaces for readability.</p> <p>If you have a custom script in place of <b>uupdate</b>, you may also encounter problems updating from Version 3.</p> </dd>
</dl> <ul> <li><b>uscan</b> invokes the custom <i>script</i> as &quot;<i>script</i> <b>--upstream-version</b> <i>version</i>&quot;.</li> <li><b>uscan</b> invokes the standard <b>uupdate</b> as &quot;<b>uupdate</b> <b>--find</b> <b>--upstream-version</b> <i>version</i>&quot;.</li>
</ul> <p>Restriction for <b>--dehs</b> is lifted by redirecting other output to STDERR when it is activated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b>mk-origtargz</b>(1), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1), <b>uupdate</b>(1), <b>devscripts.conf</b>(5), <b>debian-watch</b>(5), <b>debian-watch-4</b>(5)</p> <h2>AUTHOR</h2>
<p>The original version of uscan was written by Christoph Lameter &lt;clameter@debian.org&gt;. Significant improvements, changes and bugfixes were made by Julian Gilbey &lt;jdg@debian.org&gt;. HTTP support was added by Piotr Roszatycki &lt;dexter@debian.org&gt;. The program was rewritten in Perl by Julian Gilbey. Xavier Guimard converted it in object-oriented Perl using Moo.</p>
