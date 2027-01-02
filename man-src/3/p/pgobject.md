---
title: "PGObject(3)"
name: "pgobject"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgobject/"
description: "PGObject – A toolkit integrating intelligent PostgreSQL dbs into Perl objects"
---

<p>PGObject – A toolkit integrating intelligent PostgreSQL dbs into Perl objects</p> <h2>VERSION</h2>
<p>Version 2.4.0</p> <h2>SYNPOSIS</h2>
<p>To use without caching:</p>

<pre>  use PGObject;
</pre>
<p>To use with caching:</p>

<pre>  use PGObject ':cache';
</pre>
<p>To get basic info from a function</p>

<pre>  my $f_info = PGObject-&gt;function_info(
      dbh        =&gt;  $dbh,
      funcname   =&gt;  $funcname,
      funcschema =&gt;  'public',
  );
</pre>
<p>To get info about a function, filtered by first argument type</p>

<pre>  my $f_info = PGObject-&gt;function_info(
      dbh        =&gt;  $dbh,
      funcname   =&gt;  $funcname,
      funcschema =&gt;  'public',
      funcprefix =&gt;  'test__',
      objtype    =&gt;  'invoice',
      objschema  =&gt;  'public',
  );
</pre>
<p>To call a function with enumerated arguments</p>

<pre>  my @results = PGObject-&gt;call_procedure(
      dbh          =&gt;  $dbh,
      funcname     =&gt; $funcname,
      funcprefix =&gt;  'test__',
      funcschema   =&gt; $funcname,
      args         =&gt; [$arg1, $arg2, $arg3],
  );
</pre>
<p>To do the same with a running total</p>

<pre>  my @results = PGObject-&gt;call_procedure(
      dbh           =&gt;  $dbh,
      funcname      =&gt; $funcname,
      funcschema    =&gt; $funcname,
      args          =&gt; [$arg1, $arg2, $arg3],
      running_funcs =&gt; [{agg =&gt; 'sum(amount)', alias =&gt; 'running_total'}],
  );
