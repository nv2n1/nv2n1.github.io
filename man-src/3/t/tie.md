---
title: "tie(3)"
name: "tie"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie/"
description: "tie – Array persistence"
---

<p>tie – Array persistence</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require tie ?1.3?</p><p>::tie::tie arrayvarname options... dstype dsname...</p><p>::tie::untie arrayvarname ?token?</p><p>::tie::info ties arrayvarname</p><p>::tie::info types</p><p>::tie::info type dstype</p><p>::tie::register dsclasscmd as dstype</p><p>dsclasscmd objname ?dsname...?</p><p>ds destroy</p><p>ds names</p><p>ds size</p><p>ds get</p><p>ds set dict</p><p>ds unset ?pattern?</p><p>ds setv index value</p><p>ds unsetv index</p><p>ds getv index</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tie</b> package provides a framework for the creation of persistent Tcl array variables. It should be noted that the provided mechanism is generic enough to also allow its usage for the distribution of the contents of Tcl arrays over multiple threads and processes, i.e. communication.</p>
<p>This, persistence and communication, is accomplished by <i>tying</i>) a Tcl array variable to a <i>data source</i>. Examples of data sources are other Tcl arrays and files.</p>
<p>It should be noted that a single Tcl array variable can be tied to more than one <i>data source</i>. It is this feature which allows the framework to be used for communication as well. Just tie several Tcl arrays in many client processes to a Tcl array in a server and all changes to any of them will be distributed to all. Less centralized variants of this are of course possible as well.</p> <h2>USING TIES</h2> <h3>TIE API</h3>
<p>This section describes the basic API used to establish and remove ties between Tcl array variables and data sources. This interface is the only one a casual user has to be concerned about. The following sections about the various internal interfaces can be safely skipped.</p>
<dl> 
<dt><b>::tie::tie</b> <i>arrayvarname</i> <i>options</i>... <i>dstype</i> <i>dsname</i>...</dt> 
<dd>This command establishes a tie between the Tcl array whose name is provided by the argument <i>arrayvarname</i> and the <i>data source</i> identified by the <i>dstype</i> and its series of <i>dsname</i> arguments. All changes made to the Tcl array after this command returns will be saved to the <i>data source</i> for safekeeping (or distribution). <p>The result of the command is always a token which identifies the new tie. This token can be used later to destroy this specific tie.</p> </dd>
</dl> <dl> 
<dt>varname <i>arrayvarname</i> (in)</dt> 
<dd>The name of the Tcl array variable to connect the new tie to.</dd> 
<dt>name|command <i>dstype</i> (in)</dt> 
<dd>This argument specifies the type of the <i>data source</i> we wish to access. The <i>dstype</i> can be one of <b>log</b>, <b>array</b>, <b>remotearray</b>, <b>file</b>, <b>growfile</b>, or <b>dsource</b>; in addition, the programmer can register additional data source types. Each <i>dstype</i> is followed by one or more arguments that identify the <i>data source</i> to which the array is to be tied.</dd> 
<dt>string <i>dsname</i> (in)</dt> 
<dd>The series of <i>dsname</i> arguments coming after the <i>dstype</i> identifies the <i>data source</i> we wish to connect to, and has to be appropriate for the chosen type.</dd>
</dl> <p>The command understands a number of additional options which guide the process of setting up the connection between Tcl array and <i>data source</i>.</p>
 <dl> 
