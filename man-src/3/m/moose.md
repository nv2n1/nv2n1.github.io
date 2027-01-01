---
title: "Moose(3)"
name: "moose"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose/"
description: "Moose – A postmodern object system for Perl 5"
---

<p>Moose – A postmodern object system for Perl 5</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose; # automatically turns on strict and warnings
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  sub clear {
      my $self = shift;
      $self-&gt;x(0);
      $self-&gt;y(0);
  }
  package Point3D;
  use Moose;
  extends 'Point';
  has 'z' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  after 'clear' =&gt; sub {
      my $self = shift;
      $self-&gt;z(0);
  };</code></pre><h2>DESCRIPTION</h2>
<p>Moose is an extension of the Perl 5 object system.</p>
<p>The main goal of Moose is to make Perl 5 Object Oriented programming easier, more consistent, and less tedious. With Moose you can think more about what you want to do and less about the mechanics of OOP.</p>
<p>Additionally, Moose is built on top of Class::MOP, which is a metaclass system for Perl 5. This means that Moose not only makes building normal Perl 5 objects better, but it provides the power of metaclass programming as well.</p> <h3>New to Moose?</h3>
<p>If you're new to Moose, the best place to start is the Moose::Manual docs, followed by the Moose::Cookbook. The intro will show you what Moose is, and how it makes Perl 5 OO better.</p>
<p>The cookbook recipes on Moose basics will get you up to speed with many of Moose's features quickly. Once you have an idea of what Moose can do, you can use the API documentation to get more detail on features which interest you.</p> <h3>Moose Extensions</h3>
<p>The &quot;MooseX::&quot; namespace is the official place to find Moose extensions. These extensions can be found on the CPAN. The easiest way to find them is to search for them (&lt;https://metacpan.org/search?q=MooseX::&gt;), or to examine Task::Moose which aims to keep an up-to-date, easily installable list of Moose extensions.</p> <h2>TRANSLATIONS</h2>
<p>Much of the Moose documentation has been translated into other languages.</p>
<dl> 
<dt>Japanese</dt> 
<dd>Japanese docs can be found at &lt;http://perldoc.perlassociation.org/pod/Moose-Doc-JA/index.html&gt;. The source POD files can be found in GitHub: &lt;http://github.com/jpa/Moose-Doc-JA&gt;</dd>
</dl> <h2>BUILDING CLASSES WITH MOOSE</h2>
<p>Moose makes every attempt to provide as much convenience as possible during class construction/definition, but still stay out of your way if you want it to. Here are a few items to note when building classes with Moose.</p>
<p>When you &quot;use Moose&quot;, Moose will set the class's parent class to Moose::Object, <i>unless</i> the class using Moose already has a parent class. In addition, specifying a parent with &quot;extends&quot; will change the parent class.</p>
<p>Moose will also manage all attributes (including inherited ones) that are defined with &quot;has&quot;. And (assuming you call &quot;new&quot;, which is inherited from Moose::Object) this includes properly initializing all instance slots, setting defaults where appropriate, and performing any type constraint checking or coercion.</p> <h2>PROVIDED METHODS</h2>
<p>Moose provides a number of methods to all your classes, mostly through the inheritance of Moose::Object. There is however, one exception. By default, Moose will install a method named &quot;meta&quot; in any class which uses &quot;Moose&quot;. This method returns the current class's metaclass.</p>
<p>If you'd like to rename this method, you can do so by passing the &quot;-meta_name&quot; option when using Moose:</p>

<pre>    use Moose -meta_name =&gt; 'my_meta';
</pre>
<p>However, the Moose::Object class <i>also</i> provides a method named &quot;meta&quot; which does the same thing. If your class inherits from Moose::Object (which is the default), then you will still have a &quot;meta&quot; method. However, if your class inherits from a parent which provides a &quot;meta&quot; method of its own, your class will inherit that instead.</p>
<p>If you'd like for Moose to not install a meta method at all, you can pass &quot;undef&quot; as the &quot;-meta_name&quot; option:</p>

<pre>    use Moose -meta_name =&gt; undef;
</pre>
<p>Again, you will still inherit &quot;meta&quot; from Moose::Object in this case.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>Moose will export a number of functions into the class's namespace which may then be used to set up the class. These functions all work directly on the current class.</p> <h3>extends (@superclasses)</h3>
<p>This function will set the superclass(es) for the current class. If the parent classes are not yet loaded, then &quot;extends&quot; tries to load them.</p>
<p>This approach is recommended instead of &quot;use base&quot;/&quot;use parent&quot;, because &quot;use base&quot; actually &quot;push&quot;es onto the class's @ISA, whereas &quot;extends&quot; will replace it. This is important to ensure that classes which do not have superclasses still properly inherit from Moose::Object.</p>
<p>Each superclass can be followed by a hash reference with options. Currently, only -version is recognized:</p>

<pre>    extends 'My::Parent'      =&gt; { -version =&gt; 0.01 },
            'My::OtherParent' =&gt; { -version =&gt; 0.03 };
</pre>
<p>An exception will be thrown if the version requirements are not satisfied.</p> <h3>with (@roles)</h3>
<p>This will apply a given set of @roles to the local class.</p>
<p>Like with &quot;extends&quot;, each specified role can be followed by a hash reference with a -version option:</p>

<pre>    with 'My::Role'      =&gt; { -version =&gt; 0.32 },
         'My::Otherrole' =&gt; { -version =&gt; 0.23 };
</pre>
<p>The specified version requirements must be satisfied, otherwise an exception will be thrown.</p>
<p>If your role takes options or arguments, they can be passed along in the hash reference as well.</p>
<p>You should only use one &quot;with&quot;, even if you are consuming multiple roles. If you consume roles using multiple &quot;with&quot; statements Moose cannot detect method conflicts between those roles.</p> <h3>has $name|@$names =&gt; %options</h3>
<p>This will install an attribute of a given $name into the current class. If the first parameter is an array reference, it will create an attribute for every $name in the list. The %options will be passed to the constructor for Moose::Meta::Attribute (which inherits from Class::MOP::Attribute), so the full documentation for the valid options can be found there. These are the most commonly used options:</p>
<dl> 
<dt><i>is =&gt; 'rw'|'ro'</i></dt> 
<dd>The <i>is</i> option accepts either <i>rw</i> (for read/write) or <i>ro</i> (for read only). These will create either a read/write accessor or a read-only accessor respectively, using the same name as the $name of the attribute. <p>If you need more control over how your accessors are named, you can use the reader, writer and accessor options inherited from Class::MOP::Attribute, however if you use those, you won't need the <i>is</i> option.</p> </dd> 
<dt><i>isa =&gt; </i><i>$type_name</i></dt> 
<dd>The <i>isa</i> option uses Moose's type constraint facilities to set up runtime type checking for this attribute. Moose will perform the checks during class construction, and within any accessors. The $type_name argument must be a string. The string may be either a class name or a type defined using Moose's type definition features. (Refer to Moose::Util::TypeConstraints for information on how to define a new type, and how to retrieve type meta-data).</dd> 
<dt><i>coerce =&gt; (1|0)</i></dt> 
<dd>This will attempt to use coercion with the supplied type constraint to change the value passed into any accessors or constructors. You <b>must</b> supply a type constraint, and that type constraint <b>must</b> define a coercion. See Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion for an example.</dd> 
<dt><i>does =&gt; </i><i>$role_name</i></dt> 
<dd>This will accept the name of a role which the value stored in this attribute is expected to have consumed.</dd> 
<dt><i>required =&gt; (1|0)</i></dt> 
<dd>This marks the attribute as being required. This means a value must be supplied during class construction, <i>or</i> the attribute must be lazy and have either a default or a builder. Note that &quot;required&quot; does not say anything about the attribute's value, which can be &quot;undef&quot;.</dd> 
<dt><i>weak_ref =&gt; (1|0)</i></dt> 
<dd>This will tell the class to store the value of this attribute as a weakened reference. If an attribute is a weakened reference, it <b>cannot</b> also be coerced. Note that when a weak ref expires, the attribute's value becomes undefined, and is still considered to be set for purposes of predicate, default, etc.</dd> 
<dt><i>lazy =&gt; (1|0)</i></dt> 
<dd>This will tell the class to not create this slot until absolutely necessary. If an attribute is marked as lazy it <b>must</b> have a default or builder supplied.</dd> 
<dt><i>trigger =&gt; </i><i>$code</i></dt> 
<dd>The <i>trigger</i> option is a CODE reference which will be called after the value of the attribute is set. The CODE ref is passed the instance itself, the updated value, and the original value if the attribute was already set. <p>You <b>can</b> have a trigger on a read-only attribute.</p> <p><b>NOTE:</b> Triggers will only fire when you <b>assign</b> to the attribute, either in the constructor, or using the writer. Default and built values will <b>not</b> cause the trigger to be fired.</p> </dd> 
<dt><i>handles =&gt; ARRAY | HASH | REGEXP | ROLE | ROLETYPE | DUCKTYPE | CODE</i></dt> 
<dd>The <i>handles</i> option provides Moose classes with automated delegation features. This is a pretty complex and powerful option. It accepts many different option formats, each with its own benefits and drawbacks. <p><b>NOTE:</b> The class being delegated to does not need to be a Moose based class, which is why this feature is especially useful when wrapping non-Moose classes.</p> <p>All <i>handles</i> option formats share the following traits:</p> <p>You cannot override a locally defined method with a delegated method; an exception will be thrown if you try. That is to say, if you define &quot;foo&quot; in your class, you cannot override it with a delegated &quot;foo&quot;. This is almost never something you would want to do, and if it is, you should do it by hand and not use Moose.</p> <p>You cannot override any of the methods found in Moose::Object, or the &quot;BUILD&quot; and &quot;DEMOLISH&quot; methods. These will not throw an exception, but will silently move on to the next method in the list. My reasoning for this is that you would almost never want to do this, since it usually breaks your class. As with overriding locally defined methods, if you do want to do this, you should do it manually, not with Moose.</p> <p>You do not <i>need</i> to have a reader (or accessor) for the attribute in order to delegate to it. Moose will create a means of accessing the value for you, however this will be several times <b>less</b> efficient then if you had given the attribute a reader (or accessor) to use.</p> <p>Below is the documentation for each option format:</p> </dd>
</dl> <dl> 
<dt>&quot;ARRAY&quot;</dt> 
<dd>This is the most common usage for <i>handles</i>. You basically pass a list of method names to be delegated, and Moose will install a delegation method for each one.</dd> 
<dt>&quot;HASH&quot;</dt> 
<dd>This is the second most common usage for <i>handles</i>. Instead of a list of method names, you pass a HASH ref where each key is the method name you want installed locally, and its value is the name of the original method in the class being delegated to. <p>This can be very useful for recursive classes like trees. Here is a quick example (soon to be expanded into a Moose::Cookbook recipe):</p>  <pre>  package Tree;
  use Moose;
  has 'node' =&gt; (is =&gt; 'rw', isa =&gt; 'Any');
  has 'children' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'ArrayRef',
      default =&gt; sub { [] }
  );
  has 'parent' =&gt; (
      is          =&gt; 'rw',
      isa         =&gt; 'Tree',
      weak_ref    =&gt; 1,
      handles     =&gt; {
          parent_node =&gt; 'node',
          siblings    =&gt; 'children',
      }
  );
    </pre> <p>In this example, the Tree package gets &quot;parent_node&quot; and &quot;siblings&quot; methods, which delegate to the &quot;node&quot; and &quot;children&quot; methods (respectively) of the Tree instance stored in the &quot;parent&quot; slot.</p> <p>You may also use an array reference to curry arguments to the original method.</p>  <pre>  has 'thing' =&gt; (
      ...
      handles =&gt; { set_foo =&gt; [ set =&gt; 'foo' ] },
  );
  # $self-&gt;set_foo(...) calls $self-&gt;thing-&gt;set('foo', ...)
    </pre> <p>The first element of the array reference is the original method name, and the rest is a list of curried arguments.</p> </dd> 
