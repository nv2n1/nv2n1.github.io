---
title: "tsv3(3)"
name: "tsv3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tsv3/"
description: "tsv – Part of the Tcl threading extension allowing script level manipulation of data shared between threads."
---

<p>tsv – Part of the Tcl threading extension allowing script level manipulation of data shared between threads.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 9.0</p><p>package require thread ?3.0?</p><p>tsv::names ?pattern?</p><p>tsv::object varname element</p><p>tsv::set varname element ?value?</p><p>tsv::get varname element ?namedvar?</p><p>tsv::unset varname ?element?</p><p>tsv::exists varname element</p><p>tsv::pop varname element</p><p>tsv::move varname oldname newname</p><p>tsv::incr varname element ?count?</p><p>tsv::append varname element value ?value ...?</p><p>tsv::lock varname arg ?arg ...?</p><p>tsv::handlers</p><p>tsv::lappend varname element value ?value ...?</p><p>tsv::linsert varname element index value ?value ...?</p><p>tsv::lreplace varname element first last ?value ...?</p><p>tsv::llength varname element</p><p>tsv::lindex varname element ?index?</p><p>tsv::lrange varname element from to</p><p>tsv::lsearch varname element ?options? pattern</p><p>tsv::lset varname element index ?index ...? value</p><p>tsv::lpop varname element ?index?</p><p>tsv::lpush varname element ?index?</p><p>tsv::array set varname list</p><p>tsv::array get varname ?pattern?</p><p>tsv::array names varname ?pattern?</p><p>tsv::array size varname</p><p>tsv::array reset varname list</p><p>tsv::array bind varname handle</p><p>tsv::array unbind varname</p><p>tsv::array isbound varname</p><p>tsv::keyldel varname keylist key</p><p>tsv::keylget varname keylist key ?retvar?</p><p>tsv::keylkeys varname keylist ?key?</p><p>tsv::keylset varname keylist key value ?key value..?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This section describes commands implementing thread shared variables. A thread shared variable is very similar to a Tcl array but in contrast to a Tcl array it is created in shared memory and can be accessed from many threads at the same time. Important feature of thread shared variable is that each access to the variable is internally protected by a mutex so script programmer does not have to take care about locking the variable himself.</p>
<p>Thread shared variables are not bound to any thread explicitly. That means that when a thread which created any of thread shared variables exits, the variable and associated memory is not unset/reclaimed. User has to explicitly unset the variable to reclaim the memory consumed by the variable.</p> <h2>ELEMENT COMMANDS</h2>
<dl> 
<dt><b>tsv::names</b> ?pattern?</dt> 
<dd>Returns names of shared variables matching optional ?pattern? or all known variables if pattern is omitted.</dd> 
<dt><b>tsv::object</b> <i>varname</i> <i>element</i></dt> 
<dd>Creates object accessor command for the <i>element</i> in the shared variable <i>varname</i>. Using this command, one can apply most of the other shared variable commands as method functions of the element object command. The object command is automatically deleted when the element which this command is pointing to is unset.</dd>
</dl> <pre>    % tsv::set foo bar &quot;A shared string&quot;
    % set string [tsv::object foo bar]
    % $string append &quot; appended&quot;
    =&gt; A shared string appended
</pre> <dl> 
<dt><b>tsv::set</b> <i>varname</i> <i>element</i> ?value?</dt> 
<dd>Sets the value of the <i>element</i> in the shared variable <i>varname</i> to <i>value</i> and returns the value to caller. The <i>value</i> may be omitted, in which case the command will return the current value of the element. If the element cannot be found, error is triggered.</dd> 
<dt><b>tsv::get</b> <i>varname</i> <i>element</i> ?namedvar?</dt> 
<dd>Retrieves the value of the <i>element</i> from the shared variable <i>varname</i>. If the optional argument <i>namedvar</i> is given, the value is stored in the named variable. Return value of the command depends of the existence of the optional argument <i>namedvar</i>. If the argument is omitted and the requested element cannot be found in the shared array, the command triggers error. If, however, the optional argument is given on the command line, the command returns true (1) if the element is found or false (0) if the element is not found.</dd> 
<dt><b>tsv::unset</b> <i>varname</i> ?element?</dt> 
<dd>Unsets the <i>element</i> from the shared variable <i>varname</i>. If the optional element is not given, it deletes the variable.</dd> 
<dt><b>tsv::exists</b> <i>varname</i> <i>element</i></dt> 
<dd>Checks whether the <i>element</i> exists in the shared variable <i>varname</i> and returns true (1) if it does or false (0) if it doesn't.</dd> 
<dt><b>tsv::pop</b> <i>varname</i> <i>element</i></dt> 
<dd>Returns value of the <i>element</i> in the shared variable <i>varname</i> and unsets the element, all in one atomic operation.</dd> 
<dt><b>tsv::move</b> <i>varname</i> <i>oldname</i> <i>newname</i></dt> 
<dd>Renames the element <i>oldname</i> to the <i>newname</i> in the shared variable <i>varname</i>. This effectively performs an get/unset/set sequence of operations but all in one atomic step.</dd> 
<dt><b>tsv::incr</b> <i>varname</i> <i>element</i> ?count?</dt> 
<dd>Similar to standard Tcl <b>incr</b> command but increments the value of the <i>element</i> in shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::append</b> <i>varname</i> <i>element</i> <i>value</i> ?value ...?</dt> 
<dd>Similar to standard Tcl <b>append</b> command but appends one or more values to the <i>element</i> in shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lock</b> <i>varname</i> <i>arg</i> ?arg ...?</dt> 
<dd>This command concatenates passed arguments and evaluates the resulting script under the internal mutex protection. During the script evaluation, the entire shared variable is locked. For shared variable commands within the script, internal locking is disabled so no deadlock can occur. It is also allowed to unset the shared variable from within the script. The shared variable is automatically created if it did not exists at the time of the first lock operation.</dd>
</dl> <pre>    % tsv::lock foo {
        tsv::lappend foo bar 1
        tsv::lappend foo bar 2
        puts stderr [tsv::set foo bar]
        tsv::unset foo
    }
