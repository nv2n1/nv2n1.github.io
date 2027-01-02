---
title: "gbp.conf(5)"
name: "gbp-conf"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gbp-conf/"
description: "gbp.conf – Gbp configuration file"
---

<p>gbp.conf – Gbp configuration file</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>/etc/git-buildpackage/gbp.conf</dt> 
<dd>system wide</dd> 
<dt>~/.gbp.conf</dt> 
<dd>per user</dd> 
<dt>.gbp.conf</dt> 
<dd>per branch, can be published with the repository (deprecated)</dd> 
<dt>debian/gbp.conf</dt> 
<dd>per branch, can be published with the repository</dd> 
<dt>.git/gbp.conf</dt> 
<dd>per repository</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>gbp.conf</i> configuration files provide default global options and specific options for individual <b>gbp</b> commands. All files have the same format as described below and are parsed in the above order from top to bottom with increasing precedence. Non existing files will be skipped.</p>
<p>Each file consists of either zero or one default section, and zero or one sections for each <b>gbp</b> command. Additionally, there can be an arbitrary number of <b>remote-config</b> sections. Comments start with a hash sign (<b>#</b>). The overall layout is:</p>

<pre>      [DEFAULT]
      # This section is for global settings. Affects all commands.
      # Options set here have the lowest priority.
      key = value
      [&lt;command&gt;]
      # Specific sections for each command, like <b>buildpackage</b>
      # Options set here have lower priority than command line options
      key = value
      [remote-config &lt;name&gt;]
      # Specific sections for a remote configuration. This can be used several
      # times to set up remote configuration for <b>gbp create-remote-repo</b>
      key = value
    </pre>
<p>The sections for each command are named like the command (without <b>gbp</b>) surrounded by square brackets (e.g. <b>[buildpackage]</b>). For backwards compatibility, command sections starting with <i>git-</i> or <i>gbp-</i> are also supported but will provoke a warning when parsed by <b>gbp</b>.</p>
<p>The keys in the <b>key</b>=value pairs are named like the command-line options of the corresponding command (with the '--' stripped off) and can hold the same values, but see below for details. In case of <b>gbp buildpackage</b> and <b>gbp buildpackage-rpm</b> the key needs '--git-' instead of '--' stripped off.</p>
<p>For example, the <b>gbp-buildpackage</b>(1) manual page documents the <b>--git-export-dir</b>=directory option which can be turned into configuration file setting by dropping the <b>--git-</b> prefix:</p>

<pre>      [buildpackage]
      export-dir = directory
    </pre>
<p>Options that can be repeated on the command line take Python-like lists in the config file. For example, the <b>gbp-import-orig</b>(1) command has the <b>--filter</b>=pattern option which can be turned into a configuration file option like this:</p>

<pre>      [import-orig]
      filter = [ '.svn', '.hg' ]
    </pre>
<p>Boolean options can be either <b>True</b> or <b>False</b>. For example, <b>gbp-import-orig</b>(1) has the <b>--pristine-tar</b> and <b>--no-pristine-tar</b> options which translate to:</p>

<pre>      [import-orig]
      pristine-tar = True
    </pre>
<p>and</p>

<pre>      [import-orig]
      pristine-tar = False
    </pre>
<p>respectively.</p> <h3>REMOTE SITE CONFIGURATION</h3>
<p><b>gbp-create-remote-repo</b>(1) can additionally parse remote site configurations from <i>gbp.conf</i>. For example, a configuration like:</p>

<pre>      [remote-config pkg-libvirt]
      # Location of the repository
      remote-url-pattern = ssh://git.debian.org/git/pkg-libvirt/%(pkg)s
      # Template dir to passed to git-init
      template-dir = /srv/alioth.debian.org/chroot/home/groups/pkg-libvirt/git-template
    </pre>
<p>can be used to create remote repositories for the pkg-libvirt project using:</p>

<pre>      gbp-create-remote-repo --remote-config=pkg-libvirt
    </pre>
<p>This can be useful if you're often creating new remote repositories for different projects.</p> <h3>NOTES</h3>
<p><b>Note</b></p><p>To see the current set of values that would be applied after parsing the configuration files, use <b>gbp-config</b>(1).</p> <p><b>Note</b></p><p><b>gbp import-dscs</b> and <b>git-pbuilder</b> can't be configured via <i>gbp.conf</i>.</p> <h2>EXAMPLES</h2>
<p>An example set up for packaging work:</p>

<pre>      # $HOME/.gbp.conf
      [DEFAULT]
      pristine-tar = True
      cleaner = fakeroot debian/rules clean
      [buildpackage]
      export-dir  = ../build-area/
      [import-orig]
      dch = False
        filter = [
        '.svn',
        '.hg',
        '.bzr',
        'CVS',
        'debian/*',
        '*/debian/*'
      ]
      filter-pristine-tar = True
      [import-dsc]
      filter = [
        'CVS',
        '.cvsignore',
        '.hg',
        '.hgignore'
        '.bzr',
        '.bzrignore',
        '.gitignore'
      ]
      # End of file
    </pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be used to modify <b>gbp</b>'s configuration file handling:</p>
<dl> 
<dt><b>GBP_CONF_FILES</b></dt> 
<dd>A colon separated list of configuration files to parse. If unset or empty the default list of files is parsed (see above).</dd> 
<dt><b>GBP_DISABLE_SECTION_DEPRECATION</b></dt> 
<dd>When set to a non-empty value don't print a deprecation warning in case <b>gbp</b> encounters a section starting with <i>git-</i> or <i>gbp-</i>.</dd> 
<dt><b>GBP_DISABLE_GBP_CONF_DEPRECATION</b></dt> 
<dd>When set to a non-empty value don't print a deprecation warning in case <b>gbp</b> encounters a configuration file in a deprecated location.</dd>
</dl> <h2>FILES</h2>
<p>See <i>/etc/git-buildpackage/gbp.conf</i> for an example.</p> <h2>SEE ALSO</h2>
<p><b>gbp-config</b>(1), <b>gbp-clone</b>(1), <b>gbp-create-remote-repo</b>(1), <b>gbp-pq</b>(1), <b>gbp-pull</b>(1), <b>gbp-dch</b>(1), <b>gbp-import-dsc</b>(1), <b>gbp-import-orig</b>(1), <b>gbp-buildpackage</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHORS</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
<p>This manual page is based on a POD version by Jari Aalto &lt;jari.aalto@cante.net&gt;. Released under license GNU GPL version 2 or (at your option) any later. version.</p>
