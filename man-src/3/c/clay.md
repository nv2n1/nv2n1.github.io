---
title: "clay(3)"
name: "clay"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clay/"
description: "clay – A minimalist framework for large scale OO Projects"
---

<p>clay – A minimalist framework for large scale OO Projects</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require uuid</p><p>package require oo::dialect</p><p>proc clay::PROC name arglist body ?ninja ?</p><p>proc clay::_ancestors resultvar class</p><p>proc clay::ancestors ?args?</p><p>proc clay::args_to_dict ?args?</p><p>proc clay::args_to_options ?args?</p><p>proc clay::dynamic_arguments ensemble method arglist ?args?</p><p>proc clay::dynamic_wrongargs_message arglist</p><p>proc clay::is_dict d</p><p>proc clay::is_null value</p><p>proc clay::leaf ?args?</p><p>proc clay::K a b</p><p>proc clay::noop ?args?</p><p>proc clay::cleanup</p><p>proc clay::object_create objname ?class ?</p><p>proc clay::object_rename object newname</p><p>proc clay::object_destroy ?args?</p><p>proc clay::path ?args?</p><p>proc clay::putb ?map? text</p><p>proc clay::script_path</p><p>proc clay::NSNormalize qualname</p><p>proc clay::uuid_generate ?args?</p><p>proc clay::uuid::generate_tcl_machinfo</p><p>proc clay::uuid::tostring uuid</p><p>proc clay::uuid::fromstring uuid</p><p>proc clay::uuid::equal left right</p><p>proc clay::uuid cmd ?args?</p><p>proc clay::tree::sanitize dict</p><p>proc clay::tree::_sanitizeb path varname dict</p><p>proc clay::tree::storage rawpath</p><p>proc clay::tree::dictset varname ?args?</p><p>proc clay::tree::dictmerge varname ?args?</p><p>proc clay::tree::merge ?args?</p><p>proc dictargs::proc name argspec body</p><p>proc dictargs::method name argspec body</p><p>proc clay::dialect::Push class</p><p>proc clay::dialect::Peek</p><p>proc clay::dialect::Pop</p><p>proc clay::dialect::create name ?parent ?</p><p>proc clay::dialect::NSNormalize namespace qualname</p><p>proc clay::dialect::DefineThunk target ?args?</p><p>proc clay::dialect::Canonical namespace NSpace class</p><p>proc clay::dialect::Define namespace class ?args?</p><p>proc clay::dialect::Aliases namespace ?args?</p><p>proc clay::dialect::SuperClass namespace ?args?</p><p>proc clay::dynamic_methods class</p><p>proc clay::dynamic_methods_class thisclass</p><p>proc clay::define::Array name ?values ?</p><p>proc clay::define::Delegate name info</p><p>proc clay::define::constructor arglist rawbody</p><p>proc clay::define::Class_Method name arglist body</p><p>proc clay::define::class_method name arglist body</p><p>proc clay::define::clay ?args?</p><p>proc clay::define::destructor rawbody</p><p>proc clay::define::Dict name ?values ?</p><p>proc clay::define::Option name ?args?</p><p>proc clay::define::Method name argstyle argspec body</p><p>proc clay::define::Option_Class name ?args?</p><p>proc clay::define::Variable name ?default ?</p><p>proc clay::ensemble_methodbody ensemble einfo</p><p>proc clay::define::Ensemble rawmethod ?args?</p><p>proc clay::event::cancel self ?task *?</p><p>proc clay::event::generate self event ?args?</p><p>proc clay::event::nextid</p><p>proc clay::event::Notification_list self event ?stackvar ?</p><p>proc clay::event::notify rcpt sender event eventinfo</p><p>proc clay::event::process self handle script</p><p>proc clay::event::schedule self handle interval script</p><p>proc clay::event::subscribe self who event</p><p>proc clay::event::unsubscribe self ?args?</p><p>proc clay::singleton name script</p><p>method clay ancestors</p><p>method clay dump</p><p>method clay find path ?path...?</p><p>method clay get path ?path...?</p><p>method clay GET path ?path...?</p><p>method clay merge dict ?dict...?</p><p>method clay replace dictionary</p><p>method clay search path ?path...?</p><p>method clay set path ?path...? value</p><p>method clay ancestors</p><p>method clay cache path value</p><p>method clay cget field</p><p>method clay delegate ?stub? ?object?</p><p>method clay dump</p><p>method clay ensemble_map</p><p>method clay eval script</p><p>method clay evolve</p><p>method clay exists path ?path...?</p><p>method clay flush</p><p>method clay forward method object</p><p>method clay get path ?path...?</p><p>method clay leaf path ?path...?</p><p>method clay merge dict ?dict...?</p><p>method clay mixin class ?class...?</p><p>method clay mixinmap ?stub? ?classes?</p><p>method clay provenance path ?path...?</p><p>method clay replace dictionary</p><p>method clay search path valuevar isleafvar</p><p>method clay source filename</p><p>method clay set path ?path...? value</p><p>method InitializePublic</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Clay introduces a method ensemble to both <b>oo::class</b> and <b>oo::object</b> called clay. This ensemble handles all of the high level interactions within the framework. Clay stores structured data. Clan manages method delegation. Clay has facilities to manage the complex interactions that come about with mixins.</p>
<p>The central concept is that inside of every object and class (which are actually objects too) is a dict called clay. What is stored in that dict is left to the imagination. But because this dict is exposed via a public method, we can share structured data between object, classes, and mixins.</p> <h3>STRUCTURED DATA</h3>
<p>Clay uses a standardized set of method interactions and introspection that TclOO already provides to perform on-the-fly searches. On-the-fly searches mean that the data is never stale, and we avoid many of the sorts of collisions that would arise when objects start mixing in other classes during operation.</p>
<p>The <b>clay</b> methods for both classes and objects have a get and a set method. For objects, get will search through the local clay dict. If the requested leaf is not found, or the query is for a branch, the system will then begin to poll the clay methods of all of the class that implements the object, all of that classes’ ancestors, as well as all of the classes that have been mixed into this object, and all of their ancestors.</p>
<p>Intended branches on a tree end with a directory slash (/). Intended leaves are left unadorned. This is a guide for the tool that builds the search results to know what parts of a dict are intended to be branches and which are intended to be leaves. For simple cases, branch marking can be ignored:</p> <pre>::oo::class create ::foo { }
::foo clay set property/ color blue
::foo clay set property/ shape round
set A [::foo new]
$A clay get property/
{color blue shape round}
$A clay set property/ shape square
$A clay get property/
{color blue shape square}
</pre> <p>But when you start storing blocks of text, guessing what field is a dict and what isn’t gets messy:</p> <pre>::foo clay set description {A generic thing of designated color and shape}
$A clay get description
{A generic thing of designated color and shape}
Without a convention for discerning branches for leaves what should have been a value can be accidentally parsed as a dictionary, and merged with all of the other values that were never intended to be merge. Here is an example of it all going wrong:
::oo::class create ::foo { }
# Add description as a leaf
::foo clay set description  {A generic thing of designated color and shape}
# Add description as a branch
::foo clay set description/  {A generic thing of designated color and shape}
::oo::class create ::bar {
  superclass foo
}
# Add description as a leaf
::bar clay set description  {A drinking establishment of designated color and shape and size}
# Add description as a branch
::bar clay set description/  {A drinking establishment of designated color and shape and size}
set B [::bar new]
# As a leaf we get the value verbatim from he nearest ancestor
$B clay get description
  {A drinking establishment of designated color and shape and size}