<dt>&quot;REGEXP&quot;</dt> 
<dd>The regexp option works very similar to the ARRAY option, except that it builds the list of methods for you. It starts by collecting all possible methods of the class being delegated to, then filters that list using the regexp supplied here. <p><b>NOTE:</b> An <i>isa</i> option is required when using the regexp option format. This is so that we can determine (at compile time) the method list from the class. Without an <i>isa</i> this is just not possible.</p> </dd> 
<dt>&quot;ROLE&quot; or &quot;ROLETYPE&quot;</dt> 
<dd>With the role option, you specify the name of a role or a role type whose &quot;interface&quot; then becomes the list of methods to handle. The &quot;interface&quot; can be defined as; the methods of the role and any required methods of the role. It should be noted that this does <b>not</b> include any method modifiers or generated attribute methods (which is consistent with role composition).</dd> 
<dt>&quot;DUCKTYPE&quot;</dt> 
<dd>With the duck type option, you pass a duck type object whose &quot;interface&quot; then becomes the list of methods to handle. The &quot;interface&quot; can be defined as the list of methods passed to &quot;duck_type&quot; to create a duck type object. For more information on &quot;duck_type&quot; please check Moose::Util::TypeConstraints.</dd> 
<dt>&quot;CODE&quot;</dt> 
<dd>This is the option to use when you really want to do something funky. You should only use it if you really know what you are doing, as it involves manual metaclass twiddling. <p>This takes a code reference, which should expect two arguments. The first is the attribute meta-object this <i>handles</i> is attached to. The second is the metaclass of the class being delegated to. It expects you to return a hash (not a HASH ref) of the methods you want mapped.</p> </dd>
</dl> 
<dl> 
<dt><i>traits =&gt; [ </i><i>@role_names</i><i> ]</i></dt> 
<dd>This tells Moose to take the list of @role_names and apply them to the attribute meta-object. Custom attribute metaclass traits are useful for extending the capabilities of the <i>has</i> keyword: they are the simplest way to extend the MOP, but they are still a fairly advanced topic and too much to cover here. <p>See &quot;Metaclass and Trait Name Resolution&quot; for details on how a trait name is resolved to a role name.</p> <p>Also see Moose::Cookbook::Meta::Labeled_AttributeTrait for a metaclass trait example.</p> </dd> 
<dt><i>builder</i> =&gt; Str</dt> 
<dd>The value of this key is the name of the method that will be called to obtain the value used to initialize the attribute. See the builder option docs in Class::MOP::Attribute and/or Moose::Cookbook::Basics::BinaryTree_BuilderAndLazyBuild for more information.</dd> 
<dt><i>default</i> =&gt; SCALAR | CODE</dt> 
<dd>The value of this key is the default value which will initialize the attribute. <p>NOTE: If the value is a simple scalar (string or number), then it can be just passed as is. However, if you wish to initialize it with a HASH or ARRAY ref, then you need to wrap that inside a CODE reference. See the default option docs in Class::MOP::Attribute for more information.</p> </dd> 
<dt><i>clearer</i> =&gt; Str</dt> 
<dd>Creates a method allowing you to clear the value. See the clearer option docs in Class::MOP::Attribute for more information.</dd> 
<dt><i>predicate</i> =&gt; Str</dt> 
<dd>Creates a method to perform a basic test to see if a value has been set in the attribute. See the predicate option docs in Class::MOP::Attribute for more information. <p>Note that the predicate will return true even for a &quot;weak_ref&quot; attribute whose value has expired.</p> </dd> 
<dt><i>documentation</i> =&gt; $string</dt> 
<dd>An arbitrary string that can be retrieved later by calling &quot;$attr-&gt;documentation&quot;.</dd>
</dl> <h3>has +$name =&gt; %options</h3>
<p>This is variation on the normal attribute creator &quot;has&quot; which allows you to clone and extend an attribute from a superclass or from a role. Here is an example of the superclass usage:</p>

