---
title: "SVN::Web::Diff(3)"
name: "svn-web-diff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-diff/"
description: "SVN::Web::Diff – SVN::Web action to show differences between file revisions"
---

<p>SVN::Web::Diff – SVN::Web action to show differences between file revisions</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    diff:
      class: SVN::Web::Diff
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Returns the difference between two revisions of the same file.</p> <h2>CONFIGURATION</h2>
<p>The following configuration options may be specified in <i>config.yaml</i>.</p>
<dl> 
<dt>max_diff_size</dt> 
<dd>If showing the diff (see &quot;show_diff&quot;), this determines the maximum size of the diff that will be shown. If the size of the generated diff (in bytes) is larger than this figure then it is not shown. <p>Defaults to 200,000 bytes.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>rev1</dt> 
<dd>The first revision of the file to compare.</dd> 
<dt>rev2</dt> 
<dd>The second revision of the file to compare.</dd> 
<dt>revs</dt> 
<dd>A list of two or more revisions. If present, the smallest number in the list is assigned to &quot;rev1&quot; (overriding any given &quot;rev1&quot; value) and the largest number in the list is assigned to &quot;rev2&quot; (overriding any given &quot;rev2&quot; value). <p>In other words:</p>  <pre>    ...?rev1=5;rev2=10
    </pre> <p>is equal to:</p>  <pre>    ...?revs=10;revs=5
    </pre> <p>This supports the &quot;diff between arbitrary revisions&quot; functionality.</p> </dd> 
<dt>mime</dt> 
<dd>The desired output format. The default is &quot;html&quot; for a diff marked up in HTML. The other allowed value is &quot;text&quot;, for a plain text unified diff.</dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<dl> 
<dt>at_head</dt> 
<dd>Boolean, indicating whether or not we're currently diffing against the youngest revision of this file.</dd> 
<dt>context</dt> 
<dd>Always &quot;file&quot;.</dd> 
<dt>rev1</dt> 
<dd>The first revision of the file to compare. Corresponds with the &quot;rev1&quot; parameter, either set explicitly, or extracted from &quot;revs&quot;.</dd> 
<dt>rev2</dt> 
<dd>The second revision of the file to compare. Corresponds with the &quot;rev2&quot; parameter, either set explicitly, or extracted from &quot;revs&quot;.</dd> 
<dt>diff</dt> 
<dd>An SVN::Web::DiffParser object that contains the text of the diff. Call the object's methods to format the diff.</dd> 
<dt>diff_size</dt> 
<dd>The size of the generated diff (before parsing).</dd> 
<dt>max_diff_size</dt> 
<dd>The configured maximum diff size.</dd>
</dl> <h2>EXCEPTIONS</h2>
<dl> 
<dt>(cannot diff nodes of different types: %1 %2 %3)</dt> 
<dd>The given path has different node types at the different revisions. This probably means a file was added, deleted, and then re-added as a directory at a later date (or vice-versa).</dd> 
<dt>(path %1 is a directory at rev %2)</dt> 
<dd>The user has tried to diff two directories. This is not currently supported.</dd> 
<dt>(path %1 does not exist in revision %2)</dt> 
<dd>The given path is not present in the repository at the given revision.</dd> 
<dt>(two revisions must be provided)</dt> 
<dd>No revisions were given to diff against.</dd> 
<dt>(rev1 and rev2 must be different)</dt> 
<dd>Either only one revision number was given, or several were given, but they're the same number.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