</pre> <h2>DESCRIPTION</h2>
<p>PGObject contains the base routines for object management using discoverable stored procedures in PostgreSQL databases. This module contains only common functionality and support structures, and low-level API's. Most developers will want to use more functional modules which add to these functions.</p>
<p>The overall approach here is to provide the basics for a toolkit that other modules can extend. This is thus intended to be a component for building integration between PostgreSQL user defined functions and Perl objects.</p>
<p>Because decisions such as state handling are largely outside of the scope of this module, this module itself does not do any significant state handling. Database handles (using DBD::Pg 2.0 or later) must be passed in on every call. This decision was made in order to allow for diversity in this area, with the idea that wrapper classes would be written to implement this.</p> <h2>FUNCTIONS</h2> <h3>clear_info_cache</h3>
<p>This function clears the info cache if this was loaded with caching enabled.</p>
<p>The cache is also automatically cleared when a function that was run could not be found (this could be caused by updating the db).</p> <h3>function_info(%args)</h3>
<p>Arguments:</p>
<dl> 
<dt>dbh (required)</dt> 
<dd>Database handle</dd> 
<dt>funcname (required)</dt> 
<dd>function name</dd> 
<dt>funcschema (optional, default 'public')</dt> 
<dd>function schema</dd> 
<dt>funcprefix (optiona, default '')</dt> 
<dd>Prefix for the function. This can be useful for separating functions by class.</dd> 
<dt>argtype1 (optional)</dt> 
<dd>Name of first argument type. If not provided, does not filter on this criteria.</dd> 
<dt>argschema (optional)</dt> 
<dd>Name of first argument type's schema. If not provided defaults to 'public'</dd>
</dl>
<p>This function looks up basic mapping information for a function. If more than one function is found, an exception is raised. This function is primarily intended to be used by packages which extend this one, in order to accomplish stored procedure to object mapping.</p>
<p>Return data is a hashref containing the following elements:</p>
<dl> 
<dt>args</dt> 
<dd>This is an arrayref of hashrefs, each of which contains 'name' and 'type'</dd> 
<dt>name</dt> 
<dd>The name of the function</dd> 
<dt>num_args</dt> 
<dd>The number of arguments</dd>
</dl> <h3>call_procedure(%args)</h3>
<p>Arguments:</p>
<dl> 
<dt>funcname</dt> 
<dd>The function name</dd> 
<dt>funcschema</dt> 
<dd>The schema in which the function resides</dd> 
<dt>funcprefix (optiona, default '')</dt> 
<dd>Prefix for the function. This can be useful for separating functions by class.</dd> 
<dt>args</dt> 
<dd>This is an arrayref. Each item is either a literal value, an arrayref, or a hashref of extended information. In the hashref case, the type key specifies the string to use to cast the type in, and value is the value.</dd> 
<dt>orderby</dt> 
<dd>The list (arrayref) of columns on output for ordering.</dd> 
<dt>running_funcs</dt> 
<dd>An arrayref of running windowed aggregates. Each contains two keys, namely 'agg' for the aggregate and 'alias' for the function name. <p>These are aggregates, each one has appended 'OVER (ROWS UNBOUNDED PRECEDING)' to it.</p> </dd> 
<dt>registry</dt> 
<dd>This is the name of the registry used for type conversion. It can be omitted and defaults to 'default.' Note that use of a non-standard registry currently does *not* merge changes from the default registry, so you need to reregister types in non-default registries when you create them. <p>Please note, these aggregates are not intended to be user-supplied. Please only allow whitelisted values here or construct in a tested framework elsewhere. Because of the syntax here, there is no sql injection prevention possible at the framework level for this parameter.</p> </dd>
</dl> <h3>new_registry($registry_name)</h3>
<p>Creates a new registry if it does not exist. This is useful when segments of an application must override existing type mappings.</p>
<p>This is deprecated and throws a warning.</p>
<p>Use PGObject::Type::Registry-&gt;new_registry($registry_name) instead.</p>
<p>This no longer returns anything of significance.</p> <h3>register_type(pgtype =&gt; $tname, registry =&gt; $regname, perl_class =&gt; $pm)</h3>
<p>DEPRECATED</p>
<p>Registers a type as a class. This means that when an attribute of type $pg_type is returned, that PGObject will automatically return whatever $perl_class-&gt;from_db returns. This allows you to have a db-specific constructor for such types.</p>
<p>The registry argument is optional and defaults to 'default'</p>
<p>If the registry does not exist, an error is raised. if the pg_type is already registered to a different type, this returns 0. Returns 1 on success.</p>
<p>Use PGObject::Type::Registry-&gt;<b>register_type()</b> instead.</p> <h3>unregister_type(pgtype =&gt; $tname, registry =&gt; $regname)</h3>
<p>Deprecated.</p>
<p>Tries to unregister the type. If the type does not exist, returns 0, otherwise returns 1. This is mostly useful for when a specific type must make sure it has the slot. This is rarely desirable. It is usually better to use a subregistry instead.</p> <h2>WRITING PGOBJECT-AWARE HELPER CLASSES</h2>
<p>One of the powerful features of PGObject is the ability to declare methods in types which can be dynamically detected and used to serialize data for query purposes. Objects which contain a <b>pgobject_to_db()</b> or a <b>to_db()</b> method, that method will be called and the return value used in place of the object. This can allow arbitrary types to serialize themselves in arbitrary ways.</p>
<p>For example a date object could be set up with such a method which would export a string in yyyy-mm-dd format. An object could look up its own definition and return something like :</p>

<pre>   { cast =&gt; 'dbtypename', value =&gt; '(&quot;A&quot;,&quot;List&quot;,&quot;Of&quot;,&quot;Properties&quot;)'}
</pre>
<p>If a scalar is returned that is used as the serialized value. If a hashref is returned, it must follow the type format:</p>

<pre>  type  =&gt; variable binding type,
  cast  =&gt; db cast type
  value =&gt; literal representation of type, as intelligible by DBD::Pg
