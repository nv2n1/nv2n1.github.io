---
title: "caspar(7)"
name: "caspar"
section: "7"
letter: "c"
url: "/docs/linux/man/7-caspar/"
description: "caspar – Makefile snippets for common tasks"
---

<p>caspar – Makefile snippets for common tasks</p> <h2>SYNOPSIS</h2>
<p>In a Makefile, write either</p><pre><code>  include caspar/mk/caspar.mk
</code></pre><p>or</p><pre><code>  include caspar/mk/docbook.mk
</code></pre><p>or</p><pre><code>  include caspar/mk/pod.mk
</code></pre><p>.</p><h2>DESCRIPTION</h2><p>Caspar offers Makefile snippets for common tasks, like installing (configuration) files, or typesetting LaTeX, DocBook XML and DocBook SGML documents.</p>
<p>The typesetting functionality is delivered by <i>docbook.mk</i> and <i>pod.mk</i>. This is documented in <b>caspar-typesetting(7)</b>.</p>
<p>The installing-stuff functionality is delivered by <i>caspar.mk</i>. (That's what the rest of the manual will talk about.) It enables one to run 'make install' from within a tree which typically holds configuration files, managed using Subversion (or git or any other version control system, for that matter).</p>
<p>It is useful in cases like this: all configuration files of some host are under version control, and, after committing a change to CVS, you want to be able to easily install the new configuration file on the host.</p>
<p>With <b>caspar</b>, all you have to do is specify the hostname in one place, and specify the name of the target directory in each CVS directory.</p>
<p>It is comparable with other tools for Unix system administrators like puppet and cfengine. Main difference: the caspar code consists of less than 100 lines of GNU Make.</p> <h2>USAGE</h2><p>Within a CVS tree, create a file <i>include/install.mk</i>, with contents like e.g.</p>

<pre> csp_UHOST = root@some.host.somewhere
 include caspar/mk/caspar.mk</pre>
<p>. Within each other directory of the CVS tree which holds files, create a Makefile, which looks like e.g.</p>

<pre> csp_DIR = /some/dir/ectory/
 include ../../include/install.mk</pre>
<p>. If you'd like to use the <i>install-recursive</i> target too, in directories which hold subdirectories (but not files), you'll have to create a Makefile which looks something like</p>

<pre> include ../../include/install.mk</pre>
<p>. From within the CVS tree, one can call:</p>

<pre>  make &lt;filename&gt;-diff
  make &lt;filename&gt;-install
  make diff
  make install
  make load
  make
  make install-recursive</pre>
<p>Calling make &lt;filename&gt;-diff<i> shows the diff between the local file</i> <i>and the file as currently installed on the remote location.</i> <i>Calling make install</i> (or make<i>) now will scp all files in the current</i> <i>directory to the remote location. The </i><i>install-recursive</i><i> target descends</i> <i>down the tree, and calls make install</i><i> in each subdirectory.</i></p>
<p>Of course, you'll have to be able to ssh directly as root to the remote host to get this working (if you'd like to use csp_UHOST = root@some.host.somewhere<i>). If you don't like this, and would like to have a</i> <i>PermitRootLogin no</i> in your /etc/ssh/sshd_config<i>, you can use</i> <i>csp_sucp(1). See below.</i></p> <h2>VARIABLES</h2><p>The variables one can set in a calling Makefile are:</p>
<p> <br/> csp_UHOST<i></i> <i></i> <br/> user@host, reachable using $(csp_PUSH)<i> (which</i> <i>is scp by default)</i> <br/> <br/> <br/> csp_UHOSTS<i></i> <i></i> <br/> space separated list of user@host items, reachable using $(csp_PUSH)<i></i> <br/> <br/> <br/> csp_DIR<i></i> <i></i> <br/> directory on host, reachable using function $(csp_PUSH)<i></i> <br/> <br/> <br/> csp_PUSH<i></i> <i></i> <br/> make function for pushing files to remote location. Usually, this is a wrapper around a script or program. The function will be passed 4 arguments: 			 <i>[user@]host</i>, remote <i>directory</i> and local <i>filename</i>. <i>[user@]host</i> will be set to all elements of $(csp_UHOSTS)<i>;</i> <i></i><i>directory</i><i> will be set to $(csp_DIR)</i><i>.</i> <i>Currently, $(csp_scp_FUNC)</i><i>, $(csp_cp_FUNC)</i><i></i> <i>and $(csp_sucp_FUNC)</i><i> are supported as push</i> <i>plugins. If csp_PUSH</i><i> is unset, the default</i> <i>$(csp_scp_FUNC)</i><i> is used.</i> <br/> <br/> <br/> csp_LOAD<i></i> <i></i> <br/> the `load' target depends upon these targets. <br/> <br/> <br/> csp_BUILD<i></i> <i></i> <br/> the `build' target depends upon these targets. <br/> <br/> <br/> csp_CP<i></i> <i></i> <br/> cp binary, just &quot;cp&quot; by default <br/> <br/> <br/> csp_SCP<i></i> <i></i> <br/> scp binary, just &quot;scp&quot; by default <br/> <br/> <br/> csp_SUCP<i></i> <i></i> <br/> script wrapping sudo in ssh, &quot;csp_sucp&quot; by default <br/> <br/> <br/> csp_EXTRAFILES<i></i> <i></i> <br/> extra files which should be installed. Can be used to include files starting with a dot. <br/> <br/> <br/> csp_TABOOFILES<i></i> <i></i> <br/> files which should never be installed. Set to Makefile .%.swp %~ #%# pod2htmd.tmp pod2htmi.tmp<i> by default.</i> <br/> <br/> <br/> csp_TABOOFILES_ADD<i></i> <i></i> <br/> extra files which should never be installed; added to list in csp_TABOOFILES<i>.</i> <br/> <br/> <br/> csp_TABOOFILES_SKIP<i></i> <i></i> <br/> files which should be installed, even if in initial csp_TABOOFILES<i> list. Removed from csp_TABOOFILES</i> list. <br/> <br/> <br/> csp_TABOODIRS<i></i> <i></i> <br/> directories to exclude in install-recursive target. set to CVS .svn<i> by default.</i> <br/> <br/> <br/> csp_TABOODIRS_ADD<i>, csp_TABOODIRS_SKIP</i> <br/> see csp_TABOOFILES<i> equivalents.</i> <br/> <br/> <br/> csp_UHOSTS_SUBSET<i></i> <i></i> <br/> override csp_UHOSTS: don't push to csp_UHOSTS, but to the intersection of this space separated list of user@host items and csp_UHOSTS. <br/>
</p>
<p>The following variables might get phased out or removed soonish:</p>
<p> <br/> csp_CPFLAGS<i></i> <i></i> <br/> extra arguments to pass to cp invocation, none by default <br/> <br/> <br/> csp_SCPFLAGS<i></i> <i></i> <br/> extra arguments to pass to scp invocation, e.g. '-i .ssh/id_rsa-root<i>'</i> <br/>
</p> <h2>EXAMPLES</h2><p>Some examples:</p>
<p><b>Using csp_UHOST</b> <br/> This is the simplest way to use caspar. <i>Makefile</i> is</p>

