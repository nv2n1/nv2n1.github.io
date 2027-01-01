---
title: "mass-bug(1)"
name: "mass-bug"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mass-bug/"
description: "mass-bug – mass-file a bug report against a list of packages"
---

<p>mass-bug – mass-file a bug report against a list of packages</p> <h2>SYNOPSIS</h2>
<pre><code>mass-bug [options] --subject="bug subject" template package-list</code></pre><h2>DESCRIPTION</h2>
<p>mass-bug assists in filing a mass bug report in the Debian BTS on a set of packages. For each package in the package-list file (which should list one package per line together with an optional version number separated from the package name by an underscore), it fills out the template, adds BTS pseudo-headers, and either displays or sends the bug report.</p>
<p>Warning: Some care has been taken to avoid unpleasant and common mistakes, but this is still a power tool that can generate massive amounts of bug report mails. Use it with care, and read the documentation in the Developer's Reference about mass filing of bug reports first.</p> <h2>TEMPLATE</h2>
<p>The template file is the body of the message that will be sent for each bug report, excluding the BTS pseudo-headers. In the template, #PACKAGE# is replaced with the name of the package. If a version was specified for the package, #VERSION# will be replaced by that version.</p>
<p>The components of the version number may be specified using #EPOCH#, #UPSTREAM_VERSION# and #REVISION#. #EPOCH# includes the trailing colon and #REVISION# the leading dash so that #EPOCH#UPSTREAM_VERSION##REVISION# is always the same as #VERSION#.</p>
<p>If <b>--include</b> has been passed, #INCLUDE# is replaced by the contents of the named file. This contents is also subject to text wrapping as described below.</p>
<p>Note that text in the template will be automatically word-wrapped to 70 columns, up to the start of a signature (indicated by '-- ' at the start of a line on its own). This is another reason to avoid including BTS pseudo-headers in your template.</p> <h2>OPTIONS</h2>
<p><b>mass-bug</b> examines the <b>devscripts</b> configuration files as described below. Command line options override the configuration file settings, though.</p>
<dl> 
<dt><b>--severity=</b>(<b>wishlist</b>|<b>minor</b>|<b>normal</b>|<b>important</b>|<b>serious</b>|<b>grave</b>|<b>critical</b>)</dt> 
<dd>Specify the severity with which bugs should be filed. Default is <b>normal</b>.</dd> 
<dt><b>--display</b></dt> 
<dd>Fill out the templates for each package and display them all for verification. This is the default behavior.</dd> 
<dt><b>--send</b></dt> 
<dd>Actually send the bug reports.</dd> 
<dt><b>--subject=&quot;</b><i>bug subject</i><b>&quot;</b></dt> 
<dd>Specify the subject of the bug report. The subject will be automatically prefixed with the name of the package that the bug is filed against.</dd> 
<dt><b>--tags</b></dt> 
<dd>Set the BTS pseudo-header for tags.</dd> 
<dt><b>--user</b></dt> 
<dd>Set the BTS pseudo-header for a usertags' user.</dd> 
<dt><b>--usertags</b></dt> 
<dd>Set the BTS pseudo-header for usertags.</dd> 
<dt><b>--control=</b><i>COMMAND</i></dt> 
<dd>Add a BTS control command. This option may be repeated to add multiple control commands. For example, if you are mass-bug-filing &quot;please stop depending on this deprecated package&quot;, and bug 123456 represents removal of the deprecated package, you could use:  <pre>    mass-bug --control='block 123456 by -1' ...
    </pre> </dd> 
<dt><b>--source</b></dt> 
<dd>Specify that package names refer to source packages rather than binary packages.</dd> 
<dt><b>--sendmail=</b><i>SENDMAILCMD</i></dt> 
<dd>Specify the <b>sendmail</b> command. The command will be split on white space and will not be passed to a shell. Default is <i>/usr/sbin/sendmail</i>.</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Do not wrap the template to lines of 70 characters.</dd> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Do not read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>--include=FILENAME</b></dt> 
<dd>Include the contents of <b>FILENAME</b> in the template, replacing the #INCLUDE# placeholder. A %s in <b>FILENAME</b> gets replaced by the current package name.</dd> 
<dt><b>--help</b></dt> 
<dd>Provide a usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>DEBEMAIL</b> and <b>EMAIL</b> can be set in the environment to control the email address that the bugs are sent from.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variables are:</p>
<dl> 
<dt><b>BTS_SENDMAIL_COMMAND</b></dt> 
<dd>If this is set, specifies a <b>sendmail</b> command to use instead of <i>/usr/sbin/sendmail</i>. Same as the <b>--sendmail</b> command line option.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>This program is Copyright (C) 2006 by Joey Hess &lt;joeyh@debian.org&gt;.</p>
<p>It is licensed under the terms of the GPL, either version 2 of the License, or (at your option) any later version.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