<pre>  package Foo;
  use Moose;
  has 'message' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'Str',
      default =&gt; 'Hello, I am a Foo'
  );
  package My::Foo;
  use Moose;
  extends 'Foo';
  has '+message' =&gt; (default =&gt; 'Hello I am My::Foo');
</pre>
<p>What is happening here is that <b>My::Foo</b> is cloning the &quot;message&quot; attribute from its parent class <b>Foo</b>, retaining the &quot;is =&gt; 'rw'&quot; and isa =&gt; 'Str' characteristics, but changing the value in &quot;default&quot;.</p>
<p>Here is another example, but within the context of a role:</p>

<pre>  package Foo::Role;
  use Moose::Role;
  has 'message' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'Str',
      default =&gt; 'Hello, I am a Foo'
  );
  package My::Foo;
  use Moose;
  with 'Foo::Role';
  has '+message' =&gt; (default =&gt; 'Hello I am My::Foo');
</pre>
<p>In this case, we are basically taking the attribute which the role supplied and altering it within the bounds of this feature.</p>
<p>Note that you can only extend an attribute from either a superclass or a role, you cannot extend an attribute in a role that composes over an attribute from another role.</p>
<p>Aside from where the attributes come from (one from superclass, the other from a role), this feature works exactly the same. This feature is restricted somewhat, so as to try and force at least <i>some</i> sanity into it. Most options work the same, but there are some exceptions:</p>
<dl> 
<dt><i>reader</i></dt> 
 
