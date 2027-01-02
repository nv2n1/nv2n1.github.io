---
title: "update-service(8)"
name: "update-service"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-service/"
description: "update-service – add/remove a service to/from system-wide service supervision"
---

<p>update-service – add/remove a service to/from system-wide service supervision</p> <h2>SYNOPSIS</h2>
<p>update-service --add|--remove service-directory [service-name]</p><p>update-service defaults| defaults-disabled service-directory [service-name]</p><p>update-service --list|--check [service-name]</p><p>update-service --up|--down service-directory</p><h2>DESCRIPTION</h2>
<p><i>service-directory</i> must be a directory to be used by <b>runsv</b>(8), <i>service-name</i> must not start with a dot, and must not contain a slash.</p>
<p><b>update-service</b> adds or removes the <i>service-directory</i> to the system-wide service supervision provided through runit 's <b>runsvdir</b>(8), lists all registered system-wide services, or checks for a specific <i>service-name</i> whether it is registered.</p>
<p>When adding a service, and the <i>service-directory</i> resides in /etc/, <b>update-service</b> makes sure that the ./supervise/ subdirectories in the <i>service-directory</i>, and the optional <i>service-directory</i>/log/, are symbolic links pointing into /var/lib/supervise/, unless they already are symbolic links.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--add | -a | enable</b></dt> 
<dd>Add the service directory <i>service-directory</i> to the system-wide service supervision, under the name <i>service-name</i>. If <i>service-name</i> is not specified, <b>update-service</b> will use the basename of <i>service-directory</i>. You can use the <b>sv</b>(8) program to control the newly added service, or query its status, e.g.: <p># sv status <i>service-name</i></p>  </dd> 
<dt><b>--remove | -r | disable</b></dt> 
<dd>Remove the service directory <i>service-directory</i>, which has been added under the name <i>service-name</i>, from the system-wide service supervision. If <i>service-name</i> is not specified, <b>update-service</b> will use the basename of <i>service-directory</i>. When removing the <i>service-directory</i>, the <i>exit</i> command is sent to the corresponding <b>runsv</b>(8) process, telling it to take the service down and exit afterwards. You can use the <b>sv</b>(8) program to control the removed service, or query its status, e.g.: <p># sv status <i>service-directory</i></p> <p>When the service directory <i>service-directory</i> is removed, the service <i>service-name</i> will be marked as disabled by creating a <i>.service-name</i> symlink. This will prevent tools like <b>dh_runit</b>(1) and runit-helper from auto-enabling <i>service-name</i> at install or upgrade of the package that ships <i>service-directory</i>. The <i>.service-name</i> symlink will be removed as the <i>service-directory</i> is added again to the system-wide service supervision or when the package that ships <i>service-directory</i> is purged.</p>  </dd> 
<dt><b>defaults | defaults-disabled</b></dt> 
<dd>Respectively the same as enable | disable, but the command checks and make sure to not override any local settings. These commands are policy compliant and are supposed to be run only in dpkg maintaner scripts. The local admin should use enable | disable instead.  </dd> 
<dt><b>--list | -l</b></dt> 
<dd>If <i>service-name</i> is specified, <b>update-service</b> checks whether <i>service-name</i> is registered as system-wide service, prints a message and exits non-zero if not, or prints the <i>service-name</i> and the directory it points to and exits zero if yes. If <i>service-name</i> is not specified, it prints the names of all system-widely registered services, one per line.</dd> 
<dt><b>--check | -c</b></dt> 
<dd>The same as --list, but <b>update-service</b> doesn't print anything to standard out or standard error.  </dd> 
<dt><b>--up | -u</b></dt> 
<dd>Remove the down file, if any, from the directory <i>service-directory</i>. This way, the service represented by the <i>service-directory</i> will be started and monitored as soon as a runsv process is started for that directory; the requested status of the service will be 'up'. This is the default.  </dd> 
<dt><b>--down | -d</b></dt> 
<dd>Touch a down file into the <i>service-directory</i>. This way the service represented by <i>service-directory</i> will not be automatically started when a runsv process is started for that directory. The requested status of the service will be 'down'. A service set to <b>--down</b> does not start automatically at boot or when a <b>runsvchdir</b>(8) takes place, but can still be started using the <b>sv</b>(8) program, e.g.: <p># sv up <i>service-name</i></p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SVDIR</b></dt> 
<dd>The environment variable $SVDIR overrides the default services directory <i>/etc/service/</i>.</dd>
</dl> <h2>FILES</h2>
<p>/etc/service/</p> <h2>SEE ALSO</h2>
<p>sv(8), runsv(8), runsvdir(8)</p>
<p>http://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
