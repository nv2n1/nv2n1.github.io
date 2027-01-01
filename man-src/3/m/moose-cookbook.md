---
title: "Moose::Cookbook(3)"
name: "moose-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook/"
description: "Moose::Cookbook – How to cook a Moose"
---

<p>Moose::Cookbook – How to cook a Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>The Moose cookbook is a series of recipes showing various Moose features. Most recipes present some code demonstrating some feature, and then explain the details of the code.</p>
<p>You should probably read the Moose::Manual first. The manual explains Moose concepts without being too code-heavy.</p> <h2>RECIPES</h2> <h3>Basic Moose</h3>
<p>These recipes will give you a good overview of Moose's capabilities, starting with simple attribute declaration, and moving on to more powerful features like laziness, types, type coercion, method modifiers, and more.</p>
<dl> 
<dt>Moose::Cookbook::Basics::Point_AttributesAndSubclassing</dt> 
<dd>A simple Moose-based class. Demonstrates basic Moose attributes and subclassing.</dd> 
<dt>Moose::Cookbook::Basics::BankAccount_MethodModifiersAndSubclassing</dt> 
<dd>A slightly more complex Moose class. Demonstrates using a method modifier in a subclass.</dd> 
<dt>Moose::Cookbook::Basics::BinaryTree_AttributeFeatures</dt> 
<dd>Demonstrates several attribute features, including types, weak references, predicates (&quot;does this object have a foo?&quot;), defaults, laziness, and triggers.</dd> 
<dt>Moose::Cookbook::Basics::Company_Subtypes</dt> 
<dd>Introduces the creation and use of custom types, a &quot;BUILD&quot; method, and the use of &quot;override&quot; in a subclass. This recipe also shows how to model a set of classes that could be used to model companies, people, employees, etc.</dd> 
<dt>Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion</dt> 
<dd>This recipe covers more subtype creation, including the use of type coercions.</dd> 
<dt>Moose::Cookbook::Basics::Immutable</dt> 
<dd>Making a class immutable greatly increases the speed of accessors and object construction.</dd> 
<dt>Moose::Cookbook::Basics::BinaryTree_BuilderAndLazyBuild - Builder methods and lazy_build</dt> 
<dd>The builder feature provides an inheritable and role-composable way to provide a default attribute value.</dd> 
<dt>Moose::Cookbook::Basics::Genome_OverloadingSubtypesAndCoercion</dt> 
<dd>Demonstrates using operator overloading, coercion, and subtypes to model how eye color is determined during reproduction.</dd> 
<dt>Moose::Cookbook::Basics::Person_BUILDARGSAndBUILD</dt> 
<dd>This recipe demonstrates the use of &quot;BUILDARGS&quot; and &quot;BUILD&quot; to hook into object construction.</dd> 
<dt>Moose::Cookbook::Basics::DateTime_ExtendingNonMooseParent</dt> 
<dd>In this recipe, we make a Moose-based subclass of DateTime, a module which does not use Moose itself.</dd> 
<dt>Moose::Cookbook::Basics::Document_AugmentAndInner</dt> 
<dd>Demonstrates the use of &quot;augment&quot; method modifiers, a way of turning the usual method overriding style &quot;inside-out&quot;.</dd>
</dl> <h3>Moose Roles</h3>
<p>These recipes will show you how to use Moose roles.</p>
<dl> 
<dt>Moose::Cookbook::Roles::Comparable_CodeReuse</dt> 
<dd>Demonstrates roles, which are also sometimes known as traits or mix-ins. Roles provide a method of code re-use which is orthogonal to subclassing.</dd> 
<dt>Moose::Cookbook::Roles::Restartable_AdvancedComposition</dt> 
<dd>Sometimes you just want to include part of a role in your class. Sometimes you want the whole role but one of its methods conflicts with one in your class. With method exclusion and aliasing, you can work around these problems.</dd> 
<dt>Moose::Cookbook::Roles::ApplicationToInstance</dt> 
<dd>In this recipe, we apply a role to an existing object instance.</dd>
</dl> <h3>Meta Moose</h3>
<p>These recipes show you how to write your own meta classes, which lets you extend the object system provided by Moose.</p>
<dl> 
<dt>Moose::Cookbook::Meta::WhyMeta</dt> 
<dd>If you're wondering what all this &quot;meta&quot; stuff is, and why you should care about it, read this &quot;recipe&quot;.</dd> 
<dt>Moose::Cookbook::Meta::Labeled_AttributeTrait</dt> 
<dd>Extending Moose's attribute metaclass is a great way to add functionality. However, attributes can only have one metaclass. Applying roles to the attribute metaclass lets you provide composable attribute functionality.</dd> 
<dt>Moose::Cookbook::Meta::Table_MetaclassTrait</dt> 
<dd>This recipe takes the class metaclass we saw in the previous recipe and reimplements it as a metaclass trait.</dd> 
<dt>Moose::Cookbook::Meta::PrivateOrPublic_MethodMetaclass</dt> 
<dd>This recipe shows a custom method metaclass that implements making a method private.</dd> 
<dt>Moose::Cookbook::Meta::GlobRef_InstanceMetaclass</dt> 
<dd>This recipe shows an example of how you create your own meta-instance class. The meta-instance determines the internal structure of object instances and provide access to attribute slots. <p>In this particular instance, we use a blessed glob reference as the instance instead of a blessed hash reference.</p> </dd> 
<dt>Hooking into immutabilization (TODO)</dt> 
<dd>Moose has a feature known as &quot;immutabilization&quot;. By calling &quot;__PACKAGE__-&gt;meta()-&gt;make_immutable()&quot; after defining your class (attributes, roles, etc), you tell Moose to optimize things like object creation, attribute access, and so on. <p>If you are creating your own metaclasses, you may need to hook into the immutabilization system. This cuts across a number of spots, including the metaclass class, meta method classes, and possibly the meta-instance class as well.</p> <p>This recipe shows you how to write extensions which immutabilize properly.</p> </dd>
</dl> <h3>Extending Moose</h3>
<p>These recipes cover some more ways to extend Moose, and will be useful if you plan to write your own &quot;MooseX&quot; module.</p>
<dl> 
<dt>Moose::Cookbook::Extending::ExtensionOverview</dt> 
<dd>There are quite a few ways to extend Moose. This recipe provides an overview of each method, and provides recommendations for when each is appropriate.</dd> 
<dt>Moose::Cookbook::Extending::Debugging_BaseClassRole</dt> 
<dd>Many base object class extensions can be implemented as roles. This example shows how to provide a base object class debugging role that is applied to any class that uses a notional &quot;MooseX::Debugging&quot; module.</dd> 
<dt>Moose::Cookbook::Extending::Mooseish_MooseSugar</dt> 
<dd>This recipe shows how to provide a replacement for &quot;Moose.pm&quot;. You may want to do this as part of the API for a &quot;MooseX&quot; module, especially if you want to default to a new metaclass class or base object class.</dd>
</dl> <h2>SNACKS</h2>
<dl> 
<dt>Moose::Cookbook::Snack::Keywords</dt> 
 
<dt>Moose::Cookbook::Snack::Types</dt> 

</dl> <h2>Legacy Recipes</h2>
<p>These cover topics that are no longer considered best practice. We've kept them in case in you encounter these usages in the wild.</p>
<dl> 
<dt>Moose::Cookbook::Legacy::Labeled_AttributeMetaclass</dt> 
 
<dt>Moose::Cookbook::Legacy::Table_ClassMetaclass</dt> 
 
<dt>Moose::Cookbook::Legacy::Debugging_BaseClassReplacement</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://www.gsph.com/index.php?Lang=En&amp;ID=291&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
