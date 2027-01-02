---
title: "multiruby_setup(1)"
name: "multiruby_setup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multiruby_setup/"
description: "multiruby_setup – script to help you manage multiruby"
---

<p>multiruby_setup – script to help you manage multiruby</p> <h2>SYNOPSIS</h2>
<p>multiruby_setup [-h|cmd|spec...]</p><p>multiruby_setup mri:svn:current</p><h2>DESCRIPTION</h2>
<p>Use <b>multiruby_setup</b> to manage your installed versions of ruby. This helps you use multiruby command to run anything you want on multiple versions of ruby.</p>
<p>The various versions are installed in a subdirectory of .multiruby in your home directory.</p> <h2>OPTIONS</h2> <h3>cmds</h3>
<p><b>-h</b>, <b>--help</b>, <b>help</b> <br/> show this help.</p>
<p><b>build</b> <br/> build and install everything. used internally.</p>
<p><b>clean</b> <br/> clean scm build dirs and remove non-scm build dirs.</p>
<p><b>list</b> <br/> print installed versions.</p>
<p><b>rm:$version</b> <br/> remove a particular version.</p>
<p><b>rubygems:merge</b> <br/> symlink all rubygem dirs to one dir.</p>
<p><b>tags</b> <br/> list all tags from svn.</p>
<p><b>update</b> <br/> update svn builds.</p>
<p><b>update:rubygems</b> <br/> update rubygems and nuke install dirs.</p> <h3>specs</h3>
<p><b>the_usual</b> <br/> alias for latest versions from tar + rubygems</p>
<p><b>mri:svn:current</b> <br/> alias for mri:svn:releases and mri:svn:branches.</p>
<p><b>mri:svn:releases</b> <br/> alias for supported releases of mri ruby.</p>
<p><b>mri:svn:branches</b> <br/> alias for active branches of mri ruby.</p>
<p><b>mri:svn:branch:$branch</b> <br/> install a specific $branch of mri from svn.</p>
<p><b>mri:svn:tag:$tag</b> <br/> install a specific $tag of mri from svn.</p>
<p><b>mri:tar:$version</b> <br/> install a specific $version of mri from tarball.</p> <h3>environment variables</h3>
<p><b>GEM_URL</b> <br/> url for rubygems tarballs</p>
<p><b>MRI_SVN</b> <br/> url for MRI SVN</p>
<p><b>RUBY_URL</b> <br/> url for MRI tarballs</p>
<p><b>VERSIONS</b> <br/> what versions to install</p>
<p><b>RUBYOPT</b> is cleared on installs.</p> <h2>NOTES</h2>
<ul> <li>you can add a symlink to your rubinius build into ~/.multiruby/install</li> <li>I need patches/maintainers for other implementations.</li>
</ul> <h2>AUTHOR</h2>
<p>Ryan Davis, Eric Hodel, seattle.rb</p>
<p>This manual page is written by Praveen Arimbrathodiyl &lt;praveen@debian.org&gt; for Debian GNU System (GNU/Linux, GNU/kFreeBSD, GNU/Hurd).</p>
