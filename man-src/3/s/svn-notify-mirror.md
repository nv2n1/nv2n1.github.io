---
title: "SVN::Notify::Mirror(3)"
name: "svn-notify-mirror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-mirror/"
description: "SVN::Notify::Mirror – Keep a mirrored working copy of a repository path"
---

<p>SVN::Notify::Mirror – Keep a mirrored working copy of a repository path</p> <h2>SYNOPSIS</h2>
<p>Use svnnotify in post-commit:</p><pre><code>  svnnotify --repos-path "$1" --revision "$2" \
   --handler Mirror --to "/path/to/www/htdocs" \
   [--svn-binary /full/path/to/svn] \
   [--tag-regex "regex"]
   [--minimal]</code></pre><p>or better yet, use SVN::Notify::Config for a more sophisticated setup:</p><pre><code>  #!/usr/bin/perl -MSVN::Notify::Config=$0
  --- #YAML:1.0
  '':
    PATH: "/usr/bin:/usr/local/bin"
  'path/in/repository':
    handler: Mirror
    minimal: 1
    to: "/path/to/www/htdocs"
  'some/other/path/in/repository':
    handler: Mirror
    to: "/path/to/remote/www/htdocs"
  'some/project/tags':
    handler: Mirror
    to: "/path/to/another/dir"
    tag-regex: "TRUNK-"</code></pre><h2>DESCRIPTION</h2>
<p>Keep a directory in sync with a portion of a Subversion repository. Typically used to keep a development web server in sync with the changes made to the repository. This directory can either be on the same box as the repository itself, or it can be remote (via SSH connection).</p> <h2>USAGE</h2>
<p>Depending on whether the target is a &quot;Local Mirror&quot; or a Remote Mirror, there are different options available. All options are available either as a commandline option to svnnotify or as a hash key in SVN::Notify::Config (see their respective documentation for more details).</p> <h3>Common Options</h3>
<p>In addition to all of the options available to svnnotify, there is a single global option that affects both &quot;Local Mirror&quot; and Remote Mirror targets:</p>
<dl> 
<dt>minimal</dt> 
<dd>If the &quot;--minimal&quot; flag is passed on the commandline (or a hash entry created in a config file), then the update will occur at the shortest common path of all files/dirs that are changed for that revision. For example, using the example config file above, the following changes occured in rev 23:  <pre>  Changed paths:
    M path/in/repository/subdir/subdir2/file.1
    A path/in/repository/subdir/file.2
    M path/in/repository/subdir/subdir3/file.3
    </pre> <p><b>and</b> the checked-out mirror was in &quot;/path/to/www/htdocs&quot;, then the update would be executed in the &quot;/path/to/www/htdocs/subdir&quot; directory. This is the shorted common path of the updated files.</p> <p>NOTE: when using the SVN::Notify::Config mode, the matching path (in the above example &quot;path/in/repository&quot;) is stripped off of the shortest common path prior to appending that to the destination path (the &quot;to:&quot; key). It is assumed that a matching key is the &quot;root&quot; of the working copy.</p> </dd>
</dl> <h3>Working Copy on Mirror</h3>
<p>Because 'svn export' is not able to be consistently updated, the sync'd directory must be a full working copy, and if you are running Apache, you should add lines like the following to your Apache configuration file:</p>

<pre>  # Disallow browsing of Subversion working copy
  # administrative directories.
  &lt;DirectoryMatch &quot;^/.*/\.svn/&quot;&gt;
   Order deny,allow
   Deny from all
  &lt;/DirectoryMatch&gt;
