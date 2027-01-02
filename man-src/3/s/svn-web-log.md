---
title: "SVN::Web::Log(3)"
name: "svn-web-log"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-log/"
description: "SVN::Web::Log – SVN::Web action to show log messages for a repository path"
---

<p>SVN::Web::Log – SVN::Web action to show log messages for a repository path</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    log:
      class: SVN::Web::Log
      action_menu:
        show:
          - file
          - directory
        link_text: (view revision log)
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Shows log messages (in reverse order) for interesting revisions of a given file or directory in the repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt>limit</dt> 
<dd>The number of log entries to retrieve. The default is 20.</dd> 
<dt>rev</dt> 
<dd>The repository revision to start with. The default is the repository's youngest revision.</dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<dl> 
<dt>context</dt> 
<dd>Either &quot;directory&quot; or &quot;file&quot;.</dd> 
<dt>at_head</dt> 
<dd>A boolean value, true if the log starts with the most recent revision.</dd> 
<dt>at_oldest</dt> 
<dd>A boolean value, true if the list of revisions (&quot;revs&quot;) includes the oldest revision for this path.</dd> 
<dt>isdir</dt> 
<dd>A boolean value, true if the given path is a directory.</dd> 
<dt>rev</dt> 
<dd>The repository revision that the log starts with.</dd> 
<dt>revs</dt> 
<dd>A list of hashes. Each entry corresponds to a particular repository revision, and has the following keys.</dd>
</dl> <dl> 
<dt>rev</dt> 
<dd>The repository revision this entry is for.</dd> 
<dt>youngest_rev</dt> 
<dd>The repository's youngest revision.</dd> 
<dt>author</dt> 
<dd>The author of this change.</dd> 
<dt>date</dt> 
<dd>The date of this change, formatted according to &quot;Time and date formatting&quot; in SVN::Web.</dd> 
<dt>msg</dt> 
<dd>The log message for this change.</dd> 
<dt>paths</dt> 
<dd>A list of hashes containing information about the paths that were changed with this commit. Each hash key is the path name that was modified with this commit. Each key is a hash ref of extra information about the change to this path. These hash refs have the following keys.</dd>
</dl> <dl> 
<dt>action</dt> 
<dd>A single letter indicating the action that was carried out on the path. A file was either added &quot;A&quot;, modified &quot;M&quot;, replaced &quot;R&quot;, or deleted &quot;D&quot;.</dd> 
<dt>copyfrom</dt> 
<dd>If the file was copied from another file then this is the path of the source of the copy.</dd> 
<dt>copyfromrev</dt> 
<dd>If the file was copied from another file then this is the revision of the file that it was copied from.</dd>
</dl>  
<dl> 
<dt>limit</dt> 
<dd>The value of the &quot;limit&quot; parameter.</dd>
</dl> <h2>EXCEPTIONS</h2>
<p>None.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
