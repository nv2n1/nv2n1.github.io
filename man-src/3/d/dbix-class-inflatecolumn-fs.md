---
title: "DBIx::Class::InflateColumn::FS(3)"
name: "dbix-class-inflatecolumn-fs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-fs/"
description: "DBIx::Class::InflateColumn::FS – Inflate/deflate columns to Path::Class::File objects"
---

<p>DBIx::Class::InflateColumn::FS – Inflate/deflate columns to Path::Class::File objects</p> <h2>SYNOPSIS</h2>
<pre><code>  __PACKAGE__-&gt;load_components(qw/InflateColumn::FS Core/);
  __PACKAGE__-&gt;add_columns(
      id =&gt; {
          data_type         =&gt; 'INT',
          is_auto_increment =&gt; 1,
      },
      file =&gt; {
          data_type =&gt; 'TEXT',
          is_fs_column =&gt; 1,
          fs_column_path =&gt; '/var/lib/myapp/myfiles',
      },
      file_2 =&gt; {
          data_type =&gt; 'TEXT',
          is_fs_column =&gt; 1,
          fs_column_path =&gt; '/var/lib/myapp/myfiles',
          fs_new_on_update =&gt; 1
      },
  );
  __PACKAGE__-&gt;set_primary_key('id');
  # in application code
  $rs-&gt;create({ file =&gt; $file_handle });
  $row = $rs-&gt;find({ id =&gt; $id });
  my $fh = $row-&gt;file-&gt;open('r');</code></pre><h2>DESCRIPTION</h2>
<p>Provides inflation to a Path::Class::File object allowing file system storage of BLOBS.</p>
<p>The storage path is specified with &quot;fs_column_path&quot;. Each file receives a unique name, so the storage for all FS columns can share the same path.</p>
<p>Within the path specified by &quot;fs_column_path&quot;, files are stored in sub-directories based on the first 2 characters of the unique file names. Up to 256 sub-directories will be created, as needed. Override &quot;_fs_column_dirs&quot; in a derived class to change this behavior.</p>
<p>&quot;fs_new_on_update&quot; will create a new file name if the file has been updated.</p> <h2>METHODS</h2> <h3>inflate_result</h3> <h3>register_column</h3> <h3>fs_file_name</h3>
<p>Provides the file naming algorithm. Override this method to change it.</p>
<p>This method is called with two parameters: The name of the column and the &quot;column_info&quot; object.</p> <h3>_fs_column_dirs</h3>
<p>Returns the sub-directory components for a given file name. Override it to provide a deeper directory tree or change the algorithm.</p> <h3>copy</h3>
<p>Copies a row object, duplicating the files backing fs columns.</p> <h3>delete</h3>
<p>Deletes the associated file system storage when a row is deleted.</p> <h3>set_column</h3>
<p>Deletes file storage when an fs_column is set to undef.</p> <h3>set_inflated_column</h3>
<p>Re-inflates after setting an fs_column.</p> <h3>_inflate_fs_column</h3>
<p>Inflates a file column to a Path::Class::File object.</p> <h3>_deflate_fs_column</h3>
<p>Deflates a file column to its storage path name, relative to &quot;fs_column_path&quot;. In the database, a file column is just a place holder for inflation/deflation. The actual file lives in the file system.</p> <h3>table</h3>
<p>Overridden to provide a hook for specifying the resultset_class. If you provide your own resultset_class, inherit from InflateColumn::FS::ResultSet.</p> <h2>SUPPORT</h2>
<p>Community support can be found via:</p>

<pre>  Mailing list: http://lists.scsys.co.uk/mailman/listinfo/dbix-class/
  IRC: irc.perl.org#dbix-class
</pre>
<p>The author is &quot;semifor&quot; on IRC and a member of the mailing list.</p> <h2>AUTHOR</h2>
<p>semifor: Marc Mims &lt;marc@questright.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>mst: Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</p>
<p>mo: Moritz Onken &lt;onken@netcubed.de&gt;</p>
<p>norbi: Norbert Buchmuller &lt;norbi@nix.hu&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
