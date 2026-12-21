---
title: "systemd-sysusers(8)"
name: "systemd-sysusers"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-sysusers/"
description: "systemd-sysusers, systemd-sysusers.service – Allocate system users and groups"
---

<p>systemd-sysusers, systemd-sysusers.service – Allocate system users and groups</p> <h2>SYNOPSIS</h2>
<p>systemd-sysusers [OPTIONS...] [CONFIGFILE...]</p><p>systemd-sysusers.service</p><h2>DESCRIPTION</h2>
<p><b>systemd-sysusers</b> creates system users and groups, based on files in the format described in <b>sysusers.d</b>(5).</p>
<p>If invoked with no arguments, directives from the configuration files found in the directories specified by <b>sysusers.d</b>(5) are executed. When invoked with positional arguments, if option <b>--replace=</b><b></b><i>PATH</i> is specified, arguments specified on the command line are used instead of the configuration file <i>PATH</i>. Otherwise, just the configuration specified by the command line arguments is executed. If the string &quot;-&quot; is specified instead of a filename, the configuration is read from standard input. If the argument is a file name (without any slashes), all configuration directories are searched for a matching file and the file found that has the highest priority is executed. If the argument is a path, that file is used directly without searching the configuration directories for any other matching file.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--root=</b><b></b><i>root</i></p>
<p>Takes a directory path as an argument. All paths will be prefixed with the given alternate <i>root</i> path, including config search paths.</p><p>Note that this is not a sandboxing or security feature. <b>sysusers.d</b>(5) definitions are potentially not processed in a hermetic fashion to the specified root.</p>
<p>Added in version 215.</p> <p><b>--image=</b><b></b><i>image</i></p>
<p>Takes a path to a disk image file or block device node. If specified all operations are applied to file system in the indicated disk image. This is similar to <b>--root=</b> but operates on file systems stored in disk images or block devices. The disk image should either contain just a file system or a set of file systems within a GPT partition table, following the <b>UAPI.2 Discoverable Partitions Specification</b>[1]. For further information on supported disk images, see <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)'s switch of the same name.</p><p>Added in version 247.</p> <p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b>systemd.image-policy</b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>--replace=</b><b></b><i>PATH</i></p>
<p>When this option is given, one or more positional arguments must be specified. All configuration files found in the directories listed in <b>sysusers.d</b>(5) will be read, and the configuration given on the command line will be handled instead of and with the same priority as the configuration file <i>PATH</i>.</p><p>This option is intended to be used when package installation scripts are running and files belonging to that package are not yet available on disk, so their contents must be given on the command line, but the admin configuration might already exist and should be given higher priority.</p>
<p><b>Example 1. RPM installation script for radvd</b></p>
 <pre>echo 'u radvd - &quot;radvd daemon&quot;' | \
          systemd-sysusers --replace=/usr/lib/sysusers.d/radvd.conf -</pre> <p>This will create the radvd user as if /usr/lib/sysusers.d/radvd.conf was already on disk. An admin might override the configuration specified on the command line by placing /etc/sysusers.d/radvd.conf or even /etc/sysusers.d/00-overrides.conf.</p>
<p>Note that this is the expanded form, and when used in a package, this would be written using a macro with &quot;radvd&quot; and a file containing the configuration line as arguments.</p>
<p>Added in version 238.</p> <p><b>--dry-run</b></p>
<p>Process the configuration and figure out what entries would be created, but do not actually write anything.</p><p>Added in version 250.</p> <p><b>--inline</b></p>
<p>Treat each positional argument as a separate configuration line instead of a file name.</p><p>Added in version 238.</p> <p><b>--cat-config</b></p>
<p>Copy the contents of config files to standard output. Before each file, the filename is printed as a comment.</p>
<p><b>--tldr</b></p>
<p>Copy the contents of config files to standard output. Only the &quot;interesting&quot; parts of the configuration files are printed, comments and empty lines are skipped. Before each file, the filename is printed as a comment.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-sysusers</b> supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b>systemd.exec</b>(5) for details). The following credentials are used when passed in:</p>
<p><i>passwd.hashed-password.</i><i></i><i>user</i></p>
<p>A UNIX hashed password string to use for the specified user, when creating an entry for it. This is particularly useful for the &quot;root&quot; user as it allows provisioning the default root password to use via a unit file drop-in or from a container manager passing in this credential. Note that setting this credential has no effect if the specified user account already exists. This credential is hence primarily useful in first boot scenarios or systems that are fully stateless and come up with an empty /etc/ on every boot.</p><p>Added in version 249.</p> <p><i>passwd.plaintext-password.</i><i></i><i>user</i></p>
<p>Similar to &quot;passwd.hashed-password.<i>user</i>&quot; but expect a literal, plaintext password, which is then automatically hashed before used for the user account. If both the hashed and the plaintext credential are specified for the same user the former takes precedence. It's generally recommended to specify the hashed version; however in test environments with weaker requirements on security it might be easier to pass passwords in plaintext instead.</p><p>Added in version 249.</p> <p><i>passwd.shell.</i><i></i><i>user</i></p>
<p>Specifies the shell binary to use for the specified account when creating it.</p><p>Added in version 249.</p> <p><i>sysusers.extra</i></p>
<p>The contents of this credential may contain additional lines to operate on. The credential contents should follow the same format as any other sysusers.d/ drop-in. If this credential is passed it is processed after all of the drop-in files read from the file system.</p><p>Added in version 252.</p> <p>Note that by default the systemd-sysusers.service unit file is set up to inherit the &quot;passwd.hashed-password.root&quot;, &quot;passwd.plaintext-password.root&quot;, &quot;passwd.shell.root&quot; and &quot;sysusers.extra&quot; credentials from the service manager. Thus, when invoking a container with an unpopulated /etc/ for the first time it is possible to configure the root user's password to be &quot;systemd&quot; like this:</p>
 <pre># systemd-nspawn --image=... --set-credential=passwd.hashed-password.root:'$y$j9T$yAuRJu1o5HioZAGDYPU5d.$F64ni6J2y2nNQve90M/p0ZP0ECP/qqzipNyaY9fjGpC' ...</pre> <p>Note again that the data specified in this credential is consulted only when creating an account for the first time, it may not be used for changing the password or shell of an account that already exists.</p>
<p>Use <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1) for generating UNIX password hashes from the command line.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sysusers.d</b>(5), <b>Users, Groups, UIDs and GIDs on systemd systems</b>[2], <b>systemd.exec</b>(5), <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
<dl> 
<dt> 2.</dt> 
<dd>Users, Groups, UIDs and GIDs on systemd systems</dd>
</dl>
<p>https://systemd.io/UIDS-GIDS</p>
