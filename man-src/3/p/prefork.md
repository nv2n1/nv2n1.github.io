---
title: "prefork(3)"
name: "prefork"
section: "3"
letter: "p"
url: "/docs/linux/man/3-prefork/"
description: "prefork – Optimized module loading for forking or non-forking processes"
---

<p>prefork – Optimized module loading for forking or non-forking processes</p> <h2>SYNOPSIS</h2>
<p>In a module that normally delays module loading with require</p><pre><code>  # Module Foo::Bar only uses This::That 25% of the time.
  # We want to preload in in forking scenarios (like mod_perl), but
  # we want to delay loading in non-forking scenarios (like CGI)
  use prefork 'This::That';
  
  sub do_something {
      my $arg = shift;
  
      # Load the module at run-time as normal
      if ( $special_case ) {
          require This::That;
          This::That::blah(@_);
      }
  }
  
  # Register a module to be loaded before forking directly
  prefork::prefork('Module::Name');</code></pre><p>In a script or module that is going to be forking.</p><pre><code>  package Module::Forker;
  
  # Enable forking mode
  use prefork ':enable';
  
  # Or call it directly
  prefork::enable();</code></pre><p>In a third-party run-time loader</p><pre><code>  package Runtime::Loader;
  
  use prefork ();
  prefork::notify( \&amp;load_everything );
  
  ...
  
  sub load_everything { ... }
  
  1;</code></pre><h2>INTRODUCTION</h2>
<p>The task of optimizing module loading in Perl tends to move in two different directions, depending on the context.</p>
<p>In a procedural context, such as scripts and CGI-type situations, you can improve the load times and memory usage by loading a module at run-time, only once you are sure you will need it.</p>
<p>In the other common load profile for perl applications, the application will start up and then fork off various worker processes. To take full advantage of memory copy-on-write features, the application should load as many modules as possible before forking to prevent them consuming memory in multiple worker processes.</p>
<p>Unfortunately, the strategies used to optimise for these two load profiles are diametrically opposed. What improves a situation for one tends to make life worse for the other.</p> <h2>DESCRIPTION</h2>
<p>The &quot;prefork&quot; pragma is intended to allow module writers to optimise module loading for <b>both</b> scenarios with as little additional code as possible.</p>
<p>prefork.pm is intended to serve as a central and optional marshalling point for state detection (are we running in compile-time or run-time mode) and to act as a relatively light-weight module loader.</p> <h3>Loaders and Forkers</h3>
<p>&quot;prefork&quot; is intended to be used in two different ways.</p>
<p>The first is by a module that wants to indicate that another module should be loaded before forking. This is known as a &quot;Loader&quot;.</p>
<p>The other is a script or module that will be initiating the forking. It will tell prefork.pm that it is either going to fork, or is about to fork, or for some other reason all modules previously mentioned by the Loaders should be loaded immediately.</p> <h3>Usage as a Pragma</h3>
<p>A Loader can register a module to be loaded using the following</p>

<pre>  use prefork 'My::Module';
</pre>
<p>The same thing can be done in such a way as to not require prefork being installed, but taking advantage of it if it is.</p>

<pre>  eval &quot;use prefork 'My::Module';&quot;;
</pre>
<p>A Forker can indicate that it will be forking with the following</p>

<pre>  use prefork ':enable';
</pre>
<p>In any use of &quot;prefork&quot; as a pragma, you can only pass a single value as argument. Any additional arguments will be ignored. (This may throw an error in future versions).</p> <h3>Compatibility with mod_perl and others</h3>
<p>Part of the design of &quot;prefork&quot;, and its minimalistic nature, is that it is intended to work easily with existing modules, needing only small changes.</p>
<p>For example, &quot;prefork&quot; itself will detect the $ENV{MOD_PERL} environment variable and automatically start in forking mode.</p>
<p>prefork has support for integrating with third-party modules, such as Class::Autouse. The &quot;notify&quot; function allows these run-time loaders to register callbacks, to be called once prefork enters forking mode.</p>
<p>The synopsis entry above describes adding support for prefork.pm as a dependency. To allow your third-party module loader without a dependency and only if it is installed use the following:</p>

<pre>  eval { require prefork; }
  prefork::notify( \&amp;function ) unless $@;
</pre> <h3>Using prefork.pm</h3>
<p>From the Loader side, it is fairly simple. prefork becomes a dependency for your module, and you use it as a pragma as documented above.</p>
<p>For the Forker, you have two options. Use as a dependency or optional use.</p>
<p>In the dependency case, you add prefork as a dependency and use it as a pragma with the ':enable' option.</p>
<p>To add only optional support for prefork, without requiring it to be installed, you should wait until the moment just before you fork and then call &quot;prefork::enable&quot; directly ONLY if it is loaded.</p>

<pre>  # Load modules if any use the prefork pragma.
  prefork::enable() if $INC{prefork.pm};
</pre>
<p>This will cause the modules to be loaded ONLY if there are any modules that need to be loaded. The main advantage of the dependency version is that you only need to enable the module once, and not before each fork.</p>
<p>If you wish to have your own module leverage off the forking-detection that prefork provides, you can also do the following.</p>

<pre>  use prefork;
  if ( $prefork::FORKING ) {
      # Complete some preparation task
  }
</pre> <h3>Modules that are prefork-aware</h3>
<dl> 
<dt>mod_perl/mod_perl2</dt> 
 
<dt>Class::Autouse</dt> 

</dl> <h2>FUNCTIONS</h2> <h3>prefork $module</h3>
<p>The 'prefork' function indicates that a module should be loaded before the process will fork. If already in forking mode the module will be loaded immediately.</p>
<p>Otherwise it will be added to a queue to be loaded later if it receives instructions that it is going to be forking.</p>
<p>Returns true on success, or dies on error.</p> <h3>enable</h3>
<p>The &quot;enable&quot; function indicates to the prefork module that the process is going to fork, possibly immediately.</p>
<p>When called, prefork.pm will immediately load all outstanding modules, and will set a flag so that any further 'prefork' calls will load the module at that time.</p>
<p>Returns true, dying as normal is there is a problem loading a module.</p> <h3>notify &amp;function</h3>
<p>The &quot;notify&quot; function is used to integrate support for modules other than prefork.pm itself.</p>
<p>A module loader calls the notify function, passing it a reference to a &quot;CODE&quot; reference (either anon or a function reference). &quot;prefork&quot; will store this CODE reference, and execute it immediately as soon as it knows it is in forking-mode, but after it loads its own modules.</p>
<p>Callbacks are called in the order they are registered.</p>
<p>Normally, this will happen as soon as the &quot;enable&quot; function is called.</p>
<p>However, you should be aware that if prefork is <b>already</b> in preforking mode at the time that the notify function is called, prefork.pm will execute the function immediately.</p>
<p>This means that any third party module loader should be fully loaded and initialised <b>before</b> the callback is provided to &quot;notify&quot;.</p>
<p>Returns true if the function is stored, or dies if not passed a &quot;CODE&quot; reference, or the callback is already set in the notify queue.</p> <h2>TO DO</h2>
<p>- Add checks for more pre-forking situations</p> <h2>SUPPORT</h2>
<p>Bugs should be always submitted via the CPAN bug tracker, located at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=prefork&gt;</p>
<p>For other issues, or commercial enhancement or support, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Thank you to Phase N Australia (&lt;http://phase-n.com/&gt;) for permitting the open sourcing and release of this distribution.</p>
<p>Copyright 2004 - 2009 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
