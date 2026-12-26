---

title: "perlootut(1)"
name: "perlootut"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlootut/"
description: "perlootut – Object-Oriented Programming in Perl Tutorial"
---

<p>perlootut – Object-Oriented Programming in Perl Tutorial</p> <h2>DATE</h2>
<p>This document was created in February, 2011, and the last major revision was in February, 2013.</p>
<p>If you are reading this in the future then it's possible that the state of the art has changed. We recommend you start by reading the perlootut document in the latest stable release of Perl, rather than this version.</p> <h2>DESCRIPTION</h2>
<p>This document provides an introduction to object-oriented programming in Perl. It begins with a brief overview of the concepts behind object oriented design. Then it introduces several different OO systems from CPAN &lt;https://www.cpan.org&gt; which build on top of what Perl provides.</p>
<p>By default, Perl's built-in OO system is very minimal, leaving you to do most of the work. This minimalism made a lot of sense in 1994, but in the years since Perl 5.0 we've seen a number of common patterns emerge in Perl OO. Fortunately, Perl's flexibility has allowed a rich ecosystem of Perl OO systems to flourish.</p>
<p>If you want to know how Perl OO works under the hood, the perlobj document explains the nitty gritty details.</p>
<p>This document assumes that you already understand the basics of Perl syntax, variable types, operators, and subroutine calls. If you don't understand these concepts yet, please read perlintro first. You should also read the perlsyn, perlop, and perlsub documents.</p> <h2>OBJECT-ORIENTED FUNDAMENTALS</h2>
<p>Most object systems share a number of common concepts. You've probably heard terms like &quot;class&quot;, &quot;object, &quot;method&quot;, and &quot;attribute&quot; before. Understanding the concepts will make it much easier to read and write object-oriented code. If you're already familiar with these terms, you should still skim this section, since it explains each concept in terms of Perl's OO implementation.</p>
<p>Perl's OO system is class-based. Class-based OO is fairly common. It's used by Java, C++, C#, Python, Ruby, and many other languages. There are other object orientation paradigms as well. JavaScript is the most popular language to use another paradigm. JavaScript's OO system is prototype-based.</p> <h3>Object</h3>
<p>An <b>object</b> is a data structure that bundles together data and subroutines which operate on that data. An object's data is called <b>attributes</b>, and its subroutines are called <b>methods</b>. An object can be thought of as a noun (a person, a web service, a computer).</p>
<p>An object represents a single discrete thing. For example, an object might represent a file. The attributes for a file object might include its path, content, and last modification time. If we created an object to represent <i>/etc/hostname</i> on a machine named &quot;foo.example.com&quot;, that object's path would be &quot;/etc/hostname&quot;, its content would be &quot;foo\n&quot;, and it's last modification time would be 1304974868 seconds since the beginning of the epoch.</p>
<p>The methods associated with a file might include rename() and write().</p>
<p>In Perl most objects are hashes, but the OO systems we recommend keep you from having to worry about this. In practice, it's best to consider an object's internal data structure opaque.</p> <h3>Class</h3>
<p>A <b>class</b> defines the behavior of a category of objects. A class is a name for a category (like &quot;File&quot;), and a class also defines the behavior of objects in that category.</p>
<p>All objects belong to a specific class. For example, our <i>/etc/hostname</i> object belongs to the &quot;File&quot; class. When we want to create a specific object, we start with its class, and <b>construct</b> or <b>instantiate</b> an object. A specific object is often referred to as an <b>instance</b> of a class.</p>
<p>In Perl, any package can be a class. The difference between a package which is a class and one which isn't is based on how the package is used. Here's our &quot;class declaration&quot; for the &quot;File&quot; class:</p>

<pre>  package File;
</pre>
<p>In Perl, there is no special keyword for constructing an object. However, most OO modules on CPAN use a method named new() to construct a new object:</p>

<pre>  my $hostname = File-&gt;new(
      path          =&gt; '/etc/hostname',
      content       =&gt; &quot;foo\n&quot;,
      last_mod_time =&gt; 1304974868,
  );