# As a branch we get a recursive merge
$B clay get description/
{A drinking establishment of designated color and size thing of}
</pre> <h3>CLAY DIALECT</h3>
<p>Clay is built using the oo::dialect module from Tcllib. oo::dialect allows you to either add keywords directly to clay, or to create your own metaclass and keyword set using Clay as a foundation. For details on the keywords and what they do, consult the functions in the ::clay::define namespace.</p> <h3>METHOD DELEGATION</h3>
<p>Method Delegation It is sometimes useful to have an external object that can be invoked as if it were a method of the object. Clay provides a delegate ensemble method to perform that delegation, as well as introspect which methods are delegated in that manner. All delegated methods are marked with html-like tag markings (&lt; &gt;) around them.</p> <pre>::clay::define counter {
  Variable counter 0
  method incr {{howmuch 1}} {
    my variable counter
    incr counter $howmuch
  }
  method value {} {
    my variable counter
    return $counter
  }
  method reset {} {
    my variable counter
    set counter 0
  }
}
::clay::define example {
  variable buffer
  constructor {} {
    # Build a counter object
    set obj [namespace current]::counter
    ::counter create $obj
    # Delegate the counter
    my delegate &lt;counter&gt; $obj
  }
  method line {text} {
    my &lt;counter&gt; incr
    append buffer $text
  }
}
set A [example new]
$A line {Who’s line is it anyway?}
$A &lt;counter&gt; value
1
</pre> <h2>COMMANDS</h2>
<dl> 
<dt>proc <b>clay::PROC</b> <i>name</i> <i>arglist</i> <i>body</i> ?<i>ninja</i> <b></b>?</dt> 
<dd>Because many features in this package may be added as commands to future tcl cores, or be provided in binary form by packages, I need a declaritive way of saying <i>Create this command if there isn't one already</i>. The <i>ninja</i> argument is a script to execute if the command is created by this mechanism.</dd> 
<dt>proc <b>clay::_ancestors</b> <i>resultvar</i> <i>class</i></dt> 
 
