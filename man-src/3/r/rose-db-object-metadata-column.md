---
title: "Rose::DB::Object::Metadata::Column(3)"
name: "rose-db-object-metadata-column"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column/"
description: "Rose::DB::Object::Metadata::Column – Base class for database column metadata objects."
---

<p>Rose::DB::Object::Metadata::Column – Base class for database column metadata objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyColumnType;
  use Rose::DB::Object::Metadata::Column;
  our @ISA = qw(Rose::DB::Object::Metadata::Column);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for objects that store and manipulate database column metadata. Column metadata objects store information about columns (data type, size, etc.) and are responsible for parsing, formatting, and creating object methods that manipulate column values.</p>
<p>Rose::DB::Object::Metadata::Column objects stringify to the value returned by the name method. This allows full-blown column objects to be used in place of column name strings in most situations.</p> <h3>MAKING METHODS</h3>
<p>A Rose::DB::Object::Metadata::Column-derived object is responsible for creating object methods that manipulate column values. Each column object can make zero or more methods for each available column method type. A column method type describes the purpose of a method. The default column method types are:</p>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>A method that can both get and set the column value. If an argument is passed, then the column value is set. In either case, the current column value is returned.</dd> 
<dt>&quot;get&quot;</dt> 
<dd>A method that returns the current column value.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>A method that sets the column value.</dd>
</dl>
<p>Methods are created by calling make_methods. A list of method types can be passed to the call to make_methods. If absent, the list of method types is determined by the auto_method_types method. A list of all possible method types is available through the available_method_types method.</p>
<p>These methods make up the &quot;public&quot; interface to column method creation. There are, however, several &quot;protected&quot; methods which are used internally to implement the methods described above. (The word &quot;protected&quot; is used here in a vaguely C++ sense, meaning &quot;accessible to subclasses, but not to the public.&quot;) Subclasses will probably find it easier to override and/or call these protected methods in order to influence the behavior of the &quot;public&quot; method maker methods.</p>
<p>A Rose::DB::Object::Metadata::Column object delegates method creation to a Rose::Object::MakeMethods-derived class. Each Rose::Object::MakeMethods-derived class has its own set of method types, each of which takes it own set of arguments.</p>
<p>Using this system, four pieces of information are needed to create a method on behalf of a Rose::DB::Object::Metadata::Column-derived object:</p>
<ul> <li>The <b>column method type</b> (e.g., &quot;get_set&quot;, &quot;get&quot;, &quot;set&quot;)</li> <li>The <b>method maker class</b> (e.g., Rose::DB::Object::MakeMethods::Generic)</li> <li>The <b>method maker method type</b> (e.g., scalar)</li> <li>The <b>method maker arguments</b> (e.g., &quot;interface =&gt; 'get_set_init'&quot;)</li>
</ul>
<p>This information can be organized conceptually into a &quot;method map&quot; that connects a column method type to a method maker class and, finally, to one particular method type within that class, and its arguments.</p>
<p>The default method map is:</p>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'get_set', ...&quot;</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'get', ...&quot;</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'set', ...&quot;</dd>
</dl>
<p>Each item in the map is a column method type. For each column method type, the method maker class, the method maker method type, and the &quot;interesting&quot; method maker arguments are listed, in that order.</p>
<p>The &quot;...&quot; in the method maker arguments is meant to indicate that other arguments have been omitted. For example, the column object's default value is passed as part of the arguments for all method types. These arguments that are common to all column method types are routinely omitted from the method map for the sake of brevity. If there are no &quot;interesting&quot; method maker arguments, then &quot;...&quot; may appear by itself.</p>
<p>The purpose of documenting the method map is to answer the question, &quot;What kind of method(s) will be created by this column object for a given method type?&quot; Given the method map, it's possible to read the documentation for each method maker class to determine how methods of the specified type behave when passed the listed arguments.</p>
<p>To this end, each Rose::DB::Object::Metadata::Column-derived class in the Rose::DB::Object module distribution will list its method map in its documentation. This is a concise way to document the behavior that is specific to each column class, while omitting the common functionality (which is documented here, in the column base class).</p>
<p>Remember, the existence and behavior of the method map is really implementation detail. A column object is free to implement the public method-making interface however it wants, without regard to any conceptual or actual method map. It must then, of course, document what kinds of methods it makes for each of its method types, but it does not have to use a method map to do so.</p> <h3>TRIGGERS</h3>
<p>Triggers allow code to run in response to certain column-related events. An event may trigger zero or more pieces of code. The names and behaviors of the various kinds of events are as follows.</p>
<dl> 
<dt><b>on_get</b></dt> 
<dd>Triggered when a column value is retrieved for some purpose <i>other than</i> storage in the database. For example, when end-user code retrieves a column value by calling an accessor method, this event is triggered. This event is <i>not</i> triggered when a column value is retrieved while the object is being saved into the database. <p>Each piece of code responding to an &quot;on_get&quot; event will be passed a single argument: a reference to the object itself. The return value is not used.</p> </dd> 
<dt><b>on_set</b></dt> 
<dd>Triggered when a column value is set to a value that came from somewhere <i>other than</i> the database. For example, when end-user code sets a column value by calling a mutator method, this event is triggered. This event is <i>not</i> triggered when a column value is set while the object is being loaded from the database. <p>The &quot;on_set&quot; event occurs <i>after</i> the column value has been set. Each piece of code responding to an &quot;on_set&quot; event will be passed a single argument: a reference to the object itself. The return value is not used.</p> </dd> 
<dt><b>on_load</b></dt> 
<dd>Triggered when a column value is set while an object is being loaded from the database. <p>The &quot;on_load&quot; event occurs <i>after</i> the column value has been loaded. Each piece of code responding to an &quot;on_load&quot; event will be passed a single argument: a reference to the object itself. The return value is not used.</p> </dd> 
<dt><b>on_save</b></dt> 
<dd>Triggered when a column value is retrieved while an object is being saved into the database. <p>Each piece of code responding to an &quot;on_save&quot; event will be passed a single argument: a reference to the object itself. The return value is not used.</p> </dd> 
<dt><b>inflate</b></dt> 
<dd>Triggered when a column value is retrieved for some purpose <i>other than</i> storage in the database. For example, when end-user code retrieves a column value by calling an accessor method, and that value came directly from the database, this event is triggered. <p>Inflation will only happen &quot;as needed.&quot; That is, a value that has already been inflated will not be inflated again, and a value that comes from the database and goes back into it without ever being retrieved by end-user code will never be inflated at all.</p> <p>Each piece of code responding to an &quot;inflate&quot; event will be passed two arguments: a reference to the object itself and the value to be inflated. It should return an inflated version of that value. Note that the value to be inflated may have come from the database, or from end-user code. Be prepared to handle almost anything.</p> </dd> 
<dt><b>deflate</b></dt> 
<dd>Triggered when a column value that did not come directly from the database needs to be put into the database. For example, when a column value set by end-user code needs to be saved into the database, this event is triggered. <p>Deflation will only happen &quot;as needed.&quot; That is, a value that has already been deflated will not be deflated again, and a value that comes from the database and goes back into it without ever being retrieved by end-user code will never need to be deflated at all.</p> <p>Each piece of code responding to a &quot;deflate&quot; event will be passed two arguments: a reference to the object itself and the value to be deflated. It should return a deflated version of that value suitable for saving into the currently connected database. Note that the value to be deflated may have come from the database, or from end-user code. Be prepared to handle almost anything.</p> </dd>
</dl>
<p>All triggers are disabled while inside code called in response to a trigger event. Such code may call any other column methods, including methods that belong to its own column, without fear of infinite recursion into trigger service subroutines. Alternately, triggers may be explicitly enabled if desired. Just watch out for infinite loops.</p>
<p>For performance reasons, none of the column classes bundled with Rose::DB::Object use triggers by default. Some of them do inflate and deflate values, but they do so internally (inside the accessor and mutator methods created by the Rose::Object::MakeMethods-derived classes that service those column types). You can still add triggers to these column types, but the interaction between the internal inflate/deflate actions and the triggers for those same events can become a bit &quot;non-obvious.&quot;</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_auto_method_types [TYPES]</b></dt> 
<dd>Get or set the default list of auto_method_types. TYPES should be a list of column method types. Returns the list of default column method types (in list context) or a reference to an array of the default column method types (in scalar context). The default list contains only the &quot;get_set&quot; column method type.</dd> 
<dt><b>default_undef_overrides_default [BOOL]</b></dt> 
<dd>Get or set the default value of the undef_overrides_default attribute. The default value is undef. <p>This default only applies when the column does not have a parent metadata object or if the metadata object's column_undef_overrides_default method returns undef.</p> </dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>accessor_method_name</b></dt> 
<dd>Returns the name of the method used to get the column value. This is a convenient shortcut for:  <pre>    $column-&gt;method_name('get') || $column-&gt;method_name('get_set');
    </pre> </dd> 
