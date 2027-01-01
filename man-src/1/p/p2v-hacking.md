---
title: "p2v-hacking(1)"
name: "p2v-hacking"
section: "1"
letter: "p"
url: "/docs/linux/man/1-p2v-hacking/"
description: "p2v-hacking – extending and contributing to virt-p2v"
---

<p>p2v-hacking – extending and contributing to virt-p2v</p> <h2>DESCRIPTION</h2>
<p>This manual page is for hackers who want to extend virt-p2v itself.</p>
<p>Virt-p2v is a front end on virt-v2v. ie. All it does is act as a GUI front end, and it calls out to virt-v2v to perform the actual conversion. Therefore most of the C code is Gtk (GUI) code, or supporting code for talking to the remote conversion server. There is no special support for physical machines in virt-v2v. They are converted in the same way as foreign VMs.</p> <h2>THE SOURCE CODE</h2>
<p>Virt-p2v source is located in the github repository https://github.com/libguestfs/virt-p2v</p>
<p>Virt-p2v uses an autotools-based build system, with the main files being <i>configure.ac</i> and <i>Makefile.am</i>. See &quot;THE BUILD SYSTEM&quot;.</p>
<p>To build from source, first read the <b>p2v-building</b>(1).</p> <h3>SOURCE CODE SUBDIRECTORIES</h3>
<p>The majority of the source code is directly in the top level directory of the sources. There are also some subdirectories that contain some specific sub-parts of virt-p2v.</p>
<dl> 
<dt><i>bash</i></dt> 
<dd>Bash tab-completion scripts.</dd> 
<dt><i>build-aux</i></dt> 
<dd>Various build scripts used by autotools.</dd> 
<dt><i>miniexpect</i></dt> 
<dd>A copy of the miniexpect library from http://git.annexia.org/?p=miniexpect.git;a=summary.</dd> 
<dt><i>contrib</i></dt> 
<dd>Outside contributions, experimental parts.</dd> 
<dt><i>docs</i></dt> 
<dd>Miscellaneous manual pages.</dd> 
<dt><i>libguestfs</i></dt> 
<dd>Some sources (mostly with utilities) copied from libguestfs. Changes to the sources there ought to be forwarded to libguestfs as well.</dd> 
<dt><i>m4</i></dt> 
<dd>M4 macros used by autoconf. See &quot;THE BUILD SYSTEM&quot;.</dd> 
<dt><i>website</i></dt> 
<dd>The virt-p2v files of the http://libguestfs.org website.</dd>
</dl> <h3>THE BUILD SYSTEM</h3>
<p>Virt-p2v uses the GNU autotools build system (autoconf, automake).</p>
<p>The <i>./configure</i> script is generated from <i>configure.ac</i> and <i>m4/p2v-*.m4</i>. Most of the configure script is split over many m4 macro files by topic, for example <i>m4/p2v-libraries.m4</i> deals with the libraries required by virt-p2v.</p>
<p><i>subdir-rules.mk</i> is included in every <i>Makefile.am</i> (top level and subdirectories).</p> <h3>UNDERSTANDING THE CODE</h3>
<p><i>See also:</i> &quot;HOW VIRT-P2V WORKS&quot; in <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1)</p>
<p>There are two paths through the code, GUI or non-GUI (parsing the kernel command line):</p>

<pre> main.c ──────┬─────▶ gui.c ──────┬─────▶ conversion.c
              │                   │
              │                   │
              └────▶ kernel.c ────┘
</pre>
<p>but both paths call back to the <i>conversion.c</i> function &quot;start_conversion&quot; to run the remote virt-v2v.</p>
<p>The main task of <i>gui.c</i>/<i>kernel.c</i> is to populate the virt-v2v configuration (<i>config.c</i>).</p>
<p>During conversion, we need to establish ssh connections, and that is done using two libraries:</p>

<pre> conversion.c ──────▶ ssh.c ──────▶ miniexpect.c
</pre>
<p>where <i>ssh.c</i> is responsible for managing ssh connections overall, and <i>miniexpect.c</i> implements &quot;expect-like&quot; functionality for talking interactively to the remote virt-v2v conversion server.</p>
<p>(Note that miniexpect is a separate library with its own upstream, so if you patch miniexpect.c, then please make sure the changes get reflected in miniexpect’s upstream too: <i>http://git.annexia.org/?p=miniexpect.git;a=summary</i>)</p> <h2>RUNNING VIRT-P2V</h2>
<p>You can run the <i>virt-p2v</i> binary directly, but it will try to convert your machine’s real <i>/dev/sda</i> which is unlikely to work well. However virt-p2v also has a test mode in which you can supply a test disk:</p>

<pre> make run-virt-p2v-directly
</pre>
<p>This is a wrapper around the <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) <i>--test-disk</i> option. You can control the &quot;physical machine&quot; disk by setting &quot;PHYSICAL_MACHINE&quot; to point to a disk image.</p>
<p>A more realistic test is to run virt-p2v inside a VM on the local machine. To do that, do:</p>

<pre> make run-virt-p2v-in-a-vm
 make run-virt-p2v-in-an-nvme-vm
