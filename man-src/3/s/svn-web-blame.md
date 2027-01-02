---
title: "SVN::Web::Blame(3)"
name: "svn-web-blame"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-blame/"
description: "SVN::Web::Blame – SVN::Web action to show blame/annotation information"
---

<p>SVN::Web::Blame – SVN::Web action to show blame/annotation information</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    blame:
      class: SVN::Web::Blame
      action_menu:
        show:
          - file
        link_text: (view blame)
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Shows a specific revision of a file in the Subversion repository, with blame/annotation information.</p> <h2>OPTIONS</h2>
<dl> 
<dt>rev</dt> 
<dd>The revision of the file to show. Defaults to the repository's youngest revision. <p>If this is not an interesting revision for this file, the repository history is searched to find the youngest interesting revision for this file that is less than &quot;rev&quot;.</p> </dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<dl> 
<dt>at_head</dt> 
<dd>A boolean value, indicating whether the user is currently viewing the HEAD of the file in the repository.</dd> 
<dt>context</dt> 
<dd>Always &quot;file&quot;.</dd> 
<dt>rev</dt> 
<dd>The revision that has been returned. This is not necessarily the same as the &quot;rev&quot; option passed to the action. If the &quot;rev&quot; passed to the action is not interesting (i.e., there were no changes to the file at that revision) then the file's history is searched backwards to find the next oldest interesting revision.</dd> 
<dt>youngest_rev</dt> 
<dd>The youngest interesting revision of the file.</dd> 
<dt>mimetype</dt> 
<dd>The file's MIME type, extracted from the file's &quot;svn:mime-type&quot; property. If this is not set then &quot;text/plain&quot; is used.</dd> 
<dt>blame_details</dt> 
<dd>An array of hashes. Each entry in the array corresponds to a line from the file. Each hash contains the following keys:</dd>
</dl> <dl> 
<dt>line_no</dt> 
<dd>The line number (starting with 0) in the file.</dd> 
<dt>revision</dt> 
<dd>The revision in which this line was last changed.</dd> 
<dt>author</dt> 
<dd>The author of the revision that changed this line</dd> 
<dt>date</dt> 
<dd>The date on which the line was changed, formatted according to &quot;Time and date formatting&quot; in SVN::Web.</dd> 
<dt>line</dt> 
<dd>The contents of this line.</dd>
</dl>  <h2>EXCEPTIONS</h2>
<p>None.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
