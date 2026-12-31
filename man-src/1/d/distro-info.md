---

title: "distro-info(1)"
name: "distro-info"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distro-info/"
description: "distro-info – provides information about the distributions' releases"
---

<p>distro-info – provides information about the distributions' releases</p> <h2>SYNOPSIS</h2>
<pre><code>distro-info [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>distro-info</b> is a symlink to the distro-info command for your distribution. On Debian it links to <b>debian-distro-info</b> and on Ubuntu it links to <b>ubuntu-distro-info</b>. All options described in this manual page are available in all <b>distro-info</b> commands. All other options, which are not described here, are distribution specific.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--date</b>=<i>DATE</i></dt> 
<dd>date for calculating the version (default: epoch taken from SOURCE_DATE_EPOCH environment variable if set, otherwise today)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help message and exit</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>list all known versions</dd> 
<dt><b>-y</b>[<i>MILESTONE</i>], <b>--days</b>[=<i>MILESTONE</i>]</dt> 
<dd>display number of days until specified version reaches the specified milestone. <i>MILESTONE</i> may be one of <i>created</i>, <i>release</i>, <i>eol</i>, or <i>eol-server</i>. If no milestone is specified, assume <i>release</i>. For options that return a list, display the normal output followed by whitespace and the number of days until the specified milestone.</dd> 
<dt><b>-d</b>, <b>--devel</b></dt> 
<dd>latest development version</dd> 
<dt><b>--series</b>=<i>SERIES</i></dt> 
<dd>series to calculate the version for</dd> 
<dt><b>-s</b>, <b>--stable</b></dt> 
<dd>latest stable version</dd> 
<dt><b>--supported</b></dt> 
<dd>list of all supported versions, including development releases</dd> 
<dt><b>--unsupported</b></dt> 
<dd>list of all unsupported stable versions</dd> 
<dt><b>-c</b>, <b>--codename</b></dt> 
<dd>print the codename (default)</dd> 
<dt><b>-r</b>, <b>--release</b></dt> 
<dd>print the release version</dd> 
<dt><b>-f</b>, <b>--fullname</b></dt> 
<dd>print the full name</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debian-distro-info/">debian-distro-info</a></b>(1), <b><a href="/docs/linux/man/1-ubuntu-distro-info/">ubuntu-distro-info</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The script and this manual page was written by Benjamin Drung &lt;bdrung@debian.org&gt;.</p>
