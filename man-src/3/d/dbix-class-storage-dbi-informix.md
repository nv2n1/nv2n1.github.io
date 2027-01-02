---
title: "DBIx::Class::Storage::DBI::Informix(3)"
name: "dbix-class-storage-dbi-informix"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-informix/"
description: "DBIx::Class::Storage::DBI::Informix – Base Storage Class for Informix Support"
---

<p>DBIx::Class::Storage::DBI::Informix – Base Storage Class for Informix Support</p> <h2>DESCRIPTION</h2>
<p>This class implements storage-specific support for the Informix RDBMS</p> <h2>METHODS</h2> <h3>connect_call_datetime_setup</h3>
<p>Used as:</p>

<pre>  on_connect_call =&gt; 'datetime_setup'
</pre>
<p>In connect_info to set the &quot;DATE&quot; and &quot;DATETIME&quot; formats.</p>
<p>Sets the following environment variables:</p>

<pre>    GL_DATE=&quot;%m/%d/%Y&quot;
    GL_DATETIME=&quot;%Y-%m-%d %H:%M:%S%F5&quot;
</pre>
<p>The &quot;DBDATE&quot; and &quot;DBCENTURY&quot; environment variables are cleared.</p>
<p><b>NOTE:</b> setting the &quot;GL_DATE&quot; environment variable seems to have no effect after the process has started, so the default format is used. The &quot;GL_DATETIME&quot; setting does take effect however.</p>
<p>The &quot;DATETIME&quot; data type supports up to 5 digits after the decimal point for second precision, depending on how you have declared your column. The full possible precision is used.</p>
<p>The column declaration for a &quot;DATETIME&quot; with maximum precision is:</p>

<pre>  column_name DATETIME YEAR TO FRACTION(5)
</pre>
<p>The &quot;DATE&quot; data type stores the date portion only, and it <b>MUST</b> be declared with:</p>

<pre>  data_type =&gt; 'date'
</pre>
<p>in your Result class.</p>
<p>You will need the DateTime::Format::Strptime module for inflation to work.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