<dt><b>-open</b></dt> 
<dd>The Tcl array for the new tie is <i>loaded</i> from the <i>data source</i>, and the previously existing contents of the Tcl array are erased. Care is taken to <i>not</i> erase the previous contents should the creation of the tie fail. <p>This option and the option <b>-save</b> exclude each other. If neither this nor option <b>-save</b> are specified then this option is assumed as default.</p> </dd> 
<dt><b>-save</b></dt> 
<dd>The Tcl array for the new tie is <i>saved</i> to the <i>data source</i>, and the previously existing contents of the <i>data source</i> are erased. <p>This option and the option <b>-open</b> exclude each other. If neither this nor option <b>-open</b> are specified then option <b>-open</b> is assumed as default.</p> </dd> 
<dt><b>-merge</b></dt> 
<dd>Using this option prevents the erasure of any previously existing content and merges the data instead. It can be specified in conjunction with either <b>-open</b> or <b>-save</b>. They determine how data existing in both Tcl array and <i>data source</i>, i.e duplicates, are dealt with. <p>When used with <b>-open</b> data in the <i>data source</i> has precedence. In other words, for duplicates the data in the <i>data source</i> is loaded into the Tcl array.</p> <p>When used with <b>-save</b> data in the Tcl array has precedence. In other words, for duplicates the data in the Tcl array is saved into the <i>data source</i>.</p> </dd>
</dl> 
<dl> 
<dt><b>::tie::untie</b> <i>arrayvarname</i> ?<i>token</i>?</dt> 
<dd>This command dissolves one or more ties associated with the Tcl array named by <i>arrayvarname</i>. If no <i>token</i> is specified then all ties to that Tcl array are dissolved. Otherwise only the tie the token stands for is removed, if it is actually connected to the array. Trying to remove a specific tie not belonging to the provided array will cause an error. <p>It should be noted that while severing a tie will destroy management information internal to the package the <i>data source</i> which was handled by the tie will not be touched, only closed.</p> <p>After the command returns none of changes made to the array will be saved to the <i>data source</i> anymore.</p> <p>The result of the command is an empty string.</p> </dd>
</dl> <dl> 
<dt>varname <i>arrayname</i> (in)</dt> 
<dd>The name of a Tcl array variable which may have ties.</dd> 
<dt>handle <i>token</i> (in)</dt> 
<dd>A handle representing a specific tie. This argument is optional.</dd>
</dl> 
<dl> 
<dt><b>::tie::info</b> <b>ties</b> <i>arrayvarname</i></dt> 
<dd>This command returns a list of ties associated with the Tcl array variable named by <i>arrayvarname</i>. The result list will be empty if the variable has no ties associated with it.</dd> 
<dt><b>::tie::info</b> <b>types</b></dt> 
<dd>This command returns a dictionary of registered types, and the class commands they are associated with.</dd> 
<dt><b>::tie::info</b> <b>type</b> <i>dstype</i></dt> 
<dd>This command returns the fully resolved class command for a type name. This means that the command will follow a chain of type definitions ot its end.</dd>
</dl> <h3>STANDARD DATA SOURCE TYPES</h3>
<p>This package provides the six following types as examples and standard data sources.</p>
<dl> 
<dt><b>log</b></dt> 
<dd>This <i>data source</i> does not maintain any actual data, nor persistence. It does not accept any identifying arguments. All changes are simply logged to <b>stdout</b>.</dd> 
<dt><b>array</b></dt> 
<dd>This <i>data source</i> uses a regular Tcl array as the origin of the persistent data. It accepts a single identifying argument, the name of this Tcl array. All changes are mirrored to that array.</dd> 
<dt><b>remotearray</b></dt> 
<dd>This <i>data source</i> is similar to <b>array</b>. The difference is that the Tcl array to which we are mirroring is not directly accessible, but through a <b>send</b>-like command. <p>It accepts three identifying arguments, the name of the other Tcl array, the command prefix for the <b>send</b>-like accessor command, and an identifier for the remote entity hosting the array, in this order. All changes are mirrored to that array, via the command prefix. All commands will be executed in the context of the global namespace.</p> <p><b>send</b>-like means that the command prefix has to have <b>send</b> syntax and semantics. I.e. it is a channel over which we can send arbitrary commands to some other entity. The remote array <i>data source</i> however uses only the commands <b>set</b>, <b>unset</b>, <b>array exists</b>, <b>array names</b>, <b>array set</b>, and <b>array get</b> to retrieve and set values in the remote array.</p> <p>The command prefix and the entity id are separate to allow the data source to use options like <b>-async</b> when assembling the actual commands.</p> <p>Examples of command prefixes, listed with the id of the remote entity, without options. In reality only the part before the id is the command prefix:</p> </dd>
</dl> <dl> 
<dt><b>send</b> <i>tkname</i></dt> 
<dd>The Tcl array is in a remote interpreter and is accessed via Tk's X communication.</dd> 
<dt><b>comm::comm send</b> <i>hostportid</i></dt> 
<dd>The Tcl array is in a remote interpreter and is accessed through a socket.</dd> 
<dt><b>thread::send</b> <i>threadid</i></dt> 
<dd>The Tcl array is in a remote interpreter in a different thread of this process.</dd>
</dl> 
<dl> 
<dt><b>file</b></dt> 
<dd>This <i>data source</i> uses a single file as origin of the persistent data. It accepts a single identifying argument, the path to this file. The file has to be both readable and writable. It may not exist, the <i>data source</i> will create it in that case. This (and only this) situation will require that the directory for the file exists and is writable as well. <p>All changes are saved in the file, as proper Tcl commands, one command per operation. In other words, the file will always contain a proper Tcl script.</p> <p>If the file exists when the tie using it is set up, then it will be compacted, i.e. superfluous operations are removed, if the operations log stored in it contains either at least one operation clearing the whole array, or at least 1.5 times more operations than entries in the loaded array.</p> </dd> 
<dt><b>growfile</b></dt> 
<dd>This <i>data source</i> is like <b>file</b> in terms of the storage medium for the array data, and how it is configured. In constrast to the former it however assumes and ensures that the tied array will never shrink. I.e. the creation of new array entries, and the modification of existing entries is allowed, but the deletion of entries is not, and causes the data source to throw errors. <p>This restriction allows us to simplify both file format and access to the file radically. For one, the file is read only once and the internal cache cannot be invalidated. Second, writing data is reduced to a simple append, and no compaction step is necessary. The format of the contents is the string representation of a dictionary which can be incrementally extended forever at the end.</p> </dd> 
<dt><b>dsource</b></dt> 
<dd>This <i>data source</i> uses an explicitly specified <i>data source object</i> as the source for the persistent data. It accepts a single identifying argument, the command prefix, i.e. object command. <p>To use this type it is necessary to know how the framework manages ties and what <b>data source objects</b> are.</p> <p>All changes are delegated to the specified object.</p> </dd>
</dl> <h2>CREATING NEW DATA SOURCES</h2>
<p>This section is of no interest to the casual user of ties. Only developers wishing to create new data sources have to know the information provided herein.</p> <h3>DATA SOURCE OBJECTS</h3>
<p>All ties are represented internally by an in-memory object which mediates between the tie framework and the specific <i>data source</i>, like an array, file, etc. This is the <i>data source object</i>.</p>
<p>Its class, the <b>data source class</b> is <i>not</i> generic, but specific to the type of the <i>data source</i>. Writing a new <i>data source</i> requires us to write such a class, and then registering it with the framework as a new type.</p>
<p>The following subsections describe the various APIs a <b>data source class</b> and the objects it generates will have to follow to be compatible with the tie framework.</p>
<p>Data source objects are normally automatically created and destroyed by the framework when a tie is created, or removed. This management can be explicitly bypassed through the usage of the &quot;dsource&quot; type. The <i>data source</i> for this type is a <i>data source object</i> itself, and this object is outside of the scope of the tie framework and not managed by it. In other words, this type allows the creation of ties which talk to pre-existing <i>data source object</i>s, and these objects will survive the removal of the ties using them as well.</p> <h3>REGISTERING A NEW DATA SOURCE CLASS</h3>
<p>After a <b>data source class</b> has been written it is necessary to register it as a new type with the framework.</p>
<dl> 
<dt><b>::tie::register</b> <i>dsclasscmd</i> <b>as</b> <i>dstype</i></dt> 
<dd>Using this command causes the tie framework to remember the class command <i>dsclasscmd</i> of a <b>data source class</b> under the type name <i>dstype</i>. <p>After the call the argument <i>dstype</i> of the basic user command <b>::tie::tie</b> will accept <i>dstype</i> as a type name and translate it internally to the appropriate class command for the creation of <b>data source objects</b> for the new <i>data source</i>.</p> </dd>
</dl> <h3>DATA SOURCE CLASS</h3>
<p>Each data source class is represented by a single command, also called the <i>class command</i>, or <i>object creation command</i>. Its syntax is</p>
<dl> 
<dt><b>dsclasscmd</b> <i>objname</i> ?<i>dsname</i>...?</dt> 
<dd>The first argument of the class command is the name of the <i>data source object</i> to create. The framework itself will always supply the string <b>%AUTO%</b>, to signal that the class command has to generate not only the object, but the object name as well. <p>This is followed by a series of arguments identifying the data source the new object is for. These are the same <i>dsname</i> arguments which are given to the basic user command <b>::tie::tie</b>. Their actual meaning is dependent on the <i>data source class</i>.</p> <p>The result of the class command has to be the fully-qualified name of the new <i>data source object</i>, i.e. the name of the <i>object command</i>. The interface this command has to follow is described in the section <b>DATA SOURCE OBJECT API</b></p> </dd>
</dl> <h3>DATA SOURCE OBJECT API</h3>
<p>Please read the section <b>DATA SOURCE CLASS</b> first, to know how to generate new <i>object commands</i>.</p>
<p>Each <i>object command</i> for a <i>data source</i> object has to provide at least the methods listed below for proper inter-operation with the tie framework. Note that the names of most of the methods match the subcommands of the builtin <b>array</b> command.</p>
<dl> 
<dt><b>ds</b> <b>destroy</b></dt> 
<dd>This method is called when the object <b>ds</b> is destroyed. It now has to release all its internal resources associated with the external data source.</dd> 
<dt><b>ds</b> <b>names</b></dt> 
<dd>This command has to return a list containing the names of all keys found in the <i>data source</i> the object talks to. This is equivalent to <b>array names</b>.</dd> 
<dt><b>ds</b> <b>size</b></dt> 
<dd>This command has to return an integer number specifying the number of keys found in the <i>data source</i> the object talks to. This is equivalent to <b>array size</b>.</dd> 
<dt><b>ds</b> <b>get</b></dt> 
<dd>This command has to return a dictionary containing the data found in the <i>data source</i> the object talks to. This is equivalent to <b>array get</b>.</dd> 
<dt><b>ds</b> <b>set</b> <i>dict</i></dt> 
<dd>This command takes a dictionary and adds its contents to the data source the object talks to. This is equivalent to <b>array set</b>.</dd> 
<dt><b>ds</b> <b>unset</b> ?<i>pattern</i>?</dt> 
<dd>This command takes a pattern and removes all elements whose keys matching it from the <i>data source</i>. If no pattern is specified it defaults to <b>*</b>, causing the removal of all elements. This is nearly equivalent to <b>array unset</b>.</dd> 
<dt><b>ds</b> <b>setv</b> <i>index</i> <i>value</i></dt> 
<dd>This command has to save the <i>value</i> in the <i>data source</i> the object talks to, under the key <i>index</i>. <p>The result of the command is ignored. If an error is thrown then this error will show up as error of the set operation which caused the method call.</p> </dd> 
<dt><b>ds</b> <b>unsetv</b> <i>index</i></dt> 
<dd>This command has to remove the value under the key <i>index</i> from the <i>data source</i> the object talks to. <p>The result of the command is ignored. If an error is thrown then this error will show up as error of the unset operation which caused the method call.</p> </dd> 
<dt><b>ds</b> <b>getv</b> <i>index</i></dt> 
<dd>This command has to return the value for the key <i>index</i> in the <i>data source</i> the object talks to.</dd>
</dl>
<p>And here a small table comparing the <i>data source</i> methods to the regular Tcl commands for accessing an array.</p>
 <pre>        Regular Tcl             Data source
        -----------             -----------
        array names a           ds names
        array size  a           ds size
        array get   a           ds get
        array set   a dict      ds set   dict
        array unset a pattern   ds unset ?pattern?
        -----------             -----------
        set a($idx) $val        ds setv   idx val
        unset a($idx)           ds unsetv idx
        $a($idx)                ds getv   idx
        -----------             -----------
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tie</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>array, database, file, metakit, persistence, tie, untie</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2021 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
