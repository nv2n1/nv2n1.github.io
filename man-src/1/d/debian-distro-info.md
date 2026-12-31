---

title: "debian-distro-info(1)"
name: "debian-distro-info"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debian-distro-info/"
description: "debian-distro-info – provides information about Debian's distributions"
---

<p>debian-distro-info – provides information about Debian's distributions</p> <h2>SYNOPSIS</h2>
<pre><code>debian-distro-info [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--date</b>=<i>DATE</i></dt> 
<dd>date for calculating the version (default: epoch taken from SOURCE_DATE_EPOCH environment variable if set, otherwise today)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help message and exit</dd> 
<dt><b>--alias</b>=<i>DIST</i></dt> 
<dd>print the alias (oldstable, stable, testing, unstable) relative to the distribution codename passed as an argument. Only distribution codenames composed of lower case ASCII letters are accepted, and if the distribution does not qualify as oldstable, stable, testing, or unstable, then the same codename passed as argument is returned.</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>list all known versions</dd> 
<dt><b>-y</b>[<i>MILESTONE</i>], <b>--days</b>[=<i>MILESTONE</i>]</dt> 
<dd>display number of days until specified version reaches the specified milestone. <i>MILESTONE</i> may be one of <i>created</i>, <i>release</i>, or <i>eol</i>. If no milestone is specified, assume <i>release</i>. For options that return a list, display the normal output followed by whitespace and the number of days until the specified milestone. If milestone cannot be calculated, the string '(unknown)' is displayed. Unless one of <b>-c</b>, <b>-f</b> or <b>-r</b> is specified, only the number of days will be displayed.</dd> 
<dt><b>-d</b>, <b>--devel</b></dt> 
<dd>latest development version</dd> 
<dt><b>-o</b>, <b>--old</b></dt> 
<dd>latest old (stable) version</dd> 
<dt><b>--series</b>=<i>SERIES</i></dt> 
<dd>series to calculate the version for</dd> 
<dt><b>-s</b>, <b>--stable</b></dt> 
<dd>latest stable version</dd> 
<dt><b>--supported</b></dt> 
<dd>list of all supported versions, including development releases</dd> 
<dt><b>-t</b>, <b>--testing</b></dt> 
<dd>latest testing version</dd> 
<dt><b>--unsupported</b></dt> 
<dd>list of all unsupported stable versions</dd> 
<dt><b>-c</b>, <b>--codename</b></dt> 
<dd>print the codename (default)</dd> 
<dt><b>-r</b>, <b>--release</b></dt> 
<dd>print the release version</dd> 
<dt><b>-f</b>, <b>--fullname</b></dt> 
<dd>print the full name</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-distro-info/">distro-info</a></b>(1), <b><a href="/docs/linux/man/1-ubuntu-distro-info/">ubuntu-distro-info</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The script and this manual page was written by Benjamin Drung &lt;bdrung@debian.org&gt;.</p>
