---
title: "SQL::Translator::Producer::TT::Base(3)"
name: "sql-translator-producer-tt-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-tt-base/"
description: "SQL::Translator::Producer::TT::Base – TT (Template Toolkit) based Producer base class."
---

<p>SQL::Translator::Producer::TT::Base – TT (Template Toolkit) based Producer base class.</p> <h2>SYNOPSIS</h2>
<pre><code> # Create a producer using a template in the __DATA__ section.
 package SQL::Translator::Producer::Foo;
 use base qw/SQL::Translator::Producer::TT::Base/;
 # Convert produce call into a method call on our new class
 sub produce { return __PACKAGE__-&gt;new( translator =&gt; shift )-&gt;run; };
 # Configure the Template object.
 sub tt_config { ( INTERPOLATE =&gt; 1 ); }
 # Extra vars to add to the template
 sub tt_vars { ( foo =&gt; "bar" ); }
 # Put template in DATA section (or use file with ttfile producer arg)
 __DATA__
 Schema
 Database: [% schema.database %]
 Foo: $foo
 ...</code></pre><h2>DESCRIPTION</h2>
<p>A base class producer designed to be sub-classed to create new TT based producers cheaply - by simply giving the template to use and sprinkling in some extra template variables and config.</p>
<p>You can find an introduction to this module in SQL::Translator::Manual.</p>
<p>The 1st thing the module does is convert the produce sub routine call we get from SQL::Translator into a method call on an object, which we can then sub-class. This is done with the following code which needs to appear in <b>all</b> sub classes.</p>

<pre> # Convert produce call into an object method call
 sub produce { return __PACKAGE__-&gt;new( translator =&gt; shift )-&gt;run; };
</pre>
<p>See &quot;PRODUCER OBJECT&quot; below for details.</p>
<p>The upshot of this is we can make new template producers by sub classing this base class, adding the above snippet and a template. The module also provides a number of hooks into the templating process, see &quot;SUB CLASS HOOKS&quot; for details.</p>
<p>See the &quot;SYNOPSIS&quot; above for an example of creating a simple producer using a single template stored in the producers DATA section.</p> <h2>SUB CLASS HOOKS</h2>
<p>Sub-classes can override these methods to control the templating by giving the template source, adding variables and giving config to the Tempate object.</p> <h3>tt_config</h3>
<pre> sub tt_config { ( INTERPOLATE =&gt; 1 ); }
</pre>
<p>Return hash of Template config to add to that given to the Template &quot;new&quot; method.</p> <h3>tt_schema</h3>
<pre> sub tt_schema { &quot;foo.tt&quot;; }
 sub tt_schema { local $/ = undef; \&lt;DATA&gt;; }
</pre>
<p>The template to use, return a file name or a scalar ref of TT source, or an IO::Handle. See Template for details, as the return from this is passed on to it's &quot;produce&quot; method.</p>
<p>The default implementation uses the producer arg &quot;ttfile&quot; as a filename to read the template from. If the arg isn't there it will look for a &quot;__DATA__&quot; section in the class, reading it as template source if found. Returns undef if both these fail, causing the produce call to fail with a 'no template!' error.</p> <h3>tt_vars</h3>
<pre> sub tt_vars { ( foo =&gt; &quot;bar&quot; ); }
</pre>
<p>Return hash of template vars to use in the template. Nothing added here by default, but see &quot;tt_default_vars&quot; for the variables you get for free.</p> <h3>tt_default_vars</h3>
<p>Return a hash-ref of the default vars given to the template. You wouldn't normally over-ride this, just inherit the default implementation, to get the &quot;translator&quot; &amp; &quot;schema&quot; variables, then over-ride &quot;tt_vars&quot; to add your own.</p>
<p>The current default variables are:</p>
<dl> 
<dt>schema</dt> 
<dd>The schema to template.</dd> 
<dt>translator</dt> 
<dd>The SQL::Translator object.</dd>
</dl> <h3>pre_process_schema</h3>
<p>WARNING: This method is Experimental so may change!</p>
<p>Called with the SQL::Translator::Schema object and should return one (it doesn't have to be the same one) that will become the &quot;schema&quot; variable used in the template.</p>
<p>Gets called from tt_default_vars.</p> <h2>PRODUCER OBJECT</h2>
<p>The rest of the methods in the class set up a sub-classable producer object. You normally just inherit them.</p> <h3>new</h3>
<pre> my $tt_producer = TT::Base-&gt;new( translator =&gt; $translator );
</pre>
<p>Construct a new TT Producer object. Takes a single, named arg of the SQL::Translator object running the translation. Dies if this is not given.</p> <h3>translator</h3>
<p>Return the SQL::Translator object.</p> <h3>schema</h3>
<p>Return the SQL::Translator::Schema we are translating. This is equivalent to &quot;$tt_producer-&gt;translator-&gt;schema&quot;.</p> <h3>run</h3>
<p>Called to actually produce the output, calling the sub class hooks. Returns the produced text.</p> <h3>args</h3>
<p>Util wrapper method around &quot;TT::Base-&gt;translator-&gt;producer_args&quot; for (mostly) readonly access to the producer args. How it works depends on the number of arguments you give it and the context.</p>

<pre> No args - Return hashref (the actual hash in Translator) or hash of args.
 1 arg   - Return value of the arg with the passed name.
 2+ args - List of names. In list context returns values of the given arg
           names, returns as a hashref in scalar context. Any names given
           that don't exist in the args are returned as undef.
</pre>
<p>This is still a bit messy but is a handy way to access the producer args when you use your own to drive the templating.</p> <h2>SEE ALSO</h2>
<p>perl, SQL::Translator, Template.</p> <h2>TODO</h2>
<p>- Add support for a sqlf template repository, set as an INCLUDE_PATH, so that sub-classes can easily include file based templates using relative paths.</p>
<p>- Pass in template vars from the producer args and command line.</p>
<p>- Merge in TT::Table.</p>
<p>- Hooks to pre-process the schema and post-process the output.</p> <h2>AUTHOR</h2>
<p>Mark Addison &lt;grommit@users.sourceforge.net&gt;.</p>
