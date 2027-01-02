---
title: "Alzabo::Schema(3)"
name: "alzabo-schema"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-schema/"
description: "Alzabo::Schema – Schema objects"
---

<p>Alzabo::Schema – Schema objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw(Alzabo::Schema);</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for schema objects..</p> <h2>METHODS</h2> <h3>name</h3>
<p>Returns a string containing the name of the schema.</p> <h3>table ($name)</h3>
<p>Returns an &quot;Alzabo::Table&quot; object representing the specified table.</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the schema does not contain the table.</p> <h3>tables (@optional_list)</h3>
<p>If no arguments are given, this method returns a list of all &quot;Alzabo::Table&quot; objects in the schema, or in a scalar context the number of such tables. If one or more arguments are given, returns a list of table objects with those names, in the same order given (or the number of such tables in a scalar context, but this isn't terribly useful).</p>
<p>An &quot;Alzabo::Exception::Params&quot; exception is throws if the schema does not contain one or more of the specified tables.</p> <h3>has_table ($name)</h3>
<p>Returns a boolean value indicating whether the table exists in the schema.</p> <h3>begin_work</h3>
<p>Starts a transaction. Calls to this function may be nested and it will be handled properly.</p> <h3>rollback</h3>
<p>Rollback a transaction.</p> <h3>commit</h3>
<p>Finishes a transaction with a commit. If you make multiple calls to &quot;begin_work()&quot;, make sure to call this method the same number of times.</p> <h3>run_in_transaction ( sub { code... } )</h3>
<p>This method takes a subroutine reference and wraps it in a transaction.</p>
<p>It will preserve the context of the caller and returns whatever the wrapped code would have returned.</p> <h3>driver</h3>
<p>Returns the &quot;Alzabo::Driver&quot; object for the schema.</p> <h3>rules</h3>
<p>Returns the &quot;Alzabo::RDBMSRules&quot; object for the schema.</p> <h3>sqlmaker</h3>
<p>Returns the &quot;Alzabo::SQLMaker&quot; object for the schema.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
