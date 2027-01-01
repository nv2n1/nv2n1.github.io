---
title: "grep-excuses(1)"
name: "grep-excuses"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grep-excuses/"
description: "grep-excuses – search the testing excuses files for a specific maintainer"
---

<p>grep-excuses – search the testing excuses files for a specific maintainer</p> <h2>SYNOPSIS</h2>
<pre><code>grep-excuses [options] [maintainer|package]</code></pre><h2>DESCRIPTION</h2>
<p><b>grep-excuses</b> downloads the autoremovals and update_excuses.html files and greps them for the specified maintainer or package name. The <b>wget</b> package is required for this script. If no name is given on the command line, first the environment variable <b>DEBFULLNAME</b> is used if it is defined, and failing that, the configuration variable described below is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Do not read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>--wipnity</b>, <b>-w</b></dt> 
<dd>Get information from &lt;https://qa.debian.org/excuses.php&gt;. One or more package names must be given when using this option.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a brief usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version and copyright information.</dd> 
<dt><b>--autopkgtests</b></dt> 
<dd>Investigate and show autopkgtest (ci.debian.net) failures in your packages but apparently caused by new versions of other packages trying to migrate. (<b>--no-autopkgtests</b> can be used to override GREP_EXCUSES_AUTOPKGTESTS.)</dd> 
<dt><b>--no-autoremovals</b></dt> 
<dd>Investigate and show only testing propagation excuses, not autoremovals.</dd> 
<dt><b>--experimental</b>, <b>-e</b></dt> 
<dd>Print pseudo-excuses for manual migration from experimental to unstable.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging output to stderr (including url(s) fetched).</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variable is:</p>
<dl> 
<dt><b>GREP_EXCUSES_MAINTAINER</b></dt> 
<dd>The default maintainer, email or package to grep for if none is specified on the command line.</dd> 
<dt><b>GREP_EXCUSES_AUTOPKGTESTS</b></dt> 
<dd>Boolean: whether to show autopkgtest failures in other packages. See <b>--autopkgtests</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>devscripts.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;; modifications by Julian Gilbey &lt;jdg@debian.org&gt;.</p>
