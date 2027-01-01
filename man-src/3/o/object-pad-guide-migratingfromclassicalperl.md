---
title: "Object::Pad::Guide::MigratingFromClassicalPerl(3)"
name: "object-pad-guide-migratingfromclassicalperl"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad-guide-migratingfromclassicalperl/"
description: "Object::Pad::Guide::MigratingFromClassicalPerl"
---

<h2>TITLE</h2>
<p>Migrating from Classical Perl to Object::Pad</p> <h2>INTRODUCTION</h2>
<p>Object::Pad provides a convenient and modern syntax for writing code in a class-based object oriented style. It is likely you already have much code already written using Perl's original style, of manual calls to &quot;bless&quot;, storing instance data directly in hash keys, and so on. This guide aims to provide a sequence of steps to help rewrite this kind of code into using &quot;Object::Pad&quot; instead.</p>
<p>As well as being useful on its own, this can often serve as the first step towards a further onwards migration to Feature::Compat::Class, and eventually the native class syntax provided by recent version of Perl itself as the 'class' feature. See also perlclass.</p> <h2>SCENARIO 1 - A SIMPLE CLASS</h2>
<p>Lets suppose we have a simple module that provides some sort of object class based on a blessed hash reference. Before we start, the module file begins</p>

<pre>   use v5.36;
    
   package My::Example::Class v1.23;
   sub new
   {
      my $class = shift;
      my %params = @_;
      return bless {
         x =&gt; $params{x} // 0,
         y =&gt; $params{y} // 0,
      }, $class;
   }
   ...
</pre>
<p>Over the following steps we will look at a sequence of small changes that can be made to this file, to turn it into using &quot;Object::Pad&quot; in a good style. These steps are self-contained, in that each can be made one at a time, while the code remains fully operational with its intended behaviour, in-between. Each of these changes is also entirely internal within the source file that implements this class. The externally-visible API to this class that other code will see remains entirely unmodified.</p>
<p>As a result of this, you do not have to migrate everything all at once. You can start by altering just a few files, or making just the first few changes to some files, and the system or application as a whole will remain running just as it did before. This allows you to gradually rewrite in stages, without needing to perform one big distruptive change.</p> <h3>Step 1 - Basics</h3>
<p>The first thing to do is to add the &quot;use Object::Pad&quot; line at the start. This gives us several new keywords - most notably the &quot;class&quot; keyword which we'll use for declaring the class itself. Don't worry about imports polluting the &quot;main::&quot; namespace - the &quot;Object::Pad&quot; module only has lexical effects, so the scope of its additions is limited to this file alone.</p>
<p>We'll give a module version number to this &quot;use&quot; statement. This is important, because we want to ensure we have a sufficiently recent version of the module for our current set of features.</p>
<p>Now our file can begin</p>

<pre>   use v5.36;
   use Object::Pad v0.800;
   package My::Example::Class v1.23;
   sub new
   {
      ...
   }
</pre>
<p>Next up, we need to declare our class by using the &quot;class&quot; keyword. This can be used in place of the &quot;package&quot; keyword. As we are in the process of migrating some existing code, we need to temporarily tell &quot;Object::Pad&quot; to do something odd with the object instances.</p>
<p>Normally for a newly-written class, it will pick its own internal representation type for instances, that is largely opaque to outside interaction. This internal type may be some kind of array reference on older Perl versions, but on versions of Perl new enough to support the &quot;class&quot; feature it actually uses the same opaque representation type that core Perl classes will use.</p>
<p>Until we have finished our migration process for this class, we need to ensure it uses a blessed hash reference so that existing code we've yet to rewrite continues to work correctly. Much of this code will presume that object instances are hash references and will attempt to use individually named keys within these references to store their data. For this to keep working, we need to supply the &quot;:repr&quot; attribute, and ask to specifically use blessed hash references.</p>

<pre>   use v5.36;
   use Object::Pad v0.800;
   class My::Example::Class v1.23 :repr(HASH);
   sub new
   {
      ...
   }