<pre>  csp_UHOST = root@some.host.somewhere
  csp_DIR = /etc/
  include caspar/mk/caspar.mk</pre>
<p>Now, running &quot;make&quot; will scp all files in the current directory to root@some.host.somewhere:/etc/<i>.</i></p>
<p><b>More hosts, not scp but sudo via ssh: using csp_PUSH</b> <br/> <i>Makefile</i> is</p>

<pre>  csp_UHOSTS = root@some.host.somewhere root@some.other.host
  csp_PUSH = $(csp_sucp_FUNC)
  csp_DIR = /etc/
  include caspar/mk/caspar.mk</pre>
<p>Now, running &quot;make&quot; will use csp_sucp(1) to install all files in the current directory to both root@some.host.somewhere:/etc/ and root@some.other.host:/etc/. If a file named fstab<i> is present in the</i> <i>current directory, running &quot;make fstab-install&quot; will just install that one</i> <i>file.</i> <i>If you need to <a href="/docs/linux/man/1-sudo/">sudo</a>(1) to another user on the remote host, add something like</i></p>

<pre> csp_XARG = postgres</pre>
<p>. (If such a username is not supplied, sudo (and csp_sucp) use the default: root.)</p>
<p><b>Overriding csp_UHOSTS: csp_UHOSTS_SKIP</b> <br/> If one or some of your hosts are temporarily unavailable, and you'd like to push your files to the hosts which are alive, you can temporarily override your csp_UHOSTS. E.g., when some.other.host is not available:</p>