<dt><b>add_trigger [ EVENT, CODEREF | PARAMS ]</b></dt> 
<dd>Add a trigger, as specified by either an event and a code reference, or a set of named parameters that include an event, a code reference, and an optional name and position for the trigger. <p>If there are only two arguments, and the first is a valid event name, then the second must be a code reference. Otherwise, the arguments are taken as named parameters.</p> <p>Valid parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;code CODEREF&quot;</dt> 
<dd>A reference to a subroutine that will be called in response to a trigger event. This parameter is required. See the triggers section of this documentation for a description of the arguments to and return values expected from these routines for each type of event.</dd> 
<dt>&quot;event EVENT&quot;</dt> 
<dd>The name of the event that activates this trigger. This parameter is required. Valid event names are &quot;on_get&quot;, &quot;on_set&quot;, &quot;on_load&quot;, &quot;on_save&quot;, &quot;inflate&quot;, and &quot;deflate&quot;. See the triggers section of this documentation for more information on these event types.</dd> 
<dt>&quot;name NAME&quot;</dt> 
<dd>An optional name mapped to the triggered subroutine. If a name is not supplied, one will be generated. A known name is necessary if you ever want to delete a particular subroutine from the list of triggered subroutine for a given event.</dd> 
<dt>&quot;position POS&quot;</dt> 
<dd>The position in the list of triggered subroutines to add this new code. Triggered subroutines are kept in an ordered list. By default, new triggers are added to the end of the list, which means they run last. Valid position arguments are:</dd>
</dl> <dl> 
<dt>&quot;end&quot;, &quot;last&quot;, or &quot;push&quot;</dt> 
<dd>Add to the end of the list.</dd> 
<dt>&quot;start&quot;, &quot;first&quot;, or &quot;unshift&quot;</dt> 
<dd>Add to the beginning of the list.</dd>
</dl> <p>If omitted, the position defaults to &quot;end.&quot;</p> <p>Examples:</p>

