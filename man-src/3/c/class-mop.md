---
title: "Class::MOP(3)"
name: "class-mop"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop/"
description: "Class::MOP – A Meta Object Protocol for Perl 5"
---

<p>Class::MOP – A Meta Object Protocol for Perl 5</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This module is a fully functioning meta object protocol for the Perl 5 object system. It makes no attempt to change the behavior or characteristics of the Perl 5 object system, only to create a protocol for its manipulation and introspection.</p>
<p>That said, it does attempt to create the tools for building a rich set of extensions to the Perl 5 object system. Every attempt has been made to abide by the spirit of the Perl 5 object system that we all know and love.</p>
<p>This documentation is sparse on conceptual details. We suggest looking at the items listed in the &quot;SEE ALSO&quot; section for more information. In particular the book &quot;The Art of the Meta Object Protocol&quot; was very influential in the development of this system.</p> <h3>What is a Meta Object Protocol?</h3>
<p>A meta object protocol is an API to an object system.</p>
<p>To be more specific, it abstracts the components of an object system (classes, object, methods, object attributes, etc.). These abstractions can then be used to inspect and manipulate the object system which they describe.</p>
<p>It can be said that there are two MOPs for any object system; the implicit MOP and the explicit MOP. The implicit MOP handles things like method dispatch or inheritance, which happen automatically as part of how the object system works. The explicit MOP typically handles the introspection/reflection features of the object system.</p>
<p>All object systems have implicit MOPs. Without one, they would not work. Explicit MOPs are much less common, and depending on the language can vary from restrictive (Reflection in Java or C#) to wide open (CLOS is a perfect example).</p> <h3>Yet Another Class Builder! Why?</h3>
<p>This is <b>not</b> a class builder so much as a <i>class builder</i> <i></i><b><i>builder</i></b>. The intent is that an end user will not use this module directly, but instead this module is used by module authors to build extensions and features onto the Perl 5 object system.</p>
<p>This system is used by Moose, which supplies a powerful class builder system built entirely on top of &quot;Class::MOP&quot;.</p> <h3>Who is this module for?</h3>
<p>This module is for anyone who has ever created or wanted to create a module for the Class:: namespace. The tools which this module provides make doing complex Perl 5 wizardry simpler, by removing such barriers as the need to hack symbol tables, or understand the fine details of method dispatch.</p> <h3>What changes do I have to make to use this module?</h3>
<p>This module was designed to be as unobtrusive as possible. Many of its features are accessible without <b>any</b> change to your existing code. It is meant to be a complement to your existing code and not an intrusion on your code base. Unlike many other <b>Class::</b> modules, this module <b>does not</b> require you subclass it, or even that you &quot;use&quot; it in within your module's package.</p>
<p>The only features which require additions to your code are the attribute handling and instance construction features, and these are both completely optional features. The only reason for this is because Perl 5's object system does not actually have these features built in. More information about this feature can be found below.</p> <h3>About Performance</h3>
<p>It is a common misconception that explicit MOPs are a performance hit. This is not a universal truth, it is a side-effect of some specific implementations. For instance, using Java reflection is slow because the JVM cannot take advantage of any compiler optimizations, and the JVM has to deal with much more runtime type information as well.</p>
<p>Reflection in C# is marginally better as it was designed into the language and runtime (the CLR). In contrast, CLOS (the Common Lisp Object System) was built to support an explicit MOP, and so performance is tuned for it.</p>
<p>This library in particular does its absolute best to avoid putting <b>any</b> drain at all upon your code's performance. In fact, by itself it does nothing to affect your existing code. So you only pay for what you actually use.</p> <h3>About Metaclass compatibility</h3>
<p>This module makes sure that all metaclasses created are both upwards and downwards compatible. The topic of metaclass compatibility is highly esoteric and is something only encountered when doing deep and involved metaclass hacking. There are two basic kinds of metaclass incompatibility; upwards and downwards.</p>
<p>Upwards metaclass compatibility means that the metaclass of a given class is either the same as (or a subclass of) all of the metaclasses of the class's ancestors.</p>
<p>Downward metaclass compatibility means that the metaclasses of a given class's ancestors are all the same as (or a subclass of) that class's metaclass.</p>
<p>Here is a diagram showing a set of two classes (&quot;A&quot; and &quot;B&quot;) and two metaclasses (&quot;Meta::A&quot; and &quot;Meta::B&quot;) which have correct metaclass compatibility both upwards and downwards.</p>

<pre>    +---------+     +---------+
    | Meta::A |&lt;----| Meta::B |      &lt;....... (instance of  )
    +---------+     +---------+      &lt;------- (inherits from)
         ^               ^
         :               :
    +---------+     +---------+
    |    A    |&lt;----|    B    |
    +---------+     +---------+
</pre>
<p>In actuality, <i>all</i> of a class's metaclasses must be compatible, not just the class metaclass. That includes the instance, attribute, and method metaclasses, as well as the constructor and destructor classes.</p>
<p>&quot;Class::MOP&quot; will attempt to fix some simple types of incompatibilities. If all the metaclasses for the parent class are <i>subclasses</i> of the child's metaclasses then we can simply replace the child's metaclasses with the parent's. In addition, if the child is missing a metaclass that the parent has, we can also just make the child use the parent's metaclass.</p>
<p>As I said this is a highly esoteric topic and one you will only run into if you do a lot of subclassing of Class::MOP::Class. If you are interested in why this is an issue see the paper <i>Uniform and</i> <i>safe metaclass composition</i> linked to in the &quot;SEE ALSO&quot; section of this document.</p> <h3>Using custom metaclasses</h3>
<p>Always use the metaclass pragma when using a custom metaclass, this will ensure the proper initialization order and not accidentally create an incorrect type of metaclass for you. This is a very rare problem, and one which can only occur if you are doing deep metaclass programming. So in other words, don't worry about it.</p>
<p>Note that if you're using Moose we encourage you to <i>not</i> use the metaclass pragma, and instead use Moose::Util::MetaRole to apply roles to a class's metaclasses. This topic is covered at length in various Moose::Cookbook recipes.</p> <h2>PROTOCOLS</h2>
<p>The meta-object protocol is divided into 4 main sub-protocols:</p> <h3>The Class protocol</h3>
<p>This provides a means of manipulating and introspecting a Perl 5 class. It handles symbol table hacking for you, and provides a rich set of methods that go beyond simple package introspection.</p>
<p>See Class::MOP::Class for more details.</p> <h3>The Attribute protocol</h3>
<p>This provides a consistent representation for an attribute of a Perl 5 class. Since there are so many ways to create and handle attributes in Perl 5 OO, the Attribute protocol provide as much of a unified approach as possible. Of course, you are always free to extend this protocol by subclassing the appropriate classes.</p>
<p>See Class::MOP::Attribute for more details.</p> <h3>The Method protocol</h3>
<p>This provides a means of manipulating and introspecting methods in the Perl 5 object system. As with attributes, there are many ways to approach this topic, so we try to keep it pretty basic, while still making it possible to extend the system in many ways.</p>
<p>See Class::MOP::Method for more details.</p> <h3>The Instance protocol</h3>
<p>This provides a layer of abstraction for creating object instances. Since the other layers use this protocol, it is relatively easy to change the type of your instances from the default hash reference to some other type of reference. Several examples are provided in the <i>examples/</i> directory included in this distribution.</p>
<p>See Class::MOP::Instance for more details.</p> <h2>FUNCTIONS</h2>
<p>Note that this module does not export any constants or functions.</p> <h3>Utility functions</h3>
<p>Note that these are all called as <b>functions, not methods</b>.</p>
<p><i>Class::MOP::get_code_info($code)</i></p>
<p>This function returns two values, the name of the package the $code is from and the name of the $code itself. This is used by several elements of the MOP to determine where a given $code reference is from.</p>
<p><i>Class::MOP::class_of($instance_or_class_name)</i></p>
<p>This will return the metaclass of the given instance or class name. If the class lacks a metaclass, no metaclass will be initialized, and &quot;undef&quot; will be returned.</p>
<p>You should almost certainly be using &quot;Moose::Util::find_meta&quot; instead.</p> <h3>Metaclass cache functions</h3>
<p>&quot;Class::MOP&quot; holds a cache of metaclasses. The following are functions (<b>not methods</b>) which can be used to access that cache. It is not recommended that you mess with these. Bad things could happen, but if you are brave and willing to risk it: go for it!</p>
<p><i>Class::MOP::get_all_metaclasses</i></p>
<p>This will return a hash of all the metaclass instances that have been cached by Class::MOP::Class, keyed by the package name.</p>
<p><i>Class::MOP::get_all_metaclass_instances</i></p>
<p>This will return a list of all the metaclass instances that have been cached by Class::MOP::Class.</p>
<p><i>Class::MOP::get_all_metaclass_names</i></p>
<p>This will return a list of all the metaclass names that have been cached by Class::MOP::Class.</p>
<p><i>Class::MOP::get_metaclass_by_name($name)</i></p>
<p>This will return a cached Class::MOP::Class instance, or nothing if no metaclass exists with that $name.</p>
<p><i>Class::MOP::store_metaclass_by_name($name, </i><i>$meta</i><i>)</i></p>
<p>This will store a metaclass in the cache at the supplied $key.</p>
<p><i>Class::MOP::weaken_metaclass($name)</i></p>
<p>In rare cases (e.g. anonymous metaclasses) it is desirable to store a weakened reference in the metaclass cache. This function will weaken the reference to the metaclass stored in $name.</p>
<p><i>Class::MOP::metaclass_is_weak($name)</i></p>
<p>Returns true if the metaclass for $name has been weakened (via &quot;weaken_metaclass&quot;).</p>
<p><i>Class::MOP::does_metaclass_exist($name)</i></p>
<p>This will return true of there exists a metaclass stored in the $name key, and return false otherwise.</p>
<p><i>Class::MOP::remove_metaclass_by_name($name)</i></p>
<p>This will remove the metaclass stored in the $name key.</p>
<p>Some utility functions (such as &quot;Class::MOP::load_class&quot;) that were previously defined in &quot;Class::MOP&quot; regarding loading of classes have been extracted to Class::Load. Please see Class::Load for documentation.</p> <h2>SEE ALSO</h2> <h3>Books</h3>
<p>There are very few books out on Meta Object Protocols and Metaclasses because it is such an esoteric topic. The following books are really the only ones I have found. If you know of any more, <b><i>please</i></b><b></b> email me and let me know, I would love to hear about them.</p>
<dl> 
<dt><i>The Art of the Meta Object Protocol</i></dt> 
 
<dt><i>Advances in Object-Oriented Metalevel Architecture and Reflection</i></dt> 
 
<dt><i>Putting MetaClasses to Work</i></dt> 
 
<dt><i>Smalltalk: The Language</i></dt> 

</dl> <h3>Papers</h3>
<dl> 
<dt>&quot;Uniform and safe metaclass composition&quot;</dt> 
<dd>An excellent paper by the people who brought us the original Traits paper. This paper is on how Traits can be used to do safe metaclass composition, and offers an excellent introduction section which delves into the topic of metaclass compatibility. <p>&lt;http://scg.unibe.ch/archive/papers/Duca05ySafeMetaclassTrait.pdf&gt;</p> </dd> 
<dt>&quot;Safe Metaclass Programming&quot;</dt> 
<dd>This paper seems to precede the above paper, and propose a mix-in based approach as opposed to the Traits based approach. Both papers have similar information on the metaclass compatibility problem space. <p>&lt;http://citeseer.ist.psu.edu/37617.html&gt;</p> </dd>
</dl> <h3>Prior Art</h3>
<dl> 
<dt>The Perl 6 MetaModel work in the Pugs project</dt> 

</dl> <dl> 
<dt>&lt;http://github.com/perl6/p5-modules/tree/master/Perl6-ObjectSpace/&gt;</dt> 

</dl>  <h3>Articles</h3>
<dl> 
<dt>CPAN Module Review of Class::MOP</dt> 
<dd>&lt;http://www.oreillynet.com/onlamp/blog/2006/06/cpan_module_review_classmop.html&gt;</dd>
</dl> <h2>SIMILAR MODULES</h2>
<p>As I have said above, this module is a class-builder-builder, so it is not the same thing as modules like Class::Accessor and Class::MethodMaker. That being said there are very few modules on CPAN with similar goals to this module. The one I have found which is most like this module is Class::Meta, although its philosophy and the MOP it creates are very different from this modules.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception.</p>
<p>Please report any bugs to &quot;bug-class-mop@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p>
<p>You can also discuss feature requests or possible bugs on the Moose mailing list (moose@perl.org) or on IRC at &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Rob Kinyon</dt> 
<dd>Thanks to Rob for actually getting the development of this module kick-started.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
