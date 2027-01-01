---
title: "record(3)"
name: "record"
section: "3"
letter: "r"
url: "/docs/linux/man/3-record/"
description: "struct::record – Define and create records (similar to 'C' structures)"
---

<p>struct::record – Define and create records (similar to 'C' structures)</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require struct::record ?1.2.4?</p><p>record define recordName recordMembers ?instanceName1 instanceName2 ...?</p><p>record show record</p><p>record show instances recordName</p><p>record show members recordName</p><p>record show values instanceName</p><p>record exists record recordName</p><p>record exists instance instanceName</p><p>record delete record recordName</p><p>record delete instance instanceName</p><p>instanceName cget -member</p><p>instanceName cget -member1 -member2</p><p>instanceName cget</p><p>instanceName configure</p><p>instanceName</p><p>instanceName configure -member value</p><p>instanceName configure -member1 value1 -member2 value2</p><p>recordName instanceName|#auto ?-member1 value1 -member2 value2 ...?</p><p>instanceName cget ?-member1 -member2 ...?</p><p>instanceName configure ?-member1 value1 -member2 value2 ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>::struct::record</b> package provides a mechanism to group variables together as one data structure, similar to a <i>C</i> structure. The members of a record can be variables or other records. However, a record can not contain circular records, i.e. records that contain the same record as a member.</p>
<p>This package was structured so that it is very similar to how Tk objects work. Each record definition creates a record object that encompasses that definition. Subsequently, that record object can create instances of that record. These instances can then be manipulated with the <b>cget</b> and <b>configure</b> methods.</p>
<p>The package only contains one top level command, but several sub commands (see below). It also obeys the namespace in which the record was defined, hence the objects returned are fully qualified.</p>
<dl> 
<dt><b>record define</b> <i>recordName</i> <i>recordMembers</i> ?<i>instanceName1 instanceName2 ...</i>?</dt> 
<dd>Defines a record. <i>recordName</i> is the name of the record, and is also used as an object command. This object command is used to create instances of the record definition. The <i>recordMembers</i> are the members of the record that make up the record definition. These are variables and other records. If optional <i>instanceName</i> args are specified, then an instance is generated after the definition is created for each <i>instanceName</i>.</dd> 
<dt><b>record show</b> <i>record</i></dt> 
<dd>Returns a list of records that have been defined.</dd> 
<dt><b>record show</b> <i>instances</i> <i>recordName</i></dt> 
<dd>Returns the instances that have been instantiated by <i>recordName</i>.</dd> 
<dt><b>record show</b> <i>members</i> <i>recordName</i></dt> 
<dd>Returns the members that are defined for record <i>recordName</i>. It returns the same format as how the records were defined.</dd> 
<dt><b>record show</b> <i>values</i> <i>instanceName</i></dt> 
<dd>Returns a list of values that are set for the instance <i>instanceName</i>. The output is a list of key/value pairs. If there are nested records, then the values of the nested records will itself be a list.</dd> 
<dt><b>record exists</b> <i>record</i> <i>recordName</i></dt> 
<dd>Tests for the existence of a <i>record</i> with the name <i>recordName</i>.</dd> 
<dt><b>record exists</b> <i>instance</i> <i>instanceName</i></dt> 
<dd>Tests for the existence of a <i>instance</i> with the name <i>instanceName</i>.</dd> 
<dt><b>record delete</b> <i>record</i> <i>recordName</i></dt> 
<dd>Deletes <i>recordName</i>, and all instances of <i>recordName</i>. It will return an error if the record does not exist.</dd> 
<dt><b>record delete</b> <i>instance</i> <i>instanceName</i></dt> 
<dd>Deletes <i>instance</i> with the name of <i>instanceName</i>. It will return an error if the instance does not exist. Note that this recursively deletes any nested instances as well.</dd>
</dl> <h2>RECORD MEMBERS</h2>
<p>Record members can either be variables, or other records, However, the same record can not be nested witin itself (circular). To define a nested record, you need to specify the <b>record</b> keyword, along the with name of the record, and the name of the instance of that nested record (within the container). For example, it would look like this:</p>
 <pre># this is the nested record
