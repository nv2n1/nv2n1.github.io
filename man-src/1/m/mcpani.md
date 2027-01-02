---
title: "mcpani(1)"
name: "mcpani"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcpani/"
description: "mcpani – A command line tool to manage a CPAN Mini Mirror."
---

<p>mcpani -- A command line tool to manage a CPAN Mini Mirror.</p> <h2>SYNOPSIS</h2>
<p>mcpani [options] &lt; --add | --update | --mirror | --inject &gt;</p><p>Commands:</p><pre><code>    --add               Add a new package to the repository
          --module      Name of the module to add
          --authorid    Author ID of the module
          --modversion  Version number of the module
          --file        distribution module
    --update            Update local CPAN mirror and inject modules
    --mirror            Update local CPAN mirror from remote
    --inject            Add modules from repository to CPAN mirror</code></pre><p>Options:</p><pre><code>    -h, --help          This synopsis
    -H, --man           Detailed description
    -l, --local         local location for CPAN::Mini Mirror
    -r, --remote        CPAN mirror to mirror from
    -p, --passive       Enable passive ftp for mirroring.
    -v, --verbose       verbose output
    -V, --version       Version information.
        --signing-key   See CPAN::Checksums $SIGNING_KEY</code></pre><h2>DESCRIPTION</h2>
<p><b>mcpani</b> uses CPAN::Mini to build or update a local CPAN mirror from a remote one, while also adding private or third-party distributions.</p> <h3>Configuration file</h3>
<p><b>mcpani</b> will search the following four places in order:</p>
<ul> <li>file pointed to by the environment variable MCPANI_CONFIG</li> <li>$HOME/.mcpani/config</li> <li>/usr/local/etc/mcpani</li> <li>/etc/mcpani</li>
</ul>
<p>By default, <b>mcpani</b> uses a simple configuration file in the following format:</p>

<pre> local: /www/CPAN
 remote: ftp://ftp.cpan.org/pub/CPAN ftp://ftp.kernel.org/pub/CPAN
 repository: /work/mymodules
 passive: yes
 dirmode: 0755
</pre> <h3>Configuration options</h3>
<dl> 
<dt>&quot;dirmode&quot;</dt> 
<dd>Set the permissions of created directories to the specified mode (octal value). The default value is based on the umask (if supported).</dd> 
<dt>&quot;force&quot;</dt> 
<dd>Update modules even if the module list is out of data. This is from CPAN::Mini.</dd> 
<dt>&quot;local&quot; (required)</dt> 
<dd>Location to store local CPAN::Mini mirror</dd> 
<dt>&quot;log_level&quot;</dt> 
<dd>The logging level for CPAN::Mini.</dd> 
<dt>&quot;passive&quot;</dt> 
<dd>Enable passive FTP.</dd> 
<dt>&quot;remote&quot; (required)</dt> 
<dd>CPAN site(s) to mirror from. Multiple sites can be listed, with spaces between them.</dd> 
<dt>&quot;repository&quot;</dt> 
<dd>Location to store modules to add to the local CPAN::Mini mirror.</dd> 
<dt>&quot;skip_cleanup&quot;</dt> 
<dd>Do not remove old files in the local directory. this is from CPAN::Mini.</dd> 
<dt>&quot;skip_perl&quot;</dt> 
<dd>Do not mirror <b>perl</b> distributions. This is from CPAN::Mini.</dd> 
<dt>&quot;trace&quot;</dt> 
<dd>Enable trace logging. This is from CPAN::Mini</dd>
</dl> <h3>Command-line options</h3>
<dl> 
<dt>&quot;--add&quot;</dt> 

</dl> <dl> 
<dt>&quot;--authorid&quot; the CPAN ID</dt> 
 
<dt>&quot;--file&quot; the distribution file</dt> 
 
<dt>&quot;--module&quot; the package name of the main module</dt> 
 
<dt>&quot;-v&quot;, &quot;--verbose&quot;</dt> 
 
<dt>&quot;--version&quot; the version of the distribution</dt> 

</dl> 
<dl> 
<dt>&quot;-h&quot;, &quot;-H&quot;, &quot;--help&quot;, &quot;--man&quot;, &quot;-?&quot;</dt> 
<dd>Output a help message and exit.</dd> 
<dt>&quot;--inject&quot;</dt> 
<dd>Inject the local distributions into the local repository.</dd>
</dl> <dl> 
<dt>&quot;-v&quot;, &quot;--verbose&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;--mirror&quot;</dt> 
<dd>Update the local MiniCPAN by downloading the latest modules from the public CPAN (or the CPAN-like repo specified in the &quot;remote&quot; config. &quot;--mirror&quot; uses</dd>
</dl> <dl> 
<dt>&quot;-l&quot;, &quot;--local&quot;</dt> 
 
<dt>&quot;-r&quot;, &quot;--remote&quot;</dt> 
 
<dt>&quot;-v&quot;, &quot;--verbose&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;--update&quot;</dt> 
<dd>This runs &quot;--mirror&quot; then &quot;--inject&quot;.</dd> 
<dt>&quot;-V&quot;, &quot;--version&quot;</dt> 
<dd>Output the version of <b>mcpani</b> and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Shawn Sorichetti &quot;&lt;ssoriche@coloredblocks.net&gt;&quot;</p> <h2>SOURCE AVAILABILITY</h2>
<p>The main repository is on GitHub:</p>

<pre>        https://github.com/briandfoy/cpan-mini-inject
</pre>
<p>There are also backup repositories on several other services:</p>

<pre>        https://bitbucket.org/briandfoy/cpan-mini-inject
        https://codeberg.org/briandfoy/cpan-mini-inject
        https://gitlab.com/briandfoy/cpan-mini-inject
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2004 Shawn Sorichetti, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