<pre> % cat Makefile 
 csp_UHOSTS = root@some.host.somewhere root@some.other.host
 csp_DIR = /etc/
 include caspar/mk/caspar.mk
 % make install csp_UHOSTS_SKIP=root@some.other.host
 scp hosts root@some.host.somewhere:/etc/
 scp fstab root@some.host.somewhere:/etc/</pre>
<p><b>Overriding csp_UHOSTS in a smart way: csp_UHOSTS_SUBSET. Using multiple</b> <b>groups of hosts. Recursive make made easy.</b> <br/> If you have lots of subdirectories holding information for lots of groups of hosts, while this run you just want to install for a small group (or 1) hosts, csp_UHOSTS_SUBSET is useful. Suppose your casparized tree looks like</p>

<pre> Makefile
 apache/include/install.mk
 apache/etc/apache2/Makefile
 apache/etc/apache2/envvars
 php/include/install.mk
 php/etc/php4/apache/Makefile
 php/etc/php4/apache/php.ini
 grub/include/install.mk
 grub/boot/grub/Makefile
 grub/boot/grub/menu.lst
 logrotate/include/install.mk
 logrotate/etc/Makefile
 logrotate/etc/logrotate.conf
 nrpe/include/install.mk
 nrpe/debian/etc/default/Makefile
 nrpe/debian/etc/default/nagios-nrpe-server</pre>
<p>The file <i>apache/etc/apache2/Makefile</i> is:</p>

<pre> csp_DIR = /etc/apache2/
 include ../../include/install.mk</pre>
<p>(all other <i>Makefile</i>s are similar). The file <i>apache/include/install.mk</i> is</p>

<pre> csp_UHOSTS = root@a root@b
 include caspar/mk/caspar.mk</pre>
<p>The file <i>php/include/install.mk</i> is the same. The files <i>grub/include/install.mk</i> and <i>logrotate/include/install.mk</i> are</p>

<pre> csp_UHOSTS = root@d root@e root@f root@g
 include caspar/mk/caspar.mk</pre>
<p>The file <i>nrpe/include/install.mk</i> is</p>

<pre> csp_UHOSTS = root@d root@e root@f root@n
 include caspar/mk/caspar.mk</pre>
<p>The toplevel <i>Makefile</i> is</p>

<pre> dirs = $(patsubst %/Makefile,%,$(shell find * -mindepth 1
  -name Makefile))
 all:
     for i in $(dirs); do $(MAKE) -$(MAKEFLAGS) -C $$i; done
 install
     for i in $(dirs); do $(MAKE) -$(MAKEFLAGS) -C $$i install; done
 load
     for i in $(dirs); do $(MAKE) -$(MAKEFLAGS) -C $$i load; done</pre>
