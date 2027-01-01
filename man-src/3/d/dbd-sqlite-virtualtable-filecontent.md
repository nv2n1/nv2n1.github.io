---
title: "DBD::SQLite::VirtualTable::FileContent(3)"
name: "dbd-sqlite-virtualtable-filecontent"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sqlite-virtualtable-filecontent/"
description: "DBD::SQLite::VirtualTable::FileContent – virtual table for viewing file contents"
---

<p>DBD::SQLite::VirtualTable::FileContent -- virtual table for viewing file contents</p> <h2>SYNOPSIS</h2>
<p>Within Perl :</p><pre><code>  $dbh-&gt;sqlite_create_module(fcontent =&gt; "DBD::SQLite::VirtualTable::FileContent");</code></pre><p>Then, within SQL :</p><pre><code>  CREATE VIRTUAL TABLE tbl USING fcontent(
     source      = src_table,
     content_col = content,
     path_col    = path,
     expose      = "path, col1, col2, col3", -- or "*"
     root        = "/foo/bar"
     get_content = Foo::Bar::read_from_file
    );
  SELECT col1, path, content FROM tbl WHERE ...;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;FileContent&quot; virtual table is bound to some underlying <i>source</i> <i>table</i>, which has a column containing paths to files. The virtual table behaves like a database view on the source table, with an added column which exposes the content from those files.</p>
<p>This is especially useful as an &quot;external content&quot; to some fulltext table (see DBD::SQLite::Fulltext_search) : the index table stores some metadata about files, and then the fulltext engine can index both the metadata and the file contents.</p> <h2>PARAMETERS</h2>
<p>Parameters for creating a &quot;FileContent&quot; virtual table are specified within the &quot;CREATE VIRTUAL TABLE&quot; statement, just like regular column declarations, but with an '=' sign. Authorized parameters are :</p>
<dl> 
<dt>&quot;source&quot;</dt> 
<dd>The name of the <i>source table</i>. This parameter is mandatory. All other parameters are optional.</dd> 
<dt>&quot;content_col&quot;</dt> 
<dd>The name of the virtual column exposing file contents. The default is &quot;content&quot;.</dd> 
<dt>&quot;path_col&quot;</dt> 
<dd>The name of the column in &quot;source&quot; that contains paths to files. The default is &quot;path&quot;.</dd> 
<dt>&quot;expose&quot;</dt> 
<dd>A comma-separated list (within double quotes) of source column names to be exposed by the virtual table. The default is &quot;*&quot;, which means all source columns.</dd> 
<dt>&quot;root&quot;</dt> 
<dd>An optional root directory that will be prepended to the <i>path</i> column when opening files.</dd> 
<dt>&quot;get_content&quot;</dt> 
<dd>Fully qualified name of a Perl function for reading file contents. The default implementation just slurps the entire file into a string; but this hook can point to more sophisticated implementations, like for example a function that would remove html tags. The hooked function is called like this :  <pre>  $file_content = $get_content-&gt;($path, $root);
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Laurent Dami &lt;dami@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Laurent Dami, 2014.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
