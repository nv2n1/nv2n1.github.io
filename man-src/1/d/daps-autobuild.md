---
title: "daps-autobuild(1)"
name: "daps-autobuild"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daps-autobuild/"
description: "daps-autobuild – Automatically build books from several DAPS projects hosted on subversion or git."
---

<p>daps-autobuild – Automatically build books from several DAPS projects hosted on subversion or git.</p> <h2>SYNOPSIS</h2>
<pre><code>daps-autobuild {--config PATH_TO_CONFIG-FILE} [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>daps-autobuild is designed to automatically build/rebuild documents from several DAPS projects hosted on subversion or git. The build results (HTML, single HTML, and/or PDF) can be copied to a remote server (using rsync). If run regularly (e.g. via cron), rebuilds will only be triggered if changes in the project repository have occurred.</p>
<p>daps-autobuild needs an XML configuration file providing all the data needed to build the books (see FIXME for details). Specifying this file with <b>--config</b> is mandatory. The script automatically validates the configuration file with each run. To manually validate the configuration file, use <b>--validate</b>.</p> <h2>OPTIONS</h2>
<p>--config <i>PATH_TO_CONFIG-FILE</i></p>
<p>Path to config file. Can be specified relative or absolute. Default: unset</p>
<p>--debug</p>
<p>In case of a build failure, show a verbose DAPS log. Default: disabled</p>
<p>--force</p>
<p>Documents will only be rebuilt if the Git/SVN repository has changed since the last build. Use this option to force a rebuild even when the repository has not changed. Default: disabled (rebuilds on changes only)</p>
<p>--help</p>
<p>Display the script's help message.</p>
<p>--helpconfig</p>
<p>Show help on the config file.</p>
<p>--nosync</p>
<p>Do not rsync the manuals. Default: disabled (rsync will be done)</p>
<p>--notify</p>
<p>In case of build failures send a notification to the e-mail address specified with &lt;maintainer/&gt; in the config file. Will be ignored if maintainer is not set. Default: disabled (No notification e-mails)</p>
<p>--schema<i>PATH_TO_SCHEMA-FILE</i></p>
<p>Path to the schema used to validate the config file. Default: /usr/share/xml/daps/schema/daps-autobuild.rnc</p>
<p>--sections <i>SECT1 SECT2 ...</i></p>
<p>Space-separated list of sets that should be build. The sets need to be configured in the config file. Default: not set (all sets from the config file will be build)</p>
<p>--validate</p>
<p>Validate the config file specified with --config. Other options except --schema will be ignored.</p> <h2>SEE ALSO</h2>
<p><b>https://opensuse.github.io/daps/</b></p>
<p>DAPS project homepage</p> <h2>AUTHOR</h2>
<p><b>Frank Sundermeyer</b> &lt;fsundermeyer@opensuse.org&gt;</p>
<p>Developer</p>
