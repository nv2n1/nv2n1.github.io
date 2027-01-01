---
title: "tinysparql-introspect(1)"
name: "tinysparql-introspect"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinysparql-introspect/"
description: "tinysparql-introspect – Introspect SPARQL endpoints."
---

<p>tinysparql-introspect – Introspect SPARQL endpoints.</p> <h2>SYNOPSIS</h2>
<pre><code>tinysparql introspect [(-d |--database) &lt;file&gt; | (-b | --dbus-service) &lt;busname&gt; | (-r | --remote-service) &lt;url&gt;]
    [(-t | --tree)] [(-t | --tree) &lt;class&gt;] [(-s | --search) &lt;needle&gt;]t
tinysparql introspect [(-d |--database) &lt;file&gt; | (-b | --dbus-service) &lt;busname&gt; | (-r | --remote-service) &lt;url&gt;]
    [(-c | --list-classes)] [(-p | --list-properties)] [(-i | --list-indexes)] [(-n | --list-notifies)] [(-g | --list-graphs)]</code></pre><h2>DESCRIPTION</h2>
<p>This command allows probing of the current database schema (also known as ontology) and endpoint capabilities. If called with no additional arguments to the one specifying the database connection, all information is extracted.</p>
<p>In terms of the database ontology, it’s easy to find out what properties are indexed for speed, or notified on changes, what classes are available and the properties belonging to those classes. There are also visual tools to display an ascii tree layout of the classes and their relationships to each other.</p> <h2>OPTIONS</h2>
<p><b>-b, --dbus-service=&lt;</b><b></b><i>service_name</i><b>&gt;</b></p>
<p>Connects to a SPARQL endpoint at a D-Bus name.</p>
<p><b>-d, --database-path=&lt;</b><b></b><i>database_path</i><b>&gt;</b></p>
<p>Connects to a database by location in the filesystem.</p>
<p><b>-r, --remote-service=&lt;</b><b></b><i>url</i><b>&gt;</b></p>
<p>Connects to a HTTP SPARQL endpoint.</p>
<p><b>-c, --list-classes</b></p>
<p>Returns a list of classes which describe the ontology used for storing data. These classes are also used in queries. For example, <i>http://www.w3.org/2000/01/rdf-schema#Resource</i> is one of many classes which should be returned here.</p>
<p><b>-x, --list-class-prefixes</b></p>
<p>Returns a list of prefixes in shortened and long form. All RDF classes and properties have such a prefix that may be expressed in either form.</p>
<p><b>-p, --list-properties=[</b><b></b><i>class</i><b>]</b></p>
<p>Returns a list of properties which pertain to a <i>class</i>. You can use both formats here for the <i>class</i>, either the full name <i>http://tracker.api.gnome.org/ontology/v3/nfo#Video</i> or the shortened prefix name <i>nfo:Video</i>. See also <b>--tree</b> and <b>--query</b>.</p>
<p><b>-n, --list-notifies=[</b><b></b><i>class</i><b>]</b></p>
<p>Returns a list of classes which are notified over D-Bus about any changes that occur in the database. The <i>class</i> does not have to be supplied here. This is optional and filters the results according to any argument supplied. With no <i>class</i>, all classes are listed.</p>
<p><b>-i, --list-indexes=[</b><b></b><i>property</i><b>]</b></p>
<p>Returns a list of properties which are indexed in the database. Indexes improves query speed but also add an indexing penalty. The <i>property</i> does not have to be supplied here. This is optional and filters the results according to any argument supplied. With no <i>property</i>, all properties are listed.</p>
<p><b>-g, --list-graphs</b></p>
<p>List all the named graphs in the database. These are used by the filesystem miner to separate metadata so that apps can only see the information relevant to them.</p>
<p><b>-t, --tree=[</b><b></b><i>class</i><b>]</b></p>
<p>Prints a tree showing all parent classes of <i>class</i> in the ontology. The <i>class</i> can be provided in shorthand or longhand (see <b>--get-shorthand</b> and <b>--get-longhand</b> for details).</p>
<p>If no <i>class</i> is given, the entire tree is shown.</p>
<p>The <b>--search</b> command line option can be used to highlight parts of the tree you’re looking for. The search is case insensitive.</p>
<p>The <b>--properties</b> command line option can be used to show properties for each class displayed</p>
<p><b>-s, --search=&lt;</b><b></b><i>needle</i><b>&gt;</b></p>
<p>Returns a list of classes and properties which partially match <i>needle</i> in the ontology. Search is case insensitive. See also <b>--tree</b>.</p> <h2>SEE ALSO</h2>
<p><b>tinysparql-endpoint</b>(1).</p>
