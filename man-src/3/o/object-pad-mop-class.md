---
title: "Object::Pad::MOP::Class(3)"
name: "object-pad-mop-class"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad-mop-class/"
description: "\"Object::Pad::MOP::Class\" – meta-object representation of a \"Object::Pad\" class"
---

<p>&quot;Object::Pad::MOP::Class&quot; – meta-object representation of a &quot;Object::Pad&quot; class</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent a class or role implemented by Object::Pad. Accessors provide information about the class or role, and methods that can alter the class, typically by adding new elements to it, allow a program to extend existing classes.</p>
<p>Where possible, this API is designed to be compatible with MOP::Class.</p>
<p>This API should be considered <b>experimental</b>, and will emit warnings to that effect. They can be silenced with</p>

<pre>   use Object::Pad qw( :experimental(mop) );
</pre>
<p>or</p>

<pre>   use Object::Pad::MOP::Class qw( :experimental(mop) );
</pre> <h2>CONSTRUCTOR</h2> <h3>for_class</h3>
<pre>   $metaclass = Object::Pad::MOP::Class-&gt;for_class( $class );
</pre>
<p><i>Since version 0.38.</i></p>
<p>Returns the metaclass instance associated with the given class name. Throws an exception if the requested class is not using &quot;Object::Pad&quot;.</p> <h3>try_for_class</h3>
<pre>   $metaclass = Object::Pad::MOP::Class-&gt;try_for_class( $class );
</pre>
<p><i>Since version 0.808.</i></p>
<p>If the given class name is built using &quot;Object::Pad&quot; then returns the metaclass instance for it. If not, returns &quot;undef&quot;.</p> <h3>for_caller</h3>
<pre>   $metaclass = Object::Pad::MOP::Class-&gt;for_caller;
</pre>
<p><i>Since version 0.38.</i></p>
<p>A convenient shortcut for obtaining the metaclass instance of the calling package scope. Often handy during &quot;BEGIN&quot; blocks of the class itself to perform adjustments or additions.</p>

<pre>   class Some::Class::Here 1.234 {
      BEGIN {
         my $meta = Object::Pad::MOP::Class-&gt;for_caller;
         ...
      }
   }
</pre> <h3>create_class</h3>
<pre>   my $metaclass = Object::Pad::MOP::Class-&gt;create_class( $name, %args );
</pre>
<p><i>Since version 0.61.</i></p>
<p>Creates a new class of the given name and yields the metaclass for it.</p>
<p>Takes the following additional named arguments:</p>
<dl> 
<dt>extends =&gt; STRING</dt> 
 
<dt>isa =&gt; STRING</dt> 
<dd>An optional name of a superclass that this class will extend. These options are synonyms; new code should use &quot;isa&quot;, as &quot;extends&quot; will eventually be removed.</dd> 
<dt>abstract =&gt; BOOL</dt> 
<dd>Optionally; if given a true value the newly-created class will be declared as abstract, as if the &quot;:abstract&quot; attribute had been applied.</dd>
</dl>
<p>Once created, this metaclass must be sealed using the &quot;seal&quot; method before it can be used to actually construct object instances.</p> <h3>create_role</h3>
<pre>   my $metaclass = Object::Pad::MOP::Class-&gt;create_role( $name, %args );
</pre>
<p><i>Since version 0.61.</i></p>
<p>As &quot;create_class&quot; but creates a role instead of a class.</p> <h3>begin_class</h3>
<pre>   BEGIN {
      my $metaclass = Object::Pad::MOP::Class-&gt;begin_class( $name, %args );
      ...
   }
</pre>
<p><i>Since version 0.46.</i></p>
<p>A variant of &quot;create_class&quot; which sets the newly-created class as the current complication scope of the surrounding code, allowing it to accept &quot;Object::Pad&quot; syntax forms such as &quot;has&quot; and &quot;method&quot;.</p>
<p>This must be done during &quot;BEGIN&quot; time because of this compiletime effect. It additionally creates a deferred code block at &quot;UNITCHECK&quot; time of its surrounding scope, which is used to finalise the constructed class. In this case you do not need to remember to call &quot;seal&quot; on it; this happens automatically.</p> <h3>begin_role</h3>
<p><i>Since version 0.46.</i></p>
<p>As &quot;begin_class&quot; but creates a role instead of a class.</p> <h2>METHODS</h2> <h3>is_class</h3> <h3>is_role</h3>
<pre>   $bool = $metaclass-&gt;is_class;
   $bool = $metaclass-&gt;is_role;
