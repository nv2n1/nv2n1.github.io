---
title: "Class(3)"
name: "class"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class/"
description: "nx::Class – API reference of the base-metaclass of the NX objectsystem"
---

<p>nx::Class – API reference of the base-metaclass of the NX objectsystem</p> <h2>SYNOPSIS</h2>
<p>nx::Class create cls ?-superclasses superClassNames? ?-mixins mixinSpec? ?-filters filterSpec? ?option value ...? ?initBlock?</p><p>nx::Class new ?-superclasses superClassNames? ?-mixins mixinSpec? ?-filters filterSpec? ?initBlock?</p><p>cls ?public | private | protected? alias ?-debug? ?-deprecated? methodName ?-returns valueChecker? ?-frame object | method? cmdName</p><p>cls create instanceName ?option value option value ...?</p><p>cls delete feature arg</p><p>cls filters submethod ?arg ...?</p><p>cls ?public | protected | private? forward ?-debug? ?-deprecated? methodName ?-prefix prefixName? ?-frame object? ?-returns valueChecker? ?-verbose? ?target? ?arg ...?</p><p>cls info heritage ?pattern?</p><p>cls info instances ?-closure? ?pattern?</p><p>cls info mixinof ?-closure? ?-scope option? ?pattern?</p><p>cls info subclasses ?-closure? ?-dependent? ?pattern?</p><p>cls info superclasses ?-closure? ?pattern?</p><p>cls info info ?-asList?</p><p>cls info filters ?-guards? ?pattern?</p><p>cls info method option methodName</p><p>cls info methods ?-callprotection level? ?-type methodType? ?-path? ?namePattern?</p><p>cls info mixins ?-guards? ?pattern?</p><p>cls info slots ?-type className? ?pattern?</p><p>cls info variables ?pattern?</p><p>cls ?public | protected | private? method ?-debug? ?-deprecated? name parameters ?-checkalways? ?-returns valueChecker? body</p><p>cls mixins submethod ?arg ...?</p><p>cls new ?-childof parentName? ?option value option value ...?</p><p>cls property ?-accessor public | protected | private? ?-class className? ?-configurable trueFalse? ?-incremental? ?-trace set | get | default? spec ?initBlock?</p><p>cls require ?public | protected | private? method methodName</p><p>cls variable ?-accessor public | protected | private? ?-incremental? ?-class className? ?-configurable trueFalse? ?-initblock ?-trace set | get | default? script? spec ?defaultValue?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>nx::Class</b> is the base metaclass of the NX object system. All classes (e.g. <i>cls</i>) are (direct or indirect) instances of <b>nx::Class</b>. Therefore, the methods provided by <b>nx::Class</b> are available to all classes. A class <i>cls</i> which does not have <b>nx::Class</b> as its direct or indirect superclass is referred to as an <i>application class</i>. By default, when instantiating a new class from <b>nx::Class</b>, it becomes an application class with <b>nx::Object</b> being set as its superclass. A class <i>cls</i> which is explicitly declared as a (direct or indirect) subclass of <b>nx::Class</b> is referred to as a <i>metaclass</i>, that is, its instances will become classes as well. In other words, a metaclass instantiates and subclasses <b>nx::Class</b> at the same time.</p> <pre>+---------+
| ::nx::* |
+---------+--------------------------------------Y
|                                                |
|  instance of                                   |
|   .-------.                                    |
|  +--------'+     instance of     +----------+  |
|  |         |&lt;....................|          |  |
|  |  Class  |                     |  Object  |  |
|  |         |....................&gt;|          |  |
|  +---------+     subclass of     +-----+----+  |
|   ^   ^                                ^       |
\...|...|................................|......./
    |   |                                |
    |   |subclass.....(xor)......subclass|
    |   |of       +-----------+        of|
    |   |.........|           |..........|
    | (metaclass) |   /cls/   | (application class)
    |.............|           |
    instance of   +-----------+
</pre><p>Classes can be created in the following ways:</p><dl> 
<dt><b>nx::Class</b> <b>create</b> <i>cls</i> ?<b>-superclasses</b> <i>superClassNames</i>? ?<b>-mixins</b> <i>mixinSpec</i>? ?<b>-filters</b> <i>filterSpec</i>? ?<i>option</i> <i>value</i> ...? ?<i>initBlock</i>?</dt> 
<dd>To create a class having the explicit name <i>cls</i>, use <b>create</b>.</dd> 
<dt><b>nx::Class</b> <b>new</b> ?<b>-superclasses</b> <i>superClassNames</i>? ?<b>-mixins</b> <i>mixinSpec</i>? ?<b>-filters</b> <i>filterSpec</i>? ?<i>initBlock</i>?</dt> 
<dd>To create a class having an automatically assigned, implicit name, use <b>new</b>.</dd>
</dl>
<p>The configuration options for direct and indirect instances of <b>nx::Class</b>, which can be passed when calling <b>create</b> and <b>new</b>, are documented in the subsequent section.</p> <h2>CONFIGURATION OPTIONS FOR INSTANCES OF NX::CLASS</h2>
<p>Configuration options can be used for configuring objects during their creation by passing the options as non-positional arguments into calls of <b>new</b> and <b>create</b> (see <b>nx::Class</b>). An existing object can be queried for its current configuration using <b>cget</b> and it can be re-configured using <b>configure</b>.</p>
<dl> 
<dt><b>-superclasses</b> ?<i>superClassNames</i>?</dt> 
<dd>If <i>superClassNames</i> is not specified, returns the superclasses of the class. If provided, the class becomes the subclass of <i>superClassNames</i>.</dd> 
<dt><b>-filters</b> ?<i>filterSpecs</i>?</dt> 
<dd>Retrieves the list of filter methods currently active on instances of the class, if <i>filterSpecs</i> is not set. Otherwise, activates a list of filter methods for the instances of the class. Filters are returned or set in terms of a list of filter specifications.</dd> 
<dt><b>-mixins</b> ?<i>mixinSpecs</i>?</dt> 
<dd>Returns the list of mixin classes currently active on instances of the class, if <i>mixinSpecs</i> is not specified. Otherwise, the class is extended by the list of mixin classes provided by <i>mixinSpecs</i>. mixin classes are returned or set in terms of a list of mixin specifications.</dd>
</dl>
<p>The configuration options provided by <b>nx::Object</b> are equally available because an application class <i>cls</i> is an indirect instance of <b>nx::Object</b>.</p> <h2>METHODS FOR INSTANCES OF NX::CLASS</h2>
<dl> 
<dt><b>alias</b></dt> 