</pre>
<p>(Don't worry about that &quot;-&gt;&quot; operator, it will be explained later.)</p>
<p><i>Blessing</i></p>
<p>As we said earlier, most Perl objects are hashes, but an object can be an instance of any Perl data type (scalar, array, etc.). Turning a plain data structure into an object is done by <b>blessing</b> that data structure using Perl's &quot;bless&quot; function.</p>
<p>While we strongly suggest you don't build your objects from scratch, you should know the term <b>bless</b>. A <b>blessed</b> data structure (aka &quot;a referent&quot;) is an object. We sometimes say that an object has been &quot;blessed into a class&quot;.</p>
<p>Once a referent has been blessed, the &quot;blessed&quot; function from the Scalar::Util core module can tell us its class name. This subroutine returns an object's class when passed an object, and false otherwise.</p>

<pre>  use Scalar::Util 'blessed';
  print blessed($hash);      # undef
  print blessed($hostname);  # File
</pre>
<p><i>Constructor</i></p>
<p>A <b>constructor</b> creates a new object. In Perl, a class's constructor is just another method, unlike some other languages, which provide syntax for constructors. Most Perl classes use &quot;new&quot; as the name for their constructor:</p>

<pre>  my $file = File-&gt;new(...);
</pre> <h3>Methods</h3>
<p>You already learned that a <b>method</b> is a subroutine that operates on an object. You can think of a method as the things that an object can <i>do</i>. If an object is a noun, then methods are its verbs (save, print, open).</p>
<p>In Perl, methods are simply subroutines that live in a class's package. Methods are always written to receive the object as their first argument:</p>

<pre>  sub print_info {
      my $self = shift;
      print &quot;This file is at &quot;, $self-&gt;path, &quot;\n&quot;;
  }
  $file-&gt;print_info;
  # The file is at /etc/hostname
</pre>
<p>What makes a method special is <i>how it's called</i>. The arrow operator (&quot;-&gt;&quot;) tells Perl that we are calling a method.</p>
<p>When we make a method call, Perl arranges for the method's <b>invocant</b> to be passed as the first argument. <b>Invocant</b> is a fancy name for the thing on the left side of the arrow. The invocant can either be a class name or an object. We can also pass additional arguments to the method:</p>

<pre>  sub print_info {
      my $self   = shift;
      my $prefix = shift // &quot;This file is at &quot;;
      print $prefix, &quot;, &quot;, $self-&gt;path, &quot;\n&quot;;
  }
  $file-&gt;print_info(&quot;The file is located at &quot;);
  # The file is located at /etc/hostname
</pre> <h3>Attributes</h3>
<p>Each class can define its <b>attributes</b>. When we instantiate an object, we assign values to those attributes. For example, every &quot;File&quot; object has a path. Attributes are sometimes called <b>properties</b>.</p>
<p>Perl has no special syntax for attributes. Under the hood, attributes are often stored as keys in the object's underlying hash, but don't worry about this.</p>
<p>We recommend that you only access attributes via <b>accessor</b> methods. These are methods that can get or set the value of each attribute. We saw this earlier in the print_info() example, which calls &quot;$self-&gt;path&quot;.</p>
<p>You might also see the terms <b>getter</b> and <b>setter</b>. These are two types of accessors. A getter gets the attribute's value, while a setter sets it. Another term for a setter is <b>mutator</b></p>
<p>Attributes are typically defined as read-only or read-write. Read-only attributes can only be set when the object is first created, while read-write attributes can be altered at any time.</p>
<p>The value of an attribute may itself be another object. For example, instead of returning its last mod time as a number, the &quot;File&quot; class could return a DateTime object representing that value.</p>
<p>It's possible to have a class that does not expose any publicly settable attributes. Not every class has attributes and methods.</p> <h3>Polymorphism</h3>
<p><b>Polymorphism</b> is a fancy way of saying that objects from two different classes share an API. For example, we could have &quot;File&quot; and &quot;WebPage&quot; classes which both have a print_content() method. This method might produce different output for each class, but they share a common interface.</p>
<p>While the two classes may differ in many ways, when it comes to the print_content() method, they are the same. This means that we can try to call the print_content() method on an object of either class, and <b>we don't have to know what class the object belongs to!</b></p>
<p>Polymorphism is one of the key concepts of object-oriented design.</p> <h3>Inheritance</h3>
<p><b>Inheritance</b> lets you create a specialized version of an existing class. Inheritance lets the new class reuse the methods and attributes of another class.</p>
<p>For example, we could create a &quot;File::MP3&quot; class which <b>inherits</b> from &quot;File&quot;. A &quot;File::MP3&quot; <b>is-a</b> <i>more specific</i> type of &quot;File&quot;. All mp3 files are files, but not all files are mp3 files.</p>
<p>We often refer to inheritance relationships as <b>parent-child</b> or &quot;superclass&quot;/&quot;subclass&quot; relationships. Sometimes we say that the child has an <b>is-a</b> relationship with its parent class.</p>
<p>&quot;File&quot; is a <b>superclass</b> of &quot;File::MP3&quot;, and &quot;File::MP3&quot; is a <b>subclass</b> of &quot;File&quot;.</p>

<pre>  package File::MP3;
  use parent 'File';
</pre>
<p>The parent module is one of several ways that Perl lets you define inheritance relationships.</p>
<p>Perl allows multiple inheritance, which means that a class can inherit from multiple parents. While this is possible, we strongly recommend against it. Generally, you can use <b>roles</b> to do everything you can do with multiple inheritance, but in a cleaner way.</p>
<p>Note that there's nothing wrong with defining multiple subclasses of a given class. This is both common and safe. For example, we might define &quot;File::MP3::FixedBitrate&quot; and &quot;File::MP3::VariableBitrate&quot; classes to distinguish between different types of mp3 file.</p>
<p><i>Overriding methods and method resolution</i></p>
<p>Inheritance allows two classes to share code. By default, every method in the parent class is also available in the child. The child can explicitly <b>override</b> a parent's method to provide its own implementation. For example, if we have a &quot;File::MP3&quot; object, it has the print_info() method from &quot;File&quot;:</p>

<pre>  my $cage = File::MP3-&gt;new(
      path          =&gt; 'mp3s/My-Body-Is-a-Cage.mp3',
      content       =&gt; $mp3_data,
      last_mod_time =&gt; 1304974868,
      title         =&gt; 'My Body Is a Cage',
  );
  $cage-&gt;print_info;
  # The file is at mp3s/My-Body-Is-a-Cage.mp3
</pre>
<p>If we wanted to include the mp3's title in the greeting, we could override the method:</p>

<pre>  package File::MP3;
  use parent 'File';
  sub print_info {
      my $self = shift;
      print &quot;This file is at &quot;, $self-&gt;path, &quot;\n&quot;;
      print &quot;Its title is &quot;, $self-&gt;title, &quot;\n&quot;;
  }
  $cage-&gt;print_info;
  # The file is at mp3s/My-Body-Is-a-Cage.mp3
  # Its title is My Body Is a Cage
</pre>
<p>The process of determining what method should be used is called <b>method resolution</b>. What Perl does is look at the object's class first (&quot;File::MP3&quot; in this case). If that class defines the method, then that class's version of the method is called. If not, Perl looks at each parent class in turn. For &quot;File::MP3&quot;, its only parent is &quot;File&quot;. If &quot;File::MP3&quot; does not define the method, but &quot;File&quot; does, then Perl calls the method in &quot;File&quot;.</p>
<p>If &quot;File&quot; inherited from &quot;DataSource&quot;, which inherited from &quot;Thing&quot;, then Perl would keep looking &quot;up the chain&quot; if necessary.</p>
<p>It is possible to explicitly call a parent method from a child:</p>

<pre>  package File::MP3;
  use parent 'File';
  sub print_info {
      my $self = shift;
      $self-&gt;SUPER::print_info();
      print &quot;Its title is &quot;, $self-&gt;title, &quot;\n&quot;;
  }
</pre>
<p>The &quot;SUPER::&quot; bit tells Perl to look for the print_info() in the &quot;File::MP3&quot; class's inheritance chain. When it finds the parent class that implements this method, the method is called.</p>
<p>We mentioned multiple inheritance earlier. The main problem with multiple inheritance is that it greatly complicates method resolution. See perlobj for more details.</p> <h3>Encapsulation</h3>
<p><b>Encapsulation</b> is the idea that an object is opaque. When another developer uses your class, they don't need to know <i>how</i> it is implemented, they just need to know <i>what</i> it does.</p>
<p>Encapsulation is important for several reasons. First, it allows you to separate the public API from the private implementation. This means you can change that implementation without breaking the API.</p>
<p>Second, when classes are well encapsulated, they become easier to subclass. Ideally, a subclass uses the same APIs to access object data that its parent class uses. In reality, subclassing sometimes involves violating encapsulation, but a good API can minimize the need to do this.</p>
<p>We mentioned earlier that most Perl objects are implemented as hashes under the hood. The principle of encapsulation tells us that we should not rely on this. Instead, we should use accessor methods to access the data in that hash. The object systems that we recommend below all automate the generation of accessor methods. If you use one of them, you should never have to access the object as a hash directly.</p> <h3>Composition</h3>
<p>In object-oriented code, we often find that one object references another object. This is called <b>composition</b>, or a <b>has-a</b> relationship.</p>
<p>Earlier, we mentioned that the &quot;File&quot; class's &quot;last_mod_time&quot; accessor could return a DateTime object. This is a perfect example of composition. We could go even further, and make the &quot;path&quot; and &quot;content&quot; accessors return objects as well. The &quot;File&quot; class would then be <b>composed</b> of several other objects.</p> <h3>Roles</h3>
<p><b>Roles</b> are something that a class <i>does</i>, rather than something that it <i>is</i>. Roles are relatively new to Perl, but have become rather popular. Roles are <b>applied</b> to classes. Sometimes we say that classes <b>consume</b> roles.</p>
<p>Roles are an alternative to inheritance for providing polymorphism. Let's assume we have two classes, &quot;Radio&quot; and &quot;Computer&quot;. Both of these things have on/off switches. We want to model that in our class definitions.</p>
<p>We could have both classes inherit from a common parent, like &quot;Machine&quot;, but not all machines have on/off switches. We could create a parent class called &quot;HasOnOffSwitch&quot;, but that is very artificial. Radios and computers are not specializations of this parent. This parent is really a rather ridiculous creation.</p>
<p>This is where roles come in. It makes a lot of sense to create a &quot;HasOnOffSwitch&quot; role and apply it to both classes. This role would define a known API like providing turn_on() and turn_off() methods.</p>
<p>Perl does not have any built-in way to express roles. In the past, people just bit the bullet and used multiple inheritance. Nowadays, there are several good choices on CPAN for using roles.</p> <h3>When to Use OO</h3>
<p>Object Orientation is not the best solution to every problem. In <i>Perl</i> <i>Best Practices</i> (copyright 2004, Published by O'Reilly Media, Inc.), Damian Conway provides a list of criteria to use when deciding if OO is the right fit for your problem:</p>
<ul> <li>The system being designed is large, or is likely to become large.</li> <li>The data can be aggregated into obvious structures, especially if there's a large amount of data in each aggregate.</li> <li>The various types of data aggregate form a natural hierarchy that facilitates the use of inheritance and polymorphism.</li> <li>You have a piece of data on which many different operations are applied.</li> <li>You need to perform the same general operations on related types of data, but with slight variations depending on the specific type of data the operations are applied to.</li> <li>It's likely you'll have to add new data types later.</li> <li>The typical interactions between pieces of data are best represented by operators.</li> <li>The implementation of individual components of the system is likely to change over time.</li> <li>The system design is already object-oriented.</li> <li>Large numbers of other programmers will be using your code modules.</li>
</ul> <h2>PERL OO SYSTEMS</h2>
<p>As we mentioned before, Perl's built-in OO system is very minimal, but also quite flexible. Over the years, many people have developed systems which build on top of Perl's built-in system to provide more features and convenience.</p>
<p>We strongly recommend that you use one of these systems. Even the most minimal of them eliminates a lot of repetitive boilerplate. There's really no good reason to write your classes from scratch in Perl.</p>
<p>If you are interested in the guts underlying these systems, check out perlobj.</p> <h3>Moose</h3>
<p>Moose bills itself as a &quot;postmodern object system for Perl 5&quot;. Don't be scared, the &quot;postmodern&quot; label is a callback to Larry's description of Perl as &quot;the first postmodern computer language&quot;.</p>
<p>&quot;Moose&quot; provides a complete, modern OO system. Its biggest influence is the Common Lisp Object System, but it also borrows ideas from Smalltalk and several other languages. &quot;Moose&quot; was created by Stevan Little, and draws heavily from his work on the Raku OO design.</p>
<p>Here is our &quot;File&quot; class using &quot;Moose&quot;:</p>

<pre>  package File;
  use Moose;
  has path          =&gt; ( is =&gt; 'ro' );
  has content       =&gt; ( is =&gt; 'ro' );
  has last_mod_time =&gt; ( is =&gt; 'ro' );
  sub print_info {
      my $self = shift;
      print &quot;This file is at &quot;, $self-&gt;path, &quot;\n&quot;;
  }
</pre>
<p>&quot;Moose&quot; provides a number of features:</p>
<ul> <li>Declarative sugar <p>&quot;Moose&quot; provides a layer of declarative &quot;sugar&quot; for defining classes. That sugar is just a set of exported functions that make declaring how your class works simpler and more palatable. This lets you describe <i>what</i> your class is, rather than having to tell Perl <i>how</i> to implement your class.</p> <p>The has() subroutine declares an attribute, and &quot;Moose&quot; automatically creates accessors for these attributes. It also takes care of creating a new() method for you. This constructor knows about the attributes you declared, so you can set them when creating a new &quot;File&quot;.</p> </li> <li>Roles built-in <p>&quot;Moose&quot; lets you define roles the same way you define classes:</p>  <pre>  package HasOnOffSwitch;
  use Moose::Role;
  has is_on =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Bool',
  );
  sub turn_on {
      my $self = shift;
      $self-&gt;is_on(1);
  }
  sub turn_off {
      my $self = shift;
      $self-&gt;is_on(0);
  }
    </pre> </li> <li>A miniature type system <p>In the example above, you can see that we passed &quot;isa =&gt; 'Bool'&quot; to has() when creating our &quot;is_on&quot; attribute. This tells &quot;Moose&quot; that this attribute must be a boolean value. If we try to set it to an invalid value, our code will throw an error.</p> </li> <li>Full introspection and manipulation <p>Perl's built-in introspection features are fairly minimal. &quot;Moose&quot; builds on top of them and creates a full introspection layer for your classes. This lets you ask questions like &quot;what methods does the File class implement?&quot; It also lets you modify your classes programmatically.</p> </li> <li>Self-hosted and extensible <p>&quot;Moose&quot; describes itself using its own introspection API. Besides being a cool trick, this means that you can extend &quot;Moose&quot; using &quot;Moose&quot; itself.</p> </li> <li>Rich ecosystem <p>There is a rich ecosystem of &quot;Moose&quot; extensions on CPAN under the MooseX &lt;https://metacpan.org/search?q=MooseX&gt; namespace. In addition, many modules on CPAN already use &quot;Moose&quot;, providing you with lots of examples to learn from.</p> </li> <li>Many more features <p>&quot;Moose&quot; is a very powerful tool, and we can't cover all of its features here. We encourage you to learn more by reading the &quot;Moose&quot; documentation, starting with Moose::Manual &lt;https://metacpan.org/pod/Moose::Manual&gt;.</p> </li>
</ul>
<p>Of course, &quot;Moose&quot; isn't perfect.</p>
<p>&quot;Moose&quot; can make your code slower to load. &quot;Moose&quot; itself is not small, and it does a <i>lot</i> of code generation when you define your class. This code generation means that your runtime code is as fast as it can be, but you pay for this when your modules are first loaded.</p>
<p>This load time hit can be a problem when startup speed is important, such as with a command-line script or a &quot;plain vanilla&quot; CGI script that must be loaded each time it is executed.</p>
<p>Before you panic, know that many people do use &quot;Moose&quot; for command-line tools and other startup-sensitive code. We encourage you to try &quot;Moose&quot; out first before worrying about startup speed.</p>
<p>&quot;Moose&quot; also has several dependencies on other modules. Most of these are small stand-alone modules, a number of which have been spun off from &quot;Moose&quot;. &quot;Moose&quot; itself, and some of its dependencies, require a compiler. If you need to install your software on a system without a compiler, or if having <i>any</i> dependencies is a problem, then &quot;Moose&quot; may not be right for you.</p>
<p><i>Moo</i></p>
<p>If you try &quot;Moose&quot; and find that one of these issues is preventing you from using &quot;Moose&quot;, we encourage you to consider Moo next. &quot;Moo&quot; implements a subset of &quot;Moose&quot;'s functionality in a simpler package. For most features that it does implement, the end-user API is <i>identical</i> to &quot;Moose&quot;, meaning you can switch from &quot;Moo&quot; to &quot;Moose&quot; quite easily.</p>
<p>&quot;Moo&quot; does not implement most of &quot;Moose&quot;'s introspection API, so it's often faster when loading your modules. Additionally, none of its dependencies require XS, so it can be installed on machines without a compiler.</p>
<p>One of &quot;Moo&quot;'s most compelling features is its interoperability with &quot;Moose&quot;. When someone tries to use &quot;Moose&quot;'s introspection API on a &quot;Moo&quot; class or role, it is transparently inflated into a &quot;Moose&quot; class or role. This makes it easier to incorporate &quot;Moo&quot;-using code into a &quot;Moose&quot; code base and vice versa.</p>
<p>For example, a &quot;Moose&quot; class can subclass a &quot;Moo&quot; class using &quot;extends&quot; or consume a &quot;Moo&quot; role using &quot;with&quot;.</p>
<p>The &quot;Moose&quot; authors hope that one day &quot;Moo&quot; can be made obsolete by improving &quot;Moose&quot; enough, but for now it provides a worthwhile alternative to &quot;Moose&quot;.</p> <h3>Class::Accessor</h3>
<p>Class::Accessor is the polar opposite of &quot;Moose&quot;. It provides very few features, nor is it self-hosting.</p>
<p>It is, however, very simple, pure Perl, and it has no non-core dependencies. It also provides a &quot;Moose-like&quot; API on demand for the features it supports.</p>
<p>Even though it doesn't do much, it is still preferable to writing your own classes from scratch.</p>
<p>Here's our &quot;File&quot; class with &quot;Class::Accessor&quot;:</p>

<pre>  package File;
  use Class::Accessor 'antlers';
  has path          =&gt; ( is =&gt; 'ro' );
  has content       =&gt; ( is =&gt; 'ro' );
  has last_mod_time =&gt; ( is =&gt; 'ro' );
  sub print_info {
      my $self = shift;
      print &quot;This file is at &quot;, $self-&gt;path, &quot;\n&quot;;
  }
</pre>
<p>The &quot;antlers&quot; import flag tells &quot;Class::Accessor&quot; that you want to define your attributes using &quot;Moose&quot;-like syntax. The only parameter that you can pass to &quot;has&quot; is &quot;is&quot;. We recommend that you use this Moose-like syntax if you choose &quot;Class::Accessor&quot; since it means you will have a smoother upgrade path if you later decide to move to &quot;Moose&quot;.</p>
<p>Like &quot;Moose&quot;, &quot;Class::Accessor&quot; generates accessor methods and a constructor for your class.</p> <h3>Class::Tiny</h3>
<p>Finally, we have Class::Tiny. This module truly lives up to its name. It has an incredibly minimal API and absolutely no dependencies on any recent Perl. Still, we think it's a lot easier to use than writing your own OO code from scratch.</p>
<p>Here's our &quot;File&quot; class once more:</p>

<pre>  package File;
  use Class::Tiny qw( path content last_mod_time );
  sub print_info {
      my $self = shift;
      print &quot;This file is at &quot;, $self-&gt;path, &quot;\n&quot;;
  }
</pre>
<p>That's it!</p>
<p>With &quot;Class::Tiny&quot;, all accessors are read-write. It generates a constructor for you, as well as the accessors you define.</p>
<p>You can also use Class::Tiny::Antlers for &quot;Moose&quot;-like syntax.</p> <h3>Role::Tiny</h3>
<p>As we mentioned before, roles provide an alternative to inheritance, but Perl does not have any built-in role support. If you choose to use Moose, it comes with a full-fledged role implementation. However, if you use one of our other recommended OO modules, you can still use roles with Role::Tiny.</p>
<p>&quot;Role::Tiny&quot; provides some of the same features as Moose's role system, but in a much smaller package. Most notably, it doesn't support any sort of attribute declaration, so you have to do that by hand. Still, it's useful, and works well with &quot;Class::Accessor&quot; and &quot;Class::Tiny&quot;.</p> <h3>OO System Summary</h3>
<p>Here's a brief recap of the options we covered:</p>
<ul> <li>Moose <p>&quot;Moose&quot; is the maximal option. It has a lot of features, a big ecosystem, and a thriving user base. We also covered Moo briefly. &quot;Moo&quot; is &quot;Moose&quot; lite, and a reasonable alternative when Moose doesn't work for your application.</p> </li> <li>Class::Accessor <p>&quot;Class::Accessor&quot; does a lot less than &quot;Moose&quot;, and is a nice alternative if you find &quot;Moose&quot; overwhelming. It's been around a long time and is well battle-tested. It also has a minimal &quot;Moose&quot; compatibility mode which makes moving from &quot;Class::Accessor&quot; to &quot;Moose&quot; easy.</p> </li> <li>Class::Tiny <p>&quot;Class::Tiny&quot; is the absolute minimal option. It has no dependencies, and almost no syntax to learn. It's a good option for a super minimal environment and for throwing something together quickly without having to worry about details.</p> </li> <li>Role::Tiny <p>Use &quot;Role::Tiny&quot; with &quot;Class::Accessor&quot; or &quot;Class::Tiny&quot; if you find yourself considering multiple inheritance. If you go with &quot;Moose&quot;, it comes with its own role implementation.</p> </li>
</ul> <h3>Other OO Systems</h3>
<p>There are literally dozens of other OO-related modules on CPAN besides those covered here, and you're likely to run across one or more of them if you work with other people's code.</p>
<p>In addition, plenty of code in the wild does all of its OO &quot;by hand&quot;, using just the Perl built-in OO features. If you need to maintain such code, you should read perlobj to understand exactly how Perl's built-in OO works.</p> <h2>CONCLUSION</h2>
<p>As we said before, Perl's minimal OO system has led to a profusion of OO systems on CPAN. While you can still drop down to the bare metal and write your classes by hand, there's really no reason to do that with modern Perl.</p>
<p>For small systems, Class::Tiny and Class::Accessor both provide minimal object systems that take care of basic boilerplate for you.</p>
<p>For bigger projects, Moose provides a rich set of features that will let you focus on implementing your business logic. Moo provides a nice alternative to Moose when you want a lot of features but need faster compile time or to avoid XS.</p>
<p>We encourage you to play with and evaluate Moose, Moo, Class::Accessor, and Class::Tiny to see which OO system is right for you.</p>