</pre>
<p>Exactly one of these methods will return true, depending on whether this metaclass instance represents a true &quot;class&quot;, or a &quot;role&quot;.</p> <h3>is_abstract</h3>
<pre>   $bool = $metaclass-&gt;is_abstract;
</pre>
<p>True on a &quot;role&quot;, or a &quot;class&quot; that was declared with the &quot;:abstract&quot; attribute.</p> <h3>name</h3>
<pre>   $name = $metaclass-&gt;name;
</pre>
<p>Returns the name of the class, as a plain string.</p> <h3>superclasses</h3>
<pre>   @classes = $metaclass-&gt;superclasses;
</pre>
<p>Returns a list of superclasses, as Object::Pad::MOP::Class instances.</p>
<p>Because &quot;Object::Pad&quot; does not support multiple superclasses, this list will contain at most one item.</p> <h3>direct_roles</h3>
<pre>   @roles = $metaclass-&gt;direct_roles;
</pre>
<p>Returns a list of the roles introduced by this class (i.e. added by `does` declarations but not inherited from the superclass), as Object::Pad::MOP::Class instances.</p>
<p>This method is also aliased as &quot;roles&quot;.</p> <h3>all_roles</h3>
<pre>   @roles = $metaclass-&gt;all_roles;
</pre>
<p><i>Since version 0.56.</i></p>
<p>Returns a list of all the roles implemented by this class (i.e. including those inherited from the superclass), as Object::Pad::MOP::Class instances.</p> <h3>add_role</h3>
<pre>   $metaclass-&gt;add_role( $rolename );
   $metaclass-&gt;add_role( $rolemeta );
</pre>
<p><i>Since version 0.56.</i></p>
<p>Adds a new role to the list of those implemented by the class.</p>
<p>The new role can be specified either as a plain string giving its name, or as an &quot;Object::Pad::MOP::Class&quot; meta instance directly.</p>
<p>Before version 0.56 this was called &quot;compose_role&quot;.</p> <h3>add_BUILD</h3>
<pre>   $metaclass-&gt;add_BUILD( $code );
</pre>
<p>Adds a new &quot;BUILD&quot; block to the class, as a CODE reference.</p> <h3>add_method</h3>
<pre>   $metamethod = $metaclass-&gt;add_method( $name, %args, $code );
</pre>
<p>Adds a new named method to the class under the given name, as CODE reference.</p>
<p>Returns an instance of Object::Pad::MOP::Method to represent it.</p>
<p>Recognises the following additional named arguments:</p>
<dl> 
<dt>common =&gt; BOOL</dt> 
<dd><i>Since version 0.62.</i> <p>If true, the method is a class-common method.</p> </dd>
</dl> <h3>get_direct_method</h3>
<pre>   $metamethod = $metaclass-&gt;get_direct_method( $name );
</pre>
<p>Returns an instance of Object::Pad::MOP::Method to represent the method of the given name, if one exists. If not an exception is thrown.</p>
<p>This can only see directly-applied methods; that is, methods created by the &quot;method&quot; keyword on the class itself, or added via &quot;add_method&quot;. This will not see other names in the package stash, even if they contain a &quot;CODE&quot; slot, nor will it see methods inherited from a superclass.</p>
<p>This is also aliased as &quot;get_own_method&quot; for compatibility with the MOP::Class interface.</p> <h3>get_method</h3>
<pre>   $metamethod = $metaclass-&gt;get_method( $name );
</pre>
<p><i>Since version 0.57.</i></p>
<p>Returns an instance of Object::Pad::MOP::Method to represent the method of the given name, if one exists. If not an exception is thrown.</p>
<p>This will additionally search superclasses, and may return a method belonging to a parent class.</p> <h3>direct_methods</h3>
<pre>   @metamethods = $metaclass-&gt;direct_methods;
</pre>
<p><i>Since version 0.57.</i></p>
<p>Returns a list of Object::Pad::MOP::Method instances to represent all the direct methods of the class. This list may be empty.</p> <h3>all_methods</h3>
<pre>   @metamethods = $metaclass-&gt;all_methods;
</pre>
<p><i>Since version 0.57.</i></p>
<p>Returns a list of Object::Pad::MOP::Method instances to represent all the methods of the class, including those inherited from superclasses. This list may be empty.</p> <h3>add_field</h3>
<pre>   $metafield = $metaclass-&gt;add_field( $name, %args );
</pre>
<p><i>since version 0.60.</i></p>
<p>Adds a new field to the class, using the given name (which must begin with the sigil character &quot;$&quot;, &quot;@&quot; or &quot;%&quot;).</p>
<p>Recognises the following additional named arguments:</p>
<dl> 
<dt>default =&gt; SCALAR</dt> 
<dd><i>Since version 0.43.</i> <p>Provides a default value for the field; similar to using the syntax</p>  <pre>   has $field = SCALAR;
    </pre> <p>This value may be &quot;undef&quot;, to set the value as being optional if it additionally has a parameter name.</p> </dd> 