<dt>proc <b>clay::ancestors</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::args_to_dict</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::args_to_options</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::dynamic_arguments</b> <i>ensemble</i> <i>method</i> <i>arglist</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::dynamic_wrongargs_message</b> <i>arglist</i></dt> 
 
<dt>proc <b>clay::is_dict</b> <i>d</i></dt> 
 
<dt>proc <b>clay::is_null</b> <i>value</i></dt> 
 
<dt>proc <b>clay::leaf</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::K</b> <i>a</i> <i>b</i></dt> 
 
<dt>proc <b>clay::noop</b> ?<i>args</i>?</dt> 
<dd>Perform a noop. Useful in prototyping for commenting out blocks of code without actually having to comment them out. It also makes a handy default for method delegation if a delegate has not been assigned yet.</dd> 
<dt>proc <b>clay::cleanup</b></dt> 
<dd>Process the queue of objects to be destroyed</dd> 
<dt>proc <b>clay::object_create</b> <i>objname</i> ?<i>class</i> <b></b>?</dt> 
 
<dt>proc <b>clay::object_rename</b> <i>object</i> <i>newname</i></dt> 
 
<dt>proc <b>clay::object_destroy</b> ?<i>args</i>?</dt> 
<dd>Mark an objects for destruction on the next cleanup</dd> 
<dt>proc <b>clay::path</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::putb</b> ?<i>map</i>? <i>text</i></dt> 
<dd>Append a line of text to a variable. Optionally apply a string mapping.</dd> 
<dt>proc <b>clay::script_path</b></dt> 
 
<dt>proc <b>clay::NSNormalize</b> <i>qualname</i></dt> 
 
<dt>proc <b>clay::uuid_generate</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::uuid::generate_tcl_machinfo</b></dt> 
 
<dt>proc <b>clay::uuid::tostring</b> <i>uuid</i></dt> 
 