</pre> <h3>REQUIRED INTERFACES</h3>
<p>Registered types MUST implement a $class-&gt;from_db function accepts the string from the database as its only argument, and returns the object of the desired type.</p>
<p>Any type MAY present an $object-&gt;<b>to_db()</b> interface, requiring no arguments, and returning a valid value. These can be hashrefs as specified above, arrayrefs (converted to PostgreSQL arrays by DBD::Pg) or scalar text values.</p> <h3>UNDERSTANDING THE REGISTRY SYSTEM</h3>
<p>Note that 2.0 moves the registry to a service module which handles both registry and deserialization of database types. This is intended to be both cleaner and more flexible than the embedded system in 1.x.</p>
<p>The registry system allows Perl classes to &quot;claim&quot; PostgreSQL types within a certain domain. For example, if I want to ensure that all numeric types are turned into Math::BigFloat objects, I can build a wrapper class with appropriate interfaces, but PGObject won't know to convert numeric types to this new class, so this is what registration is for.</p>
<p>By default, these mappings are fully global. Once a class claims a type, unless another type goes through the trouble of unregisterign the first type and making sure it gets the authoritative spot, all items of that type get turned into the appropriate Perl object types. While this is sufficient for the vast number of applications, however, there may be cases where names conflict across schemas or the like. To address this application components may create their own registries. Each registry is fully global, but application components can specify non-standard registries when calling procedures, and PGObject will use only those components registered on the non-standard registry when checking rows before output.</p>
<p><i>Backwards Incompatibilities from 1.x</i></p>
<p>Deserialization occurs in a context which specifies a registry. In 1.x there were no concerns about default mappings but now this triggers a warning. The most basic and frequently used portions of this have been kept but return values for registering types has changed. We no longer provide a return variable but throw an exception if the type cannot be safely registered.</p>
<p>This follows a philosophy of throwing exceptions when guarantees cannot be met.</p>
<p>We now throw warnings when the default registry is used.</p>
<p>Longer-run, deserializers should use the PGObject::Type::Registry interface directly.</p> <h2>WRITING TOP-HALF OBJECT FRAMEWORKS FOR PGOBJECT</h2>
<p>PGObject is intended to be the database-facing side of a framework for objects. The intended structure is for three tiers of logic:</p>
<dl> 
<dt>Database facing, low-level API's</dt> 
 
<dt>Object management modules</dt> 
 
<dt>Application handlers with things like database connection management.</dt> 

</dl>
<p>By top half, we are referring to the second tier. The third tier exists in the client application.</p>
<p>The PGObject module provides only low-level API's in that first tier. The job of this module is to provide database function information to the upper level modules.</p>
<p>We do not supply type information, If your top-level module needs this, please check out https://code.google.com/p/typeutils/ which could then be used via our function mapping APIs here.</p> <h3>Safely Handling Memoization of Catalog Lookups</h3>
<p>It is important to remember, when writing PGObject top half frameworks that the catalog lookups may be memoized and may come back as a data structure. This means that changes to the structures returned from <b>get_function_info()</b> in this module and similar functions in other catalog-bound modules may not be safe to modify in arbitrary ways. Therefore we recommend that the return values from catalog-lookup functions are treated as immutable.</p>
<p>Normalizing output is safe provided there are no conflicts between naming conventions. This is usually true since different naming conventions would interfere withmapping. However, there could be cases where it is not true, for example, where two different mapping modules agree on a subset of normalization conventions but differ on some details. The two might safely handle the same conventions but normalize differently resulting in conflicts of both were used.</p> <h2>A BRIEF GUIDE TO THE NAMESPACE LAYOUT</h2>
<p>Most names underneath PGObject can be assumed to be top-half modules and modules under those can be generally assumed to be variants on those. There are, however, a few reserved names:</p>
<dl> 
<dt>::Debug is reserved for debugging information. For example, functions which retrieve sources of functions, or grab diagnostics, or the like would go here.</dt> 
 
<dt>::Test is reserved for test framework extensions applible only here</dt> 
 
<dt>::Type is reserved for PG aware type classes.</dt> 
<dd>For example, one might have PGObject::Type::BigFloat for a Math::Bigfloat wrapper, or PGObject::Type::DateTime for a DateTime wrapper.</dd> 
<dt>::Util is reserved for utility functions and classes.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Chris Travers, &quot;&lt;chris.travers at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-pgobject at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=PGObject&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc PGObject
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=PGObject&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/dist/PGObject&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>This code has been loosely based on code written for the LedgerSMB open source accounting and ERP project. While that software uses the GNU GPL v2 or later, this is my own reimplementation, based on my original contributions to that project alone, and it differs in significant ways. This being said, without LedgerSMB, this module wouldn't exist, and without the lessons learned there, and the great people who have helped make this possible, this framework would not be half of what it is today.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>PGObject::Simple - Simple mapping of object properties to stored proc args</dt> 
 
<dt>PGObject::Simple::Role - Moose-enabled wrapper for PGObject::Simple</dt> 

</dl> <h2>COPYRIGHT</h2>
<pre>  COPYRIGHT (C) 2013-2014 Chris Travers
  COPYRIGHT (C) 2014-2021 The LedgerSMB Core Team
</pre>
<p>Redistribution and use in source and compiled forms with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer as the first lines of this file unmodified.</li> <li>Redistributions in compiled form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the source code, documentation, and/or other materials provided with the distribution.</li>
</ul> <h2>LICENSE</h2>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR(S) &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR(S) BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