<dt>param =&gt; STRING</dt> 
<dd><i>Since version 0.43.</i> <p>Provides a parameter name for the field; similar to setting it using the &quot;:param&quot; attribute. This parameter will be required unless a default value is set (such value may still be &quot;undef&quot;).</p> </dd> 
<dt>reader =&gt; STRING</dt> 
 
<dt>writer =&gt; STRING</dt> 
 
<dt>mutator =&gt; STRING</dt> 
<dd><i>Since version 0.46.</i></dd> 
<dt>accessor =&gt; STRING</dt> 
<dd><i>Since version 0.56.</i> <p>Provides method names for generated reader, writer, lvalue-mutator or reader+writer accessor methods, similar to setting them via the &quot;:reader&quot;, &quot;:writer&quot;, &quot;:mutator&quot; or &quot;:accessor&quot; attributes.</p> </dd> 
<dt>weak =&gt; BOOL</dt> 
<dd><i>Since version 0.46.</i> <p>If true, reference values assigned into the field by the constructor or accessor methods will be weakened, similar to setting the &quot;:weak&quot; attribute.</p> </dd> 
<dt>attributes =&gt; ARRAY</dt> 
<dd><i>Since version 0.811.</i> <p>Provides additional attributes to apply to the field, as if declared by attribute syntax. This is largely useful for applying third-party field attributes.</p> <p>The referenced array should contain an even-sized list of pairs. The first of each pair will be the name of an attribute, and the second will be a value to pass (or &quot;undef&quot; if not applicable). Note that if the third-party attribute provides separate parse and apply phases in its hook functions, the parse part will <i>not</i> be invoked by this parameter. Whatever value is passed must be something accepted by the apply phase alone.</p> </dd>
</dl>
<p>Returns an instance of Object::Pad::MOP::Field to represent it.</p> <h3>add_slot</h3>
<pre>   $metafield = $metaclass-&gt;add_slot( $name, %args );
</pre>
<p><i>Now deprecated.</i></p>
<p>Back-compatibility alias for &quot;add_field&quot;.</p> <h3>get_field</h3>
<pre>   $metafield = $metaclass-&gt;get_field( $name );
</pre>
<p><i>Since version 0.60.</i></p>
<p>Returns an instance of Object::Pad::MOP::Field to represent the field of the given name, if one exists. If not an exception is thrown.</p> <h3>get_slot</h3>
<pre>   $metafield = $metaclass-&gt;get_slot( $name );
</pre>
<p><i>Now deprecated.</i></p>
<p>Back-compatibility alias for &quot;get_field&quot;.</p> <h3>fields</h3>
<pre>   @metafields = $metaclass-&gt;fields;
</pre>
<p><i>Since version 0.60.</i></p>
<p>Returns a list of Object::Pad::MOP::Field instances to represent all the fields of the class. This list may be empty.</p> <h3>slots</h3>
<pre>   @metafields = $metaclass-&gt;slots;
</pre>
<p><i>Since version 0.42; now deprecated.</i></p>
<p>Back-compatibility alias for &quot;fields&quot;.</p> <h3>add_required_method</h3>
<pre>   $metaclass-&gt;add_required_method( $name );
</pre>
<p><i>Since version 0.61.</i></p>
<p>Adds a new required method to the role, whose name is given as a plain string.</p>
<p>Currently returns nothing. This should be considered temporary, as eventually a metatype for required methods will be added, at which point this method can return instances of it. It may also take additional parameters to define the required method with. Currently extra parameters are not permitted.</p> <h3>required_method_names</h3>
<pre>   @names = $metaclass-&gt;required_method_names;
</pre>
<p><i>Since version 0.61.</i></p>
<p>Returns a list names of required methods for the role, as plain strings.</p>
<p>This should be considered a temporary method. Currently there is no metatype for required methods, so they are represented as plain strings. Eventually a type may be defined and a &quot;required_methods&quot; method will be added.</p> <h3>seal</h3>
<pre>   $metaclass-&gt;seal;
</pre>
<p><i>Since version 0.61.</i></p>
<p>If the metaclass was created by &quot;create_class&quot; or &quot;create_role&quot;, this method must be called once everything has been added into it, as the class will not yet be ready to construct actual object instances before this is done.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