<dt><i>writer</i></dt> 
 
<dt><i>accessor</i></dt> 
 
<dt><i>clearer</i></dt> 
 
<dt><i>predicate</i></dt> 
<dd>These options can be added, but cannot override a superclass definition.</dd> 
<dt><i>traits</i></dt> 
<dd>You are allowed to <b>add</b> additional traits to the &quot;traits&quot; definition. These traits will be composed into the attribute, but preexisting traits <b>are not</b> overridden, or removed.</dd>
</dl> <h3>before $name|@names|\@names|qr/.../ =&gt; sub { ... }</h3> <h3>after $name|@names|\@names|qr/.../ =&gt; sub { ... }</h3> <h3>around $name|@names|\@names|qr/.../ =&gt; sub { ... }</h3>
<p>These three items are syntactic sugar for the before, after, and around method modifier features that Class::MOP provides. More information on these may be found in Moose::Manual::MethodModifiers and the Class::MOP::Class documentation.</p> <h3>override ($name, &amp;sub)</h3>
<p>An &quot;override&quot; method is a way of explicitly saying &quot;I am overriding this method from my superclass&quot;. You can call &quot;super&quot; within this method, and it will work as expected. The same thing <i>can</i> be accomplished with a normal method call and the &quot;SUPER::&quot; pseudo-package; it is really your choice.</p> <h3>super</h3>
<p>The keyword &quot;super&quot; is a no-op when called outside of an &quot;override&quot; method. In the context of an &quot;override&quot; method, it will call the next most appropriate superclass method with the same arguments as the original method.</p> <h3>augment ($name, &amp;sub)</h3>
<p>An &quot;augment&quot; method, is a way of explicitly saying &quot;I am augmenting this method from my superclass&quot;. Once again, the details of how &quot;inner&quot; and &quot;augment&quot; work is best described in the Moose::Cookbook::Basics::Document_AugmentAndInner.</p> <h3>inner</h3>
<p>The keyword &quot;inner&quot;, much like &quot;super&quot;, is a no-op outside of the context of an &quot;augment&quot; method. You can think of &quot;inner&quot; as being the inverse of &quot;super&quot;; the details of how &quot;inner&quot; and &quot;augment&quot; work is best described in the Moose::Cookbook::Basics::Document_AugmentAndInner.</p> <h3>blessed</h3>
<p>This is the &quot;Scalar::Util::blessed&quot; function. It is highly recommended that this is used instead of &quot;ref&quot; anywhere you need to test for an object's class name.</p> <h3>confess</h3>
<p>This is the &quot;Carp::confess&quot; function, and exported here for historical reasons.</p> <h2>METACLASS</h2>
<p>When you use Moose, you can specify traits which will be applied to your metaclass:</p>