<dt>proc <b>clay::uuid::fromstring</b> <i>uuid</i></dt> 
<dd>Convert a string representation of a uuid into its binary format.</dd> 
<dt>proc <b>clay::uuid::equal</b> <i>left</i> <i>right</i></dt> 
<dd>Compare two uuids for equality.</dd> 
<dt>proc <b>clay::uuid</b> <i>cmd</i> ?<i>args</i>?</dt> 
<dd>uuid generate -&gt; string rep of a new uuid uuid equal uuid1 uuid2</dd> 
<dt>proc <b>clay::tree::sanitize</b> <i>dict</i></dt> 
<dd>Output a dictionary removing any . entries added by <b>clay::tree::merge</b></dd> 
<dt>proc <b>clay::tree::_sanitizeb</b> <i>path</i> <i>varname</i> <i>dict</i></dt> 
<dd>Helper function for ::clay::tree::sanitize Formats the string representation for a dictionary element within a human readable stream of lines, and determines if it needs to call itself with further indentation to express a sub-branch</dd> 
<dt>proc <b>clay::tree::storage</b> <i>rawpath</i></dt> 
<dd>Return the path as a storage path for clay::tree with all branch terminators removed. This command will also break arguments up if they contain /. <p>Example:</p> </dd>
</dl> <pre> &gt; clay::tree::storage {foo bar baz bang}
 foo bar baz bang
 &gt; clay::tree::storage {foo bar baz bang/}
 foo bar baz bang
 &gt; clay::tree::storage {foo bar baz bang:}
 foo bar baz bang:
 &gt; clay::tree::storage {foo/bar/baz bang:}
 foo bar baz bang:
 &gt; clay::tree::storage {foo/bar/baz/bang}
 foo bar baz bang
</pre> <dl> 
<dt>proc <b>clay::tree::dictset</b> <i>varname</i> ?<i>args</i>?</dt> 
<dd>Set an element with a recursive dictionary, marking all branches on the way down to the final element. If the value does not exists in the nested dictionary it is added as a leaf. If the value already exists as a branch the value given is merged if the value is a valid dict. If the incoming value is not a valid dict, the value overrides the value stored, and the value is treated as a leaf from then on. <p>Example:</p> </dd>
</dl> <pre> &gt; set r {}
 &gt; ::clay::tree::dictset r option color default Green
 . {} option {. {} color {. {} default Green}}
 &gt; ::clay::tree::dictset r option {Something not dictlike}
 . {} option {Something not dictlike}
 # Note that if the value is not a dict, and you try to force it to be
 # an error with be thrown on the merge
 &gt; ::clay::tree::dictset r option color default Blue
 missing value to go with key
</pre> <dl> 
<dt>proc <b>clay::tree::dictmerge</b> <i>varname</i> ?<i>args</i>?</dt> 
<dd>A recursive form of dict merge, intended for modifying variables in place. <p>Example:</p> </dd>
</dl> <pre> &gt; set mydict {sub/ {sub/ {description {a block of text}}}}
 &gt; ::clay::tree::dictmerge mydict {sub/ {sub/ {field {another block of text}}}}]
 &gt; clay::tree::print $mydict
 sub/ {
   sub/ {
     description {a block of text}
     field {another block of text}
   }
 }
</pre> <dl> 
<dt>proc <b>clay::tree::merge</b> ?<i>args</i>?</dt> 
<dd>A recursive form of dict merge <p>A routine to recursively dig through dicts and merge adapted from http://stevehavelka.com/tcl-dict-operation-nested-merge/</p> <p>Example:</p> </dd>
</dl> <pre> &gt; set mydict {sub/ {sub/ {description {a block of text}}}}
 &gt; set odict [clay::tree::merge $mydict {sub/ {sub/ {field {another block of text}}}}]
 &gt; clay::tree::print $odict
 sub/ {
   sub/ {
     description {a block of text}
     field {another block of text}
   }
 }
</pre> <dl> 
<dt>proc <b>dictargs::proc</b> <i>name</i> <i>argspec</i> <i>body</i></dt> 
<dd>Named Procedures as new command</dd> 
<dt>proc <b>dictargs::method</b> <i>name</i> <i>argspec</i> <i>body</i></dt> 
 
<dt>proc <b>clay::dialect::Push</b> <i>class</i></dt> 
 
<dt>proc <b>clay::dialect::Peek</b></dt> 
 
<dt>proc <b>clay::dialect::Pop</b></dt> 
 
<dt>proc <b>clay::dialect::create</b> <i>name</i> ?<i>parent</i> <b></b>?</dt> 
<dd>This proc will generate a namespace, a &quot;mother of all classes&quot;, and a rudimentary set of policies for this dialect.</dd> 
<dt>proc <b>clay::dialect::NSNormalize</b> <i>namespace</i> <i>qualname</i></dt> 
<dd>Support commands; not intended to be called directly.</dd> 
<dt>proc <b>clay::dialect::DefineThunk</b> <i>target</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::dialect::Canonical</b> <i>namespace</i> <i>NSpace</i> <i>class</i></dt> 
 