</pre>
<p>These also run qemu with the &quot;physical machine&quot; disk (which you can set by setting &quot;PHYSICAL_MACHINE&quot;), a virtual CD, and a variety of network cards for testing. The second target exposes the &quot;physical machine&quot; disk as an NVMe controller, plus adds two blank disks as distinct namespaces of another NVMe controller. You can change the qemu binary and add extra qemu options by setting &quot;QEMU&quot; and/or &quot;QEMU_OPTIONS&quot; on the make commandline.</p>
<p>A third way to run virt-p2v simulates fairly accurately the program being downloaded over PXE and then doing an automatic conversion of the source physical machine (the non-GUI path -- see next section below):</p>

<pre> make run-virt-p2v-non-gui-conversion
</pre> <h2>EXTENDING VIRT-P2V</h2> <h3>FORMATTING CODE</h3>
<p>Our C source code generally adheres to some basic code-formatting conventions. The existing code base is not totally consistent on this front, but we do prefer that contributed code be formatted similarly. In short, use spaces-not-TABs for indentation, use 2 spaces for each indentation level, and other than that, follow the K&amp;R style.</p>
<p>If you use Emacs, add the following to one of your start-up files (e.g., ~/.emacs), to help ensure that you get indentation right:</p>

<pre> ;;; In virt-p2v, indent with spaces everywhere (not TABs).
 ;;; Exceptions: Makefile and ChangeLog modes.
 (add-hook 'find-file-hook
     '(lambda () (if (and buffer-file-name
                          (string-match &quot;/virt-p2v\\&gt;&quot;
                              (buffer-file-name))
                          (not (string-equal mode-name &quot;Change Log&quot;))
                          (not (string-equal mode-name &quot;Makefile&quot;)))
                     (setq indent-tabs-mode nil))))
 
 ;;; When editing C sources in virt-p2v, use this style.
 (defun virt-p2v-c-mode ()
   &quot;C mode with adjusted defaults for use with virt-p2v.&quot;
   (interactive)
   (c-set-style &quot;K&amp;R&quot;)
   (setq c-indent-level 2)
   (setq c-basic-offset 2))
 (add-hook 'c-mode-hook
           '(lambda () (if (string-match &quot;/virt-p2v\\&gt;&quot;
                               (buffer-file-name))
                           (virt-p2v-c-mode))))
</pre> <h3>TESTING YOUR CHANGES</h3>
<p>Turn warnings into errors when developing to make warnings hard to ignore:</p>

<pre> ./configure --enable-werror
</pre>
<p>Useful targets are:</p>
<dl> 
<dt>&quot;make check&quot;</dt> 
<dd>Runs the regular test suite. <p>This is implemented using the regular automake &quot;TESTS&quot; target. See the automake documentation for details.</p> </dd> 
<dt>&quot;make check-valgrind&quot;</dt> 
<dd>Runs a subset of the test suite under valgrind.</dd> 
<dt>&quot;make check-slow&quot;</dt> 
<dd>Runs some slow/long-running tests which are not run by default. <p>To mark a test as slow/long-running:</p> </dd>
</dl> <ul> <li>Add it to the list of &quot;TESTS&quot; in the <i>Makefile.am</i>, just like a normal test.</li> <li>Modify the test so it checks if the &quot;SLOW=1&quot; environment variable is set, and if <i>not</i> set it skips (ie. returns with exit code 77). If using $TEST_FUNCTIONS, you can call the function &quot;slow_test&quot; for this.</li> <li>Add a variable &quot;SLOW_TESTS&quot; to the <i>Makefile.am</i> listing the slow tests.</li> <li>Add a rule to the <i>Makefile.am</i>:  <pre> check-slow:
   $(MAKE) check TESTS=&quot;$(SLOW_TESTS)&quot; SLOW=1
    </pre> </li>
</ul>  <h3>VALGRIND</h3>
<p>When you do &quot;make check-valgrind&quot;, it searches for any <i>Makefile.am</i> in the tree that has a &quot;check-valgrind:&quot; target and runs it.</p>
<p>Writing the <i>Makefile.am</i> and tests correctly to use valgrind and working with automake parallel tests is subtle.</p>
<p>If your tests are run via a shell script wrapper, then in the wrapper use:</p>

<pre> $VG virt-foo
</pre>
<p>and in the <i>Makefile.am</i> use:</p>

<pre> check-valgrind:
     make VG=&quot;@VG@&quot; check
</pre>
<p>However, if your binaries run directly from the &quot;TESTS&quot; rule, you have to modify the <i>Makefile.am</i> like this:</p>

<pre> LOG_COMPILER = $(VG)
 
 check-valgrind:
     make VG=&quot;@VG@&quot; check
</pre>
<p>In either case, check that the right program is being tested by examining the <i>valgrind*</i> log files carefully.</p> <h3>SUBMITTING PATCHES</h3>
<p>Submit patches to the mailing list: https://lists.libguestfs.org and CC to rjones@redhat.com.</p>
<p>You do not need to subscribe to the mailing list if you don’t want to. There may be a short delay while your message is moderated.</p> <h2>SEE ALSO</h2>
<p><b>p2v-building</b>(1), <b>p2v-release-notes</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2019 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs (which include virt-p2v), use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of virt-p2v.</li> <li>Where you got virt-p2v (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li>
</ul>