</pre> <h3>Step 2 - Constructor</h3>
<p>We could at this point try running the code already, although in practice we haven't really changed anything yet. If we did we'd get one warning already:</p>

<pre>    Subroutine new redefined at ...
</pre>
<p>This warning comes because &quot;Object::Pad&quot; has already provided a constructor method, named &quot;new&quot;, so our code doesn't have to. The next thing we need to do, then, is to get rid of our current &quot;new&quot; method and move the code elsewhere.</p>
<p>Looking in more detail at our original code, we can take a look at the &quot;new&quot; method. This takes a hash of incoming parameters, and extracts a couple of values to use as instance fields, along with defaulting values in case they are missing. This includes the &quot;bless&quot; expression itself.</p>

<pre>   sub new
   {
      my $class = shift;
      my %params = @_;
      return bless {
         x =&gt; $params{x} // 0,
         y =&gt; $params{y} // 0,
      }, $class;
   }
</pre>
<p>We can replace this constructor with a &quot;BUILD&quot; phaser. This is a named block, much like &quot;BEGIN&quot; or similar in core Perl, which provides some code that runs at a particular time. The code in this block runs as part of the constructor that &quot;Object::Pad&quot; provided for us.</p>
<p>Much like with the &quot;:repr&quot; attribute we added earlier, this block is more of a temporary tool to aid the process of migrating existing code. It wouldn't be used in a newly-written native class - there are better things to use there. But for now, it is required because it gives us a way to handle the incoming arguments to the constructor and set up the initial values of those fields.</p>
<p>Within the scope of the &quot;BUILD&quot; phaser, a lexical variable called $self is implicitly visible; its value will be a reference to the object being constructed. This will be a common theme later on - you don't need to specifically handle this as an argument; it is done automatically. When the &quot;BUILD&quot; phaser runs, it receives as any extra arguments into its @_ array all of the additional values that the caller passed to the constructor. So we can inspect them there in the same way.</p>
<p>We can now replace the entire &quot;sub new&quot; with the following &quot;BUILD&quot; phaser</p>

<pre>   BUILD
   {
      my %params = @_;
      $self-&gt;{x} = $params{x} // 0;
      $self-&gt;{y} = $params{y} // 0;
   }
</pre>
<p>Since we're on a version of Perl that is newer than &quot;v5.26&quot;, we can use subroutine signature syntax to further tidy this block up. Like subroutines (and as we'll see later on, methods), these &quot;BUILD&quot; phasers can be annotated with a signature, to automatically unpack the arguments passed in. We can write this even shorter.</p>

<pre>   BUILD ( %params )
   {
      $self-&gt;{x} = $params{x} // 0;
      $self-&gt;{y} = $params{y} // 0;
   }
</pre> <h3>Step 3 - Method</h3>
<p>Now lets turn our focus to the other methods in the file. Most likely there were some existing methods designed as field accessors, and perhaps other behaviour that actually performs some real work. For the sake of providing some interesting variety of styles to migrate from, lets look at a few different ways the existing code might have been written.</p>

<pre>   sub x { return shift-&gt;{x}; }
   sub set_x { $_[0]-&gt;{x} = $_[1]; }
   sub y ( $self )
   {
      return $self-&gt;{y};
   }
   sub set_y ( $self, $new_y )
   {
      $self-&gt;{y} = $new_y;
   }
   sub reset
   {
      my $self = shift;
      $self-&gt;{x} = $self-&gt;{y} = 0;
   }
</pre>
<p>In each of these cases, we can use another of &quot;Object::Pad&quot;'s new keywords, &quot;method&quot;. A &quot;method&quot; declaration is similar to a &quot;sub&quot;, except that it automatically handles the implicit $self argument at the beginning of the argument list. In each method body, we already have such a variable in scope without needing to have explicitly created it ourselves.</p>

