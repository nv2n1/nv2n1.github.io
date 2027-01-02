---
title: "App::perlbrew(3)"
name: "app-perlbrew"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-perlbrew/"
description: "App::perlbrew – Manage perl installations in your \"$HOME\""
---

<p>App::perlbrew – Manage perl installations in your &quot;$HOME&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    # Installation
    curl -L https://install.perlbrew.pl | bash
    # Initialize
    perlbrew init
    # See what is available
    perlbrew available
    # Install some Perls
    perlbrew install 5.32.1
    perlbrew install perl-5.28.3
    perlbrew install perl-5.33.6
    # See what were installed
    perlbrew list
    # Swith to an installation and set it as default
    perlbrew switch perl-5.32.1
    # Temporarily use another version only in current shell.
    perlbrew use perl-5.28.3
    perl -v
    # Turn it off and go back to the system perl.
    perlbrew off
    # Turn it back on with 'switch', or 'use'
    perlbrew switch perl-5.32.1
    perlbrew use perl-5.32.1
    # Exec something with all perlbrew-ed perls
    perlbrew exec -- perl -E 'say $]'</code></pre><h2>DESCRIPTION</h2>
<p>perlbrew is a program to automate the building and installation of perl in an easy way. It provides multiple isolated perl environments, and a mechanism for you to switch between them.</p>
<p>Everything are installed unter &quot;~/perl5/perlbrew&quot;. You then need to include a bashrc/cshrc provided by perlbrew to tweak the PATH for you. You then can benefit from not having to run &quot;sudo&quot; commands to install cpan modules because those are installed inside your &quot;HOME&quot; too.</p>
<p>For the documentation of perlbrew usage see perlbrew command on MetaCPAN &lt;https://metacpan.org/&gt;, or by running &quot;perlbrew help&quot;, or by visiting perlbrew's official website &lt;https://perlbrew.pl/&gt;. The following documentation features the API of &quot;App::perlbrew&quot; module, and may not be remotely close to what your want to read.</p> <h2>INSTALLATION</h2>
<p>It is the simplest to use the perlbrew installer, just paste this statement to your terminal:</p>

<pre>    curl -L https://install.perlbrew.pl | bash
</pre>
<p>Or this one, if you have &quot;fetch&quot; (default on FreeBSD):</p>

<pre>    fetch -o- https://install.perlbrew.pl | sh
</pre>
<p>After that, &quot;perlbrew&quot; installs itself to &quot;~/perl5/perlbrew/bin&quot;, and you should follow the instruction on screen to modify your shell rc file to put it in your PATH.</p>
<p>The installed perlbrew command is a standalone executable that can be run with system perl. The minimum required version of system perl is 5.8.0, which should be good enough for most of the OSes these days.</p>
<p>A fat-packed version of patchperl is also installed to &quot;~/perl5/perlbrew/bin&quot;, which is required to build old perls.</p>
<p>The directory &quot;~/perl5/perlbrew&quot; will contain all install perl executables, libraries, documentations, lib, site_libs. In the documentation, that directory is referred as &quot;perlbrew root&quot;. If you need to set it to somewhere else because, say, your &quot;HOME&quot; has limited quota, you can do that by setting &quot;PERLBREW_ROOT&quot; environment variable before running the installer:</p>

<pre>    export PERLBREW_ROOT=/opt/perl5
    curl -L https://install.perlbrew.pl | bash
</pre>
<p>As a result, different users on the same machine can all share the same perlbrew root directory (although only original user that made the installation would have the permission to perform perl installations.)</p>
<p>If you need to install perlbrew using a Perl that isn't either &quot;/usr/bin/perl&quot; or &quot;/usr/local/bin/perl&quot;, set and export the environment variable &quot;PERLBREW_SYSTEM_PERL&quot; and then install as described above. Note that you must not use a perlbrew-managed perl.</p>
<p>You may also install perlbrew from CPAN:</p>

<pre>    cpan App::perlbrew
</pre>
<p>In this case, the perlbrew command is installed as &quot;/usr/bin/perlbrew&quot; or &quot;/usr/local/bin/perlbrew&quot; or others, depending on the location of your system perl installation.</p>
<p>Please make sure not to run this with one of the perls brewed with perlbrew. It's the best to turn perlbrew off before you run that, if you're upgrading.</p>

<pre>    perlbrew off
    cpan App::perlbrew
</pre>
<p>You should always use system cpan (like /usr/bin/cpan) to install &quot;App::perlbrew&quot; because it will be installed under a system PATH like &quot;/usr/bin&quot;, which is not affected by perlbrew &quot;switch&quot; or &quot;use&quot; command.</p>
<p>The &quot;self-upgrade&quot; command will not upgrade the perlbrew installed by cpan command, but it is also easy to upgrade perlbrew by running &quot;cpan App::perlbrew&quot; again.</p> <h2>PROJECT DEVELOPMENT</h2>
<p>perlbrew project &lt;https://perlbrew.pl/&gt; uses github &lt;https://github.com/gugod/App-perlbrew/issues&gt; for issue tracking. Issues sent to these two systems will eventually be reviewed and handled. To participate, you need a github account.</p>
<p>Please briefly read the short instructions about how to get your work released to CPAN:</p>
<p>&lt;https://github.com/gugod/App-perlbrew/blob/develop/CONTRIBUTING.md&gt;</p> <h2>AUTHOR</h2>
<p>Kang-min Liu &quot;&lt;gugod@gugod.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2023 Kang-min Liu &quot;&lt;gugod@gugod.org&gt;&quot;.</p> <h2>LICENCE</h2>
<p>The MIT License</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
