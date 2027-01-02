---
title: "HTML::Mason::Subclassing(3)"
name: "html-mason-subclassing"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-subclassing/"
description: "HTML::Mason::Subclassing – Documentation on Subclassing Internal Mason classes"
---

<p>HTML::Mason::Subclassing – Documentation on Subclassing Internal Mason classes</p> <h2>DESCRIPTION</h2>
<p>This is the deep voodoo guide, for folks who want to create their own custom subclasses for parts of Mason, such as the Request or Interp objects.</p> <h2>Class::Container</h2>
<p>A number of modules in Mason are subclasses of &quot;Class::Container&quot;. This module was originally part of the Mason core as &quot;HTML::Mason::Container&quot;, but Ken Williams decided to release it separately on CPAN.</p>
<p>It was created to encapsulate some common behaviors for Mason objects such as parameter validation and the creation of &quot;contained&quot; objects.</p>
<p>Basically, any Mason object which takes parameters to its constructor <b>must</b> inherit from this module. Of course, since all of the classes that you might consider subclassing already inherit from &quot;Class::Container&quot;, you won't need to inherit from it directly. However, you may need to use some of its methods.</p>
<p>So before you go further we highly recommend familiarizing yourself with &quot;Class::Container&quot; and its methods. Also feel free to look at some of the Mason core modules to see how &quot;Class::Container&quot; is used within Mason itself.</p> <h2>SUBCLASSABLE CLASSES</h2>
<p>The following classes have been designed with subclassing in mind:</p>
<ul> <li>HTML::Mason::Request <p>This object is your old friend $m. The request contains information about the current request context, and provides methods for calling other components.</p> </li> <li>HTML::Mason::Resolver <p>The resolver's job is to translate a component paths into an actual component. Mason comes with a single Resolver subclass, &quot;HTML::Mason::Resolver::File&quot;, which is used to translate component paths into filesystem paths.</p> </li> <li>HTML::Mason::ComponentSource <p>An object of this class represents a component's source. These objects are instantiated by the resolver when it finds a component matching a given path.</p> </li> <li>HTML::Mason::Lexer <p>The lexer is responsible for parsing a component. Creating a new lexer would allow you to change Mason's component syntax.</p> </li> <li>HTML::Mason::Compiler <p>The compiler takes the parsed chunks from the lexer and gives them meaning. The default compiler, &quot;HTML::Mason::Compiler::ToObject&quot;, turns a Mason component into a Mason &quot;object file&quot;, which contains actual Perl code.</p> </li> <li>HTML::Mason::ApacheHandler <p>The ApacheHandler class is the bridge between the mod_perl world and Mason, primarily Mason's Interp class.</p> <p>It also provides its own &quot;HTML::Mason::Request&quot; and &quot;HTML::Resolver::File&quot; subclasses which implement some mod_perl specific behaviors and features.</p> </li> <li>HTML::Mason::Interp <p>The Interp is the core of Mason, and is primarily responsible for making all the other objects do their jobs.</p> </li>
</ul> <h2>CONSTRUCTORS</h2>
<p>If you choose to override the constructor, which is always &quot;new&quot; with Mason objects, that you make sure to call the superclass's constructor and that you use the object returned by it. A good boilerplate for an overridden constructor looks something like this:</p>

<pre>  sub new
  {
      my $class = shift;
      my $self = $class-&gt;SUPER::new(@_);
      $self-&gt;_do_some_init;
      return $self;
  }
</pre> <h2>Request</h2> <h3>What to Subclass?</h3>
<p>One important thing to know about this class is that it is actually several classes. The first, &quot;HTML::Mason::Request&quot;, is used when ApacheHandler is not loaded. The other, &quot;HTML::Mason::Request::ApacheHandler&quot;, is loaded by ApacheHandler and used to provide some mod_perl specific features. Similar, the CGIHandler class provides its own request subclass, &quot;HTML::Mason::Request::CGIHandler&quot;.</p>
<p>It is impossible to know which one of these to subclass at compile time, since it is possible that your subclass will be loaded before either ApacheHandler or CGIHandler.</p>
<p>To handle this, simply call the alter_superclass() method in your constructor, like this:</p>

<pre>  sub new
  {
      my $class = shift;
      $class-&gt;alter_superclass( $HTML::Mason::ApacheHandler::VERSION ?
                                'HTML::Mason::Request::ApacheHandler' :
                                $HTML::Mason::CGIHandler::VERSION ?
                                'HTML::Mason::Request::CGI' :
                                'HTML::Mason::Request' );
      my $self = $class-&gt;SUPER::new(@_);
      ...
      return $self;
  }
</pre>
<p>It is quite important that you do this as these handler-specific subclasses provide important functionality. The alter_superclass() method is implemented in the &quot;HTML::Mason::Request&quot; base class, and will do the right thing even in cases of multiple inheritance. It also cooperates with &quot;Class::Container&quot; to make sure that it sees changes to the inheritance hierarchy.</p> <h3>The <b>exec()</b> method</h3>
<p>The &quot;exec&quot; method is called in order to execute a request, and is the method that you are most likely to want to override.</p>
<p>However, if you do override it we suggest that you make sure to call the parent class's &quot;exec&quot; method to implement the actual component execution and there is no need for you to re-implement them.</p>
<p>Since the exec() method is scalar/list context-sensitive, your &quot;exec&quot; method will need to preserve that. Here is a boilerplate:</p>