<pre>   method x { return $self-&gt;{x}; }
   method set_x { $self-&gt;{x} = $_[0]; }
   method y
   {
      return $self-&gt;{y};
   }
   method set_y ( $new_y )
   {
      $self-&gt;{y} = $new_y;
   }
   method reset
   {
      $self-&gt;{x} = $self-&gt;{y} = 0;
   }
</pre>
<p>In particular with the &quot;set_x&quot; method, note that since the implicit $self has been shifted out of the arguments array, the new value for the field now appears at $_[0], not $_[1] as it had done prior.</p>
<p>Like we did earlier with the &quot;BUILD&quot; phaser, we can additionally make consistent use of subroutine signatures while we're here, to have some neater handling of the other arguments passed in to these method. While we're at it it's always good practice to mark an empty signature &quot;()&quot; on any methods we're not expecting to pass additional arguments into, so that at runtime it will complain if someone accidentally does.</p>

<pre>   method x ()             { return $self-&gt;{x}; }
   method set_x ( $new_x ) { $self-&gt;{x} = $new_x; }
   method y ()             { return $self-&gt;{y}; }
   method set_y ( $new_y ) { $self-&gt;{y} = $new_y; }
   method reset ()
   {
      $self-&gt;{x} = $self-&gt;{y} = 0;
   }
</pre> <h3>Step 4 - Fields</h3>
<p>One of the key benefits of using &quot;Object::Pad&quot; over plain classical Perl style is that all of the fields that store data within each instance are accessible using syntax that makes them look like lexical variables, rather than hash-key access via $self. All of our changes so far have been leading up to the ability to do exactly this. So lets do that now.</p>
<p>So far in all of our code, we have only used fields &quot;$self-&gt;{x}&quot; and &quot;$self-&gt;{y}&quot;. We can now declare those two using the &quot;field&quot; keyword, and replace all of the occurances in existing code with those names.</p>

<pre>   field $x;
   field $y;
   BUILD ( %params )
   {
      $x = $params{x} // 0;
      $y = $params{y} // 0;
   }
   method x ()             { return $x; }
   method set_x ( $new_x ) { $x = $new_x; }
   method y ()             { return $y; }
   method set_y ( $new_y ) { $y = $new_y; }
   method reset ()
   {
      $x = $y = 0;
   }
</pre>
<p>At this point it may be that there is now no longer any code left which tries to access $self as if it was a hash reference. All of the basic field access in these methods has been updated to use the real &quot;field&quot; variables. If we're sure we have no other code left in this file, and no other code elsewhere that, for example, tries to make any subclasses of this class, then it will be safe to remove the :repr(HASH) attribute on the &quot;class&quot; line.</p>

<pre>   use v5.36;
   use Object::Pad v0.800;
   class My::Example::Class v1.23;
</pre>
<p>If not, there is no great trouble in it remaining there for a while longer, until a wider and more complete migration of the entire codebase has been completed. They can be tidied up at the end.</p> <h3>Step 5 - Convenience Accessors</h3>
<p>At this point, you may notice a common pattern with the accessor methods we defined. We have two reader methods that simply return the current value of the fields, and two writer methods that simply set a new value.</p>
<p>As this is such a common pattern, &quot;Object::Pad&quot; provides some attributes you can annotate onto a &quot;field&quot; declaration to have it build these methods for you. These attributes are called &quot;:reader&quot; and &quot;:writer&quot;.</p>

<pre>   field $x :reader :writer;
   field $y :reader :writer;