</dl> <dl> 
<dt><i>cls</i> ?<b>public</b> | <b>private</b> | <b>protected</b>? <b> alias</b> ?<b>-debug</b>? ?<b>-deprecated</b>? <i>methodName</i> ?<b>-returns</b> <i>valueChecker</i>? ?<b>-frame</b> <b>object</b> | <b>method</b>? <i>cmdName</i></dt> 
<dd>Define an alias method for the given class. The resulting method registers a pre-existing Tcl command <i>cmdName</i> under the (alias) name <i>methodName</i> with the class. If <i>cmdName</i> refers to another <b>method</b>, the corresponding argument should be a valid method handle. If a Tcl command (e.g., a <b>proc</b>), the argument should be a fully qualified Tcl command name. If aliasing a subcommand (e.g., <b>array exists</b>) of a Tcl namespace ensemble (e.g., <b>array</b>), <i>cmdName</i> must hold the fully qualified subcommand name (and not the ensemble name of the subcommand). <p>As for a regular <b>class method</b>, <b>-returns</b> allows for setting a value checker on the values returned by the aliased command <i>cmdName</i>.</p> <p>When creating an alias method for a <i>C-implemented</i> Tcl command (i.e., command defined using the Tcl/NX C-API), <b>-frame</b> sets the scope for variable references used in the aliased command. If the provided value is <b>object</b>, then variable references will be resolved in the context of the called object, i.e., the object upon which the alias method is invoked, as if they were object variables. There is no need for using the colon-prefix notation for identifying object variables. If the value is <b>method</b>, then the aliased command will be executed as a regular method call. The command is aware of its called-object context; i.e., it can resolve <b>::nx::self</b>. In addition, the alias method has access to the method-call context (e.g., <b>nx::next</b>). If <b>-frame</b> is omitted, and by default, the variable references will resolve in the context of the caller of the alias method.</p> <p>To express deprecation of the alias method <i>methodName</i>, set the <b>-deprecated</b> flag. Deprecated methods remain usable from client code, but their usage will be signaled to the developer and/or can be tracked using <b>::nsf::deprecated</b>. To register <i>methodName</i> with the debugger, set the <b>-debug</b> flag. Entering and exiting a method, which was flagged for debugging, is recorded by calling the redefinable callback procs <b>::nsf::debug::call</b> and <b>::nsf::debug::exit</b>, respectively. By default, these callbacks forward to <b>::nsf::log</b>, which can also be customized at the script level.</p> </dd>
</dl> <dl> 
<dt><b>__class_configureparameter</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>__class_configureparameter</b></dt> 
<dd>Computes and returns the configuration options available for <i>cls</i> instances, to be consumed as method-parameter specification by <b>configure</b>.</dd>
</dl> <dl> 
<dt><b>create</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>create</b> <i>instanceName</i> ?<i>option</i> <i>value</i> <i>option</i> <i>value</i> ...?</dt> 
<dd>This factory method creates an instance <i>instanceName</i> of <i>cls</i> and returns <i>instanceName</i>.</dd>
</dl> <pre>% nx::Class create AClass {
    :method init args {
      next
    }; # initialization method for instances of 'AClass'
  }; # defines a class 'AClass' being an instance of 'nx::Class'
::AClass
% ::AClass create anInstance; # defines an object 'anInstance' being an instance of 'AClass'
::anInstance
% ::anInstance info class
::AClass
% ::AClass info class
::nx::Class
</pre> <dl> 
 
<dd><b>create</b> accepts the configuration options <i>option</i> available for this instance, such as those defined by properties of <i>cls</i> (see <b>property</b>). <p>Note that <b>create</b> is called internally when defining an instance of <i>cls</i> using <b>new</b>.</p> <p>By calling <b>create</b> on <b>nx::Class</b> itself, the created instance will become a new application class <i>instanceName</i> on which <b>create</b> can also be applied (i.e., it can be instantiated). If the so-created class has <b>::nx::Class</b> its direct or indirect superclass, <i>instanceName</i> is referred to as a metaclass; that is, a class whose instances are again classes.</p> </dd>
</dl> <dl> 
<dt><b>delete</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>delete</b> <i>feature</i> <i>arg</i></dt> 
<dd>This method serves as the equivalent to Tcl's <b>rename</b> for removing structural (properties, variables) and behavioral features (methods) of the class:</dd> 
<dt><i>cls</i> <b>delete property</b> <i>propertyName</i></dt> 
 
<dt><i>cls</i> <b>delete variable</b> <i>variableName</i></dt> 
 