</pre> <dl> 
<dt><b>tsv::handlers</b></dt> 
<dd>Returns the names of all persistent storage handlers enabled at compile time. See <b>ARRAY COMMANDS</b> for details.</dd>
</dl> <h2>LIST COMMANDS</h2>
<p>Those command are similar to the equivalently named Tcl command. The difference is that they operate on elements of shared arrays.</p>
<dl> 
<dt><b>tsv::lappend</b> <i>varname</i> <i>element</i> <i>value</i> ?value ...?</dt> 
<dd>Similar to standard Tcl <b>lappend</b> command but appends one or more values to the <i>element</i> in shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::linsert</b> <i>varname</i> <i>element</i> <i>index</i> <i>value</i> ?value ...?</dt> 
<dd>Similar to standard Tcl <b>linsert</b> command but inserts one or more values at the <i>index</i> list position in the <i>element</i> in the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lreplace</b> <i>varname</i> <i>element</i> <i>first</i> <i>last</i> ?value ...?</dt> 
<dd>Similar to standard Tcl <b>lreplace</b> command but replaces one or more values between the <i>first</i> and <i>last</i> position in the <i>element</i> of the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::llength</b> <i>varname</i> <i>element</i></dt> 
<dd>Similar to standard Tcl <b>llength</b> command but returns length of the <i>element</i> in the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lindex</b> <i>varname</i> <i>element</i> ?index?</dt> 
<dd>Similar to standard Tcl <b>lindex</b> command but returns the value at the <i>index</i> list position of the <i>element</i> from the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lrange</b> <i>varname</i> <i>element</i> <i>from</i> <i>to</i></dt> 
<dd>Similar to standard Tcl <b>lrange</b> command but returns values between <i>from</i> and <i>to</i> list positions from the <i>element</i> in the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lsearch</b> <i>varname</i> <i>element</i> ?options? <i>pattern</i></dt> 
<dd>Similar to standard Tcl <b>lsearch</b> command but searches the <i>element</i> in the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lset</b> <i>varname</i> <i>element</i> <i>index</i> ?index ...? <i>value</i></dt> 
<dd>Similar to standard Tcl <b>lset</b> command but sets the <i>element</i> in the shared variable <i>varname</i> instead of the Tcl variable.</dd> 
<dt><b>tsv::lpop</b> <i>varname</i> <i>element</i> ?index?</dt> 
<dd>Similar to the standard Tcl <b>lindex</b> command but in addition to returning, it also splices the value out of the <i>element</i> from the shared variable <i>varname</i> in one atomic operation. In contrast to the Tcl <b>lindex</b> command, this command returns no value to the caller.</dd> 
<dt><b>tsv::lpush</b> <i>varname</i> <i>element</i> ?index?</dt> 
<dd>This command performs the opposite of the <b>tsv::lpop</b> command. As its counterpart, it returns no value to the caller.</dd>
</dl> <h2>ARRAY COMMANDS</h2>
<p>This command supports most of the options of the standard Tcl <b>array</b> command. In addition to those, it allows binding a shared variable to some persistent storage databases. Currently the persistent options supported are the famous GNU Gdbm and LMDB. These options have to be selected during the package compilation time. The implementation provides hooks for defining other persistency layers, if needed.</p>
<dl> 
<dt><b>tsv::array set</b> <i>varname</i> <i>list</i></dt> 
<dd>Does the same as standard Tcl <b>array set</b>.</dd> 
<dt><b>tsv::array get</b> <i>varname</i> ?pattern?</dt> 
<dd>Does the same as standard Tcl <b>array get</b>.</dd> 
<dt><b>tsv::array names</b> <i>varname</i> ?pattern?</dt> 
<dd>Does the same as standard Tcl <b>array names</b>.</dd> 
<dt><b>tsv::array size</b> <i>varname</i></dt> 
<dd>Does the same as standard Tcl <b>array size</b>.</dd> 
<dt><b>tsv::array reset</b> <i>varname</i> <i>list</i></dt> 
<dd>Does the same as standard Tcl <b>array set</b> but it clears the <i>varname</i> and sets new values from the list atomically.</dd> 
<dt><b>tsv::array bind</b> <i>varname</i> <i>handle</i></dt> 
<dd>Binds the <i>varname</i> to the persistent storage <i>handle</i>. The format of the <i>handle</i> is &lt;handler&gt;:&lt;address&gt;, where &lt;handler&gt; is &quot;gdbm&quot; for GNU Gdbm and &quot;lmdb&quot; for LMDB and &lt;address&gt; is the path to the database file.</dd> 
<dt><b>tsv::array unbind</b> <i>varname</i></dt> 
<dd>Unbinds the shared <i>array</i> from its bound persistent storage.</dd> 
<dt><b>tsv::array isbound</b> <i>varname</i></dt> 
<dd>Returns true (1) if the shared <i>varname</i> is bound to some persistent storage or zero (0) if not.</dd>
</dl> <h2>KEYED LIST COMMANDS</h2>
<p>Keyed list commands are borrowed from the TclX package. Keyed lists provide a structured data type built upon standard Tcl lists. This is a functionality similar to structs in the C programming language.</p>
<p>A keyed list is a list in which each element contains a key and value pair. These element pairs are stored as lists themselves, where the key is the first element of the list, and the value is the second. The key-value pairs are referred to as fields. This is an example of a keyed list:</p> <pre>    {{NAME  {Frank  Zappa}} {JOB {musician and composer}}}
</pre><p>Fields may contain subfields; `.' is the separator character. Subfields are actually fields where the value is another keyed list. Thus the following list has the top level fields ID and NAME, and subfields NAME.FIRST and NAME.LAST:</p><pre>    {ID 106} {NAME {{FIRST Frank} {LAST Zappa}}}
</pre><p>There is no limit to the recursive depth of subfields, allowing one to build complex data structures. Keyed lists are constructed and accessed via a number of commands. All keyed list management commands take the name of the variable containing the keyed list as an argument (i.e. passed by reference), rather than passing the list directly.</p><dl> 
<dt><b>tsv::keyldel</b> <i>varname</i> <i>keylist</i> <i>key</i></dt> 
<dd>Delete the field specified by <i>key</i> from the keyed list <i>keylist</i> in the shared variable <i>varname</i>. This removes both the key and the value from the keyed list.</dd> 
<dt><b>tsv::keylget</b> <i>varname</i> <i>keylist</i> <i>key</i> ?retvar?</dt> 
<dd>Return the value associated with <i>key</i> from the keyed list <i>keylist</i> in the shared variable <i>varname</i>. If the optional <i>retvar</i> is not specified, then the value will be returned as the result of the command. In this case, if key is not found in the list, an error will result. <p>If <i>retvar</i> is specified and <i>key</i> is in the list, then the value is returned in the variable <i>retvar</i> and the command returns 1 if the key was present within the list. If <i>key</i> isn't in the list, the command will return 0, and <i>retvar</i> will be left unchanged. If {} is specified for <i>retvar</i>, the value is not returned, allowing the Tcl programmer to determine if a <i>key</i> is present in a keyed list without setting a variable as a side-effect.</p> </dd> 
<dt><b>tsv::keylkeys</b> <i>varname</i> <i>keylist</i> ?key?</dt> 
<dd>Return the a list of the keys in the keyed list <i>keylist</i> in the shared variable <i>varname</i>. If <i>key</i> is specified, then it is the name of a key field whose subfield keys are to be retrieved.</dd> 
<dt><b>tsv::keylset</b> <i>varname</i> <i>keylist</i> <i>key</i> <i>value</i> ?key value..?</dt> 
<dd>Set the value associated with <i>key</i>, in the keyed list <i>keylist</i> to <i>value</i>. If the <i>keylist</i> does not exists, it is created. If <i>key</i> is not currently in the list, it will be added. If it already exists, <i>value</i> replaces the existing value. Multiple keywords and values may be specified, if desired.</dd>
</dl> <h2>DISCUSSION</h2>
<p>The current implementation of thread shared variables allows for easy and convenient access to data shared between different threads. Internally, the data is stored in Tcl objects and all package commands operate on internal data representation, thus minimizing shimmering and improving performance. Special care has been taken to assure that all object data is properly locked and deep-copied when moving objects between threads.</p>
<p>Due to the internal design of the Tcl core, there is no provision of full integration of shared variables within the Tcl syntax, unfortunately. All access to shared data must be performed with the supplied package commands. Also, variable traces are not supported. But even so, benefits of easy, simple and safe shared data manipulation outweighs imposed limitations.</p> <h2>CREDITS</h2>
<p>Thread shared variables are inspired by the nsv interface found in AOLserver, a highly scalable Web server from America Online.</p> <h2>SEE ALSO</h2>
<p>thread, tpool, ttrace</p> <h2>KEYWORDS</h2>
<p>locking, synchronization, thread shared data, threads</p>