<pre>    use Moose -traits =&gt; 'My::Trait';
</pre>
<p>This is very similar to the attribute traits feature. When you do this, your class's &quot;meta&quot; object will have the specified traits applied to it.</p> <h3>Metaclass and Trait Name Resolution</h3>
<p>By default, when given a trait name, Moose simply tries to load a class of the same name. If such a class does not exist, it then looks for a class matching <b>Moose::Meta::$type::Custom::Trait::$trait_name</b>. The $type variable here will be one of <b>Attribute</b> or <b>Class</b>, depending on what the trait is being applied to.</p>
<p>If a class with this long name exists, Moose checks to see if it has the method &quot;register_implementation&quot;. This method is expected to return the <i>real</i> class name of the trait. If there is no &quot;register_implementation&quot; method, it will fall back to using <b>Moose::Meta::$type::Custom::Trait::$trait</b> as the trait name.</p>
<p>The lookup method for metaclasses is the same, except that it looks for a class matching <b>Moose::Meta::$type::Custom::$metaclass_name</b>.</p>
<p>If all this is confusing, take a look at Moose::Cookbook::Meta::Labeled_AttributeTrait, which demonstrates how to create an attribute trait.</p> <h2>UNIMPORTING FUNCTIONS</h2> <h3><b>unimport</b></h3>
<p>Moose offers a way to remove the keywords it exports, through the &quot;unimport&quot; method. You simply have to say &quot;no Moose&quot; at the bottom of your code for this to work. Here is an example:</p>

