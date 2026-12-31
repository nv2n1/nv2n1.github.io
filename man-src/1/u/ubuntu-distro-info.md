---

title: "ubuntu-distro-info(1)"
name: "ubuntu-distro-info"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubuntu-distro-info/"
description: "ubuntu-distro-info – provides information about Ubuntu's distributions"
---

<p>ubuntu-distro-info – provides information about Ubuntu's distributions</p> <h2>SYNOPSIS</h2>
<pre><code>ubuntu-distro-info [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--date</b>=<i>DATE</i></dt> 
<dd>date for calculating the version (default: epoch taken from SOURCE_DATE_EPOCH environment variable if set, otherwise today)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help message and exit</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>list all known versions</dd> 
<dt><b>-y</b>[<i>MILESTONE</i>], <b>--days</b>[=<i>MILESTONE</i>]</dt> 
<dd>display number of days until specified version reaches the specified milestone. <i>MILESTONE</i> may be one of <i>created</i>, <i>release</i>, <i>eol</i>, or <i>eol-server</i>. If no milestone is specified, assume <i>release</i>. For options that return a list, display the normal output followed by whitespace and the number of days until the specified milestone. If milestone cannot be calculated (for example if the <i>eol-server</i> milestone is specified for a non-server release), the string '(unknown)' is displayed. Unless one of <b>-c</b>, <b>-f</b> or <b>-r</b> is specified, only the number of days will be displayed.</dd> 
<dt><b>-d</b>, <b>--devel</b></dt> 
<dd>latest development version</dd> 
<dt><b>-l</b>, <b>--latest</b></dt> 
<dd>prints the latest development version. In case of outdated distribution data, the latest stable version will be printed.</dd> 
<dt><b>--lts</b></dt> 
<dd>latest long term support (LTS) version</dd> 
<dt><b>--series</b>=<i>SERIES</i></dt> 
<dd>series to calculate the version for</dd> 
<dt><b>-s</b>, <b>--stable</b></dt> 
<dd>latest stable version</dd> 
<dt><b>--supported</b></dt> 
<dd>list of all supported versions, including the development release</dd> 
<dt><b>--supported-esm</b></dt> 
<dd>list of all Ubuntu Advantage supported stable versions</dd> 
<dt><b>--supported-legacy</b></dt> 
<dd>list of all stable versions supported by Ubuntu Pro with Legacy add-on</dd> 
<dt><b>--unsupported</b></dt> 
<dd>list of all unsupported stable versions</dd> 
<dt><b>-c</b>, <b>--codename</b></dt> 
<dd>print the codename (default)</dd> 
<dt><b>-r</b>, <b>--release</b></dt> 
<dd>print the release version</dd> 
<dt><b>-f</b>, <b>--fullname</b></dt> 
<dd>print the full name</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debian-distro-info/">debian-distro-info</a></b>(1), <b><a href="/docs/linux/man/1-distro-info/">distro-info</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The script and this manual page was written by Benjamin Drung &lt;bdrung@debian.org&gt;.</p>
