---
title: "SVN::Notify::Mirror::Rsync(3)"
name: "svn-notify-mirror-rsync"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-mirror-rsync/"
description: "SVN::Notify::Mirror::Rsync – Mirror a repository path via Rsync"
---

<p>SVN::Notify::Mirror::Rsync – Mirror a repository path via Rsync</p> <h2>SYNOPSIS</h2>
<p>Use svnnotify in post-commit:</p><pre><code>  svnnotify --repos-path "$1" --revision "$2" \
   --handler Mirror::Rsync --to "/path/to/local/htdocs" \
   [--svn-binary /full/path/to/svn] \
   --rsync-host remote_server \
   [--rsync-delete=[yes|no]] \
   [--rsync-dest "/path/on/remote/server"] \
   [--rsync-args arg1 [--rsync-args arg2...]]
   [[--rsync-ssh] [--ssh-user remote_user] \
   [--ssh-identity /home/user/.ssh/id_rsa]]</code></pre><p>or better yet, use SVN::Notify::Config for a more sophisticated setup:</p><pre><code>  #!/usr/bin/perl -MSVN::Notify::Config=$0
  --- #YAML:1.0
  '':
    PATH: "/usr/bin:/usr/local/bin"
  'path/in/repository':
    handler: Mirror
    to: "/path/to/www/htdocs"
  'some/other/path/in/repository':
    handler: Mirror
    to: "/path/to/local/www/htdocs"
    rsync-host: "remote_host"
    rsync-dest: "/path/on/remote/www/htdocs"
    ssh-user: "remote_user"
    ssh-identity: "/home/user/.ssh/id_rsa"</code></pre><h2>DESCRIPTION</h2>
<p>Keep a directory in sync with a portion of a Subversion repository. Typically used to keep a development web server in sync with the changes made to the repository. This directory can either be on the same box as the repository itself, or it can be remote (via SSH connection).</p> <h2>USAGE</h2>
<p>Depending on whether the target is a &quot;Local Mirror&quot; or a Remote Mirror, there are different options available. All options are available either as a commandline option to svnnotify or as a hash key in SVN::Notify::Config (see their respective documentation for more details).</p> <h3>Working Copy on Local host</h3>
<p>Because 'svn export' is not able to be consistently updated, the local rsync'd directory must be a full working copy. The remote server will only contain the ordinary files (no Subversion admin files).</p>
<p>The files in the working copy must be writeable (preferrably owned) by the user identity executing the hook script (this is the user identity that is running Apache or svnserve respectively).</p> <h2>Local Mirror</h2>
<p>Please see SVN::Notify::Mirror for details.</p> <h3>Remote Mirror</h3>
<p>Used for directories not located on the same machine as the repository itself. Typically, this might be a production web server located in a DMZ, so special consideration must be paid to security concerns. In particular, the remote mirror server may not be able to directly access the repository box.</p>
<ul> <li>rsync-host <p>This value is required and must be the hostname or IP address of the remote host (where the mirror directories reside).</p> </li> <li>rsync-delete <p>The default mode of operation is to delete remote files which are not present in the local working copy. NOTE: this will <b>delete</b> any unversioned files in the remote directory tree. Unless you have all of your files under version control, you should pass the &quot;--no-rsync-delete&quot; or &quot;--rsync-delete no&quot; option.</p> </li> <li>rsync-dest <p>This optional value specifies the path to update on the remote host. If you do not specify this value, the same path as passed in as the &quot;--to&quot; parameter will be used (this may not be what you meant to do).</p> </li> <li>rsync-args <p>This optional parameter can be used to pass additional commandline options to the rsync command. You can use this multiple times in order to pass multiple options. The default args are &quot;--archive --compress&quot;. See the &quot;rsync-ssh&quot; options for using SSH instead of RSH (rather than pass those commands via &quot;--rsync-args&quot;</p> </li> <li>rsync-ssh <p>This optional parameter signals that you wish to use SSH instead of whatever the default remote shell program is configured in your copy of rsync. You may need to set one or more of the &quot;ssh-*&quot; parameters as well.</p> </li> <li>ssh-user <p>If the remote user is different than the local user executing the postcommit script, you can specify it with this parameter. You would often use this in conjunction with the next parameter.</p> </li> <li>ssh-identity <p>This value may be optional and should be the full path to the local identity file being used to authenticate with the remote host. If you are setting the ssh-user to be something other than the local user name, you will typically also have to set the ssh-identity.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>John Peacock &lt;jpeacock@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2008 John Peacock</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>SVN::Notify, SVN::Notify::Config, SVN::Notify::Mirror</p>