<dt>proc <b>clay::dialect::Define</b> <i>namespace</i> <i>class</i> ?<i>args</i>?</dt> 
<dd>Implementation of the languages' define command</dd> 
<dt>proc <b>clay::dialect::Aliases</b> <i>namespace</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::dialect::SuperClass</b> <i>namespace</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::dynamic_methods</b> <i>class</i></dt> 
 
<dt>proc <b>clay::dynamic_methods_class</b> <i>thisclass</i></dt> 
 
<dt>proc <b>clay::define::Array</b> <i>name</i> ?<i>values</i> <b></b>?</dt> 
<dd>New OO Keywords for clay</dd> 
<dt>proc <b>clay::define::Delegate</b> <i>name</i> <i>info</i></dt> 
<dd>An annotation that objects of this class interact with delegated methods. The annotation is intended to be a dictionary, and the only reserved key is <i>description</i>, a human readable description.</dd> 
<dt>proc <b>clay::define::constructor</b> <i>arglist</i> <i>rawbody</i></dt> 
 
<dt>proc <b>clay::define::Class_Method</b> <i>name</i> <i>arglist</i> <i>body</i></dt> 
<dd>Specify the a method for the class object itself, instead of for objects of the class</dd> 
<dt>proc <b>clay::define::class_method</b> <i>name</i> <i>arglist</i> <i>body</i></dt> 
<dd>And alias to the new Class_Method keyword</dd> 
<dt>proc <b>clay::define::clay</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::define::destructor</b> <i>rawbody</i></dt> 
 
<dt>proc <b>clay::define::Dict</b> <i>name</i> ?<i>values</i> <b></b>?</dt> 
 
<dt>proc <b>clay::define::Option</b> <i>name</i> ?<i>args</i>?</dt> 
<dd>Define an option for the class</dd> 
<dt>proc <b>clay::define::Method</b> <i>name</i> <i>argstyle</i> <i>argspec</i> <i>body</i></dt> 
 
<dt>proc <b>clay::define::Option_Class</b> <i>name</i> ?<i>args</i>?</dt> 
<dd>Define a class of options All field / value pairs will be be inherited by an option that specify <i>name</i> as it class field.</dd> 
<dt>proc <b>clay::define::Variable</b> <i>name</i> ?<i>default</i> <b></b>?</dt> 
<dd>This keyword can also be expressed:</dd>
</dl> <pre>property variable NAME {default DEFAULT}</pre> <p>Variables registered in the variable property are also initialized (if missing) when the object changes class via the <i>morph</i> method.</p>
<dl> 
<dt>proc <b>clay::ensemble_methodbody</b> <i>ensemble</i> <i>einfo</i></dt> 
<dd>Produce the body of an ensemble's public dispatch method ensemble is the name of the the ensemble. einfo is a dictionary of methods for the ensemble, and each value is a script to execute on dispatch <p>Example:</p> </dd>
</dl> <pre> ::clay::ensemble_methodbody foo {
   bar {tailcall my Foo_bar {*}$args}
   baz {tailcall my Foo_baz {*}$args}
   clock {return [clock seconds]}
   default {puts &quot;You gave me $method&quot;}
 }
</pre> <dl> 
<dt>proc <b>clay::define::Ensemble</b> <i>rawmethod</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>clay::event::cancel</b> <i>self</i> ?<i>task</i> <b>*</b>?</dt> 
<dd>Cancel a scheduled event</dd> 
<dt>proc <b>clay::event::generate</b> <i>self</i> <i>event</i> ?<i>args</i>?</dt> 
<dd>Generate an event Adds a subscription mechanism for objects to see who has recieved this event and prevent spamming or infinite recursion</dd> 
<dt>proc <b>clay::event::nextid</b></dt> 
 
