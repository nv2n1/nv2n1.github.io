---
title: "debsnap(1)"
name: "debsnap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsnap/"
description: "debsnap – retrieve old snapshots of Debian packages"
---

<p>debsnap – retrieve old snapshots of Debian packages</p>
 <h2>SYNOPSIS</h2>
<p>debsnap [options] package [version]</p><p>debsnap [-h | --help] [--version]</p><h2>DESCRIPTION</h2>
<p><b>debsnap</b> is a tool to help with retrieving snapshots of old packages from a daily archive repository.</p>
<p>The only publicly available snapshot archive is currently located at <i>https://snapshot.debian.org</i></p>
<p>By default, debsnap will download all the available versions for <i>package</i> that are found in the snapshot archive. If a <i>version</i> is specified, only that particular version will be downloaded, if available.</p>

 <h2>OPTIONS</h2>
<p>The following options are available:</p>

<dl> 
<dt><b>-d</b><i> destination, </i><b>--destdir</b><i> destination</i></dt> 
<dd>Directory to place retrieved packages.  </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force writing into an existing <i>destination</i>. By default <b>debsnap</b> will insist the destination directory does not exist yet unless it is explicitly specified to be '<b>.</b>' (the current working directory). This is to avoid files being accidentally overwritten by what is fetched from the archive and to provide a guarantee for other scripts that only the files fetched will be present there upon completion.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report on the <b>debsnap</b> configuration being used and progress during the download operation. Please always use this option when reporting bugs.  </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Don't download but just list versions.  </dd> 
<dt><b>--binary</b></dt> 
<dd>Download binary packages instead of source packages.  </dd> 
<dt><b>-a</b>, <b>--architecture</b></dt> 
<dd>Specify architecture of downloaded binary packages. Implies <b>--binary</b>. This can be given multiple times in order to download binary packages for multiple architectures.  </dd> 
<dt><b>--first</b></dt> 
<dd>Specify the minimum version of a package which will be downloaded. Any versions which compare larger than this, according to <b>dpkg</b>, will be considered for download. May be used in combination with <b>--last</b>.  </dd> 
<dt><b>--last</b></dt> 
<dd>Specify the maximum version of a package which will be downloaded. Any package versions which compare less than this, according to <b>dpkg</b>, will be considered for download. May be used in combination with <b>--first</b>.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of these options.  </dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of <b>debsnap</b>.   </dd>
</dl> <h2>CONFIGURATION OPTIONS</h2>
<p><b>debsnap</b> may also be configured through the use of the following options in the devscripts configuration files:</p>

<dl> 
<dt><b>DEBSNAP_VERBOSE</b></dt> 
<dd>Same as the command line option <b>--verbose</b>. Set to <i>yes</i> to enable.  </dd> 
<dt><b>DEBSNAP_DESTDIR</b></dt> 
<dd>Set a default path for the destination directory. If unset <i>./source-&lt;package_name&gt;</i> will be used. The command line option <b>--destdir</b> will override this.  </dd> 
<dt><b>DEBSNAP_BASE_URL</b></dt> 
<dd>The base url for the snapshots archive. <p>If unset this defaults to <i>https://snapshot.debian.org</i></p>  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>debsnap</b> will return an exit status of 0 if all operations succeeded, 1 if a fatal error occurred, and 2 if some packages failed to be downloaded but operations otherwise succeeded as expected. In some cases packages may fail to be downloaded because they are no longer available on the snapshot mirror, so any caller should expect this may occur in normal use.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>debsnap -a amd64 xterm 256-1</b></dt> 
<dd>Download the binary package of a specific xterm version for amd64 architecture.</dd> 
<dt><b>debsnap -a armel xterm</b></dt> 
<dd>Download binary packages for all versions of xterm for armel architecture.</dd> 
<dt><b>debsnap --binary xterm 256-1</b></dt> 
<dd>Download binary packages for a specific xterm version but for all architectures.</dd> 
<dt><b>debsnap --binary xterm</b></dt> 
<dd>Download binary packages for all versions of xterm for all architectures.</dd> 
<dt><b>debsnap -v --first 347-1 --last 348-2 xterm</b></dt> 
<dd>Download source packages for local architecture of xterm, between 347-1 and 348-2 revisions, inclusive, showing the progress when doing it.</dd> 
<dt><b>aptitude search '~i' -F '%p %V' | while read pkg ver; do debsnap -a $(dpkg-architecture -qDEB_HOST_ARCH) -a all $pkg $ver; done</b></dt> 
<dd>Download binary packages of all packages that are installed on the system.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/devscripts.conf</i></dt> 
<dd>Global devscripts configuration options. Will override hardcoded defaults.</dd> 
<dt><i>~/.devscripts</i></dt> 
<dd>Per-user configuration options. Will override any global configuration.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>devscripts</b>(1), <b>devscripts.conf</b>(5), <b>git-debimport</b>(1)</p>
 <h2>AUTHORS</h2>
<p>David Paleino &lt;dapal@debian.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010 David Paleino</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i>.</p>
 <h2>BUGS</h2> <h3>Reporting bugs</h3>
<p>The program is part of the devscripts package. Please report bugs using `<b>reportbug devscripts</b>`</p>
