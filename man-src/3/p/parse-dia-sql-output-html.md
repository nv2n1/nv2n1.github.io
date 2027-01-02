---
title: "Parse::Dia::SQL::Output::HTML(3)"
name: "parse-dia-sql-output-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output-html/"
description: "Parse::Dia::SQL::Output::HTML – Create HTML documentation."
---

<p>Parse::Dia::SQL::Output::HTML – Create HTML documentation.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL;
    my $dia = Parse::Dia::SQL-&gt;new(
      file =&gt; 'foo.dia',
      db   =&gt; 'html' [ , htmlformat =&gt; {formatfile} ]
    );
    print $dia-&gt;get_sql();</code></pre><h2>DESCRIPTION</h2>
<p>This sub-class creates HTML formatted database documentation.</p>
<p>HTML formatting is controlled by templates selected with the optional <i>htmlformat</i> parameter which supplies a format file. See &quot;HTML formats&quot; for more.</p>
<p>The generated HTML is intended to be useful rather than beautiful.</p>
<p>This sub-class follows the same structure as the rdbms output sub-classes with the intent of maintaining consistency, even though this give less than optimum efficiency.</p> <h3>new</h3>
<p>The constructor.</p>
<p>Object names in HTML have no inherent limit. 64 has been arbitrarily chosen.</p> <h3>get_sql</h3>
<p>Return all sql documentation.</p>
<p>First build the data structures:</p>

<pre>  schema create
  view create
  permissions create
  inserts
  associations create  (indices first, then foreign keys)
</pre>
<p>Then generate the output:</p>

<pre>  html start
  html comments
  body start
  generate main html
  body end
  html end
</pre> <h3>_get_preamble</h3>
<p>HTML Header</p> <h3>_get_comment</h3>
<p>Comment for HTML Header</p> <h3>get_smallpackage_pre_sql</h3>
<p>HTML Body start</p> <h3>get_smallpackage_post_sql</h3>
<p>HTML Body close</p> <h3>_get_postscript</h3>
<p>HTML close</p> <h3>_get_create_table_sql</h3>
<p>Extracts the documentation details for a single table.</p> <h3>get_schema_drop</h3>
<p>Do nothing</p> <h3>get_view_drop</h3>
<p>Do nothing</p> <h3>_get_fk_drop</h3>
<p>Do nothing</p> <h3>_get_drop_index_sql</h3>
<p>Do nothing</p> <h3>get_permissions_create</h3>
<p>Permissions are formatted as &quot;{type} {name} to {list of roles}&quot; where:</p>
<p>&quot;type&quot; is the operation &quot;GRANT&quot;, &quot;REVOKE&quot; etc</p>
<p>&quot;name&quot; is the permission name &quot;SELECT&quot;, &quot;INSERT&quot; etc</p>
<p>&quot;list of roles&quot; is the set of datbase roles affected.</p>
<p><i>Warning</i></p>
<p>Permissions are at best lightly tested (ie potentially buggy)</p> <h3>get_permissions_drop</h3>
<p>Do nothing</p> <h3>_get_create_association_sql</h3>
<p>Extracts the documentation for table relationships.</p> <h3>_get_create_index_sql</h3>
<p>Extracts the documentation for table indices.</p> <h3>generate_html</h3>
<p>Do the output</p> <h3>set_html_template</h3>
<p>Set up the formatting template</p>
<p>Template elements use &quot;{placeholders}&quot; to identify how the document should be built.</p> <h2>HTML Formats</h2>
<p>The default format may be all you need. If you want to create different HTML formats for different uses, create a format file with template elements defined between &quot;{def:element}&quot; and &quot;{/def:element}&quot; markers. You only need to define those elements that you want to be <i>different</i> from the defaults.</p>
<p>Any text outside the &quot;{def:element}&quot; and &quot;{/def:element}&quot; is ignored, so you can add comments without affecting the output.</p>
<p>Any &quot;\n&quot; literals in the format file are replaced with newlines; although newlines in the generated HTML typically have no effect on the layout, they can make the output easier for humans to read.</p> <h3>Template elements</h3>
<p><i>htmlpreamble</i></p>
<p>The start of the html document.</p>
<p><i>Placeholders</i>: filename</p>
<p><i>Default</i>: &lt;html&gt;&lt;head&gt;\n&lt;title&gt;Database documentation: {filename}&lt;/title&gt;</p>
<p><i>htmlcomment</i></p>
<p>A generated comment at the start of the html document. This is the standard comment at the start of the SQL script.</p>
<p><i>Placeholders</i>: htmlcomment</p>
<p><i>Default</i>: \n&lt;!-- {htmlcomment} --&gt;\n</p>
<p><i>htmlstartbody</i></p>
<p>The start body html tag.</p>
<p><i>Default</i>: &lt;/head&gt;&lt;body&gt;</p>
<p><i>htmlendbody</i></p>
<p>The end body html tag.</p>
<p><i>Placeholders</i>: gentime</p>
<p><i>Default</i>: &lt;p style=&quot;font-size:75%&quot;&gt;Generated at {gentime}.&lt;/p&gt;</p>
<p><i>htmlend</i></p>
<p>The end html tag.</p>
<p><i>Default</i>: &lt;/html&gt;</p>
<p><i>tablelist</i></p>
<p>The bit at the top of the page which lists all the tables. Each is formatted with &quot;tablelistitem&quot;, separated by &quot;tablelistsep&quot;.</p>
<p><i>Placeholders</i>: tablelist (the assembled list of table), filename</p>
<p><i>Default</i>:</p>