record define mynestedrecord {
    nest1
    nest2
}
# This is the main record
record define myrecord {
    mem1
    mem2
    {record mynestedrecord mem3}
}
</pre><p>You can also assign default or initial values to the members of a record, by enclosing the member entry in braces:</p> <pre>record define myrecord {
    mem1
    {mem2 5}
}
</pre><p>All instances created from this record definition will initially have <b>5</b> as the value for member <i>mem2</i>. If no default is given, then the value will be the empty string.</p><h3>GETTING VALUES</h3>
<p>To get a value of a member, there are several ways to do this.</p>
<dl> 
<dt><i>instanceName</i> <b>cget</b> -<i>member</i></dt> 
<dd>In this form the built-in <b>cget</b> instance method returns the value of the specified <i>member</i>. Note the leading dash. <p>To reach a nested member use <i>dot notation</i>:</p> </dd>
</dl> <pre><i>instanceName</i> <b>cget</b> -mem3.nest1
</pre> <dl> 
<dt><i>instanceName</i> <b>cget</b> -<i>member1</i> -<i>member2</i></dt> 
<dd>In this form the built-in <b>cget</b> instance method returns a list containing the values of both specified members, in the order of specification.</dd> 
<dt><i>instanceName</i> <b>cget</b></dt> 
 
<dt><i>instanceName</i> <b>configure</b></dt> 
 
<dt><i>instanceName</i></dt> 
<dd>These forms are all equivalent. They return a dictionary of all members and the associated values.</dd>
</dl> <h3>SETTING VALUES</h3>
<p>To set a value of a member, there are several ways to do this.</p>
<dl> 
<dt><i>instanceName</i> <b>configure</b> -<i>member</i> <i>value</i></dt> 
<dd>In this form the built-in <b>configure</b> instance method sets the specified <i>member</i> to the given <i>value</i>. Note the leading dash. <p>To reach a nested member use <i>dot notation</i>:</p> </dd>
</dl> <pre><i>instanceName</i> <b>configure</b> -mem3.nest1 value
</pre> <dl> 
<dt><i>instanceName</i> <b>configure</b> -<i>member1</i> <i>value1</i> -<i>member2</i> <i>value2</i></dt> 
<dd>In this form the built-in <b>configure</b> instance method sets all specified members to the associated values.</dd>
</dl> <h3>ALIAS ACCESS</h3>
<p>In the original implementation, access was done by using dot notation similar to how <i>C</i> structures are accessed. However, there was a concensus to make the interface more Tcl like, which made sense. However, the original alias access still exists. It might prove to be helpful to some.</p>
<p>Basically, for every member of every instance, an alias is created. This alias is used to get and set values for that member. An example will illustrate the point, using the above defined records:</p>
 <pre>% # Create an instance first
