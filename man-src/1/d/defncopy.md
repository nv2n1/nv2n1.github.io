---

title: "defncopy(1)"
name: "defncopy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-defncopy/"
description: "defncopy – extract procedures and views from a Microsoft server."
---

<p><code>defncopy</code> – extract procedures and views from a Microsoft server.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>defncopy</code></td> <td>[<code>-v</code>] [<code>-U</code> <var>username</var>] [<code>-P</code> <var>password</var>] [<code>-S</code> <var>server</var>] [<code>-D</code> <var>database</var>] [<code>-i</code> <var>input_file</var>] [<code>-o</code> <var>output_file</var>] [<var>owner.object_name</var> [<var>owner.object_name ...</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>defncopy</code> is a utility program distributed with FreeTDS. It replaces a similar program of the same name distributed by Sybase.</p>
<p><code>defncopy</code> reads the text of a stored procedure or view, and writes a script suitable for recreating the procedure or view. For tables, it reads the output of sp_help and constructs a ‘<code>CREATE TABLE</code>’ statement, complete with ‘<code>CREATE INDEX</code>’,too. <var>owner</var> is optional if you or the database owner is the owner of the procedure/view being copied. <var>object_name</var> is the name of the system object you wish to extract.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>database server login name.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>database server password.</dd> 
<dt><code>-S</code> <var>server</var></dt> 
<dd>database server to which to connect.</dd> 
<dt><code>-D</code> <var>database</var></dt> 
<dd>database to use. Optional if the procedure/view being extracted is in your default database.</dd> 
<dt><code>-i</code> <var>input_file</var></dt> 
<dd>a script to apply to the database. Not currently implemented.</dd> 
<dt><code>-o</code> <var>output_file</var></dt> 
<dd>a file to hold the script, defaults to standard output.</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information and copyright notice.</dd>
</dl> <h2>NOTES</h2>
<p><code>defncopy</code> is a filter; it reads from standard input, writes to standard output, and writes errors to standard error. The <code>-i</code>, <code>-o</code>, and <code>-e</code> options override these defaults.</p>
<p><code>defncopy</code> makes use of the db-lib API provided by FreeTDS. This API is of course also available to application developers.</p> <h2>EXIT STATUS</h2>
<p><code>defncopy</code> exits 0 on success, and &gt;0 if the server cannot process the query.</p>
<p><code>defncopy</code> will report any errors returned by the server, but will continue processing.</p> <h2>HISTORY</h2>
<p><code>defncopy</code> first appeared in FreeTDS 0.63.</p> <h2>AUTHORS</h2>
<p>The <code>defncopy</code> utility was written by James K. Lowden ⟨jklowden@schemamania.org.⟩</p> <h2>BUGS</h2>
<p>Works only with Microsoft servers and ancient Sybase servers. Does not create primary keys. Many options are defined by Sybase that this version does not implement. Feel free to correct this situation. In theory, <code>defncopy</code> could apply/produce DDL for any system object, but at present only tables, procedures and views are supported, and only for extraction.</p>