<p>(we don't feel like sticking a <i>Makefile</i> in all non-leaf nodes of our tree).</p>
<p>Now, when running &quot;csp_UHOSTS_SUBSET='root@e root@f root@m root@n' make<i>&quot;</i> <i>in the toplevel, caspar just takes the intersection of csp_UHOSTS_SUBSET and</i> <i>csp_UHOSTS for each csp_UHOSTS list. So, caspar will not push anything for</i> <i></i><i>apache/</i><i> and </i><i>php/</i><i>. The files </i><i>grub/boot/grub/menu.lst</i><i> and</i> <i></i><i>logrotate/etc/logrotate.conf</i><i> will get pushed to root@e</i><i> and</i> <i>root@f</i><i> only. The file </i><i>nrpe/debian/etc/default/nagios-nrpe-server</i><i></i> <i>will get pushed to root@e</i><i>, root@f</i><i> and root@n</i><i>.</i></p>
<p>This is often better than just overriding csp_UHOSTS on the commandline (or in your shell's environment): if the intersection of the original csp_UHOSTS and your new csp_UHOSTS is empty, chances are big you've just forgotten to clean your environment.</p>
<p><b>Creating remote directories if needed</b> <br/> <i>Makefile</i> is</p>

<pre>  csp_DIR = /some/dir/ectory/
  csp_PUSH = $(csp_scpmkdir_FUNC)
  csp_UHOST = root@some.host.somewhere
  include caspar/mk/caspar.mk</pre>
<p>Now, before calling scp, caspar will run 'mkdir -p' to create any missing remote directories.</p>
<p><b>Using csp_CP and csp_LOAD</b> <br/> <i>username/etc/Makefile</i> is</p>

<pre>  csp_UHOST = dummy
  csp_PUSH = $(csp_cp_FUNC)
  csp_DIR = $(HOME)/etc/
  csp_LOAD = crontab-load
  include ../include/install.mk
  crontab-load = crontab $(csp_DIR)/crontab</pre>
<p>while <i>../include/install.mk</i> is just</p>

<pre>  include caspar/mk/caspar.mk</pre>
<p>. Setting csp_PUSH<i> to $(csp_cp_FUNC)</i> causes <a href="/docs/linux/man/1-cp/">cp</a>(1) to get executed by &quot;make install&quot; (not <a href="/docs/linux/man/1-scp/">scp</a>(1)). Setting csp_LOAD<i> causes &quot;make load&quot; to execute the crontab command. Just</i> <i>running &quot;make&quot; is OK too, since &quot;make&quot; calls both &quot;make install&quot; and &quot;make</i> <i>load&quot;.</i></p>
<p><b>Using csp_DIR, csp_LOAD and <a href="/docs/linux/man/1-install/">install</a>(1)</b> <br/> To install a file on the local host, create e.g. a file <i>etc/uruk/Makefile</i> like:</p>

<pre>  csp_UHOST = dummy
  csp_DIR = /etc/uruk/
  csp_PUSH = $(csp_install_FUNC)
  csp_LOAD = uruk-load
  include caspar/mk/caspar.mk
  uruk-load = sudo invoke-rc.d uruk force-reload</pre>
<p><b>Using csp_DIR and csp_LOAD, take 2</b> <br/> <i>etc/Makefile</i> is</p>

<pre>  csp_DIR = /etc/
  csp_LOAD = aliases-load
  include ../include/install.mk
  aliases-load = $(csp_SSH) $1 &quot;cd /etc &amp;&amp; postalias aliases; postfix reload&quot;</pre>
<p>while <i>../include/install.mk</i> is</p>

<pre>  csp_UHOST = root@some.host.somewhere
  include caspar/mk/caspar.mk</pre>
<p><b>Building files locally</b> <br/> Note: csp_BUILD is deprecated. You should not use it. If you'd like to build some files locally from local sources, before installing the just built files, do e.g.:</p>

<pre> csp_UHOST = root@some.host.somewhere
 csp_DIR = /etc/
 csp_EXTRAFILES = sshd_config
 csp_TABOOFILES_ADD = sshd_config.m4
 include caspar/mk/caspar.mk
 sshd_config: sshd_config.m4
     m4 $&lt; &gt; $@</pre>
<p>List all source files in csp_TABOOFILES_ADD: this way, they won't get installed on the csp_UHOST.</p>
<p><b>Using csp_sucp_FUNC and csp_LOAD</b> <br/> If you'd like to use csp_sucp and want a `load' target, do something like:</p>

<pre> csp_PUSH = $(csp_sucp_FUNC)
 csp_UHOST = foobar.example.com
 csp_DIR = /etc/uruk/
 csp_LOAD = rc-load
 include caspar/mk/caspar.mk
 rc-load = $(csp_SSH) $1 sudo invoke-rc.d uruk force-reload</pre>
<p><b>Using the &quot;verify&quot; target</b> <br/> If you want to do some syntax check on the local host for a configuration file, define a -verify target (or pattern target):</p>

<pre> bar.pem-verify: bar.pem.asc bar.pem
	gpg --verify $^
 %.php-verify: %.php
     php -l $&lt;</pre>
<p>This command will be invoked when you &quot;make verify&quot; and &quot;make install&quot;.</p>
<p><b>Using the &quot;check&quot; target</b> <br/> If you want to do some syntax check on the remote host, before loading the just installed configuration file, do</p>

<pre>  csp_UHOST = foobar.example.com
  csp_DIR = /etc/
  csp_LOAD = my-load
  csp_CHECK = my-check
  my-check = $(csp_SSH) $1 do-check-stuff
  my-load = $(csp_SSH) $1 do-load-stuff
  include caspar/mk/caspar.mk</pre>
<p>This way, &quot;make load&quot; won't cause the file to load if the check fails (which is probably what you want). You could even give the file a temporary name and have the load target rename it to its real name only after a successful check. As a convenience, if a foo-check variable is defined, it is automatically added as a dependency for any csp_LOAD targets named foo or foo-something.</p>
<p><b>Combining the csp_LOAD target with multiple hosts; building files remotely</b> <br/> Here's an example doing some preprocessing on the remote hosts before reloading the configuration:</p>

<pre>  csp_DIR = /etc/ssh/
  csp_UHOSTS = root@some.host.somewhere root@some.other.host
  csp_LOAD = sshd_config-load
  sshd_config-load = $(csp_SSH) $1 &quot;set -e; \
         cd $(csp_DIR); \
         m4 sshd_config.m4 &gt;sshd_config; \
         service ssh reload&quot;
  include caspar/mk/caspar.mk</pre>
<p>(The old, deprecated way is to explicitly specify the loop over the hosts:</p>

<pre>  csp_DIR = /etc/ssh/
  sshd_config-load:
      for suh in $(csp_UHOSTS); do \
        $(csp_SSH) $$suh &quot;set -e;
         cd $(csp_DIR); \
         m4 sshd_config.m4 &gt; sshd_config; \
         service ssh reload&quot;; \
      done</pre>
<p>. You should not use this method. Please consider rewriting any existing caspar snippets using the simpler method described above.)</p>
<p><b>Using the csp_TABOOFILES_{ADD,SKIP} variables; another way to perform remote builds</b> <br/> Using the csp_TABOOFILES_{ADD,SKIP} variables is handy if you want to <i>install</i> a <i>Makefile</i>, instead of using it: Create <i>Makefile</i> just as you'd like to have it installed on the remote location. Now, create <i>GNUmakefile</i> as e.g.</p>

<pre>  csp_TABOOFILES_SKIP = Makefile
  csp_TABOOFILES_ADD = GNUmakefile
  csp_DIR = /etc/foobar/
  csp_UHOST = root@some.host.somewhere
  include caspar/mk/caspar.mk
  load:
        $(csp_SSH) $(csp_UHOST) &quot;make -C $(csp_DIR)&quot;</pre>
<p>Now, make install<i> and make load</i> will do the right thing.</p>
<p><b>Using the csp_EXTRAFILES variable</b> <br/> Using the csp_EXTRAFILES variable can be handy if you want to install files with a leading dot. E.g.:</p>

<pre>  csp_EXTRAFILES = .bashrc
  csp_UHOST = root@some.host.somewhere
  csp_DIR =
  include caspar/mk/caspar.mk</pre>
<p><b>Overriding csp_UHOSTS</b> <br/> Supply e.g.</p>

<pre> csp_UHOSTS = root@localhost root@some.host.somewhere</pre>
<p>in <i>install.mk</i>, to install on multiple hosts. Run</p>

<pre> make filename-install csp_UHOSTS=joe@otherhost</pre>
<p>to install filename as joe@otherhost<i>, instead of the default as given in</i> <i></i><i>install.mk</i><i>. If you want to enable passing csp_UHOSTS as a shell</i> <i>environment variable, you'll have to use conditional assignment in your</i> <i>Makefile:</i></p>

<pre> csp_UHOSTS ?= root@localhost root@some.host.somewhere</pre>
<p>This allows it to run</p>

<pre> % export csp_UHOSTS=foo@bar
 % make filename-install</pre>
<p>to install on foo@bar<i>.</i></p>
<p><b>Using sudo locally for installing files</b> <br/> If you'd like to install files like</p>

<pre>  sudo cp foo.rc /etc/foobar/</pre>
<p>you could set up your <i>Makefile</i> as</p>

<pre> csp_DIR = /etc/foobar/
 csp_UHOST = dummy
 csp_PUSH = sudo cp $(1) $(3)
 include caspar/mk/caspar.mk</pre>
<p>This is like csp_sucp, but without the ssh wrapping: it works on localhost only.</p>
<p><b>Plugging your own install script in caspar</b> <br/> If your script foobar<b> should be called as e.g.</b></p>

<pre>  foobar --file=fstab --user@host=joe@some.host \
    --dir=/etc/ --debuglevel=3</pre>
<p>then make sure your <i>Makefile</i> features something like</p>

<pre>  csp_foobar_FUNC = foobar --file=$(1) --user@host=$(2) \
    --dir=$(3) --debuglevel=$(4)
  csp_PUSH = $(csp_foobar_FUNC)
  csp_XARG = 3</pre>
<p>You can now use csp_UHOST<i> and csp_DIR</i> just as you're used to.</p>
<p><b>More advanced tricks</b> <br/> When you don't want to ssh to root@some.host.somewhere<b> directly, you could</b> <b>do</b></p>

<pre> sudo rsync -az /path/to/your/config_archive /etc</pre>
<p>on some.host.somewhere (e.g. from cron).</p> <h2>FILES</h2><p><i>caspar/mk/caspar.mk</i>, <i>caspar/mk/docbook.mk</i>, <i>caspar/mk/pod.mk</i></p> <h2>ENVIRONMENT</h2><p>For <i>caspar.mk</i>: csp_CP<i>, csp_LOAD</i>, csp_SCP<i>, csp_UHOST</i>, csp_PUSH<i>, ...</i></p> <h2>BUGS</h2><p>Very likely, GNU Make is not the best tool for doing the stuff <i>caspar.mk</i> is doing. For the list of reported bugs, see http://bugs.debian.org/src:caspar. See also TODO, distributed with the caspar package. (And online at http://mdcc.cx/pub/caspar/caspar-latest/TODO.)</p> <h2>TRIVIA</h2><p>Caspar is named after Caspar the Friendly Ghost, since that's the title of the Daniel Johnston song I was listening to when deciding to package my homegrown scripts.</p> <h2>AUTHOR</h2><p>Joost van Baal-Ilić</p> <h2>SEE ALSO</h2><p><b>caspar-typesetting(7)</b> <b>csp_helper(1)</b></p>
<p>The caspar homepage is at http://mdcc.cx/caspar/ .</p>
<p>The document <i>&quot;Versiebeheer en</i> <i>software-packages: Waarom en Hoe&quot;</i> (in Dutch) describes some of the reasons why people might want to use tools like caspar.</p>
<p>Jeroen Hoppenbrouwers blogs about the way he uses caspar, in <i>&quot;Using Subversion and Caspar to</i> <i>maintain a Linux host&quot;</i>.</p>
<p>Lots of tools overlap (partly) with caspar in their functionality. Here's a list.</p>
<p>ansible (http://www.ansible.com/); code is on github (https://github.com/ansible/ansible)</p>
<p>cfengine (http://www.cfengine.org/), by Mark Burgess e.a., builds expert systems to administrate and configure large computer networks: it delivers a very big superset of caspar's installation mechanism.</p>
<p>Puppet (http://reductivelabs.com/projects/puppet), also something like a configuration management system.</p>
<p>Here's an older list; a big part of it was collected by Ray Miller (http://users.ox.ac.uk/~raym/) of Oxford University, and published in the article &quot;Configuration Management with Subversion, YAML and Perl Template Toolkit&quot; in the SANE 2006 (http://www.sane.nl/sane2006/) conference proceedings. FIXME: Check urls, update</p>
<p>docbookmk, by Michael Wiedmann (http://www.miwie.org/docbkmake/) offers probably a superset of Caspar's <i>docbook.mk</i> functionality.</p>
<p>latex-make by the LaTeX Utils project on http://gforge.inria.fr/projects/latex-utils/ seems to provide similar functionality as <i>docbook.mk</i> for LaTeX documents.</p>
<p>Latexmk by John Collins e.a. on http://www.phys.psu.edu/~collins/software/latexmk-jcc/ is another implementation of this idea.</p>
<p>SUP, the Software Upgrade Protocol and it's implementation by Carnegie Mellon University offers another way to distribute (configuration)files. Beware though: between Nov 1996 and June 2004, no new release has been published. The Debian (ftp://ftp.debian.org/debian/pool/main/s/sup/) and NetBSD packages are likely still maintained, though.</p>
<p>PIKT (http://www.pikt.org/) is intended primarily for system monitoring, but does do configuration management too.</p>
<p>LCFG (http://www.lcfg.org/) is another configuration management system.</p>
<p>The Arusha Project (ARK, at http://ark.sf.net/) provides a framework for collaborative system administration.</p>
<p>Bcfg2 (http://trac.mcs.anl.gov/projects/bcfg2/) is yet another configuration management system.</p>
<p>quattor (http://quattor.web.cern.ch/) is a system administration toolkit for installation, configuration and management of Unix systems.</p>
<p>rb3 and friends, as written and used by Ray Miller e.a. at Oxford University, (http://users.ox.ac.uk/~raym/software/configuration-management/).</p>
<p>The <i>svk</i> version control system is said to be quite usable for handling configuration file management (without a separate install mechanism like caspar). See also <i>this</i> <i>discussion on the Debian development list</i>.</p>
<p>On the http://www.infrastructures.org/ website on automated (Unix) system administration, you can find some thoughts on managing configuration files using a version control system.</p>