% myrecord inst1
::inst1
% # To get a member of an instance, just use the alias. It behaves
% # like a Tcl command:
% inst1.mem1
% # To set a member via the alias, just include a value. And optionally
% # the equal sign - syntactic sugar.
% inst1.mem1 = 5
5
% inst1.mem1
5
% # For nested records, just continue with the dot notation.
% # note, no equal sign.
% inst1.mem3.nest1 10
10
% inst1.mem3.nest1
10
% # just the instance by itself gives all member/values pairs for that
% # instance
% inst1
-mem1 5 -mem2 {} -mem3 {-nest1 10 -nest2 {}}
% # and to get all members within the nested record
% inst1.mem3
-nest1 10 -nest2 {}
</pre> <h2>RECORD COMMAND</h2>
<p>The following subcommands and corresponding arguments are available to any record command:</p>
<dl> 
<dt><i>recordName</i> <i>instanceName</i>|<b>#auto</b> ?<i>-member1 value1 -member2 value2 ...</i>?</dt> 
<dd>Using the <i>recordName</i> object command that was created from the record definition, instances of the record definition can be created. Once an instance is created, it inherits the members of the record definition, very similar to how objects work. During instance generation, an object command for the instance is created as well, using <i>instanceName</i>. <p>This object command is used to access the data members of the instance. During the instantiation, while values for that instance may be given, when done, <i>all</i> values must be given, and be given as key/value pairs, like for method <b>configure</b>. Nested records have to be in list format.</p> <p>Optionally, <b>#auto</b> can be used in place of <i>instanceName</i>. When <b>#auto</b> is used, the instance name will be automatically generated, and of the form <b>recordName</b><b>N</b>, where <b>N</b> is a unique integer (starting at 0) that is generated.</p> </dd>
</dl> <h2>INSTANCE COMMAND</h2>
<p>The following subcommands and corresponding arguments are available to any record instance command:</p>
<dl> 
<dt><i>instanceName</i> <b>cget</b> ?<i>-member1 -member2 ...</i>?</dt> 
<dd>Each instance has the method <b>cget</b>. This is very similar to how Tk widget's <b>cget</b> command works. It queries the values of the members for that particular instance. If no arguments are given, then a dictionary is returned.</dd> 
<dt><i>instanceName</i> <b>configure</b> ?<i>-member1 value1 -member2 value2 ...</i>?</dt> 
<dd>Each instance has the method <b>configure</b>. This is very similar to how Tk widget's <b>configure</b> command works. It sets the values of the particular members for that particular instance. If no arguments are given, then a dictionary list is returned.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Two examples are provided to give a good illustration on how to use this package.</p> <h3>EXAMPLE 1 - CONTACT INFORMATION</h3>
<p>Probably the most obvious example would be to hold contact information, such as addresses, phone numbers, comments, etc. Since a person can have multiple phone numbers, multiple email addresses, etc, we will use nested records to define these. So, the first thing we do is define the nested records:</p>
 <pre>##
##  This is an interactive example, to see what is returned by
##  each command as well.
##
% namespace import ::struct::record::*
% # define a nested record. Notice that country has default 'USA'.
% record define locations {
    street
    street2
    city
    state
    zipcode
    {country USA}
    phone
}
::locations
% # Define the main record. Notice that it uses the location record twice.
% record define contacts {
    first
    middle
    last
    {record locations home}
    {record locations work}
}
::contacts
% # Create an instance for the contacts record.
% contacts cont1
::cont1
% # Display some introspection values
% record show records
::contacts ::locations
% #
% record show values cont1
-first {} -middle {} -last {} -home {-street {} -street2 {} -city {} -state {} -zipcode {} -country USA -phone {}} -work {-street {} -street2 {} -city {} -state {} -zipcode {} -country USA -phone {}}
% #
% record show instances contacts
::cont1
% #
% cont1 config
-first {} -middle {} -last {} -home {-street {} -street2 {} -city {} -state {} -zipcode {} -country USA -phone {}} -work {-street {} -street2 {} -city {} -state {} -zipcode {} -country USA -phone {}}
% #
% cont1 cget
-first {} -middle {} -last {} -home {-street {} -street2 {} -city {} -state {} -zipcode {} -country USA -phone {}} -work {-street {} -street2 {} -city {} -state {} -zipcode {} -country USA -phone {}}
% # copy one record to another record
% record define contacts2 [record show members contacts]
::contacts2
% record show members contacts2
first middle last {record locations home} {record locations work}
% record show members contacts
first middle last {record locations home} {record locations work}
%
</pre> <h3>EXAMPLE 2 - LINKED LIST</h3>
<p>This next example just illustrates a simple linked list</p>
 <pre>% # define a very simple record for linked list
% record define linkedlist {
    value
    next
}
::linkedlist
% linkedlist lstart
::lstart
% lstart config -value 1 -next [linkedlist #auto]
% [lstart cget -next] config -value 2 -next [linkedlist #auto]
% [[lstart cget -next] cget -next] config -value 3 -next &quot;end&quot;
% set next lstart
lstart
% while 1 {
    lappend values [$next cget -value]
    set next [$next cget -next]
    if {[string match &quot;end&quot; $next]} break
}
% puts &quot;$values&quot;
1 2 3
% # cleanup linked list
% # We could just use delete record linkedlist also
% foreach I [record show instances linkedlist] {
    record delete instance $I
}
% record show instances linkedlist
%
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: record</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>data structures, record, struct</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Brett Schwarz &lt;brett_schwarz@yahoo.com&gt;
</pre>