<dt><i>cls</i> <b>delete method</b> <i>methodName</i></dt> 
<dd>Removes a property <i>propertyName</i>, variable <i>variableName</i>, and method <i>methodName</i>, respectively, previously defined for the scope of the class. <p><b>delete method</b> can be equally used for removing regular methods (see <b> method</b>), an alias method (see <b> alias</b>), and a forwarder method (see <b> forward</b>).</p> </dd>
</dl> <dl> 
<dt><b>filters</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b></b> <b>filters</b> <i>submethod</i> ?<i>arg</i> ...?</dt> 
<dd>Accesses and modifies the list of methods which are registered as filters with <i>cls</i> using a specific setter or getter <i>submethod</i>:</dd>
</dl> <dl> 
<dt><i>cls</i> <b></b> <b>filters add</b> <i>spec</i> ?<i>index</i>?</dt> 
<dd>Inserts a single filter into the current list of filters of <i>cls</i>. Using <i>index</i>, a position in the existing list of filters for inserting the new filter can be set. If omitted, <i>index</i> defaults to the list head (0).</dd> 
<dt><i>cls</i> <b></b> <b>filters clear</b></dt> 
<dd>Removes all filters from <i>cls</i> and returns the list of removed filters. Clearing is equivalent to passing an empty list for <i>filterSpecList</i> to <b>class</b> <b>filter set</b>.</dd> 
<dt><i>cls</i> <b></b> <b>filters delete</b> ?<b>-nocomplain</b>? <i>specPattern</i></dt> 
<dd>Removes a single filter from the current list of filters of <i>cls</i> whose spec matches <i>specPattern</i>. <i>specPattern</i> can contain special matching chars (see <b>string match</b>). <b>class</b> <b>filters delete</b> will throw an error if there is no matching filter, unless <b>-nocomplain</b> is set.</dd> 
<dt><i>cls</i> <b></b> <b>filters get</b></dt> 
<dd>Returns the list of current filter specifications registered for <i>cls</i>.</dd> 
<dt><i>cls</i> <b></b> <b>filters guard</b> <i>methodName</i> ?<i>expr</i>?</dt> 
<dd>If <i>expr</i> is specified, registers a guard expression <i>expr</i> with a filter <i>methodName</i>. This requires that the filter <i>methodName</i> has been previously set using <b></b> <b>filters set</b> or added using <b></b> <b>filters add</b>. <i>expr</i> must be a valid Tcl expression (see <b>expr</b>). An empty string for <i>expr</i> will clear the currently registered guard expression for filter <i>methodName</i>. <p>If <i>expr</i> is omitted, returns the guard expression set on the filter <i>methodName</i> defined for <i>cls</i>. If none is available, an empty string will be returned.</p> </dd> 
<dt><i>cls</i> <b></b> <b>filters methods</b> ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is omitted, returns all filter names which are defined by <i>cls</i>. By specifying <i>pattern</i>, the returned filters can be limited to those whose names match <i>patterns</i> (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b></b> <b>filters set</b> <i>filterSpecList</i></dt> 
<dd><i>filterSpecList</i> takes a list of filter specs, with each spec being itself either a one-element or a two-element list: <i>methodName</i> ?-guard <i>guardExpr</i>?. <i>methodName</i> identifies an existing method of <i>cls</i> which becomes registered as a filter. If having three elements, the third element <i>guardExpr</i> will be stored as a guard expression of the filter. This guard expression must be a valid Tcl expression (see <b>expr</b>). <i>expr</i> is evaluated when <i>cls</i> receives a message to determine whether the filter should intercept the message. Guard expressions allow for realizing context-dependent or conditional filter composition.</dd>
<dd>Every <i>methodName</i> in a <i>spec</i> must resolve to an existing method in the scope of the class. To access and to manipulate the list of filters of <i>cls</i>, <b>cget</b>|<b>configure</b> <b>-filters</b> can also be used.</dd></dl> <dl> 
<dt><b>forward</b></dt> 

</dl> <dl> 
<dt><i>cls</i> ?<b>public</b> | <b>protected</b> | <b>private</b>? <b> forward</b> ?<b>-debug</b>? ?<b>-deprecated</b>? <i>methodName</i> ?<b>-prefix</b> <i>prefixName</i>? ?<b>-frame</b> <b>object</b>? ?<b>-returns</b> <i>valueChecker</i>? ?<b>-verbose</b>? ?<i>target</i>? ?<i>arg</i> ...?</dt> 
<dd>Define a forward method for the given class. The definition of a forward method registers a predefined, but changeable list of forwarder arguments under the (forwarder) name <i>methodName</i>. Upon calling the forward method, the forwarder arguments are evaluated as a Tcl command call. That is, if present, <i>target</i> is interpreted as a Tcl command (e.g., a Tcl <b>proc</b> or an object) and the remainder of the forwarder arguments <i>arg</i> as arguments passed into this command. The actual method arguments to the invocation of the forward method itself are appended to the list of forwarder arguments. If <i>target</i> is omitted, the value of <i>methodName</i> is implicitly set and used as <i>target</i>. This way, when providing a fully-qualified Tcl command name as <i>methodName</i> without <i>target</i>, the unqualified <i>methodName</i> (<b>namespace tail</b>) is used as the forwarder name; while the fully-qualified one serves as the <i>target</i>. <p>As for a regular <b> method</b>, <b>-returns</b> allows for setting a value checker on the values returned by the resulting Tcl command call. When passing <b>object</b> to <b>-frame</b>, the resulting Tcl command is evaluated in the context of the object receiving the forward method call. This way, variable names used in the resulting execution of a command become resolved as object variables.</p> <p>To express deprecation of the forward method <i>methodName</i>, set the <b>-deprecated</b> flag. Deprecated methods remain usable from client code, but their usage will be signaled to the developer and/or can be tracked using <b>::nsf::deprecated</b>. To register <i>methodName</i> with the debugger, set the <b>-debug</b> flag. Entering and exiting a method, which was flagged for debugging, is recorded by calling the redefinable callback procs <b>::nsf::debug::call</b> and <b>::nsf::debug::exit</b>, respectively. By default, these callbacks forward to <b>::nsf::log</b>, which can also be customized at the script level.</p> <p>The list of forwarder arguments <i>arg</i> can contain as its elements a mix of literal values and placeholders. Placeholders are prefixed with a percent symbol (%) and substituted for concrete values upon calling the forward method. These placeholders allow for constructing and for manipulating the arguments to be passed into the resulting command call on the fly:</p> </dd>
</dl> <ul> <li><b>%method</b> becomes substituted for the name of the forward method, i.e. <i>methodName</i>.</li> <li><b>%self</b> becomes substituted for the name of the object receiving the call of the forward method.</li> <li><b>%1</b> becomes substituted for the first method argument passed to the call of forward method. This requires, in turn, that <i>at least</i> one argument is passed along with the method call. <p>Alternatively, <b>%1</b> accepts an optional argument <i>defaults</i>: {<b>%1</b> <i>defaults</i>}. <i>defaults</i> must be a valid Tcl list of two elements. For the first element, <b>%1</b> is substituted when there is no first method argument which can be consumed by <b>%1</b>. The second element is inserted upon availability of a first method argument with the consumed argument being appended right after the second list element. This placeholder is typically used to define a pair of getter/setter methods.</p> </li> <li>{<b>%@</b><i>index</i> <i>value</i>} becomes substituted for the specified <i>value</i> at position <i>index</i> in the forwarder-arguments list, with <i>index</i> being either a positive integer, a negative integer, or the literal value <b>end</b> (such as in Tcl's <b>lindex</b>). Positive integers specify a list position relative to the list head, negative integers give a position relative to the list tail. Indexes for positioning placeholders in the definition of a forward method are evaluated from left to right and should be used in ascending order. <p>Note that <i>value</i> can be a literal or any of the placeholders (e.g., <b>%method</b>, <b>%self</b>). Position prefixes are exempted, they are evaluated as <b>%</b><i>cmdName</i>-placeholders in this context.</p> </li> <li>{<b>%argclindex</b> <i>list</i>} becomes substituted for the <i>n</i>th element of the provided <i>list</i> , with <i>n</i> corresponding to the number of method arguments passed to the forward method call.</li> <li><b>%%</b> is substituted for a single, literal percent symbol (%).</li> <li><b>%</b><i>cmdName</i> is substituted for the value returned from executing the Tcl command <i>cmdName</i>. To pass arguments to <i>cmdName</i>, the placeholder should be wrapped into a Tcl <b>list</b>: {<b>%</b><i>cmdName</i> ?<i>arg</i> ...?}. <p>Consider using fully-qualified Tcl command names for <i>cmdName</i> to avoid possible name conflicts with the predefined placeholders, e.g., <b>%self</b> vs. %<b>::nx::self</b>.</p> </li>
</ul> <p>To disambiguate the names of subcommands or methods, which potentially become called by a forward method, a prefix <i>prefixName</i> can be set using <b>-prefix</b>. This prefix is prepended automatically to the argument following <i>target</i> (i.e., a second argument), if present. If missing, <b>-prefix</b> has no effect on the forward method call.</p>
<p>To inspect and to debug the conversions performed by the above placeholders, setting the switch <b>-verbose</b> will have the command list to be executed (i.e., after substitution) printed using <b>::nsf::log</b> (debugging level: <b>notice</b>) upon calling the forward method.</p> <dl> 
<dt><b>info</b></dt> 
<dd>A collection of introspection submethods on the structural features (e.g. configuration options, superclasses) and the behavioral features (e.g. methods, filters) provided by <i>cls</i> to its instances.</dd>
</dl> <dl> 
<dt><i>cls</i> <b>info heritage</b> ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is omitted, returns the list of object names of all the direct and indirect superclasses and <i>per-class</i> mixin classes of <i>cls</i>, in their order of precedence, which are active for instances of <i>cls</i>. If <i>pattern</i> is specified, only superclasses and mixin classes whose names match <i>pattern</i> will be listed (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b>info instances</b> ?<b>-closure</b>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns a list of the object names of all the direct instances of <i>cls</i>. If the switch <b>-closure</b> is set, indirect instances are also returned. A direct instance is created by using <b>create</b> or <b>new</b> on <i>cls</i>, an indirect instance was created from a direct or indirect subclass of <i>cls</i>. If <i>pattern</i> is specified, only instances whose names match <i>pattern</i> will be listed (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b>info mixinof</b> ?<b>-closure</b>? ?<b>-scope</b> <i>option</i>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns a list of the object names of all the objects for which <i>cls</i> is active as a direct mixin class. If the switch <b>-closure</b> is set, objects which have <i>cls</i> as an indirect mixin class are also returned. If <i>pattern</i> is specified, only objects whose names match <i>pattern</i> will be listed (see <b>string match</b>). Valid values of <i>option</i> are <b>all</b>, <b>object</b>, and <b>class</b>. Passing <b>object</b> will have only objects returned which have <i>cls</i> as <i>per-object</i> mixin class. Passing <b>class</b> will have only classes returned which have <i>cls</i> as <i>per-class</i> mixin class. <b>all</b> (the default) will have contained both in the returned list.</dd> 
<dt><i>cls</i> <b>info subclasses</b> ?<b>-closure</b>? ?<b>-dependent</b>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns a list of the object names of the direct subclasses of <i>cls</i>. If the switch <b>-closure</b> is set, indirect subclasses are also returned. If the switch <b>-dependent</b> is on, indirect subclasses introduced by mixin class relations of subclasses of <i>cls</i> are also reported. <b>-closure</b> and <b>-dependent</b> are mutually exclusive. If <i>pattern</i> is specified, only subclasses whose names match <i>pattern</i> will be listed (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b>info superclasses</b> ?<b>-closure</b>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns a list of the object names of all direct superclasses of <i>cls</i>. If the switch <b>-closure</b> is set, indirect superclasses will also be returned. If <i>pattern</i> is specified, only superclasses whose names match <i>pattern</i> will be listed (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b>info info</b> ?<b>-asList</b>?</dt> 
<dd>Returns the available submethods of the <b>info</b> method ensemble for <i>cls</i>, either as a pretty-printed string or as a Tcl list (if the switch <b>-asList</b> is set) for further processing.</dd> 
<dt><i>cls</i> <b>info filters</b> ?<b>-guards</b>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is omitted, returns all filter names which are defined by <i>cls</i>. By turning on the switch <b>-guards</b>, the corresponding guard expressions, if any, are also reported along with each filter as a three-element list: <i>filterName</i> -guard <i>guardExpr</i>. By specifying <i>pattern</i>, the returned filters can be limited to those whose names match <i>patterns</i> (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b>info method</b> <i>option</i> <i>methodName</i></dt> 
<dd>This introspection submethod provides access to the details of <i>methodName</i> provided by <i>cls</i>. If <i>methodName</i> is not the name of an existing method, an empty string is returned. To disambiguate between a non-existing method and an empty string as valid return value (e.g., for <b>info method args|parameters|args|...</b>), use <b>info method exists</b>. <p>Permitted values for <i>option</i> are:</p> </dd>
</dl> <ul> <li><b>args</b> returns a list containing the parameter names of <i>methodName</i>, in order of the method-parameter specification.</li> <li><b>body</b> returns the body script of <i>methodName</i>.</li> <li><b>callprotection</b> returns the call-protection level set for <i>methodName</i>; possible values: <b>public</b>, <b>protected</b>, <b>private</b>.</li> <li><b>debug</b> returns 1 if <i>methodName</i> is in debug mode, 0 otherwise.</li> <li><b>definition</b> returns a canonical command list which allows for (re-)define <i>methodName</i>.</li> <li><b>definitionhandle</b> returns the method handle for a submethod in a method ensemble from the perspective of <i>cls</i> as method provider. <i>methodName</i> must contain a complete method path.</li> <li><b>deprecated</b> returns 1 if <i>methodName</i> is deprecated, 0 otherwise.</li> <li><b>exists</b> returns 1 if there is a <i>methodName</i> provided by <i>cls</i>, returns 0 otherwise.</li> <li><b>handle</b> returns the method handle for <i>methodName</i>.</li> <li><b>origin</b> returns the aliased command if <i>methodName</i> is an alias method, or an empty string otherwise.</li> <li><b>parameters</b> returns the parameter specification of <i>methodName</i> as a list of parameter names and type specifications.</li> <li><b>registrationhandle</b> returns the method handle for a submethod in a method ensemble from the perspective of the method caller. <i>methodName</i> must contain a complete method path.</li> <li><b>returns</b> gives the type specification defined for the return value of <i>methodName</i>.</li> <li><b>submethods</b> returns the names of all submethods of <i>methodName</i>, if <i>methodName</i> is a method ensemble. Otherwise, an empty string is returned.</li> <li><b>syntax</b> returns the method parameters of <i>methodName</i> as a concrete-syntax description to be used in human-understandable messages (e.g., errors or warnings, documentation strings).</li> <li><b>type</b> returns whether <i>methodName</i> is a <i>scripted</i> method, an <i>alias</i> method, a <i>forwarder</i> method, or a <i>setter</i> method.</li>
</ul> <dl> 
<dt><i>cls</i> <b>info methods</b> ?<b>-callprotection</b> <i>level</i>? ?<b>-type</b> <i>methodType</i>? ?<b>-path</b>? ?<i>namePattern</i>?</dt> 
<dd>Returns the names of all methods defined by <i>cls</i>. Methods covered include those defined using <b> alias</b> and <b> forward</b>. The returned methods can be limited to those whose names match <i>namePattern</i> (see <b>string match</b>). <p>By setting <b>-callprotection</b>, only methods of a certain call protection <i>level</i> (<b>public</b>, <b>protected</b>, or <b>private</b>) will be returned. Methods of a specific type can be requested using <b>-type</b>. The recognized values for <i>methodType</i> are:</p> </dd>
</dl> <ul> <li><b>scripted</b> denotes methods defined using <b>class</b> <b>method</b>;</li> <li><b>alias</b> denotes alias methods defined using <b>class</b> <b>alias</b>;</li> <li><b>forwarder</b> denotes forwarder methods defined using <b>class</b> <b>forward</b>;</li> <li><b>setter</b> denotes methods defined using <b>::nsf::setter</b>;</li> <li><b>all</b> returns methods of any type, without restrictions (also the default value);</li>
</ul> <dl> 
<dt><i>cls</i> <b>info mixins</b> ?<b>-guards</b>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is omitted, returns the object names of the mixin classes which extend <i>cls</i> directly. By turning on the switch <b>-guards</b>, the corresponding guard expressions, if any, are also reported along with each mixin as a three-element list: <i>className</i> -guard <i>guardExpr</i>. The returned mixin classes can be limited to those whose names match <i>patterns</i> (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b>info slots</b> ?<b>-type</b> <i>className</i>? ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is not specified, returns the object names of all slot objects defined by <i>cls</i>. The returned slot objects can be limited according to any or a combination of the following criteria: First, slot objects can be filtered based on their command names matching <i>pattern</i> (see <b>string</b> <b>match</b>). Second, <b>-type</b> allows one to select slot objects which are instantiated from a subclass <i>className</i> of <b>nx::Slot</b> (default: <b>nx::Slot</b>).</dd> 
<dt><i>cls</i> <b>info variables</b> ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is omitted, returns the object names of all slot objects provided by <i>cls</i> which are responsible for managing properties and variables of <i>cls</i>. Otherwise, only slot objects whose names match <i>pattern</i> are returned. <p>This is equivalent to calling: <i>cls</i> <b>info slots</b> <b>-type</b> <b>::nx::VariableSlot</b> <i>pattern</i>.</p> <p>To extract details of each slot object, use the <b>info</b> submethods available for each slot object.</p> </dd>
</dl> <dl> 
<dt><b>method</b></dt> 

</dl> <dl> 
<dt><i>cls</i> ?<b>public</b> | <b>protected</b> | <b>private</b>? <b> method</b> ?<b>-debug</b>? ?<b>-deprecated</b>? <i>name</i> <i>parameters</i> ?<b>-checkalways</b>? ?<b>-returns</b> <i>valueChecker</i>? <i>body</i></dt> 
<dd>Defines a scripted method <i>methodName</i> for the scope of the class. The method becomes part of the class's signature interface. Besides a <i>methodName</i>, the method definition specifies the method <i>parameters</i> and a method <i>body</i>. <p><i>parameters</i> accepts a Tcl <b>list</b> containing an arbitrary number of non-positional and positional parameter definitions. Each parameter definition comprises a parameter name, a parameter-specific value checker, and parameter options.</p> <p>The <i>body</i> contains the method implementation as a script block. In this body script, the colon-prefix notation is available to denote an object variable and a self call. In addition, the context of the object receiving the method call (i.e., the message) can be accessed (e.g., using <b>nx::self</b>) and the call stack can be introspected (e.g., using <b>nx::current</b>).</p> <p>Optionally, <b>-returns</b> allows for setting a value checker on values returned by the method implementation. By setting the switch <b>-checkalways</b>, value checking on arguments and return value is guaranteed to be performed, even if value checking is temporarily disabled; see <b>nx::configure</b>).</p> <p>To express deprecation of the method <i>name</i>, set the <b>-deprecated</b> flag. Deprecated methods remain usable from client code, but their usage will be signaled to the developer and/or can be tracked using <b>::nsf::deprecated</b>. To register <i>name</i> with the debugger, set the <b>-debug</b> flag. Entering and exiting a method, which was flagged for debugging, is recorded by calling the redefinable callback procs <b>::nsf::debug::call</b> and <b>::nsf::debug::exit</b>, respectively. By default, these callbacks forward to <b>::nsf::log</b>, which can also be customized at the script level.</p> <p>A method closely resembles a Tcl <b>proc</b>, but it differs in some important aspects: First, a method can define non-positional parameters and value checkers on arguments. Second, the script implementing the method body can contain object-specific notation and commands (see above). Third, method calls <i>cannot</i> be intercepted using Tcl <b>trace</b>. Note that an existing Tcl <b>proc</b> can be registered as an alias method with the class (see <b> alias</b>).</p> </dd>
</dl> <dl> 
<dt><b>mixins</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b> mixins</b> <i>submethod</i> ?<i>arg</i> ...?</dt> 
<dd>Accesses and modifies the list of mixin classes of <i>cls</i> using a specific setter or getter <i>submethod</i>:</dd>
</dl> <dl> 
<dt><i>cls</i> <b></b> <b>mixins add</b> <i>spec</i> ?<i>index</i>?</dt> 
<dd>Inserts a single mixin class into the current list of mixin classes of <i>cls</i>. Using <i>index</i>, a position in the existing list of mixin classes for inserting the new mixin class can be set. If omitted, <i>index</i> defaults to the list head (0).</dd> 
<dt><i>cls</i> <b></b> <b>mixins classes</b> ?<i>pattern</i>?</dt> 
<dd>If <i>pattern</i> is omitted, returns the object names of the mixin classes which extend <i>cls</i> directly. By specifying <i>pattern</i>, the returned mixin classes can be limited to those whose names match <i>pattern</i> (see <b>string match</b>).</dd> 
<dt><i>cls</i> <b></b> <b>mixins clear</b></dt> 
<dd>Removes all mixin classes from <i>cls</i> and returns the list of removed mixin classes. Clearing is equivalent to passing an empty list for <i>mixinSpecList</i> to <b></b> <b>mixins set</b>.</dd> 
<dt><i>cls</i> <b></b> <b>mixins delete</b> ?<b>-nocomplain</b>? <i>specPattern</i></dt> 
<dd>Removes a mixin class from a current list of mixin classes of <i>cls</i> whose spec matches <i>specPattern</i>. <i>specPattern</i> can contain special matching chars (see <b>string match</b>). <b>class</b> <b>mixins delete</b> will throw an error if there is no matching mixin class, unless <b>-nocomplain</b> is set.</dd> 
<dt><i>cls</i> <b></b> <b>mixins get</b></dt> 
<dd>Returns the list of current mixin specifications.</dd> 
<dt><i>cls</i> <b></b> <b>mixins guard</b> <i>className</i> ?<i>expr</i>?</dt> 
<dd>If <i>expr</i> is specified, a guard expression <i>expr</i> is registered with the mixin class <i>className</i>. This requires that the corresponding mixin class <i>className</i> has been previously set using <b>class</b> <b>mixins set</b> or added using <b></b> <b>mixins add</b>. <i>expr</i> must be a valid Tcl expression (see <b>expr</b>). An empty string for <i>expr</i> will clear the currently registered guard expression for the mixin class <i>className</i>. <p>If <i>expr</i> is not specified, returns the active guard expression. If none is available, an empty string will be returned.</p> </dd> 
<dt><i>cls</i> <b></b> <b>mixins set</b> <i>mixinSpecList</i></dt> 
<dd><i>mixinSpecList</i> represents a list of mixin class specs, with each spec being itself either a one-element or a three-element list: <i>className</i> ?-guard <i>guardExpr</i>?. If having one element, the element will be considered the <i>className</i> of the mixin class. If having three elements, the third element <i>guardExpr</i> will be stored as a guard expression of the mixin class. This guard expression will be evaluated using <b>expr</b> when <i>cls</i> receives a message to determine if the mixin is to be considered during method dispatch or not. Guard expressions allow for realizing context-dependent or conditional mixin composition.</dd>
<dd>At the time of setting the mixin relation, that is, calling <b></b> <b>mixins</b>, every <i>className</i> as part of a spec must be an existing instance of <b>nx::Class</b>. To access and to manipulate the list of mixin classes of <i>cls</i>, <b>cget</b>|<b>configure</b> <b>-mixins</b> can also be used.</dd></dl> <dl> 
<dt><b>new</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>new</b> ?<b>-childof</b> <i>parentName</i>? ?<i>option</i> <i>value</i> <i>option</i> <i>value</i> ...?</dt> 
<dd>A factory method to create autonamed instances of <i>cls</i>. It returns the name of the newly created instance. For example:</dd>
</dl> <pre>% nx::Class create AClass; # defines a class 'AClass' being an instance of 'nx::Class'
::AClass
% set inst [::AClass new]; # defines an autonamed object being an instance of 'AClass'
::nsf::__#0
% $inst info class
::AClass
</pre> <dl> 
 
<dd>The factory method will provide computed object names of the form, e.g. <b>::nsf::__#0</b>. The uniqueness of generated object names is guaranteed for the scope of the current Tcl interpreter only. <p>It is a frontend to <b>create</b> which will be called by <b>new</b> once the name of the instance has been computed, passing along the arguments <i>option</i> to <b>new</b> as the configuration options (see <b>create</b>).</p> <p>If <b>-childof</b> is provided, the new object will be created as a nested object of <i>parentName</i>. <i>parentName</i> can be the name of either an existing NX object or an existing Tcl namespace. If non-existing, a Tcl namespace <i>parentName</i> will be created on the fly.</p> </dd>
</dl> <dl> 
<dt><b>property</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>property</b> ?<b>-accessor</b> <b>public</b> | <b>protected</b> | <b>private</b>? ?<b>-class</b> <i>className</i>? ?<b>-configurable</b> <i>trueFalse</i>? ?<b>-incremental</b>? ?<b>-trace</b> <b>set</b> | <b>get</b> | <b>default</b>? <i>spec</i> ?<i>initBlock</i>?</dt> 
<dd>Defines a property for the scope of the class. The <i>spec</i> provides the property specification as a <b>list</b> holding at least one element or, maximum, two elements: <i>propertyName</i>?<b>:</b><i>typeSpec</i>? ?<i>defaultValue</i>?. The <i>propertyName</i> is also used as to form the names of the getter/setter methods, if requested (see <b>-accessor</b>). It is, optionally, equipped with a <i>typeSpec</i> following a colon delimiter which specifies a value checker for the values which become assigned to the property. The second, optional element sets a <i>defaultValue</i> for this property. <p>If <b>-accessor</b> is set, a property will provide for different getter and setter methods:</p> </dd>
</dl> <dl> 
<dt><i>obj</i> <i>propertyName</i> <b>exists</b></dt> 
<dd>Returns 1 if the value store of <i>propertyName</i> (e.g., an object variable) exists and has been given a value, returns 0 otherwise.</dd> 
<dt><i>obj</i> <i>propertyName</i> <b>set</b> <i>value</i></dt> 
<dd>Sets the property <i>propertyName</i> to <i>value</i>.</dd> 
<dt><i>obj</i> <i>propertyName</i> <b>get</b></dt> 
<dd>Returns the current value of property <i>propertyName</i>.</dd> 
<dt><i>obj</i> <i>propertyName</i> <b>unset</b></dt> 
<dd>Removes the value store of <i>propertyName</i> (e.g., an object variable), if existing.</dd>
<dd>The option value passed along <b>-accessor</b> sets the level of call protection for the generated getter and setter methods: <b>public</b>, <b>protected</b>, or <b>private</b>. By default, no getter and setter methods are created. <p>Turning on the switch <b>-incremental</b> provides a refined setter interface to the value managed by the property. First, setting <b>-incremental</b> implies requesting <b>-accessor</b> (set to <b>public</b> by default, if not specified explicitly). Second, the managed value will be considered a valid Tcl list. A multiplicity of <b>1..*</b> is set by default, if not specified explicitly as part of <i>spec</i>. Third, to manage this list value element-wise (<i>incrementally</i>), two additional setter methods become available:</p> </dd></dl> <dl> 
<dt><i>obj</i> <i>propertyName</i> <b>add</b> <i>element</i> ?<i>index</i>?</dt> 
<dd>Adding <i>element</i> to the managed list value, at the list position given by <i>index</i> (by default: 0).</dd> 
<dt><i>obj</i> <i>propertyName</i> <b>delete</b> ?<b>-nocomplain</b>? <i>elementPattern</i></dt> 
<dd>Removing the first occurrence of an element from the managed list value which matches <i>elementPattern</i>. <i>elementPattern</i> can contain matching characters (see <b>string match</b>). An error will be thrown if there is no match, unless <b>-nocomplain</b> is set.</dd>
</dl> <p>By setting <b>-configurable</b> to <b>true</b> (the default), the property can be accessed and modified through <b>cget</b> and <b>configure</b>, respectively. If <b>false</b>, no configuration option will become available via <b>cget</b> and <b>configure</b>.</p>
<p>If neither <b>-accessor</b> nor <b>-configurable</b> are requested, the value managed by the property will have to be accessed and modified directly. If the property manages an object variable, its value will be readable and writable using <b>set</b> and <b>eval</b>.</p>
<p>The <b>-trace</b> option causes certain slot methods to be executed whenever <b>get</b>, <b>set</b>, or <b>default</b> operations are invoked on the property:</p> <ul> <li><b>set</b>: <i>slot</i> <b>value=set</b> <i>obj</i> <i>propertyName</i> <i>value</i></li> <li><b>get</b>: <i>slot</i> <b>value=get</b> <i>obj</i> <i>propertyName</i></li> <li><b>default</b>: <i>slot</i> <b>value=default</b> <i>obj</i> <i>propertyName</i></li>
</ul> <p>A property becomes implemented by a slot object under any of the following conditions:</p> <ul> <li><b>-configurable</b> equals <b>true</b> (by default).</li> <li><b>-accessor</b> is one of <b>public</b>, <b>protected</b>, or <b>private</b>.</li> <li><b>-incremental</b> is turned on.</li> <li><i>initBlock</i> is a non-empty string.</li>
</ul> <dl> 
 
<dd>Assuming default settings, every property is realized by a slot object. <p>Provided a slot object managing the property is to be created, a custom class <i>className</i> from which this slot object is to be instantiated can be set using <b>-class</b>. The default value is <b>::nx::VariableSlot</b>.</p> <p>The last argument <i>initBlock</i> accepts an optional Tcl script which is passed into the initialization procedure (see <b>configure</b>) of the property's slot object. See also <b></b><i>initBlock</i> for <b>create</b> and <b>new</b>.</p> </dd>
</dl> <dl> 
<dt><b>require</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>require</b> ?<b>public</b> | <b>protected</b> | <b>private</b>? <b> method</b> <i>methodName</i></dt> 
<dd>Attempts to register a method definition made available using <b>::nsf::method::provide</b> under the name <i>methodName</i> with <i>cls</i> . The registered method is subjected to default call protection (<b>protected</b>), if not set explicitly.</dd>
</dl> <dl> 
<dt><b>variable</b></dt> 

</dl> <dl> 
<dt><i>cls</i> <b>variable</b> ?<b>-accessor</b> <b>public</b> | <b>protected</b> | <b>private</b>? ?<b>-incremental</b>? ?<b>-class</b> <i>className</i>? ?<b>-configurable</b> <i>trueFalse</i>? ?<b>-initblock</b> ?<b>-trace</b> <b>set</b> | <b>get</b> | <b>default</b>? <i>script</i>? <i>spec</i> ?<i>defaultValue</i>?</dt> 
<dd>Defines a variable for the scope of the class. The <i>spec</i> provides the variable specification: <i>variableName</i>?<b>:</b><i>typeSpec</i>?. The <i>variableName</i> will be used to name the underlying Tcl variable and the getter/setter methods, if requested (see <b>-accessor</b>). <i>spec</i> is optionally equipped with a <i>typeSpec</i> following a colon delimiter which specifies a value checker for the values managed by the variable. Optionally, a <i>defaultValue</i> can be defined. <p>If <b>-accessor</b> is set explicitly, a variable will provide for getter and setter methods:</p> </dd>
</dl> <dl> 
<dt><i>obj</i> <i>variableName</i> <b>exists</b></dt> 
<dd>Returns 1 if the value store of <i>variableName</i> (e.g., an object variable) exists and has been given a value, returns 0 otherwise.</dd> 
<dt><i>obj</i> <i>variableName</i> <b>set</b> <i>varValue</i></dt> 
<dd>Sets <i>variableName</i> to <i>varValue</i>.</dd> 
<dt><i>obj</i> <i>variableName</i> <b>get</b></dt> 
<dd>Returns the current value of <i>variableName</i>.</dd> 
<dt><i>obj</i> <i>variableName</i> <b>unset</b></dt> 
<dd>Removes <i>variableName</i>, if existing, underlying the property.</dd>
<dd>The option value passed along <b>-accessor</b> sets the level of call protection for the getter and setter methods: <b>public</b>, <b>protected</b>, or <b>private</b>. By default, no getter and setter methods are created. <p>Turning on the switch <b>-incremental</b> provides a refined setter interface to the value managed by the variable. First, setting <b>-incremental</b> implies requesting <b>-accessor</b> (<b>public</b> by default, if not specified explicitly). Second, the managed value will be considered a valid Tcl list. A multiplicity of <b>1..*</b> is set by default, if not specified explicitly as part of <i>spec</i> (see above). Third, to manage this list value element-wise (<i>incrementally</i>), two additional setter operations become available:</p> </dd></dl> <dl> 
<dt><i>obj</i> <i>variableName</i> <b>add</b> <i>element</i> ?<i>index</i>?</dt> 
<dd>Adding <i>element</i> to the managed list value, at the list position given by <i>index</i> (by default: 0).</dd> 
<dt><i>obj</i> <i>variableName</i> <b>delete</b> ?<b>-nocomplain</b>? <i>elementPattern</i></dt> 
<dd>Removing the first occurrence of an element from the managed list value which matches <i>elementPattern</i>. <i>elementPattern</i> can contain matching characters (see <b>string match</b>). An error will be thrown if there is no match, unless <b>-nocomplain</b> is set.</dd>
</dl> <p>By setting <b>-configurable</b> to <b>true</b>, the variable can be accessed and modified via <b>cget</b> and <b>configure</b>, respectively. If <b>false</b> (the default), the interface based on <b>cget</b> and <b>configure</b> will not become available. In this case, and provided that <b>-accessor</b> is set, the variable can be accessed and modified via the getter/setter methods. Alternatively, the underlying Tcl variable, which is represented by the variable, can always be accessed and modified directly, e.g., using <b>eval</b>. By default, <b>-configurable</b> is <b>false</b>.</p>
<p>The <b>-trace</b> option causes certain slot methods to be executed whenever <b>get</b>, <b>set</b>, or <b>default</b> operations are invoked on the variable:</p> <ul> <li><b>set</b>: <i>slot</i> <b>value=set</b> <i>obj</i> <i>variableName</i> <i>value</i></li> <li><b>get</b>: <i>slot</i> <b>value=get</b> <i>obj</i> <i>variableName</i></li> <li><b>default</b>: <i>slot</i> <b>value=default</b> <i>obj</i> <i>variableName</i></li>
</ul> <p>A variable becomes implemented by a slot object under any of the following conditions:</p> <ul> <li><b>-configurable</b> equals <b>true</b>.</li> <li><b>-accessor</b> is one of <b>public</b>, <b>protected</b>, or <b>private</b>.</li> <li><b>-incremental</b> is turned on.</li> <li><b>-initblock</b> is a non-empty string.</li>
</ul> <dl> 
 
<dd>Provided a slot object managing the variable is to be created, a custom class <i>className</i> from which this slot object is to be instantiated can be set using <b>-class</b>. The default value is <b>::nx::VariableSlot</b>. <p>Using <b>-initblock</b>, an optional Tcl <i>script</i> can be defined which becomes passed into the initialization procedure (see <b>configure</b>) of the variable's slot object. See also <b></b><i>initBlock</i> for <b>create</b> and <b>new</b>.</p> </dd>
</dl> <h2>OBJECT LIFE CYCLE</h2>
<p><b>nx::Class</b> provides means to control important stages through which an NX object passes between and including its creation and its destruction: allocation, recreation, deallocation.</p> <pre>        /cls/-&gt;create(/instance/)
                  .---------------.   exists?    [false]   .----------------.                   .-------------------.
             ----&gt;|Class::create()|----&gt;&lt;&gt;----------------&gt;|Class::__alloc()|-----------&gt;&lt;&gt;----&gt;|Object::configure()|
                  `---------------'      |      (1)        `----------------'             ^ (3) `---------+---------'
                                  [true] |                                                |               | (4)
                                         |  .-------------------.                         |      .------------------.
                                         `-&gt;|Class::__recreate()|-------------------------'      |/instance/-&gt;init()|
                                      (2)   `-------------------'                                `------------------'
    /instance/-&gt;destroy()
        .-----------------.     .------------------.
   ----&gt;|Object::destroy()|----&gt;|Class::__dealloc()|
        `-----------------' (5) `------------------'
</pre><p>Object creation is controlled by the factory method <b>create</b>, provided by <b>nx::Class</b> to its instance <i>cls</i>. <b>create</b> produces a new object <i>instance</i> as an instance of <i>cls</i> in a number of steps.</p><dl> 
<dt>[1]</dt> 
<dd>If <i>instance</i> does not represent an existing object, an internal call to <b>__alloc</b>, provided by <b>nx::Class</b>, runs the <i>allocation</i> procedure for a fresh <i>instance</i> of <i>cls</i>.</dd> 
<dt>[2]</dt> 
<dd>If <i>instance</i> corresponds to an existing object, the <i>recreation</i> procedure is triggered by calling <b>__recreate</b> defined by <b>nx::Class</b>.</dd> 
<dt>[3]</dt> 
<dd>The newly allocated or recreated object <i>instance</i> is then configured by dispatching <b>configure</b>, provided by <b>nx::Object</b>, which consumes the configuration options passed into <b>create</b>. This will establish the instance's initial state, e.g. by setting object variables and object relations according to the configuration options and corresponding default values.</dd> 
<dt>[4]</dt> 
<dd>Finally, the initialization method <b>init</b> is dispatched, if available for <i>instance</i>. <b>init</b> can be defined by <i>cls</i> on behalf of its instance <i>instance</i>, e.g. to lay out a class-specific initialization behavior.</dd>
</dl> <pre>% nx::Class create Foo {:property x}
% Foo method init {} {set :y [expr {${:x} + 1}]}
% Foo public method bar {} {return ${:y}}
% Foo create f1 -x 101
% f1 cget -x
101
% f1 bar
102
</pre> <dl> 
 
<dd>Alternatively, the object <i>instance</i> may define a per-object <b>init</b> on its own. A per-object <b>init</b> can be chained to a class-level <b>init</b> using <b>nx::next</b>, just like a regular method. <p>Note that the definition of an <b>init</b> method must contain an empty parameter specification, since <b>init</b> is always called with an empty argument list.</p> </dd>
</dl>
<p>Object destruction, such as triggered by an application-level <b>destroy</b> call (5), is finalized by <b>__dealloc</b> offered by <b>nx::Class</b>.</p>
<p>In the following, the three built-in procedures --- allocation, recreation, and deallocation --- are explained:</p>
<ul> <li><i>Allocation</i>: <b>__alloc</b> creates a blank object <i>instance</i> as an instance of <i>cls</i> and returns the fully-qualified <i>instance</i>. <b>__alloc</b> is primarily used internally by <b>create</b> to allocate a Tcl memory storage for <i>instance</i> and to register <i>instance</i> with the Tcl interpreter as a new command.</li> <li><i>Recreation</i>: Recreation is the NX scheme for resolving naming conflicts between objects: An object is requested to be created using <b>create</b> or <b>new</b> while an object of an identical object name, e.g. <i>instance</i>, already exists:</li>
</ul> <pre>% Object create Bar
::Bar
% Object create Bar; # calls Object-&gt;__recreate(::Bar, ...)
::Bar
</pre> <dl> 
 
<dd>In such a situation, the built-in <b>__recreate</b> first unsets the object state (i.e., Tcl variables held by the object) and removes relations of the object under recreation with other objects. Then, second, standard object initialization is performed by calling <b>configure</b> and <b>init</b>, if any. <p>Alternatively, recreation will be performed as a sequence of <b>destroy</b> and <b>create</b> calls in the following recreation scenarios:</p> </dd>
</dl> <ul> <li>An existing class is requested to be recreated as an object.</li> <li>An existing object is requested to be recreated as a class.</li>
</ul> <pre>  % Object create Bar
  ::Bar
  % Class create Bar; # calls Bar-&gt;destroy() &amp; Class::create(::Bar, ...)
</pre> <dl> 
<dt>•</dt> 
<dd>An object of an object system other than NX (e.g. XOTcl2) is asked to be recreated.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>Deallocation</i>: <b>__dealloc</b> marks an instance <i>instance</i> of <i>cls</i> for deletion by returning its Tcl memory representation to the Tcl memory pool and by unregistering the corresponding Tcl command with the Tcl interpreter. <p>Beware that <b>__dealloc</b> does not necessarily cause the object to be deleted immediately. Depending on the lifecycle of the object's environment (e.g. the Tcl interp interpreter, the containing namespace) and on call references down the callstack, the actual memory freeing/returning operation may occur at a later point.</p> </dd>
</dl>
<p>The three methods <b>__alloc</b>, <b>__recreate</b>, and <b>__dealloc</b> are internally provided and internally called. By default, they are not part of the method interface of <i>cls</i> and cannot be called directly by clients of <i>cls</i>. In addition, <b>__alloc</b>, <b>__recreate</b>, and <b>__dealloc</b> are protected from redefinition by a script.</p>
<p>To extend or to replace the built-in allocation, recreation, and deallocation procedure, the methods <b>__alloc</b>, <b>__recreate</b>, and <b>__dealloc</b> can be refined by providing a custom method implementation:</p>
<ul> <li>as a per-object method of <i>cls</i>;</li> <li>as a method of a per-object mixin class extending <i>cls</i>;</li> <li>as a method of a per-class mixin class extending <b>nx::Class</b>;</li> <li>as a method of a subclass specializing <b>nx::Class</b>, from which <i>cls</i> is to be instantiated.</li>
</ul>
<p>This custom implementation can redirect to the built-in <b>__alloc</b>, <b>__recreate</b>, and <b>__dealloc</b>, respectively, by using <b>nx::next</b>. By providing such a custom implementation, <b>__alloc</b>, <b>__recreate</b>, and <b>__dealloc</b>, respectively, become available as callable methods of <i>cls</i>:</p>
<dl> 
<dt><i>cls</i> <b>__alloc</b> <i>instance</i></dt> 
 
<dt><i>cls</i> <b>__recreate</b> <i>instance</i> ?<i>arg</i> ...?</dt> 
 
<dt><i>cls</i> <b>__dealloc</b> <i>instance</i></dt> 

</dl> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2014-2019 Stefan Sobernig &lt;stefan.sobernig@wu.ac.at&gt;, Gustaf Neumann &lt;gustaf.neumann@wu.ac.at&gt;; available under the Creative Commons Attribution 3.0 Austria license (CC BY 3.0 AT).
</pre>