<pre> &lt;h1&gt;Data Dictionary for {filename}&lt;/h1&gt;
 &lt;h2\&gt;List of Tables&lt;/h2&gt;
 {tablelist}
 &lt;hr width='80%'/&gt;
</pre>
<p><i>tablelistitem</i></p>
<p>An individual element (table) in the table list</p>
<p><i>Placeholders</i>: tablename, tablecomment</p>
<p><i>Default</i>: &lt;a href='#{tablename}'&gt;{tablename}&lt;/a&gt;</p>
<p><i>tablelistsep</i></p>
<p>Separator between individual elements in the table list.</p>
<p><i>Default</i>: &quot;, &quot;</p>
<p><i>tablestart</i></p>
<p>Introduction to the table details</p>
<p><i>Default</i>: &lt;h2&gt;Table details&lt;/h2&gt;</p>
<p><i>table</i></p>
<p>Details of one table.</p>
<p><i>Placeholders</i>: tablename, comment, refto, refby, tablerowdata, autoupdate, indices, permissions.</p>
<p><i>Default</i>:</p>

<pre> &lt;h3&gt;Table: {tablename}&lt;a name='{tablename}'/&gt;&lt;/h3&gt;
 {comment}
 {refto}
 {refby}
 &lt;table border='1' cellspacing='0' cellpadding='1'&gt;
 &lt;tr&gt;&lt;td&gt;Field&lt;/td&gt;&lt;td&gt;Type&lt;/td&gt;&lt;td&gt;Default&lt;/td&gt;&lt;td&gt;Description&lt;/td&gt;&lt;/tr&gt;
 {tablerowdata}
 &lt;/table&gt;
 {autoupdate}
 {indices}
 {permissions}
 &lt;hr width='80%'/&gt;
