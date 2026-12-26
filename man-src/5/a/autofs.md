---
title: "autofs(5)"
name: "autofs"
section: "5"
letter: "a"
url: "/docs/linux/man/5-autofs/"
description: "autofs – Format of the automounter maps"
---

<p>autofs – Format of the automounter maps</p> <h2>DESCRIPTION</h2>
<p>The automounter maps are FILE, NIS, NISPLUS or LDAP (including LDAP via SSS) referred to by the master map of the automounter (see <b><a href="/docs/linux/man/5-auto-master/">auto.master</a></b>(5)). These maps describe how file systems below the mount point of the map (given in the master map) are to be mounted. This page describes the <b>sun</b> map format; if another map format, other than <b>amd ,</b> is specified (e.g. <b>hesiod</b>), this documentation does not apply.</p>
<p>Indirect maps, except for the internal hosts map, can be changed on the fly and the automouter will recognize those changes on the next operation it performs on that map. Direct maps require a HUP signal be sent to the daemon to refresh their contents as does the master map.</p> <h2>SUN FORMAT</h2>
<p>This is a description of the text file format. Other methods of specifying these files may exist. All empty lines or lines beginning with # are ignored. The basic format of one line in such maps is:</p>
<p><b>key </b>[<b>-options</b>] <b>location</b></p>
<dl> 
<dt><b>key</b></dt> 
<dd>For indirect mounts this is the part of the path name between the mount point and the path into the filesystem when it is mounted. Usually you can think about the key as a sub-directory name below the autofs managed mount point. <p>For direct mounts this is the full path of each mount point. This map is always associated with the /- mount point in the master map.</p> </dd> 
<dt><b>options</b></dt> 
<dd>Zero or more options may be given. Options can also be given in the <b>auto.master</b> file in which case both values are cumulative (this is a difference from SunOS). The options are a list of comma separated options as customary for the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) command. <p>There are several special options</p> </dd>
</dl> <dl> 
<dt><b>-fstype=</b></dt> 
<dd>is used to specify a filesystem type if the filesystem is not of the default NFS type. This option is processed by the automounter and not by the mount command.</dd> 
<dt><b>-strict</b></dt> 
<dd>is used to treat errors when mounting file systems as fatal. This is important when multiple file systems should be mounted (`multi-mounts'). If this option is given, no file system is mounted at all if at least one file system can't be mounted.</dd> 
<dt><b>-use-weight-only</b></dt> 
<dd>is used to make the weight the sole factor in selecting a server when multiple servers are present in a map entry.</dd> 
<dt><b>-no-use-weight-only</b></dt> 
<dd>can be used to negate the option if it is present in the master map entry for the map but is not wanted for the given mount.</dd>
</dl> <dl> 
<dt><b>location</b></dt> 
<dd>The location specifies from where the file system is to be mounted. In the most cases this will be an NFS volume and the usual notation <i>host:pathname</i> is used to indicate the remote filesystem and path to be mounted. If the filesystem to be mounted begins with a / (such as local <i>/dev</i> entries or smbfs shares) a : needs to be prefixed (e.g. <i>:/dev/sda1</i>).</dd>
</dl> <h2>EXAMPLE</h2>
<p>Indirect map:</p>
 <pre>kernel	-ro,soft	ftp.kernel.org:/pub/linux
boot	-fstype=ext2	:/dev/hda1
windoze	-fstype=smbfs	://windoze/c
removable	-fstype=ext2	:/dev/hdd
cd	-fstype=iso9660,ro	:/dev/hdc
floppy	-fstype=auto	:/dev/fd0
server	-rw,hard	/ -ro myserver.me.org:/ \
			/usr myserver.me.org:/usr \
			/home myserver.me.org:/home</pre> <p>In the first line we have a NFS remote mount of the kernel directory on <i>ftp.kernel.org</i>. This is mounted read-only. The second line mounts an ext2 volume from a local ide drive. The third makes a share exported from a Windows machine available for automounting. The rest should be fairly self-explanatory. The last entry (the last three lines) is an example of a multi-map (see below).</p>
<p>If you use the automounter for a filesystem without access permissions (like <b>vfat</b>), users usually can't write on such a filesystem because it is mounted as user <b>root</b>. You can solve this problem by passing the option <i>gid=&lt;gid&gt;</i>, e.g. <i>gid=floppy</i>. The filesystem is then mounted as group <b>floppy</b> instead of <b>root</b>. Then you can add the users to this group, and they can write to the filesystem. Here's an example entry for an autofs map:</p>
 <pre>floppy-vfat  -fstype=vfat,sync,gid=floppy,umask=002  :/dev/fd0</pre> <p>Direct map:</p>
 <pre>/nfs/apps/mozilla	bogus:/usr/local/moxill
/nfs/data/budgets	tiger:/usr/local/budgets
/tst/sbin		bogus:/usr/sbin</pre>  <h2>FEATURES</h2> <h3>Map Key Substitution</h3>
<p>An &amp; character in the <b>location</b> is expanded to the value of the <b>key</b> field that matched the line (which probably only makes sense together with a wildcard key).</p> <h3>Wildcard Key</h3>
<p>A map key of * denotes a wild-card entry. This entry is consulted if the specified key does not exist in the map. A typical wild-card entry looks like this:</p>
 <pre>*	server:/export/home/&amp;</pre> <p>The special character '&amp;' will be replaced by the provided key. So, in the example above, a lookup for the key 'foo' would yield a mount of server:/export/home/foo.</p> <h3>Variable Substitution</h3>
<p>The following special variables will be substituted in the location field of an automounter map entry if prefixed with $ as customary from shell scripts (curly braces can be used to separate the field name):</p>
 <pre>ARCH	Architecture (uname -m)
CPU	Processor Type
HOST	Hostname (uname -n)
OSNAME	Operating System (uname -s)
OSREL	Release of OS (uname -r)
OSVERS	Version of OS (uname -v)</pre> <p>autofs provides additional variables that are set based on the user requesting the mount:</p>
 <pre>USER	The user login name
UID	The user login ID
GROUP	The user group name
GID	The user group ID
HOME	The user home directory
SHOST	Short hostname (domain part removed if present)</pre> <p>If a program map is used these standard environment variables will have a prefix of &quot;AUTOFS_&quot; to prevent interpreted languages like python from being able to load and execute arbitrary code from a user home directory.</p>
<p>Additional entries can be defined with the -Dvariable=Value map-option to <b><a href="/docs/linux/man/8-automount/">automount</a></b>(8).</p> <h3>Executable Maps</h3>
<p>A map can be marked as executable. A <b>program</b> map will be called with the key as an argument. It may return no lines of output if there's an error, or one or more lines containing a map entry (with \ quoting line breaks). The map entry corresponds to what would normally follow a map key.</p>
<p>An executable map can return an error code to indicate the failure in addition to no output at all. All output sent to stderr is logged into the system logs.</p> <h3>Multiple Mounts</h3>
<p>A <b>multi-mount map</b> can be used to name multiple filesystems to mount. It takes the form:</p>
 <pre><b>key [ -options ] [[/] location [/relative-mount-point [ -options ] location...]...</b></pre> 
<p>This may extend over multiple lines, quoting the line-breaks with `\´. If present, the per-mountpoint mount-options are appended to the default mount-options. This behaviour may be overridden by the append_options configuration setting.</p> <h3>Replicated Server</h3>
<p>A mount location can specify multiple hosts for a location, portentially with a different export path for the same file system. Historically these different locations are read-only and provide the same replicated file system.</p>
 <pre>Multiple replicated hosts, same path:
&lt;path&gt; host1,host2,hostn:/path/path
Multiple hosts, some with same path, some with another
&lt;path&gt; host1,host2:/blah host3:/some/other/path
Multiple replicated hosts, different (potentially) paths:
&lt;path&gt; host1:/path/pathA host2:/path/pathB
Multiple weighted, replicated hosts same path:
&lt;path&gt; host1(5),host2(6),host3(1):/path/path
Multiple weighted, replicated hosts different (potentially) paths:
&lt;path&gt; host1(3):/path/pathA host2(5):/path/pathB
Anything else is questionable and unsupported, but these variations will also work:
&lt;path&gt; host1(3),host:/blah</pre> <h2>UNSUPPORTED</h2>
<p>This version of the automounter supports direct maps stored in FILE, NIS, NISPLUS and LDAP (including LDAP via SSS) only.</p> <h2>AMD FORMAT</h2>
<p>This is a description of the text file format. Other methods of specifying mount map entries may be required for different map sources. All empty lines or lines beginning with # are ignored. The basic format of one line in such maps is:</p>
<p><b>key location-list</b></p>
<dl> 
<dt><b>key</b></dt> 
<dd>A <b>key</b> is a path (or a single path component alone) that may end in the wildcard key, &quot;*&quot;, or the wildcard key alone and must not begin with the &quot;/&quot; character.</dd> 
<dt><b>location-list</b></dt> 
<dd>Following the <b>key</b> is a mount <b>location-list</b>.</dd> 
<dt>A <b>location-list</b> list has the following syntax:</dt> 
 
<dt><b>location[ location[ ... ]] [|| location[ location[ ... ]]</b></dt> 

</dl>
<p>A mount <b>location-list</b> can use the cut operator, <b>||</b>, to specify locations that should be tried if none of the locations to the left of it where selected for a mount attempt.</p>
<p>A mount <b>location</b> consists of an optional colon separated list of <b>selectors</b>, followed by a colon separated list of <b>option:=value</b> pairs.</p>
<p>The <b>selectors</b> that may be used return a value or boolean result. Those that return a value may be to used with the comparison operators <b>==</b> and <b>!=</b> and those that return a boolean result may be negated with the <b>!</b>.</p>
<p>For a <b>location</b> to be selected for a mount attempt all of its <b>selectors</b> must evaluate to true. If a <b>location</b> is selected for a mount attempt and succeeds the lookup is completed and returns success. If the mount attempt fails the procedure continues with the next <b>location</b> until they have all been tried.</p>
<p>In addition, some <b>selectors</b> take no arguments, some one argument and others optionally take two arguments.</p>
<p>The <b>selectors</b> that take no arguments are:</p> <dl> 
<dt><b>arch</b></dt> 
<dd>The machine architecture which, if not set in the configuration, is obtained using <a href="/docs/linux/man/2-uname/">uname</a>(2).</dd> 
<dt><b>karch</b></dt> 
<dd>The machine kernel architecture which, if not set in the configuration, is obtained using <a href="/docs/linux/man/2-uname/">uname</a>(2).</dd> 
<dt><b>os</b></dt> 
<dd>The operating system name, if not set in the configuration, is obtained using <a href="/docs/linux/man/2-uname/">uname</a>(2).</dd> 
<dt><b>osver</b></dt> 
<dd>The operating system version, if not set in the configuration, is obtained using <a href="/docs/linux/man/2-uname/">uname</a>(2).</dd> 
<dt><b>full_os</b></dt> 
<dd>The full operating system name, if not set in the configuration this selector has no value.</dd> 
<dt><b>vendor</b></dt> 
<dd>The operating system vendor name, if not set in the configuration this selector has the value &quot;unknown&quot;.</dd> 
<dt><b>byte</b></dt> 
<dd>The endianness of the hardware.</dd> 
<dt><b>cluster</b></dt> 
<dd>The name of the local cluster. It has a value only if it is set in the configuration.</dd> 
<dt><b>autodir</b></dt> 
<dd>The base path under which external mounts are done if they are needed. Most mounts are done in place but some can't be and this is the base path under which those mounts will be done.</dd> 
<dt><b>domain</b></dt> 
<dd>The local domain name. It is set to the value of the configuration option <b>sub_domain</b>. If sub_domain is not given in the configuration it is set to the domain part of the local host name, as given by <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2).</dd> 
<dt><b>host</b></dt> 
<dd>The local host name, without the domain part, as given by <a href="/docs/linux/man/2-gethostname/">gethostname</a>(2).</dd> 
<dt><b>hostd</b></dt> 
<dd>The full host name. If <b>sub_domain</b> is given in the configuration this is set to the contatenation of <b>host</b> and <b>sub_domain</b> deperated by a <b>.</b>. If <b>sub_domain</b> is not set in the configuration the value of <b>domain</b> is used instead of <b>sub_domain</b>.</dd> 
<dt><b>uid</b></dt> 
<dd>The numeric value of the uid of the user that first requested the mount. Note this is usual the same as that used by amd but can be different within autofs.</dd> 
<dt><b>gid</b></dt> 
<dd>The numeric value of the gid of the user that first requested the mount. Note this is usual the same as that used by amd but can be different within autofs.</dd> 
<dt><b>key</b></dt> 
<dd>The string value of the key being looked up.</dd> 
<dt><b>map</b></dt> 
<dd>The string value of the map name used to lookup <b>key</b>s.</dd> 
<dt><b>path</b></dt> 
<dd>The string value of the full path to the mount being requested.</dd> 
<dt><b>dollar</b></dt> 
<dd>Evaluates to the string &quot;$&quot;.</dd>
</dl> <dl> 
<dt>The <b>selectors</b> that take one argument are:</dt> 

</dl> <dl> 
<dt><b>in_network(network) , network(network) , netnumber(network) , wire(network)</b></dt> 
<dd>These <b>selectors</b> are all the same. <b>in_network()</b> is the preferred usage. The <b>network</b> argument is an address (which may include a subnet mask) or network name. The function compares <b>network</b> against each interface and returns true if <b>network</b> belongs to the network the interface is connected to.</dd> 
<dt><b>xhost(hostname)</b></dt> 
<dd>The <b>xhost()</b> selector compares <b>hostname</b> to the <b>${host}</b> and if it doesn't match it attempts to lookup the cannonical name of <b>hostname</b> and compares it to <b>${host}</b> as well.</dd> 
<dt><b>exists(filename)</b></dt> 
<dd>Returns true if <b>filename</b> exits as determined by <a href="/docs/linux/man/2-lstat/">lstat</a>(2).</dd> 
<dt><b>true()</b></dt> 
<dd>Evaluates to true, the argument is ignored and may be empty.</dd> 
<dt><b>false()</b></dt> 
<dd>Evaluates to false, the argument is ignored and may be empty.</dd>
</dl> <dl> 
<dt>The <b>selectors</b> that take up to two arguments are:</dt> 

</dl> <dl> 
<dt><b>netgrp(netgroup[,hostname])</b></dt> 
<dd>The <b>netgrp()</b> selector returns true if <b>hostname</b> is a member of the netgroup <b>netgroup</b>. If <b>hostname</b> is not given <b>${host}</b> is used for the comparison.</dd> 
<dt><b>netgrpd(netgroup[,hostname])</b></dt> 
<dd>The <b>netgrpd()i</b> selector behaves the same as <b>netgrp()</b> except that if <b>hostname</b> is not given <b>${hostd}</b>, the fully qualified hostname, is used instead of <b>${host}</b>.</dd>
</dl> <dl> 
<dt>The <b>options</b> that may be used are:</dt> 

</dl> <dl> 
<dt><b>type</b></dt> 
<dd>This is the mount filesystem <b>type</b>. It can have a value of <b>auto</b>, <b>link</b>, <b>linkx</b>, <b>host</b>, <b>lofs</b>, <b>ext2-4</b>, <b>xfs</b>, <b>nfs</b>, <b>nfsl</b> or <b>cdfs</b>. Other types that are not yet implemented or are not available in autofs are <b>nfsx</b>, <b>lustre</b>, <b>jfs</b>, <b>program</b>, <b>cachefs</b> and <b>direct</b>.</dd> 
<dt><b>maptype</b></dt> 
<dd>The <b>maptype</b> option specifies the type of the map source and can have a value of <b>file</b>, <b>nis</b>, <b>nisplus</b>, <b>exec</b>, <b>ldap</b> or <b>hesiod</b>. Map sources either not yet implemented or not available in autofs are <b>sss</b>, <b>ndbm</b>, <b>passwd</b> and <b>union</b>.</dd> 
<dt><b>fs</b></dt> 
<dd>The option <b>fs</b> is used to specify the local filesystem. The meaning of this option (and whether or not it is used) is dependent on the mount filesystem <b>type</b>.</dd> 
<dt><b>rhost</b></dt> 
<dd>The remote host name for network mount requests.</dd> 
<dt><b>rfs</b></dt> 
<dd>The remote host filesystem path for network mount requests.</dd> 
<dt><b>dev</b></dt> 
<dd>Must resolve to the device file for local device mount requests.</dd> 
<dt><b>sublink</b></dt> 
<dd>The <b>sublink</b> option is used to specify a subdirectory within the mount location to which this entry will point.</dd> 
<dt><b>pref</b></dt> 
<dd>The <b>pref</b> option is used to specify a prefix that is prepended to the lookup key before looking up the map entry key.</dd> 
<dt><b>opts</b></dt> 
<dd>The <b>opts</b> option is used to specify mount options to be used for the mount. If a &quot;<b>-</b>&quot; is given it is ignored. Options that may be used are dependent on the mount filesystem.</dd> 
<dt><b>addopts</b></dt> 
<dd>The <b>addopts</b> option is used to specify additional mount options used in addition to the default mount options for the mount location.</dd> 
<dt><b>remopts</b></dt> 
<dd>The <b>addopts</b> option is used to specify mount options used instead the options given in <b>opts</b> when the mount location is on a remote retwork.</dd>
</dl> <dl> 
<dt>A number of <b>options</b> aren't available or aren't yet implemented</dt> 
<dd>within autofs, these are:</dd>
</dl> <dl> 
<dt><b>cache</b></dt> 
<dd>The <b>cache option</b> isn't used by autofs. The map entry cache is continually updated and stale entries cleaned on re-load when map changes are detected so these configuration entries are not used. The <b>regex</b> map key matching is not implemented and may not be due to the potential overhead of the full map scans needed on every key lookup.</dd> 
<dt><b>cachedir</b></dt> 
<dd>The <b>cachefs</b> filesystem is not available on Linux, a different implementation is used for caching network mounted file systems.</dd> 
<dt><b>mount , unmount , umount</b></dt> 
<dd>These <b>options</b> are used by the amd <b>program</b> mount type which is not yet implemented.</dd> 
<dt><b>delay</b></dt> 
<dd>This <b>option</b> is not used by the autofs implementation and is ignored.</dd>
</dl> <h2>FEATURES</h2> <h3>Key Matching</h3>
<p>The amd parser key matching is unusual.</p>
<p>The key string to be looked up is constructed by prepending the prefix, if there is one.</p>
<p>The resulting relative path string is matched by first trying the sting itself. If no match is found the last component of the key string is replaced with the wildcard match character (&quot;*&quot;) and a wildcard match is attempted. This process continues until a match is found or until the last match, against the wildcard match key alone, fails to match a map entry and the key lookup fails.</p> <h3>Macro Usage</h3>
<p>Macros are used a lot in the autofs amd implementation.</p>
<p>Many of the option values are set as macro variables corresponding to the option name during the map entry parse. So they may be used in subsequent option values. Beware though, the order in which option values is not necessarily left to right so you may get unexpected results.</p> <h2>EXAMPLE</h2>
<p>Example NFS mount map:</p>
<p>Assuming we have the autofs master map entry:</p>
 <pre>/test	file,amd:/etc/amd.test</pre> <p>And the following map in /etc/amd.test:</p>
 <pre>/defaults	type:=nfs;rhost:=bilbo
apps	rfs:=/autofs
util	rhost:=zeus;rfs:=/work/util
local	rfs:=/shared;sublink:=local</pre> <p>In the first line we have an NFS remote mount of the exported directory /autofs from host bilbo which would be mounted on /test/apps. Next another nfs mount for the exported directory /work/util from host zeus. This would be mounted on /test/util.</p>
<p>Finally, we have an example of the use of the <b>sublink</b> option. In this case the filesystem bilbo:/shared would be mounted on a path external the automount directory (under the directory given by configuration option auto_dir) and the path /test/local either symlinked or bind mounted (depending on the setting autofs_use_lofs) to the &quot;local&quot; subdirectory of the external mount.</p> <h2>NOTES</h2>
<p>To be able to use IPv6 within autofs maps the package must be build to use the libtirpc library for its RPC communications. This is because the glibc RPC implementation doesn't support IPv6 and is deprecated so this is not likely to change.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-automount/">automount</a></b>(8), <b><a href="/docs/linux/man/5-auto-master/">auto.master</a></b>(5), <b><a href="/docs/linux/man/8-autofs/">autofs</a></b>(8), <b><a href="/docs/linux/man/5-autofs-conf/">autofs.conf</a></b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/5-autofs_ldap_auth-conf/">autofs_ldap_auth.conf</a></b>(5).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christoph Lameter &lt;chris@waterf.org&gt;, for the Debian GNU/Linux system. Edited by H. Peter Avian &lt;hpa@transmeta.com&gt;, Jeremy Fitzhardinge &lt;jeremy@goop.org&gt; and Ian Kent &lt;raven@themaw.net&gt;.</p>
