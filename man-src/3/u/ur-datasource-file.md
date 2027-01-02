---
title: "UR::DataSource::File(3)"
name: "ur-datasource-file"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-file/"
description: "UR::DataSource::File – Parent class for file-based data sources"
---

<p>UR::DataSource::File – Parent class for file-based data sources</p> <h2>DEPRECATED</h2>
<p>This module is deprecated. Use UR::DataSource::Filesystem instead.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyNamespace::DataSource::MyFile;
  class MyNamespace::DataSource::MyFile {
      is =&gt; ['UR::DataSource::File', 'UR::Singleton'],
  };
  sub server { '/path/to/file' }
  sub delimiter { "\t" }
  sub column_order { ['thing_id', 'thing_name', 'thing_color' ] }
  sub sort_order { ['thing_id'] }
  package main;
  class MyNamespace::Thing {
      id_by =&gt; 'thing_id',
      has =&gt; [ 'thing_id', 'thing_name', 'thing_color' ],
      data_source =&gt; 'MyNamespace::DataSource::MyFile',
  }
  my @objs = MyNamespace::Thing-&gt;get(thing_name =&gt; 'Bob');</code></pre><h2>DESCRIPTION</h2>
<p>Classes which wish to retrieve their data from a regular file can use a UR::DataSource::File-based data source. The modules implementing these data sources live under the DataSource subdirectory of the application's Namespace, by convention. Besides defining a class for your data source inheriting from UR::DataSource::File, it should have the following methods, either as properties or functions in the package.</p> <h3>Configuration</h3>
<p>These methods determine the configuration for your data source.</p>
<dl> 
<dt><b>server()</b></dt> 
<dd><b>server()</b> should return a string representing the pathname of the file where the data is stored.</dd> 
<dt><b>file_list()</b></dt> 
<dd>The <b>file_list()</b> method should return a listref of pathnames to one or more identical files where data is stored. Use <b>file_list()</b> instead of <b>server()</b> when you want to load-balance several NFS servers, for example. <p>You must have either <b>server()</b> or <b>file_list()</b> in your module, but not both. The existence of <b>server()</b> takes precedence over <b>file_list()</b>.</p> </dd> 
<dt><b>delimiter()</b></dt> 
<dd><b>delimiter()</b> should return a string representing how the fields in each record are split into columns. This string is interpreted as a regex internally. The default delimiter is &quot;\s*,\s*&quot; meaning that the file is separated by commas.</dd> 
<dt><b>record_separator()</b></dt> 
<dd><b>record_separator()</b> should return a string that gets stored in $/ before <b>getline()</b> is called on the file's filehandle. The default <b>record_separator()</b> is &quot;\n&quot; meaning that the file's records are separated by newlines.</dd> 
<dt><b>skip_first_line()</b></dt> 
<dd><b>skip_first_line()</b> should return a boolean value. If true, the first line of the file is ignored, for example if the first line defines the columns in the file.</dd> 
<dt><b>column_order()</b></dt> 
<dd><b>column_order()</b> should return a listref of column names in the file. column_order is required; there is no default.</dd> 
<dt><b>sort_order()</b></dt> 
<dd>If the data file is sorted in some way, <b>sort_order()</b> should return a listref of column names (which must exist in <b>column_order()</b>) by which the file is sorted. This gives the system a hint about how the file is structured, and is able to make shortcuts when reading the file to speed up data access. The default is to assume the file is not sorted.</dd>
</dl> <h2>INHERITANCE</h2>
<pre>  UR::DataSource
</pre> <h2>SEE ALSO</h2>
<p>UR, UR::DataSource</p>
