---
title: "who-uploads(1)"
name: "who-uploads"
section: "1"
letter: "w"
url: "/docs/linux/man/1-who-uploads/"
description: "who-uploads – identify the uploaders of Debian source packages"
---

<p>who-uploads – identify the uploaders of Debian source packages</p> <h2>SYNOPSIS</h2>
<pre><code>who-uploads [options] source_package ...</code></pre><h2>DESCRIPTION</h2>
<p><b>who-uploads</b> uses the Package Tracking System (PTS) to identify the uploaders of the three most recent versions of the given source packages. Note that the uploaders are identified using their <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) keys; installing a recent version of the <i>debian-keyring</i> package should provide most of the required keys.</p>
<p>Note that because the PTS uses source packages, you must give the source package names, not the binary package names.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b>, <b>--max-uploads=</b><i>N</i></dt> 
<dd>Specify the maximum number of uploads to display for each package; the default is 3. Note that you may not see this many uploads if there are not this many recorded in the PTS.</dd> 
<dt><b>--keyring </b><i>keyring</i></dt> 
<dd>Add <i>keyring</i> to the list of keyrings to be searched for the uploader's GPG key.</dd> 
<dt><b>--no-default-keyrings</b></dt> 
<dd>By default, <b>who-uploads</b> uses the three Debian keyrings <i>/usr/share/keyrings/debian-keyring.gpg</i>, <i>/usr/share/keyrings/debian-nonupload.gpg</i>, and <i>/usr/share/keyrings/debian-maintainers.gpg</i> (although this default can be changed in the configuration file, see below). Specifying this option means that the default keyrings will not be examined. The <b>--keyring</b> option overrides this one.</dd> 
<dt><b>--date</b></dt> 
<dd>Show the date of the upload alongside the uploader's details</dd> 
<dt><b>--nodate</b>, <b>--no-date</b></dt> 
<dd>Do not show the date of the upload alongside the uploader's details. This is the default behaviour.</dd> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Do not read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display a help message and exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information and exit successfully.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variables are:</p>
<dl> 
<dt><b>WHOUPLOADS_DATE</b></dt> 
<dd>Show the date of the upload alongside the uploader's details. By default, this is &quot;no&quot;.</dd> 
<dt><b>WHOUPLOADS_MAXUPLOADS</b></dt> 
<dd>The maximum number of uploads to display for each package. By default, this is 3.</dd> 
<dt><b>WHOUPLOADS_KEYRINGS</b></dt> 
<dd>This is a colon-separated list of the default keyrings to be used. By default, it is the three Debian keyrings <i>/usr/share/keyrings/debian-keyring.gpg</i>, <i>/usr/share/keyrings/debian-nonupload.gpg</i>, and <i>/usr/share/keyrings/debian-maintainers.gpg</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>The original version of <b>who-uploads</b> was written by Adeodato Simó &lt;dato@net.com.org.es&gt;. The current version is by Julian Gilbey &lt;jdg@debian.org&gt;.</p>