<pre>    package Person;
    use Moose;
    has 'first_name' =&gt; (is =&gt; 'rw', isa =&gt; 'Str');
    has 'last_name'  =&gt; (is =&gt; 'rw', isa =&gt; 'Str');
    sub full_name {
        my $self = shift;
        $self-&gt;first_name . ' ' . $self-&gt;last_name
    }
    no Moose; # keywords are removed from the Person package
</pre> <h2>EXTENDING AND EMBEDDING MOOSE</h2>
<p>To learn more about extending Moose, we recommend checking out the &quot;Extending&quot; recipes in the Moose::Cookbook, starting with Moose::Cookbook::Extending::ExtensionOverview, which provides an overview of all the different ways you might extend Moose. Moose::Exporter and Moose::Util::MetaRole are the modules which provide the majority of the extension functionality, so reading their documentation should also be helpful.</p> <h3>The MooseX:: namespace</h3>
<p>Generally if you're writing an extension <i>for</i> Moose itself you'll want to put your extension in the &quot;MooseX::&quot; namespace. This namespace is specifically for extensions that make Moose better or different in some fundamental way. It is traditionally <b>not</b> for a package that just happens to use Moose. This namespace follows from the examples of the &quot;LWPx::&quot; and &quot;DBIx::&quot; namespaces that perform the same function for &quot;LWP&quot; and &quot;DBI&quot; respectively.</p> <h2>METACLASS COMPATIBILITY AND MOOSE</h2>
<p>Metaclass compatibility is a thorny subject. You should start by reading the &quot;About Metaclass compatibility&quot; section in the Class::MOP docs.</p>
<p>Moose will attempt to resolve a few cases of metaclass incompatibility when you set the superclasses for a class, in addition to the cases that Class::MOP handles.</p>
<p>Moose tries to determine if the metaclasses only &quot;differ by roles&quot;. This means that the parent and child's metaclass share a common ancestor in their respective hierarchies, and that the subclasses under the common ancestor are only different because of role applications. This case is actually fairly common when you mix and match various &quot;MooseX::*&quot; modules, many of which apply roles to the metaclass.</p>
<p>If the parent and child do differ by roles, Moose replaces the metaclass in the child with a newly created metaclass. This metaclass is a subclass of the parent's metaclass which does all of the roles that the child's metaclass did before being replaced. Effectively, this means the new metaclass does all of the roles done by both the parent's and child's original metaclasses.</p>
<p>Ultimately, this is all transparent to you except in the case of an unresolvable conflict.</p> <h2>CAVEATS</h2>
<p>It should be noted that &quot;super&quot; and &quot;inner&quot; <b>cannot</b> be used in the same method. However, they may be combined within the same class hierarchy; see <i>t/basics/override_augment_inner_super.t</i> for an example.</p>
<p>The reason for this is that &quot;super&quot; is only valid within a method with the &quot;override&quot; modifier, and &quot;inner&quot; will never be valid within an &quot;override&quot; method. In fact, &quot;augment&quot; will skip over any &quot;override&quot; methods when searching for its appropriate &quot;inner&quot;.</p>
<p>This might seem like a restriction, but I am of the opinion that keeping these two features separate (yet interoperable) actually makes them easy to use, since their behavior is then easier to predict. Time will tell whether I am right or not (UPDATE: so far so good).</p> <h2>GETTING HELP</h2>
<p>We offer both a mailing list and a very active IRC channel.</p>
<p>The mailing list is &lt;mailto:moose@perl.org&gt;. You must be subscribed to send a message. To subscribe, send an empty message to &lt;mailto:moose-subscribe@perl.org&gt;</p>
<p>You can also visit us at &quot;#moose&quot; on &lt;irc://irc.perl.org/#moose&gt; This channel is quite active, and questions at all levels (on Moose-related topics ;) are welcome.</p> <h2>WHAT DOES MOOSE STAND FOR?</h2>
<p>Moose doesn't stand for one thing in particular, however, if you want, here are a few of our favorites. Feel free to contribute more!</p>
<ul> <li>Make Other Object Systems Envious</li> <li>Makes Object Orientation So Easy</li> <li>Makes Object Orientation Spiffy- Er (sorry ingy)</li> <li>Most Other Object Systems Emasculate</li> <li>Moose Often Ovulate Sorta Early</li> <li>Moose Offers Often Super Extensions</li> <li>Meta Object Obligates Salivary Excitation</li> <li>Meta Object Orientation Syntax Extensions</li> <li>Moo, Only Overengineered, Slow, and Execrable (blame rjbs!)</li> <li>Massive Object-Oriented Stacktrace Emitter</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>I blame Sam Vilain for introducing me to the insanity that is meta-models.</dt> 
 
