---
title: "guestfs-tools-release-notes-1.56(1)"
name: "guestfs-tools-release-notes-1-56"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-tools-release-notes-1-56/"
description: "guestfs-tools-release-notes – guestfs tools release Notes"
---

<p>guestfs-tools-release-notes – guestfs tools release Notes</p> <h2>RELEASE NOTES FOR GUESTFS TOOLS 1.56</h2>
<p>These are the release notes for guestfs tools stable release 1.56. This describes the major changes since 1.54.</p>
<p>Guestfs tools 1.56.0 was released on <b>9 July 2026</b>.</p> <h3>virt-builder</h3>
<p>Fix building of &quot;debian-13&quot; template (pulsarrush).</p>
<p>Use HTTPS to fetch templates (Xiang Hua Chen).</p> <h3>virt-customize</h3>
<p>Fix SELinux relabelling of &quot;split /usr&quot; guests.</p>
<p>Fix Windows Update and &quot;pnputil /e&quot; command in Windows guests after virtio-win drivers are injected (Cole Robinson).</p>
<p>When injecting virtio-win drivers in Windows guests, install <i>blnsvr.exe</i> (the balloon server) (Cole Robinson).</p>
<p>Fix installation of Windows Vista and Windows 2008 Server R1 drivers (Cole Robinson).</p>
<p>Remove the RHEL subscription-manager feature (Cole Robinson).</p>
<p>In firstboot scripts, print Windows &quot;%USERNAME%&quot; and &quot;%USERDOMAIN%&quot; which can be used to diagnose failures caused by insufficient permissions (Ming Xie).</p>
<p>Windows firstboot scripts may now exit with code 250, meaning that no reboot is required after the script. The next script in sequence runs immediately (Srihari Parimi).</p>
<p>On Windows, a sentinel file is created after all firstboot scripts have run, which may be used to indicate that firstboot has completed.</p> <h3>virt-inspector</h3>
<p>Add &quot;&lt;windows_group_policy/&gt;&quot; if Windows Group Policy was detected inside a guest.</p>
<p>New &quot;&lt;class&gt;&quot; element used to indicate the category of applications, such as antivirus.</p>
<p>For XFS filesystems, new &quot;&lt;type version=&quot;4|5&quot;&gt;&quot; to indicate XFSv4 or XFSv5. (This is also displayed in <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) output.)</p>
<p>Add support for Kylin, NeoKylin and Anolis Linux (grass lu).</p> <h3>virt-sysprep</h3>
<p>Add a new operation to clean zsh history files (Fazle Arefin).</p> <h3>Common changes</h3>
<p>Some bash completion scripts that were no longer used by guestfs-tools were removed. Also new &quot;./configure --with-bash-completion&quot; and &quot;./configure --with-bash-completion-dir&quot; options were added (Christopher Byrne).</p>
<p>All tools taking a LUKS key file now allow a binary file to be used.</p> <h3>Documentation</h3>
<p>Use qemu option <i>-cpu max</i> in documentation about running virt-builder guests.</p>
<p>All information related to firstboot scripts was moved to and consolidated in &quot;FIRSTBOOT&quot; in <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1) (Srihari Parimi).</p>
<p>Removed a lot of obsolete documentation in the <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1) man page.</p> <h3>Build changes</h3>
<p>Fix Weblate (i18n) web hooks (Rafael Fontenelle).</p>
<p>Fixes for OCaml 5.</p>
<p>Add github CI (Cole Robinson).</p>
<p>Remove &quot;AM_GNU_GETTEXT&quot; macro and replace it with simpler &quot;LIBINTL&quot; checks (Cole Robinson).</p>
<p>Build Bison-based parser with <i>-Wno-yacc</i> to reduce yacc compatibility warnings that we don't care about (Cole Robinson).</p>
<p>Various build warnings were cleaned up (Cole Robinson).</p>
<p>&quot;CFLAGS&quot; is now prepended to the default, allowing default flags to be overridden. In addition <i>-fPIC</i> is added to the default flags (Cole Robinson).</p>
<p>Many memory leaks identified by Claude Code were fixed (shivanayak).</p> <h3>Internals</h3>
<p>OCaml quoted string literals (&quot;{|..|}&quot;) are used throughout the code to make it easier to include verbatim scripts, code, regexps etc.</p>
<p>The sources for <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1), <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1) and <b>virt-tail</b>(1) previously used a single source directory (<i>cat/</i>) for no particular reason. These were moved to separate directories.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://issues.redhat.com/browse/RHEL-100682</dt> 
<dd>Installing drivers on firstboot sometimes fail with PnP service not available [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-108174</dt> 
<dd>selinux-relabel doesn't work across filesystem boundaries (because setfiles doesn't) [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-125955</dt> 
<dd>virt-inspector detect if AV/GPOs are present in a VM [guestfs tools]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-144074</dt> 
<dd>Expose XFS version in virt-filesystems</dd> 
<dt>https://issues.redhat.com/browse/RHEL-170706</dt> 
<dd>Virt-customize firstboot scripts (on Windows) should be able to skip reboots</dd> 
<dt>https://issues.redhat.com/browse/RHEL-170708</dt> 
<dd>Document that exit code 249 means we retry the firstboot script (Windows only)</dd> 
<dt>https://issues.redhat.com/browse/RHEL-171896</dt> 
<dd>virt-v2v failing with binary LUKS keys [guestfs-tools]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-94873</dt> 
<dd>Need to update uri to https:// for conf file in /etc/virt-builder/repos.d [rhel-10.1]</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://libguestfs.org/</p> <h2>AUTHORS</h2>
<dl> 
<dt>Christopher Byrne</dt> 
 
<dt>Cole Robinson</dt> 
 
<dt>Fazle Arefin</dt> 
 
<dt>Fco. Javier F. Serrador</dt> 
 
<dt>pulsarrush</dt> 
 
<dt>Rafael Fontenelle</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Srihari Parimi</dt> 
 
<dt>Temuri Doghonadze</dt> 
 
<dt>Yuri Chornoivan</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2026 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
