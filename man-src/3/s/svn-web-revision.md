---
title: "SVN::Web::Revision(3)"
name: "svn-web-revision"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-revision/"
description: "SVN::Web::Revision – SVN::Web action to view a repository revision"
---

<p>SVN::Web::Revision – SVN::Web action to view a repository revision</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    revision:
      class: SVN::Web::Revision
      opts:
        max_diff_size: 200_000
        show_diff: 1 # or 0
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Shows information about a specific revision in a Subversion repository.</p> <h2>CONFIGURATION</h2>
<p>The following configuration options may be specified in <i>config.yaml</i>.</p>
<dl> 
<dt>max_diff_size</dt> 
<dd>If showing the diff (see &quot;show_diff&quot;), this determines the maximum size of the diff that will be shown. If the size of the generated diff (in bytes) is larger than this figure then it is not shown. <p>Defaults to 200,000 bytes.</p> </dd> 
<dt>show_diff</dt> 
<dd>Boolean indicating whether or not a diff of every file that was changed in the revision should be shown. <p>Defaults to 1.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>rev</dt> 
<dd>The revision to show. If not provided then use the repository's youngest revision.</dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<dl> 
<dt>context</dt> 
<dd>Always &quot;revision&quot;.</dd> 
<dt>rev</dt> 
<dd>The revision that is being shown.</dd> 
<dt>youngest_rev</dt> 
<dd>The repository's youngest revision. This is useful when constructing &quot;next revision&quot; and &quot;previous revision&quot; links.</dd> 
<dt>date</dt> 
<dd>The date on which the revision was committed, formatted according to &quot;Time and date formatting&quot; in SVN::Web.</dd> 
<dt>author</dt> 
<dd>The revision's author.</dd> 
<dt>msg</dt> 
<dd>The log message associated with this revision.</dd> 
<dt>paths</dt> 
<dd>A hash of hash refs. Each key is a path name. The value is a further hash ref with the following keys.</dd>
</dl> <dl> 
<dt>isdir</dt> 
<dd>A boolean value, true if the given path is a directory.</dd> 
<dt>diff</dt> 
<dd>A SVN::Web::DiffParser object representing the diff. This may be undef, if the generated diff was larger than &quot;max_diff_size&quot; or if &quot;show_diff&quot; is false.</dd> 
<dt>diff_size</dt> 
<dd>The size of the generated diff (before parsing).</dd> 
<dt>max_diff_size</dt> 
<dd>The configured maximum diff size.</dd> 
<dt>action</dt> 
<dd>A single letter indicating the action that carried out on the path. A file was either added &quot;A&quot;, modified &quot;M&quot;, replaced &quot;R&quot;, or deleted &quot;D&quot;.</dd> 
<dt>copyfrom</dt> 
<dd>If the file was copied from another file then this is the path of the source of the copy.</dd> 
<dt>copyfromrev</dt> 
<dd>If the file was copied from another file then this is the revision of the file that it was copied form.</dd>
</dl>  <h2>EXCEPTIONS</h2>
<dl> 
<dt>(revision %1 does not exist)</dt> 
<dd>The given revision does not exist in the repository.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