<pre>    # Add trigger using an event name and a code reference
    $column-&gt;add_trigger(on_set =&gt; sub { print &quot;set!\n&quot; });
    # Same as above, but using named parameters
    $column-&gt;add_trigger(event =&gt; 'on_set',
                         code  =&gt; sub { print &quot;set!\n&quot; });
    # Same as the above, but with a custom name and explicit position
    $column-&gt;add_trigger(event    =&gt; 'on_set',
                         code     =&gt; sub { print &quot;set!\n&quot; },
                         name     =&gt; 'debugging',
                         position =&gt; 'end');
</pre> <dl> 
<dt><b>alias [NAME]</b></dt> 
<dd>Get or set an alternate name for this column.</dd> 
<dt><b>available_method_types</b></dt> 
<dd>Returns the full list of column method types supported by this class.</dd> 
<dt><b>auto_method_types [TYPES]</b></dt> 
<dd>Get or set the list of column method types that are automatically created when make_methods is called without an explicit list of column method types. The default list is determined by the default_auto_method_types class method.</dd> 
<dt><b>build_method_name_for_type TYPE</b></dt> 
<dd>Return a method name for the column method type TYPE. The default implementation returns the column's alias (if defined) or name for the method type &quot;get_set&quot;, and the same thing with a &quot;get_&quot; or &quot;set_&quot; prefix for the &quot;get&quot; and &quot;set&quot; column method types, respectively.</dd> 
<dt><b>default [VALUE]</b></dt> 
<dd>Get or set the default value of the column.</dd> 
<dt><b>default_exists</b></dt> 
<dd>Returns true if a default value exists for this column (even if it is undef), false otherwise.</dd> 
<dt><b>delete_default</b></dt> 
<dd>Deletes the default value for this column.</dd> 
<dt><b>delete_trigger PARAMS</b></dt> 
<dd>Delete a triggered subroutine from the list of triggered subroutines for a given event. You must know the name applied to the triggered subroutine when it was added in order to delete it. PARAMS are name/value pairs.</dd>
</dl> <dl> 
<dt>&quot;name NAME&quot;</dt> 
<dd>The name applied to the triggered subroutine when it was added via the added method. This parameter is required.</dd> 
<dt>&quot;event EVENT&quot;</dt> 
<dd>The name of the event that activates this trigger. This parameter is required. Valid event names are &quot;on_get&quot;, &quot;on_set&quot;, &quot;on_load&quot;, &quot;on_save&quot;, &quot;inflate&quot;, and &quot;deflate&quot;. See the triggers section of this documentation for more information on these event types.</dd>
</dl> <p>A fatal error will occur if a matching trigger cannot be found.</p>
<p>Examples:</p>

