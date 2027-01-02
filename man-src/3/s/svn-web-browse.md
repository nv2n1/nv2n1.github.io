---
title: "SVN::Web::Browse(3)"
name: "svn-web-browse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-browse/"
description: "SVN::Web::Browse – SVN::Web action to browse a Subversion repository"
---

<p>SVN::Web::Browse – SVN::Web action to browse a Subversion repository</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    browse:
      class: SVN::Web::Browse
      action_menu:
        show:
          - directory
        link_text: (browse directory)
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Returns a file/directory listing for the given repository path.</p> <h2>OPTIONS</h2>
<dl> 
<dt>rev</dt> 
<dd>The repository revision to show. Defaults to the repository's youngest revision.</dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<dl> 
<dt>at_head</dt> 
<dd>A boolean value, indicating whether or not the user is currently browsing the HEAD of the repository.</dd> 
<dt>context</dt> 
<dd>Always &quot;directory&quot;.</dd> 
<dt>entries</dt> 
<dd>A list of hash refs, one for each file and directory entry in the browsed path. The list is ordered with directories first, then files, sorted alphabetically. <p>Each hash ref has the following keys.</p> </dd>
</dl> <dl> 
<dt>name</dt> 
<dd>The entry's name.</dd> 
<dt>path</dt> 
<dd>The entry's full path.</dd> 
<dt>rev</dt> 
<dd>The entry's most recent interesting revision.</dd> 
<dt>size</dt> 
<dd>The entry's size, in bytes. The empty string '' for directories.</dd> 
<dt>type</dt> 
<dd>The entry's &quot;svn:mime-type&quot; property. Not set for directories.</dd> 
<dt>author</dt> 
<dd>The userid that committed the most recent interesting revision for this entry.</dd> 
<dt>date</dt> 
<dd>The date of the entry's most recent interesting revision, formatted according to &quot;Time and date formatting&quot; in SVN::Web.</dd> 
<dt>msg</dt> 
<dd>The log message for the entry's most recent interesting revision.</dd>
</dl> 
<dl> 
<dt>rev</dt> 
<dd>The repository revision that is being browsed. Will be the same as the &quot;rev&quot; parameter given to the action, unless that parameter was not set, in which case it will be the repository's youngest revision.</dd> 
<dt>youngest_rev</dt> 
<dd>The repository's youngest revision.</dd>
</dl> <h2>EXCEPTIONS</h2>
<dl> 
<dt>(path %1 does not exist in revision %2)</dt> 
<dd>The given path is not present in the repository at the given revision.</dd> 
<dt>(path %1 is not a directory in revision %2)</dt> 
<dd>The given path exists in the repository at the given revision, but is not a directory. This action is only used to browse directories.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