<dt>I blame Audrey Tang for then encouraging my meta-model habit in #perl6.</dt> 
 
<dt>Without Yuval &quot;nothingmuch&quot; Kogman this module would not be possible, and it certainly wouldn't have this name ;P</dt> 
 
<dt>The basis of the TypeContraints module was Rob Kinyon's idea originally, I just ran with it.</dt> 
 
<dt>Thanks to mst &amp; chansen and the whole #moose posse for all the early ideas/feature-requests/encouragement/bug-finding.</dt> 
 
<dt>Thanks to David &quot;Theory&quot; Wheeler for meta-discussions and spelling fixes.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://moose.perl.org/&gt;</dt> 
<dd>This is the official web home of Moose. It contains links to our public git repository, as well as links to a number of talks and articles on Moose and Moose related technologies.</dd> 
<dt>the Moose manual</dt> 
<dd>This is an introduction to Moose which covers most of the basics.</dd> 
<dt>Modern Perl, by chromatic</dt> 
<dd>This is an introduction to modern Perl programming, which includes a section on Moose. It is available in print and as a free download from &lt;http://onyxneon.com/books/modern_perl/&gt;.</dd> 
<dt>The Moose is flying, a tutorial by Randal Schwartz</dt> 
<dd>Part 1 - &lt;http://www.stonehenge.com/merlyn/LinuxMag/col94.html&gt; <p>Part 2 - &lt;http://www.stonehenge.com/merlyn/LinuxMag/col95.html&gt;</p> </dd> 
<dt>Several Moose extension modules in the &quot;MooseX::&quot; namespace.</dt> 
<dd>See &lt;https://metacpan.org/search?q=MooseX::&gt; for extensions.</dd>
</dl> <h3>Books</h3>
<dl> 
<dt>The Art of the MetaObject Protocol</dt> 
<dd>I mention this in the Class::MOP docs too, as this book was critical in the development of both modules and is highly recommended.</dd>
</dl> <h3>Papers</h3>
<dl> 
<dt>&lt;http://www.cs.utah.edu/plt/publications/oopsla04-gff.pdf&gt;</dt> 
<dd>This paper (suggested by lbr on #moose) was what lead to the implementation of the &quot;super&quot;/&quot;override&quot; and &quot;inner&quot;/&quot;augment&quot; features. If you really want to understand them, I suggest you read this.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception.</p>
<p>Please report any bugs to &quot;bug-moose@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. You can also submit a &quot;TODO&quot; test as a pull request at &lt;https://github.com/moose/Moose&gt;.</p>
<p>You can also discuss feature requests or possible bugs on the Moose mailing list (moose@perl.org) or on IRC at &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>FEATURE REQUESTS</h2>
<p>We are very strict about what features we add to the Moose core, especially the user-visible features. Instead we have made sure that the underlying meta-system of Moose is as extensible as possible so that you can add your own features easily.</p>
<p>That said, occasionally there is a feature needed in the meta-system to support your planned extension, in which case you should either email the mailing list (moose@perl.org) or join us on IRC at &lt;irc://irc.perl.org/#moose&gt; to discuss. The Moose::Manual::Contributing has more detail about how and when you can contribute.</p> <h2>CABAL</h2>
<p>There are only a few people with the rights to release a new version of Moose. The Moose Cabal are the people to go to with questions regarding the wider purview of Moose. They help maintain not just the code but the community as well. See the list below under &quot;AUTHORS&quot;.</p> <h2>CONTRIBUTORS</h2>
<p>Moose is a community project, and as such, involves the work of many, many members of the community beyond just the members in the cabal. In particular:</p>
<p>Dave (autarch) Rolsky wrote most of the documentation in Moose::Manual.</p>
<p>John (jgoulah) Goulah wrote Moose::Cookbook::Snack::Keywords.</p>
<p>Jess (castaway) Robinson wrote Moose::Cookbook::Snack::Types.</p>
<p>Aran (bluefeet) Clary Deltac wrote Moose::Cookbook::Basics::Genome_OverloadingSubtypesAndCoercion.</p>
<p>Anders (Debolaz) Nor Berle contributed Test::Moose and Moose::Util.</p>
<p>Also, the code in Moose::Meta::Attribute::Native is based on code from the MooseX::AttributeHelpers distribution, which had contributions from:</p>
<p>Chris (perigrin) Prather</p>
<p>Cory (gphat) Watson</p>
<p>Evan Carroll</p>
<p>Florian (rafl) Ragwitz</p>
<p>Jason May</p>
<p>Jay Hannah</p>
<p>Jesse (doy) Luehrs</p>
<p>Paul (frodwith) Driver</p>
<p>Robert (rlb3) Boone</p>
<p>Robert Buels</p>
<p>Robert (phaylon) Sedlacek</p>
<p>Shawn (Sartak) Moore</p>
<p>Stevan Little</p>
<p>Tom (dec) Lanyon</p>
<p>Yuval Kogman</p>
<p>Finally, these people also contributed various tests, bug fixes, documentation, and features to the Moose codebase:</p>
<p>Aankhen</p>
<p>Adam (Alias) Kennedy</p>
<p>Christian (chansen) Hansen</p>
<p>Cory (gphat) Watson</p>
<p>Dylan Hardison (doc fixes)</p>
<p>Eric (ewilhelm) Wilhelm</p>
<p>Evan Carroll</p>
<p>Guillermo (groditi) Roditi</p>
<p>Jason May</p>
<p>Jay Hannah</p>
<p>Jonathan (jrockway) Rockway</p>
<p>Matt (mst) Trout</p>
<p>Nathan (kolibrie) Gray</p>
<p>Paul (frodwith) Driver</p>
<p>Piotr (dexter) Roszatycki</p>
<p>Robert Buels</p>
<p>Robert (phaylon) Sedlacek</p>
<p>Robert (rlb3) Boone</p>
<p>Sam (mugwump) Vilain</p>
<p>Scott (konobi) McWhirter</p>
<p>Shlomi (rindolf) Fish</p>
<p>Tom (dec) Lanyon</p>
<p>Wallace (wreis) Reis</p>
<p>... and many other #moose folks</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