</pre>
<p><i>tablekeyrow, tablerow</i></p>
<p>Details of an individual field (column) from the (table) in the table detail.</p>
<p>tablekeyrow is used for primary key fields, tablerow for other fields.</p>
<p><i>Placeholders</i>: name, type, default, comment.</p>
<p><i>Default</i> <b>tablekeyrow</b>: &lt;tr&gt;&lt;td&gt;&lt;b&gt;{name}&lt;/b&gt;&lt;/td&gt;&lt;td&gt;{type}&lt;/td&gt;&lt;td&gt;{default}&lt;/td&gt;&lt;td&gt;{comment}&lt;/td&gt;&lt;/tr&gt;</p>
<p><i>Default</i> <b>tablerow</b>: &lt;tr&gt;&lt;td&gt;{name}&lt;/td&gt;&lt;td&gt;{type}&lt;/td&gt;&lt;td&gt;{default}&lt;/td&gt;&lt;td&gt;{comment}&lt;/td&gt;&lt;/tr&gt;</p>
<p><i>tablecomment</i></p>
<p>Table comments/description.</p>
<p><i>Placeholders</i>: comment</p>
<p><i>Default</i>: &lt;p&gt;{comment}&lt;/p&gt;</p>
<p><i>tablecommentlist</i></p>
<p>Table comments/description in a list context</p>
<p><i>Placeholders</i>: comment</p>
<p><i>Default</i>: {comment}</p>
<p><i>autoupdate</i></p>
<p>Auto update code, if used.</p>
<p><i>Placeholders</i>: autoupdate</p>
<p><i>Default</i>: &lt;p&gt;Automatically set:{autoupdate}&lt;/p&gt;</p>
<p><i>refby, refto</i></p>
<p>References by - a list of tables that refer to this one via foreign keys.</p>
<p>References to - a list of tables to which this table refers via foreign keys.</p>
<p>The whole section is omitted if there are no references (including any static text).</p>
<p><i>Placeholders</i>: refbylist, reftolist respectively.</p>
<p><i>Default</i>: <b>refby</b> &lt;p&gt;Referenced by: {refbylist}&lt;/p&gt;</p>
<p><i>Default</i>: <b>refto</b> &lt;p&gt;References: {reftolist}&lt;/p&gt;</p>
<p><i>refbyitem, reftoitem</i></p>
<p>A single item in the reference by list</p>
<p><i>Placeholders</i>: tablename, key, fk, action, refname</p>
<p>Here <i>tablename</i> is the other table, <i>key</i> is the field in this table, <i>fk</i> is the field in the other table, <i>action</i> in the action on update/delete (such as cascade or update) and <i>refname</i> is the name of the constraint.</p>
<p><i>Default</i>: &lt;a href='#{tablename}'&gt;{tablename}&lt;/a&gt;</p>
<p><i>refbysep, reftosep</i></p>
<p>Separator between references.</p>
<p><i>Default</i>: &quot;, &quot;</p>
<p><i>indices</i></p>
<p>List of indices on this tables.</p>
<p>The whole section is omitted if there are no indices (including any static text).</p>
<p><i>Placeholders</i>: indexlist</p>
<p><i>Default</i>: &lt;h4&gt;Indices&lt;/h4&gt;&lt;p&gt;{indexlist}&lt;/p&gt;</p>
<p><i>indexitem</i></p>
<p>A single item in the index list</p>
<p><i>Placeholders</i>: tablename, columns, comment, type, indexname</p>
<p>Here <i>tablename</i> is the indexed (ie current) table, <i>columns</i> is the set of columns in the index, <i>comment</i> is the index comment if any, <i>type</i> is 'unique' (or blank) and <i>indexname</i> is the name of the index.</p>
<p><i>Default</i>: {indexname}: {type} on {columns} {comment}</p>
<p><i>indexsep</i></p>
<p>Separator between indices.</p>
<p><i>Default</i>: &quot;&lt;br\&quot;&gt;</p>
<p><i>permission</i></p>
<p>A list of permissions granted on this table.</p>
<p><i>Placeholders</i>: permissionlist</p>
<p><i>Default</i>: &lt;h4&gt;Permissions&lt;/h4&gt;&lt;p&gt;{permissionlist}&lt;/p&gt;</p>
<p><i>permissionitem</i></p>
<p>A single permission in the list</p>
<p><i>Placeholders</i>: permission</p>
<p><i>Default</i>: {permission}</p>
<p><i>permissionsep</i></p>
<p>Separator between permissions.</p>
<p><i>Default</i>: &lt;br/&gt;</p>
<p><i>fieldblank</i></p>
<p>Replacement character(s) for blank values. Default value is empty.</p> <h3>Sample format file</h3>
<p>This format file generates vertical lists of tables and references rather than single paragraph, comma separated lists (which is the default).</p>

<pre> {def:tablelist}
 &lt;h1&gt;List of Tables&lt;/h1&gt;
 &lt;table border='1' cellspacing='0' cellpadding='2'&gt;
 &lt;tr&gt;&lt;td&gt;&lt;b&gt;Name&lt;/b&gt;&lt;/td&gt;&lt;td&gt;&lt;b&gt;Description&lt;/b&gt;&lt;/td&gt;&lt;/tr&gt;
 {tablelist}
 &lt;/table&gt;
 &lt;hr width='80%'/&gt;
 {/def:tablelist}
 {def:tablelistitem}&lt;tr&gt;&lt;td&gt;&lt;a href='#{tablename}'&gt;{tablename}&lt;/a&gt;&lt;/td&gt;&lt;td&gt;{tablecomment}&lt;/td&gt;&lt;/tr&gt; {/def:tablelistitem}
 {def:tablelistsep}\n{/def:tablelistsep}
 {def:refby}&lt;p&gt;&lt;b&gt;Referenced by:&lt;/b&gt; &lt;br/&gt;{refbylist}&lt;/p&gt;{/def:refby}
 {def:refbyitem}{fk}=&lt;a href='#{tablename}'&gt;{tablename}&lt;/a&gt;.{key} {action}{/def:refbyitem}
 {def:refbysep} &lt;br/&gt;{/def:refbysep}
 {def:refto}&lt;p&gt;&lt;b&gt;References:&lt;/b&gt; &lt;br/&gt;{reftolist}&lt;/p&gt;{/def:refto}
 {def:reftoitem} {fk}=&lt;a href='#{tablename}'&gt;{tablename}&lt;/a&gt;.{key} {action}{/def:reftoitem}
 {def:reftosep}&lt;br/&gt;{/def:reftosep}
 # Comments don't matter
 {def:permission}&lt;h4&gt;Permissions&lt;/h4&gt;&lt;p&gt;{permissionlist}&lt;/p&gt;{/def:permission}
 {def:permissionitem}{permission}{/def:permissionitem}
 {def:permissionsep}&lt;br/&gt;{/def:permissionsep}
</pre>
<p>Note that comments or other text outside the {def:} The other template elements are the same as the default.</p> <h2>TODO</h2>
<p>Things that might get added in future versions:</p>
<p>Views are not currently documented.</p>
<p>Bugs etc</p>