<pre>  sub exec
  {
      my $self = shift;
      ... # do something cool
      my @r;
      if (wantarray)
      {
          @r = $self-&gt;SUPER::exec(@_);
      }
      else
      {
          $r[0] = $self-&gt;SUPER::exec(@_);
      }
      ... # maybe do some cleanup
      return wantarray ? @r : $r[0];
  }
</pre> <h3>Subrequests</h3>
<p>Your custom request class will also be used to implement subrequests, which are implemented by calling &quot;exec&quot; just like any other method. If you only want to do certain things in &quot;exec&quot; for the first request, you can simply check the value of &quot;$self-&gt;is_subrequest&quot;.</p> <h3>Examples</h3>
<p>See the &quot;MasonX::Request::WithApacheSession&quot; module on CPAN.</p> <h2>Resolver and ComponentSource</h2>
<p>The resolver takes a component path and figures out what component that path corresponds to.</p>
<p>All resolver classes must implement two methods, &quot;get_info&quot; and &quot;glob_path&quot;. The first takes a component path and returns a new &quot;HTML::Mason::ComponentSource&quot; object. This object contains information about the component, such as its last modified time and its source. See the &quot;HTML::Mason::ComponentSource&quot; documentation for more details.</p>
<p>You may choose to provide your own ComponentSource subclass as well, if your resolver implementation can take advantage of it.</p>
<p>The &quot;glob_path&quot; method is responsible for translating a component path like <i>/foo/*/bar</i> into a list of component paths that match that glob pattern.</p> <h2>Lexer</h2>
<p>The rationale for providing your own lexer would be to extend or replace Mason's syntax.</p>
<p>The lexer is called by the compiler via its &quot;lex&quot; method. The arguments it receives are the component name, source, and the compiler object. See the Compiler class documentation for details on what methods the lexer can call.</p> <h2>Compiler</h2>
<p>See the Compiler class documentation for details on what methods a subclass of this class needs to provide.</p>
<p>If you simply want to tweak Mason's existing behavior, you will probably want to subclass &quot;HTML::Mason::Compiler::ToObject&quot;, which is the default Compiler class. For example, if you wanted to do something like make attributes dynamic, you could override the _flags_or_attr() method in ToObject.</p>
<p>If you want to drastically change the behavior, you can subclass &quot;HTML::Mason::Compiler&quot; instead. An example of this would be creating a compiler that generates &quot;EmbPerl&quot; or &quot;Apache::ASP&quot; as output.</p> <h2>ApacheHandler</h2>
<p>The methods that you are most likely to want to subclass are documented in the &quot;ApacheHandler class&quot; documentation.</p>
<p>Providing an ApacheHandler subclass gives you a chance to do your own client parameter parsing, as well as the capability of providing a different way of handling requests.</p> <h2>CGIHandler</h2>
<p>Like the ApacheHandler, you could subclass this module in order to provide your own argument processing or to step in and provide a different way to handle requests.</p> <h2>USING SUBCLASSES</h2>
<p>When using your custom subclasses, we recommend that you take advantage of Mason's ability to construct subclassed object on the fly.</p>
<p>For example, if you're subclassed the Interp object, you can still let the ApacheHandler object create the Interp object for you, as long as you give it the appropriate interp_class parameter. This is important because Mason may internally set up certain defaults for contained objects. For example, the ApacheHandler, by default, will tell the Interp object to use the &quot;HTML::Mason::Request::ApacheHandler&quot; Request subclass. If you create an Interp object manually and you want to use that Interp object with ApacheHandler, you'll have to specify the same Request class.</p>
<p>For example:</p>

<pre>  my $interp =
      My::Interp-&gt;new
          ( request_class  =&gt; 'HTML::Mason::Request::ApacheHandler',
            my_new_interp_param =&gt; 42,
          );
  my $ah = HTML::Mason::ApacheHandler-&gt;new( interp =&gt; $interp );
</pre>
<p>It is far easier to simply do this:</p>

<pre>  my $ah =
      HTML::Mason::ApacheHandler-&gt;new
          ( interp_class =&gt; 'My::Interp',
            my_new_interp_param =&gt; 42,
          );
</pre>
<p>Your new parameter, &quot;my_new_interp_param&quot;, will still be passed to the &quot;My::Interp&quot; constructor, but this also gives ApacheHandler a chance to set various parameters for the Interp object. Of course, you can still override these defaults explicitly:</p>

<pre>  my $ah =
      HTML::Mason::ApacheHandler-&gt;new
          ( interp_class =&gt; 'My::Interp',
            resolver_class =&gt; 'My::Resolver'.
            my_new_interp_param =&gt; 42,
          );
</pre>
<p>If you need access to the interp object's methods directly, it will be always be available via &quot;$ah-&gt;interp&quot;.</p>
