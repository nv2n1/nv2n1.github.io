---
title: "PGObject::Type::Registry(3)"
name: "pgobject-type-registry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgobject-type-registry/"
description: "PGObject::Type::Registry – Registration of types for handing db types"
---

<p>PGObject::Type::Registry – Registration of types for handing db types</p> <h2>SYNOPSIS</h2>
<pre><code>  PGObject::Type::Registry-&gt;add_registry('myapp'); # required
  PGObject::Type::Registry-&gt;register_type(
     registry =&gt; 'myapp', dbtype =&gt; 'int4',
     apptype =&gt; 'PGObject::Type::BigFloat'
  );
  # to get back a type:
  my $number = PGObject::Type::Registry-&gt;deserialize(
     registry =&gt; 'myapp', dbtype =&gt; 'int4',
     dbstring =&gt; '1023'
  );
  # To get registry data:
  my %registry = PGObject::Type::Registry-&gt;inspect(registry =&gt; 'myapp');</code></pre><h2>DESCRIPTION</h2>
<p>The PGObject type registry stores data for serialization and deserialization relating to the database.</p> <h2>USE</h2>
<p>Generally we like to separate applications into their own registries so that different libraries can be used in a more harmonious way.</p> <h2>CREATING A REGISTRY</h2>
<p>You must create a registry before using it. This is there to ensure that we make sure that subtle problems are avoided and strings returned when serialized types expected. This is idempotent and repeat calls are safe. There is no abiltiy to remove an existing registry though you can loop through and remove the existing registrations.</p> <h3>new_registry(name)</h3> <h2>REGISTERING A TYPE</h2> <h3>register_type</h3>
<p>Args:</p>

<pre>    registry =&gt; 'default', #warning thrown if not specified
    dbtype =&gt; [required], #exception thrown if not specified
    apptype =&gt; [required], #exception thrown if not specified
</pre>
<p>Use:</p>
<p>This registers a type for use by PGObject. PGObject calls with the same registry key will serialize to this type, using the from_db method provided.</p>
<p>from_db will be provided two arguments. The first is the string from the database and the second is the type provided. The second argument is optional and passed along for the db interface class's use.</p>
<p>A warning is thrown if no</p> <h2>UNREGISTERING A TYPE</h2>
<p>To unregister a type, you provide the dbtype and registry information, both of which are required. Note that at this time this is rarely needed.</p> <h3>unregister_type</h3> <h2>DESERIALIZING A VALUE</h2> <h3>deserialize</h3>
<p>This function deserializes a data from a db string.</p>
<p>Mandatory args are dbtype and dbstring The registry arg should be provided but if not, a warning will be issued and 'default' will be used.</p>
<p>This function returns the output of the from_db method.</p> <h3>deserializer</h3>
<p>This returns a coderef to deserialize data from a db string. The coderef should be called with a single argument: the argument that would be passed as 'dbstring' into &quot;deserialize&quot;. E.g.:</p>

<pre>   my $deserializer = PGObject::Type::Registry-&gt;deserializer(dbtype =&gt; $type);
   my $value = $deserializer-&gt;($dbvalue);
</pre>
<p>Mandatory argument is dbtype. The registry arg should be provided but if not, a warning will be issued and 'default' will be used.</p>
<p>This function returns the output of the &quot;from_db&quot; method of the registered class.</p> <h3>rowhash_deserializer</h3>
<p>This returns a coderef to deserialize data from a call to e.g. &quot;fetchrow_arrayref&quot;. The coderef should be called with a single argument: the hash that holds the row values with the keys being the column names.</p>
<p>Mandatory argument is &quot;types&quot;, which is either an arrayref or hashref. In case of a hashref, the keys are the names of the columns to be expected in the data hashrefs. The values are the types (same as the &quot;dbtype&quot; parameter of the &quot;deserialize&quot; method). In case of an arrayref, an additional argument &quot;columns&quot; is required, containing the names of the columns in the same order as &quot;types&quot;.</p>
<p>The registry arg should be provided but if not, a warning will be issued and 'default' will be used.</p>
<p>This function returns the output of the &quot;from_db&quot; method of the registered class.</p> <h2>INSPECTING A REGISTRY</h2>
<p>Sometimes we need to see what types are registered. To do this, we can request a copy of the registry.</p> <h3>inspect($name)</h3>
<p>$name is required. If it does not exist an exception is thrown.</p> <h3><b>list()</b></h3>
<p>Returns a list of existing registries.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>COPYRIGHT (C) 2017-2021 The LedgerSMB Core Team</p>
<p>Redistribution and use in source and compiled forms with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer as the first lines of this file unmodified.</li> <li>Redistributions in compiled form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the source code, documentation, and/or other materials provided with the distribution.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR(S) &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR(S) BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