<dt>proc <b>clay::event::Notification_list</b> <i>self</i> <i>event</i> ?<i>stackvar</i> <b></b>?</dt> 
<dd>Called recursively to produce a list of who recieves notifications</dd> 
<dt>proc <b>clay::event::notify</b> <i>rcpt</i> <i>sender</i> <i>event</i> <i>eventinfo</i></dt> 
<dd>Final delivery to intended recipient object</dd> 
<dt>proc <b>clay::event::process</b> <i>self</i> <i>handle</i> <i>script</i></dt> 
<dd>Evaluate an event script in the global namespace</dd> 
<dt>proc <b>clay::event::schedule</b> <i>self</i> <i>handle</i> <i>interval</i> <i>script</i></dt> 
<dd>Schedule an event to occur later</dd> 
<dt>proc <b>clay::event::subscribe</b> <i>self</i> <i>who</i> <i>event</i></dt> 
<dd>Subscribe an object to an event pattern</dd> 
<dt>proc <b>clay::event::unsubscribe</b> <i>self</i> ?<i>args</i>?</dt> 
<dd>Unsubscribe an object from an event pattern</dd> 
<dt>proc <b>clay::singleton</b> <i>name</i> <i>script</i></dt> 
<dd>An object which is intended to be it's own class.</dd>
</dl> <h2>CLASSES</h2> <h3>CLASS CLAY::CLASS</h3>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>clay ancestors</b></dt> 
<dd>Return this class and all ancestors in search order.</dd> 
<dt>method <b>clay dump</b></dt> 
<dd>Return a complete dump of this object's clay data, but only this object's clay data.</dd> 
<dt>method <b>clay find</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Pull a chunk of data from the clay system. If the last element of <i>path</i> is a branch, returns a recursive merge of all data from this object and it's constituent classes of the data in that branch. If the last element is a leaf, search this object for a matching leaf, or search all constituent classes for a matching leaf and return the first value found. If no value is found, returns an empty string. If a branch is returned the topmost . entry is omitted.</dd> 
<dt>method <b>clay get</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Pull a chunk of data from the class's clay system. If no value is found, returns an empty string. If a branch is returned the topmost . entry is omitted.</dd> 
<dt>method <b>clay GET</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Pull a chunk of data from the class's clay system. If no value is found, returns an empty string.</dd> 
<dt>method <b>clay merge</b> <i>dict</i> ?<b>dict...</b>?</dt> 
<dd>Recursively merge the dictionaries given into the object's local clay storage.</dd> 
<dt>method <b>clay replace</b> <i>dictionary</i></dt> 
<dd>Replace the contents of the internal clay storage with the dictionary given.</dd> 
<dt>method <b>clay search</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Return the first matching value for the path in either this class's clay data or one of its ancestors</dd> 
<dt>method <b>clay set</b> <i>path</i> ?<b>path...</b>? <i>value</i></dt> 
<dd>Merge the conents of <b>value</b> with the object's clay storage at <b>path</b>.</dd>
</dl> <h3>CLASS CLAY::OBJECT</h3>
<p>clay::object This class is inherited by all classes that have options.</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>clay ancestors</b></dt> 
<dd>Return the class this object belongs to, all classes mixed into this object, and all ancestors of those classes in search order.</dd> 
<dt>method <b>clay cache</b> <i>path</i> <i>value</i></dt> 
<dd>Store VALUE in such a way that request in SEARCH for PATH will always return it until the cache is flushed</dd> 
<dt>method <b>clay cget</b> <i>field</i></dt> 
<dd>Pull a value from either the object's clay structure or one of its constituent classes that matches the field name. The order of search us: <p>1. The as a value in local dict variable config</p> <p>2. The as a value in local dict variable clay</p> <p>3. As a leaf in any ancestor as a root of the clay tree</p> <p>4. As a leaf in any ancestor as <b>const</b> <i>field</i></p> <p>5. As a leaf in any ancestor as <b>option</b> <i>field</i> <b>default</b></p> </dd> 
<dt>method <b>clay delegate</b> ?<i>stub</i>? ?<i>object</i>?</dt> 
<dd>Introspect or control method delegation. With no arguments, the method will return a key/value list of stubs and objects. With just the <i>stub</i> argument, the method will return the object (if any) attached to the stub. With a <i>stub</i> and an <i>object</i> this command will forward all calls to the method <i>stub</i> to the <i>object</i>.</dd> 
<dt>method <b>clay dump</b></dt> 
<dd>Return a complete dump of this object's clay data, as well as the data from all constituent classes recursively blended in.</dd> 
<dt>method <b>clay ensemble_map</b></dt> 
<dd>Return a dictionary describing the method ensembles to be assembled for this object</dd> 
<dt>method <b>clay eval</b> <i>script</i></dt> 
<dd>Evaluated a script in the namespace of this object</dd> 
<dt>method <b>clay evolve</b></dt> 
<dd>Trigger the <b>InitializePublic</b> private method</dd> 
<dt>method <b>clay exists</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Returns 1 if <i>path</i> exists in either the object's clay data. Values greater than one indicate the element exists in one of the object's constituent classes. A value of zero indicates the path could not be found.</dd> 
<dt>method <b>clay flush</b></dt> 
<dd>Wipe any caches built by the clay implementation</dd> 
<dt>method <b>clay forward</b> <i>method</i> <i>object</i></dt> 
<dd>A convenience wrapper for</dd>
</dl> <pre>oo::objdefine [self] forward {*}$args</pre> <dl> 
<dt>method <b>clay get</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Pull a chunk of data from the clay system. If the last element of <i>path</i> is a branch (ends in a slash /), returns a recursive merge of all data from this object and it's constituent classes of the data in that branch. If the last element is a leaf, search this object for a matching leaf, or search all constituent classes for a matching leaf and return the first value found. If no value is found, returns an empty string.</dd> 
<dt>method <b>clay leaf</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>A modified get which is tailored to pull only leaf elements</dd> 
<dt>method <b>clay merge</b> <i>dict</i> ?<b>dict...</b>?</dt> 
<dd>Recursively merge the dictionaries given into the object's local clay storage.</dd> 
<dt>method <b>clay mixin</b> <i>class</i> ?<b>class...</b>?</dt> 
<dd>Perform [oo::objdefine [self] mixin] on this object, with a few additional rules: Prior to the call, for any class was previously mixed in, but not in the new result, execute the script registered to mixin/ unmap-script (if given.) For all new classes, that were not present prior to this call, after the native TclOO mixin is invoked, execute the script registered to mixin/ map-script (if given.) Fall all classes that are now present and “mixed in”, execute the script registered to mixin/ react-script (if given.)</dd> 
<dt>method <b>clay mixinmap</b> ?<i>stub</i>? ?<i>classes</i>?</dt> 
<dd>With no arguments returns the map of stubs and classes mixed into the current object. When only stub is given, returns the classes mixed in on that stub. When stub and classlist given, replace the classes currently on that stub with the given classes and invoke clay mixin on the new matrix of mixed in classes.</dd> 
<dt>method <b>clay provenance</b> <i>path</i> ?<b>path...</b>?</dt> 
<dd>Return either <b>self</b> if that path exists in the current object, or return the first class (if any) along the clay search path which contains that element.</dd> 
<dt>method <b>clay replace</b> <i>dictionary</i></dt> 
<dd>Replace the contents of the internal clay storage with the dictionary given.</dd> 
<dt>method <b>clay search</b> <i>path</i> <i>valuevar</i> <i>isleafvar</i></dt> 
<dd>Return true, and set valuevar to the value and isleafar to true for false if PATH was found in the cache.</dd> 
<dt>method <b>clay source</b> <i>filename</i></dt> 
<dd>Source the given filename within the object's namespace</dd> 
<dt>method <b>clay set</b> <i>path</i> ?<b>path...</b>? <i>value</i></dt> 
<dd>Merge the conents of <b>value</b> with the object's clay storage at <b>path</b>.</dd> 
<dt>method <b>InitializePublic</b></dt> 
<dd>Instantiate variables. Called on object creation and during clay mixin.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sean Woods <i>mailto:&lt;yoda@etoyoc.com&gt;</i></p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>oo</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>TclOO, oo</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2018 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