</pre>
<p>The files in the working copy must be writeable (preferrably owned) by the user identity executing the hook script (this is the user identity that is running Apache or svnserve respectively).</p> <h3>Local Mirror</h3>
<p>Used for directories local to the repository itself (NFS or other network mounted drives count). The only required options are:</p>
<ul> <li>handler = Mirror <p>Specifies that this module is called to process the Notify event.</p> </li> <li>to = /path/to/working/copy <p>Specified which directory should be updated.</p> </li>
</ul> <h3>Remote Mirror</h3>
<p>Used for mirrors on some other box, e.g. a web server in a DMZ network. See SVN::Notify::Mirror::SSH or SVN::Notify::Mirror::Rsync for more details. All &quot;ssh-*&quot; options are now deprecated in the base class and support for them will be removed in the next major release. Please update your configurations (see SVN::Notify::Mirror::SSH for details).</p> <h3>Methods of Mirroring</h3>
<p>There are two schemes to keep a directory synced to a path in the repository:</p>
<dl> 
<dt>1. Update a checked out working copy</dt> 
<dd>This is the normal mode of operation and is commonly used to keep a test web server in sync with the repository on every commit.</dd> 
<dt>2. Switch a working copy to a new tag</dt> 
<dd>This is the preferred method when you want to keep a production web server up to date with only specific revisions, through the use of smart tagging.</dd>
</dl>
<p>For the latter case, SVN::Notify::Mirror can be configured to monitor a path in the repository and only trigger an update when the path matches a specific regular expression, and do so by switching the mirrored path to the new tag.</p>
<dl> 
<dt>•</dt> 
<dd>tag-regex <p>This optional parameter works with any &quot;Local Mirror&quot; or &quot;Remote Mirror&quot;, using any of the applicable transfer methods (currently local, SSH, or Rsync). The &quot;--tag-regex&quot; parameter takes a string which will be interpreted as a conventional Perl regex, and only those repository paths which match the regex will be updated. The regex also determines what the mirrored directory will be switched to.</p> <p>For example, using a SVN::Notify::Config file (which is the most useful way to employ this option):</p>  <pre>  #!/usr/bin/perl -MSVN::Notify::Config=$0
  --- #YAML:1.0
  '':
    PATH: &quot;/usr/bin:/usr/local/bin&quot;
  'project1/trunk':
    handler: Mirror
    to: &quot;/path/to/test/htdocs&quot;
  'project1/tags':
    handler: Mirror
    to: &quot;/path/to/production/htdocs&quot;
    tag-regex: &quot;TRUNK-&quot;
    </pre> <p>This would have the effect of keeping the path &quot;/path/to/test/htdocs&quot; in sync on every commit, but &quot;/path/to/production/htdocs&quot; would be switched only when a tag was created in &quot;project1/tags&quot; that matched the string &quot;TRUNK-&quot;. <b>NOTE:</b> this is not a sophisticated regex; in particular you should not employ anchors, since the URL is not split into repos-root and path segments before testing.</p> <p>To initialize the switch directory, you must perform an initial checkout like this:</p>  <pre> $ svn checkout file://$REPOS/project1/tags/TRUNK-0_0_1
    </pre> <p>where &quot;TRUNK-0_0_1&quot; is the name of any path in the &quot;.../tags/&quot; folder.</p> </dd>
</dl> <h2>PREREQUISITES (Optional and otherwise)</h2>
<p>The only mandatory prerequisite is SVN::Notify (obviously), but the presence of several other modules will enable other features:</p>
<dl> 
<dt>SVN::Notify::Config</dt> 
<dd>Permits a YAML config file to be used as the entire postcommit script, like the second example in the SYNOPSIS above.</dd> 
<dt>Net::SSH</dt> 
<dd>Required to use SSH to update a remote working copy. See SVN::Notify::Mirror::SSH for usage of that transport method.</dd> 
<dt>File::Rsync</dt> 
<dd>Required to use rsync to update a remote working copy See SVN::Notify::Mirror::RSync for usage of that transport method..</dd>
</dl>
<p>If you install any of these modules after installing SVN::Notify::Mirror, those features will be available immediately (though you can rerun the install in order to see the tests).</p> <h2>AUTHOR</h2>
<p>John Peacock &lt;jpeacock@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2008 John Peacock</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>SVN::Notify, SVN::Notify::Config</p>
