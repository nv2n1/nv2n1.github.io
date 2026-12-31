---

title: "cddb-tool(1)"
name: "cddb-tool"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cddb-tool/"
description: "cddb-tool – Get CDDB information"
---

<p>cddb-tool – Get CDDB information</p> <h2>SYNOPSIS</h2>
<p>cddb-tool parse file [-i|-d|-a|-t] [num|-c|-p]</p><p>cddb-tool template disc-id tracks</p><p>cddb-tool send [file] address</p><p>cddb-tool query server user host disc-id tracks</p><p>cddb-tool read server user host disc-id genre</p><p>cddb-tool help</p><h2>DESCRIPTION</h2>
<p>cddb-tool is a backend tool for abcde. It is passed information from cd-discid and uses it look up the CD title, artist, and track information on the cddb database (http://freedb.freedb.org) on the internet.</p> <h2>COMMANDS</h2>
<p><b>parse</b> <i>[file] option</i></p>
<p>Get data out of a cddb file (use &quot;-&quot; for stdin). Options (use one and only one):</p> <dl> 
<dt><b>id</b></dt> 
<dd>prints disc id</dd> 
<dt><b>album</b></dt> 
<dd>prints album title</dd> 
<dt><b>track num</b></dt> 
<dd>prints title of track num</dd> 
<dt><b>artist</b></dt> 
<dd>prints artist</dd> 
<dt><b>category</b></dt> 
<dd>prints category</dd> 
<dt><b>cddbgenre</b></dt> 
<dd>synonym for category</dd> 
<dt><b>all</b></dt> 
<dd>parse file and dumps to stdout in a form sourceable by the shell</dd>
</dl> <p><b>send</b> <i>[file] address</i></p>
<p>Mails file file (or stdin of no file specified) to specified address, using correct format. Category should be one of blues, classical, country, data, folk, jazz, newage, reggae, rock, soundtrack, misc.</p>
<p><b>template</b> <i>[disc-id] [tracks]</i></p>
<p>Generates a template (empty) cddb file to stdout. The command line should be essentially the output of cd-discid.</p>
<p><b>query</b> <i>[server] [user] [host] [disc-id] [tracks]</i></p>
<p>Looks up disc on server (should be of form &quot;http://host/cddb/cddb.cgi&quot;) remainder of command line is in the same form as that returned by the cd-discid program. Uses wget, so if you need to use a proxy then just configure wget to do so. user and host will be used for identifying ourselves to the CDDB server. Outputs response code and entries with matching CDDB entries, if successful, from the CDDB server.</p>

<p><b>read</b> <i>[server] [user] [host] [disc-id] [genre]</i></p>
<p>Dumps CDDB entry to stdout. File will contain an extra #CATEGORY= line, which leaves it a valid CDDB file but which will be recognized by parse and send commands. Uses wget, so if you need to use a proxy then just configure wget to do so. user and host will be used for identifying ourselves to the CDDB server.</p>
<p><b>help</b></p>
<p>Prints usage information.</p>
 <h2>AUTHOR</h2>
<p>Nathaniel Smith &lt;njs@uclink4.berkeley.edu&gt;, maintained as part of abcde by Robert Woodcock &lt;rcw@debian.org&gt;. Manual page compiled from help information by Robert Woodcock.</p>