<pre>    # Add two named triggers
    $column-&gt;add_trigger(event =&gt; 'on_set',
                         code  =&gt; sub { print &quot;set!\n&quot; },
                         name  =&gt; 'debugging');
    $column-&gt;add_trigger(event =&gt; 'on_set',
                         code  =&gt; sub { shift-&gt;do_something() },
                         name  =&gt; 'side_effect');
    # Delete the side_effect trigger
    $column-&gt;delete_trigger(event =&gt; 'on_set',
                            name  =&gt; 'side_effect');
    # Fatal error: no trigger subroutine for this column
    # named &quot;nonesuch&quot; for the event type &quot;on_set&quot;
    $column-&gt;delete_trigger(event =&gt; 'on_set',
                            name  =&gt; 'nonesuch');
</pre> <dl> 
<dt><b>delete_triggers [EVENT]</b></dt> 
<dd>Delete all triggers for EVENT. If EVENT is omitted, delete all triggers for all events for this column. <p>Valid event names are &quot;on_get&quot;, &quot;on_set&quot;, &quot;on_load&quot;, &quot;on_save&quot;, &quot;inflate&quot;, and &quot;deflate&quot;. See the triggers section of this documentation for more information on these event types.</p> </dd> 
<dt><b>disable_triggers</b></dt> 
<dd>Disable all triggers for this column.</dd> 
<dt><b>enable_triggers</b></dt> 
<dd>Enable all triggers for this column.</dd> 
<dt><b>format_value DB, VALUE</b></dt> 
<dd>Convert VALUE into a string suitable for the database column of this type. VALUE is expected to be like the return value of the parse_value method. DB is a Rose::DB object that may be used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>is_primary_key_member [BOOL]</b></dt> 
<dd>Get or set the boolean flag that indicates whether or not this column is part of the primary key for its table.</dd> 
<dt><b>load_on_demand [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not a column's value should be loaded only when needed. If true, then the column's value will not automatically be fetched from the database when an object is loaded. It will be fetched only if the column value is subsequently requested through its accessor method. (This is often referred to as &quot;lazy loading.&quot;) The default value is false. <p>Note: a column that is part of a primary key cannot be loaded on demand.</p> </dd> 
<dt><b>lazy [BOOL]</b></dt> 
<dd>This is an alias for the load_on_demand method. It exists to allow this common usage scenario:  <pre>    __PACKAGE__-&gt;meta-&gt;columns
    (
      ...
      notes =&gt; { type =&gt; 'text', length =&gt; 1024, lazy =&gt; 1 },
    );
    </pre> <p>without requiring the longer &quot;load_on_demand&quot; parameter name to be used.</p> </dd> 
<dt><b>make_methods PARAMS</b></dt> 
<dd>Create object method used to manipulate column values. PARAMS are name/value pairs. Valid PARAMS are:</dd>
</dl> <dl> 
<dt>&quot;preserve_existing BOOL&quot;</dt> 
<dd>Boolean flag that indicates whether or not to preserve existing methods in the case of a name conflict.</dd> 
<dt>&quot;replace_existing BOOL&quot;</dt> 
<dd>Boolean flag that indicates whether or not to replace existing methods in the case of a name conflict.</dd> 
<dt>&quot;target_class CLASS&quot;</dt> 
<dd>The class in which to make the method(s). If omitted, it defaults to the calling class.</dd> 
<dt>&quot;types ARRAYREF&quot;</dt> 
<dd>A reference to an array of column method types to be created. If omitted, it defaults to the list of column method types returned by auto_method_types.</dd>
</dl> <p>If any of the methods could not be created for any reason, a fatal error will occur.</p> <dl> 
<dt><b>manager_uses_method [BOOL]</b></dt> 
<dd>If true, then Rose::DB::Object::QueryBuilder will pass column values through the object method(s) associated with this column when composing SQL queries where &quot;query_is_sql&quot; is not set. The default value is false. See the Rose::DB::Object::QueryBuilder documentation for more information. <p>Note: the method is named &quot;manager_uses_method&quot; instead of, say, &quot;query_builder_uses_method&quot; because Rose::DB::Object::QueryBuilder is rarely used directly. Instead, it's mostly used indirectly through the Rose::DB::Object::Manager class.</p> </dd> 
<dt><b>method_name TYPE [, NAME]</b></dt> 
<dd>Get or set the name of the column method of type TYPE.</dd> 
<dt><b>mutator_method_name</b></dt> 
<dd>Returns the name of the method used to set the column value. This is a convenient shortcut for:  <pre>    $column-&gt;method_name('set') || $column-&gt;method_name('get_set');
    </pre> </dd> 
<dt><b>name [NAME]</b></dt> 
<dd>Get or set the name of the column, not including the table name, username, schema, or any other qualifier.</dd> 
<dt><b>nonpersistent [BOOL]</b></dt> 
<dd>Get or set a boolean flag that indicates whether or not the column is non-persistent.</dd> 
<dt><b>not_null [BOOL]</b></dt> 
<dd>Get or set a boolean flag that indicates whether or not the column value can be null.</dd> 
<dt><b>parse_value DB, VALUE</b></dt> 
<dd>Parse and return a convenient Perl representation of VALUE. What form this value will take is up to the column subclass. If VALUE is a keyword or otherwise has special meaning to the underlying database, it may be returned unmodified. DB is a Rose::DB object that may be used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>primary_key_position [INT]</b></dt> 
<dd>Get or set the column's ordinal position in the primary key. Returns undef if the column is not part of the primary key. Position numbering starts from 1.</dd> 
<dt><b>remarks [TEXT]</b></dt> 
<dd>Get or set a text description of the column.</dd> 
<dt><b>rw_method_name</b></dt> 
<dd>Returns the name of the method used to get or set the column value. This is a convenient shortcut for:  <pre>    $column-&gt;method_name('get_set');
    </pre> </dd> 
<dt><b>should_inline_value DB, VALUE</b></dt> 
<dd>Given the Rose::DB-derived object DB and the column value VALUE, return true of the value should be &quot;inlined&quot; (i.e., not bound to a &quot;?&quot; placeholder and passed as an argument to DBI's execute method), false otherwise. The default implementation always returns false. <p>This method is necessary because some DBI drivers do not (or cannot) always do the right thing when binding values to placeholders in SQL statements. For example, consider the following SQL for the Informix database:</p>  <pre>    CREATE TABLE test (d DATETIME YEAR TO SECOND);
    INSERT INTO test (d) VALUES (CURRENT);
    </pre> <p>This is valid Informix SQL and will insert a row with the current date and time into the &quot;test&quot; table.</p> <p>Now consider the following attempt to do the same thing using DBI placeholders (assume the table was already created as per the CREATE TABLE statement above):</p>  <pre>    $sth = $dbh-&gt;prepare('INSERT INTO test (d) VALUES (?)');
    $sth-&gt;execute('CURRENT'); # Error!
    </pre> <p>What you'll end up with is an error like this:</p>  <pre>    DBD::Informix::st execute failed: SQL: -1262: Non-numeric 
    character in datetime or interval.
    </pre> <p>In other words, DBD::Informix has tried to quote the string &quot;CURRENT&quot;, which has special meaning to Informix only when it is not quoted.</p> <p>In order to make this work, the value &quot;CURRENT&quot; must be &quot;inlined&quot; rather than bound to a placeholder when it is the value of a &quot;DATETIME YEAR TO SECOND&quot; column in an Informix database.</p> <p>All of the information needed to make this decision is available to the call to should_inline_value. It gets passed a Rose::DB-derived object, from which it can determine the database driver, and it gets passed the actual value, which it can check to see if it matches &quot;/^current$/i&quot;.</p> <p>This is just one example. Each subclass of Rose::DB::Object::Metadata::Column must determine for itself when a value needs to be inlined.</p> </dd> 
<dt><b>triggers EVENT [, CODEREF | ARRAYREF ]</b></dt> 
<dd>Get or set the list of trigger subroutines for EVENT. Valid event names are &quot;on_get&quot;, &quot;on_set&quot;, &quot;on_load&quot;, &quot;on_save&quot;, &quot;inflate&quot;, and &quot;deflate&quot;. See the triggers section of this documentation for more information on these event types. <p>If passed a code ref or a reference to an array of code refs, then the list of trigger subroutines for EVENT is replaced with those code ref(s).</p> <p>Returns a reference to an array of trigger subroutines for the event type EVENT. If there are no triggers for EVENT, undef will be returned.</p> </dd> 
<dt><b>triggers_disabled</b></dt> 
<dd>Returns true if triggers are disabled for this column, false otherwise.</dd> 
<dt><b>type</b></dt> 
<dd>Returns the (possibly abstract) data type of the column. The default implementation returns &quot;scalar&quot;.</dd> 
<dt><b>undef_overrides_default [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not setting the column to an undef value overrides the column's default value. <p>The default value of this attribute is determined by the parent metadata object's column_undef_overrides_default method, or the column's default_undef_overrides_default class method id the metadata object's column_undef_overrides_default method returns undef, or if the column has no parent metadata object.</p> <p>Example: consider a Rose::DB::Object-derived &quot;Person&quot; class with a &quot;name&quot; column set up like this:</p>  <pre>    package Person;
    ...
       columns =&gt;
       [
         name =&gt; { type =&gt; 'varchar', default =&gt; 'John Doe' },
         ...
       ],
    ...
    </pre> <p>The following behavior is the same regardless of the setting of the undef_overrides_default attribute for the &quot;name&quot; column:</p>  <pre>    $p = Person-&gt;new;
    print $p-&gt;name; # John Doe
    $p-&gt;name('Larry Wall');
    print $p-&gt;name; # Larry Wall
    </pre> <p>If undef_overrides_default is <b>false</b> for the &quot;name&quot; column, then this is the behavior of explicitly setting the column to undef:</p>  <pre>    $p-&gt;name(undef);
    print $p-&gt;name; # John Doe
    </pre> <p>If undef_overrides_default is <b>true</b> for the &quot;name&quot; column, then this is the behavior of explicitly setting the column to undef:</p>  <pre>    $p-&gt;name(undef);
    print $p-&gt;name; # undef
    </pre> <p>The undef_overrides_default attribute can be set directly on the column:</p>  <pre>    name =&gt; { type =&gt; 'varchar', default =&gt; 'John Doe', 
              undef_overrides_default =&gt; 1 },
    </pre> <p>or it can be set class-wide using the meta object's column_undef_overrides_default attribute:</p>  <pre>    Person-&gt;meta-&gt;column_undef_overrides_default(1);
    </pre> <p>or it can be set for all classes that use a given Rose::DB::Object::Metadata-derived class using the default_column_undef_overrides_default class method:</p>  <pre>    My::DB::Object::Metadata-&gt;default_column_undef_overrides_default(1);
    </pre> </dd>
</dl> <h2>PROTECTED API</h2>
<p>These methods are not part of the public interface, but are supported for use by subclasses. Put another way, given an unknown object that &quot;isa&quot; Rose::DB::Object::Metadata::Column, there should be no expectation that the following methods exist. But subclasses, which know the exact class from which they inherit, are free to use these methods in order to implement the public API described above.</p>
<dl> 
<dt><b>method_maker_arguments TYPE</b></dt> 
<dd>Returns a hash (in list context) or reference to a hash (in scalar context) of name/value arguments that will be passed to the method_maker_class when making the column method type TYPE.</dd> 
<dt><b>method_maker_class TYPE [, CLASS]</b></dt> 
<dd>If CLASS is passed, the name of the Rose::Object::MakeMethods-derived class used to create the object method of type TYPE is set to CLASS. <p>Returns the name of the Rose::Object::MakeMethods-derived class used to create the object method of type TYPE.</p> </dd> 
<dt><b>method_maker_type TYPE [, NAME]</b></dt> 
<dd>If NAME is passed, the name of the method maker method type for the column method type TYPE is set to NAME. <p>Returns the method maker method type for the column method type TYPE.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