</pre>
<p>The &quot;:reader&quot; attribute will create a reader method identical to the ones we manually created in the previous example. By default each method will be named as per the field it is attached to.</p>
<p>Likewise, the &quot;:writer&quot; attribute will create a writer method identical to the ones we created as well. Its naming convention is that it will prepend &quot;set_&quot; to the name of the field, so once again its default behaviour already matches the names of the accessors we wish to be created.</p>
<p>With these in place we can entirely delete our manually-written &quot;x&quot;, &quot;set_x&quot;, &quot;y&quot; and &quot;set_y&quot; methods.</p> <h3>Step 6 - Parameters and Field Defaults</h3>
<p>Recall earlier that we created the &quot;BUILD&quot; block as a temporary migration tool to help handle constructor parameters. Now that we have real &quot;field&quot; declarations it is time to fix that up into a more appropriate way of working.</p>
<p>As was the case with the &quot;:reader&quot; and &quot;:writer&quot; attributes on a field, there is another attribute called &quot;:param&quot; that can be applied which requests some implicit behaviour by &quot;Object::Pad&quot; itself, to assign the value of a field from a named parameter passed to the constructor.</p>

<pre>   field $x :reader :writer :param;
   field $y :reader :writer :param;
</pre>
<p>As it stands, these create named parameters to the class constructor that act much like signature parameters without defaulting expressions - in that, they are mandatory. An error is raised at runtime if a caller does not provide a corresponding value for one.</p>

<pre>   My::Example::Class-&gt;new( x =&gt; 100 )
</pre>

<pre>   Required parameter 'y' is missing for My::Example::Class constructor at ...
</pre>
<p>In order to match the behaviour of the original &quot;sub new&quot; and later the &quot;BUILD&quot; phaser we temporarily added, we should provide a default value for these fields that will be applied if the caller did not pass in a more specific one. Since the original behaviour applied the value 0 using the &quot;//&quot; operator, we can preserve this same behaviour by using the &quot;//=&quot; assignment operator. This applies the default if the named parameter was absent, or given as the value &quot;undef&quot;.</p>

<pre>   field $x :reader :writer :param //= 0;
   field $y :reader :writer :param //= 0;
</pre>
<p>As these defaulting operators entirely provide the behaviour we wrote manually in the &quot;BUILD&quot; phaser, we can delete that too.</p> <h3>The End Result</h3>
<p>Now we have finished these steps, we have fully converted our original class that was written using classical Perl with manual &quot;bless&quot; expressions into using all of the conveniences and features of the object system provided by &quot;Object::Pad&quot;. Many of the behaviours that had been explicitly provided in manually-written code are now implied by standard features of the object system. This makes them easier to comprehend at a quick glance. There is no custom code to have to read and understand, instead the mere presence of the standard keywords and attributes.</p>
<p>Having started with the customly-written code at the beginning, we are now left with far fewer lines. The entire behaviour is now captured by this:</p>

<pre>   use v5.36;
   use Object::Pad v0.800;
   class My::Example::Class v1.23;
   field $x :reader :writer :param //= 0;
   field $y :reader :writer :param //= 0;
   method reset ()
   {
      $x = $y = 0;
   }
</pre> <h3>Addendum - Conventions on Field Names</h3>
<p>Since these field variables are lexically scoped at the entire file level, in larger code examples it can sometimes be hard to remember that they even are field variables, confusing them with signature parameters or lexicals within individual methods and smaller bodies of code. With the previous style of using blessed hash references, the &quot;$self-&gt;{...}&quot; pattern gives an obvious visual clue, but that kind of clue is lacking here.</p>
<p>It is a common style choice in larger classes to give field variables names all beginning with a single underscore character, to distinguish them. This naming style makes it a little easier to see at a glance when looking at code that may be far away from the field declarations, that these variables even are fields.</p>

<pre>   field $_x;
   field $_y;
   BUILD ( %params )
   {
      $_x = $params{x} // 0;
      $_y = $params{y} // 0;
   }
   method reset ()
   {
      $_x = $_y = 0;
   }
   ...
</pre>
<p>Since &quot;Object::Pad&quot; knows about the naming convention of beginning each field variable with a leading underscore it will ignore that for the purposes of things like handling constructor arguments for &quot;:param&quot;, or generating accessor methods for &quot;:reader&quot; and &quot;:writer&quot;. Thus the methods are still named &quot;x&quot; and &quot;y&quot; as we would like.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
