---
title: "Catalyst::Upgrading(3)"
name: "catalyst-upgrading"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-upgrading/"
description: "Catalyst::Upgrading – Instructions for upgrading to the latest Catalyst"
---

<p>Catalyst::Upgrading – Instructions for upgrading to the latest Catalyst</p> <h2>Upgrading to Catalyst 5.90121</h2>
<p>A new &quot;log_stats&quot; method has been added. This will only affect subclasses that have a method with this name added.</p> <h2>Upgrading to Catalyst 5.90100</h2>
<p>We changed the way the middleware stash works so that it no longer localizes the PSGI env hashref. This was done to fix bugs where people set PSGI ENV hash keys and found them to disappear in certain cases. It also means that now if a sub applications sets stash variables, that stash will now bubble up to the parent application. This may be a breaking change for you since previous versions of this code did not allow that. A workaround is to explicitly delete stash keys in your sub application before returning control to the parent application.</p> <h2>Upgrading to Catalyst 5.90097</h2>
<p>In older versions of Catalyst one could construct a URI with a fragment (such as https://localhost/foo/bar#fragment) by using a '#' in the path or final argument, for example:</p>

<pre>    $c-&gt;uri_for($action, 'foo#fragment');
</pre>
<p>This behavior was never documented and would break if using the Unicode plugin, or when adding a query to the arguments:</p>

<pre>    $c-&gt;uri_for($action, 'foo#fragment', +{ a=&gt;1, b=&gt;2});
</pre>
<p>would define a fragment like &quot;#fragment?a=1&amp;b=2&quot;.</p>
<p>When we introduced UTF-8 encoding by default in Catalyst 5.9008x this side effect behavior was broken since we started encoding the '#' when it was part of the URI path.</p>
<p>In version 5.90095 and 5.90096 we attempted to fix this, but all we managed to do was break people with URIs that included '#' as part of the path data, when it was not expected to be a fragment delimiter.</p>
<p>In general Catalyst prefers an explicit specification rather than relying on side effects or domain specific mini languages. As a result we are now defining how to set a fragment for a URI via -&gt;uri_for:</p>

<pre>    $c-&gt;uri_for($action_or_path, \@captures_or_args, @args, \$query, \$fragment);
</pre>
<p>If you are relying on the previous side effect behavior your URLs will now encode the '#' delimiter, which is going to be a breaking change for you. You need to alter your code to match the new specification or modify uri_for for your local case. Patches to solve this are very welcomed, as long as they don't break existing test cases.</p>
<p><b>NOTE</b> If you are using the string form of the first argument:</p>

<pre>    $c-&gt;uri_for('/foo/bar#baz')
</pre>
<p>construction, we do not attempt to encode this and it will make a URL with a fragment of 'baz'.</p> <h2>Upgrading to Catalyst 5.90095</h2>
<p>The method &quot;last_error&quot; in &quot;Catalyst&quot; was actually returning the first error. This has been fixed but there is a small chance it could be a breaking issue for you. If this gives you trouble changing to &quot;shift_errors&quot; is the easiest workaround (although that does modify the error stack so if you are relying on that not being changed you should try something like @{$c-&gt;errors}[-1] instead. Since this method is relatively new and the cases when the error stack actually has more than one error in it, we feel the exposure is very low, but bug reports are very welcomed.</p> <h2>Upgrading to Catalyst 5.90090</h2>
<p>Catalyst::Utils has a new method 'inject_component' which works the same as the method of the same name in CatalystX::InjectComponent. You should start converting any use of the non core method in your code as future changes to Catalyst will be synchronized to the core method first. We reserve the right to cease support of the non core version should we reach a point in time where it cannot be properly supported as an external module. Luckily this should be a trivial search and replace. Change all occurrences of:</p>

<pre>    CatalystX::InjectComponent-&gt;inject(...)
</pre>
<p>Into</p>

<pre>    Catalyst::Utils::inject_component(...)
</pre>
<p>and we expect everything to work the same (we'd consider it not working the same to be a bug, and please report it.)</p>
<p>We also cored features from CatalystX::RoleApplicator to compose a role into the request, response and stats classes. The main difference is that with CatalystX::RoleApplicator you did:</p>

<pre>    package MyApp;
    use Catalyst;
    use CatalystX::RoleApplicator;
    __PACKAGE__-&gt;apply_request_class_roles(
      qw/My::Request::Role Other::Request::Role/);
</pre>
<p>Whereas now we have three class attributes, 'request_class_traits', 'response_class_traits' and 'stats_class_traits', so you use like this (note this value is an ArrayRef)</p>

<pre>    package MyApp;
    use Catalyst;
    __PACKAGE__-&gt;request_class_traits([qw/
      My::Request::Role
      Other::Request::Role/]);
</pre>
<p>(And the same for response_class_traits and stats_class_traits. We left off the traits for Engine, since that class does a lot less nowadays, and dispatcher. If you used those and can share a use case, we'd be likely to support them.</p>
<p>Lastly, we have some of the feature from CatalystX::ComponentsFromConfig in core. This should mostly work the same way in core, except for now the core version does not create an automatic base wrapper class for your configured components (it requires these to be catalyst components and injects them directly. So if you make heavy use of custom base classes in CatalystX::ComponentsFromConfig you might need a bit of work to use the core version (although there is no reason to stop using CatalystX::ComponentsFromConfig since it should continue to work fine and we'd consider issues with it to be bugs). Here's one way to map from CatalystX::ComponentsFromConfig to core:</p>
<p>In CatalystX::ComponentsFromConfig:</p>

<pre>    MyApp-&gt;config(
      'Model::MyClass' =&gt; {
          class =&gt; 'MyClass',
          args =&gt; { %args },
      });
</pre>
<p>and now in core:</p>

<pre>    MyApp-&gt;config(
      inject_components =&gt; {
        'Model::MyClass' =&gt; { from_component =&gt; 'My::Class' },
      },
      'Model::MyClass' =&gt; {
        %args
      },
    );
</pre>
<p>Although the core behavior requires more code, it better separates concerns as well as plays more into core Catalyst expectations of how configuration should look.</p>
<p>Also we added a new develop console mode only warning when you call a component with arguments that don't expect or do anything meaningful with those args. Its possible if you are logging debug mode in production (please don't...) this could add verbosity to those logs if you also happen to be calling for components and passing pointless arguments. We added this warning to help people not make this error and to better understand the component resolution flow.</p> <h2>Upgrading to Catalyst 5.90085</h2>
<p>In this version of Catalyst we made a small change to Chained Dispatching so that when two or more actions all have the same path specification AND they all have <b>Args</b>(0), we break the tie by choosing the last action defined, and not the first one defined. This was done to normalize Chaining to following the 'longest Path wins, and when several actions match the same Path specification we choose the last defined.' rule. Previously <b>Args</b>(0) was hard coded to be a special case such that the first action defined would match (which is not the case when Args is not zero.)</p>
<p>Its possible that this could be a breaking change for you, if you had used action roles (custom or otherwise) to add additional matching rules to differentiate between several <b>Args</b>(0) actions that share the same root action chain. For example if you have code now like this:</p>

<pre>    sub check_default :Chained(/) CaptureArgs(0) { ... }
      sub default_get :Chained('check_default') PathPart('') Args(0) GET {
          pop-&gt;res-&gt;body('get3');
      }
      sub default_post :Chained('check_default') PathPart('') Args(0) POST {
          pop-&gt;res-&gt;body('post3');
      }
      sub chain_default :Chained('check_default') PathPart('') Args(0) {
          pop-&gt;res-&gt;body('chain_default');
      }
</pre>
<p>The way that chaining will work previous is that when two or more equal actions can match, the 'top' one wins. So if the request is &quot;GET .../check_default&quot; BOTH actions 'default_get' AND 'chain_default' would match. To break the tie in the case when Args is 0, we'd previous take the 'top' (or first defined) action. Unfortunately this treatment of <b>Args</b>(0) is special case. In all other cases we choose the 'last defined' action to break a tie. So this version of Catalyst changed the dispatcher to make <b>Args</b>(0) no longer a special case for breaking ties. This means that the above code must now become:</p>

<pre>    sub check_default :Chained(/) CaptureArgs(0) { ... }
      sub chain_default :Chained('check_default') PathPart('') Args(0) {
          pop-&gt;res-&gt;body('chain_default');
      }
      sub default_get :Chained('check_default') PathPart('') Args(0) GET {
          pop-&gt;res-&gt;body('get3');
      }
      sub default_post :Chained('check_default') PathPart('') Args(0) POST {
          pop-&gt;res-&gt;body('post3');
      }
</pre>
<p>If we want it to work as expected (for example we we GET to match 'default_get' and POST to match 'default_post' and any other http Method to match 'chain_default').</p>
<p>In other words <b>Arg</b>(0) and chained actions must now follow the normal rule where in a tie the last defined action wins and you should place all your less defined or 'catch all' actions first.</p>
<p>If this causes you trouble and you can't fix your code to conform, you may set the application configuration setting &quot;use_chained_args_0_special_case&quot; to true and that will revert you code to the previous behavior.</p> <h3>More backwards compatibility options with UTF-8 changes</h3>
<p>In order to give better backwards compatibility with the 5.90080+ UTF-8 changes we've added several configuration options around control of how we try to decode your URL keywords / query parameters.</p>
<p>&quot;do_not_decode_query&quot;</p>
<p>If true, then do not try to character decode any wide characters in your request URL query or keywords. Most readings of the relevant specifications suggest these should be UTF-* encoded, which is the default that Catalyst will use, however if you are creating a lot of URLs manually or have external evil clients, this might cause you trouble. If you find the changes introduced in Catalyst version 5.90080+ break some of your query code, you may disable the UTF-8 decoding globally using this configuration.</p>
<p>This setting takes precedence over &quot;default_query_encoding&quot; and &quot;decode_query_using_global_encoding&quot;</p>
<p>&quot;default_query_encoding&quot;</p>
<p>By default we decode query and keywords in your request URL using UTF-8, which is our reading of the relevant specifications. This setting allows one to specify a fixed value for how to decode your query. You might need this if you are doing a lot of custom encoding of your URLs and not using UTF-8.</p>
<p>This setting take precedence over &quot;decode_query_using_global_encoding&quot;.</p>
<p>&quot;decode_query_using_global_encoding&quot;</p>
<p>Setting this to true will default your query decoding to whatever your general global encoding is (the default is UTF-8).</p> <h2>Upgrading to Catalyst 5.90080</h2>
<p>UTF8 encoding is now default. For temporary backwards compatibility, if this change is causing you trouble, you can disable it by setting the application configuration option to undef:</p>

<pre>    MyApp-&gt;config(encoding =&gt; undef);
</pre>
<p>But please consider this a temporary measure since it is the intention that UTF8 is enabled going forwards and the expectation is that other ecosystem projects will assume this as well. At some point you application will not correctly function without this setting.</p>
<p>As of 5.90084 we've added two additional configuration flags for more selective control over some encoding changes: 'skip_body_param_unicode_decoding' and 'skip_complex_post_part_handling'. You may use these to more selectively disable new features while you are seeking a long term fix. Please review CONFIGURATION in Catalyst.</p>
<p>For further information, please see Catalyst::UTF8</p>
<p>A number of projects in the wider ecosystem required minor updates to be able to work correctly. Here's the known list:</p>
<p>Catalyst::View::TT, Catalyst::View::Mason, Catalyst::View::HTML::Mason, Catalyst::View::Xslate, Test::WWW::Mechanize::Catalyst</p>
<p>You will need to update to modern versions in most cases, although quite a few of these only needed minor test case and documentation changes so you will need to review the changelog of each one that is relevant to you to determine your true upgrade needs.</p> <h2>Upgrading to Catalyst 5.90060</h2>
<p>Starting in the v5.90059_001 development release, the regexp dispatch type is no longer automatically included as a dependency. If you are still using this dispatch type, you need to add Catalyst::DispatchType::Regex into your build system.</p>
<p>The standalone distribution of Regexp will be supported for the time being, but should we find that supporting it prevents us from moving Catalyst forward in necessary ways, we reserve the right to drop that support. It is highly recommended that you use this last stage of deprecation to change your code.</p> <h2>Upgrading to Catalyst 5.90040</h2> <h3>Catalyst::Plugin::Unicode::Encoding is now core</h3>
<p>The previously stand alone Unicode support module Catalyst::Plugin::Unicode::Encoding has been brought into core as a default plugin. Going forward, all you need is to add a configuration setting for the encoding type. For example:</p>

<pre>    package Myapp::Web;
    use Catalyst;
    __PACKAGE__-&gt;config( encoding =&gt; 'UTF-8' );
</pre>
<p>Please note that this is different from the old stand alone plugin which applied &quot;UTF-8&quot; encoding by default (that is, if you did not set an explicit &quot;encoding&quot; configuration value, it assumed you wanted UTF-8). In order to preserve backwards compatibility you will need to explicitly turn it on via the configuration setting. THIS MIGHT CHANGE IN THE FUTURE, so please consider starting to test your application with proper UTF-8 support and remove all those crappy hacks you munged into the code because you didn't know the Plugin existed :)</p>
<p>For people that are using the Plugin, you will note a startup warning suggesting that you can remove it from the plugin list. When you do so, please remember to add the configuration setting, since you can no longer rely on the default being UTF-8. We'll add it for you if you continue to use the stand alone plugin and we detect this, but this backwards compatibility shim will likely be removed in a few releases (trying to clean up the codebase after all).</p>
<p>If you have trouble with any of this, please bring it to the attention of the Catalyst maintainer group.</p> <h3>basic async and event loop support</h3>
<p>This version of Catalyst offers some support for using AnyEvent and IO::Async event loops in your application. These changes should work fine for most applications however if you are already trying to perform some streaming, minor changes in this area of the code might affect your functionality. Please see Catalyst::Response\write_fh for more and for a basic example.</p>
<p>We consider this feature experimental. We will try not to break it, but we reserve the right to make necessary changes to fix major issues that people run into when the use this functionality in the wild.</p> <h2>Upgrading to Catalyst 5.90030</h2> <h3>Regex dispatch type is deprecated.</h3>
<p>The Regex dispatchtype (Catalyst::DispatchType::Regex) has been deprecated.</p>
<p>You are encouraged to move your application to Chained dispatch (Catalyst::DispatchType::Chained).</p>
<p>If you cannot do so, please add a dependency to Catalyst::DispatchType::Regex to your application's Makefile.PL</p> <h2>Upgrading to Catalyst 5.9</h2>
<p>The major change is that Plack, a toolkit for using the PSGI specification, now replaces most of the subclasses of Catalyst::Engine. If you are using one of the standard subclasses of Catalyst::Engine this should be a straightforward upgrade for you. It was a design goal for this release to preserve as much backwards compatibility as possible. However, since Plack is different from Catalyst::Engine, it is possible that differences exist for edge cases. Therefore, we recommend that care be taken with this upgrade and that testing should be greater than would be the case with a minor point update. Please inform the Catalyst developers of any problems so that we can fix them and incorporate tests.</p>
<p>It is highly recommended that you become familiar with the Plack ecosystem and documentation. Being able to take advantage of Plack development and middleware is a major bonus to this upgrade. Documentation about how to take advantage of Plack::Middleware by writing your own &quot;.psgi&quot; file is contained in Catalyst::PSGI.</p>
<p>If you have created a custom subclass of &lt;Catalyst:Engine&gt;, you will need to convert it to be a subclass of Plack::Handler.</p>
<p>If you are using the Plack engine, Catalyst::Engine::PSGI, this new release supersedes that code.</p>
<p>If you are using a subclass of Catalyst::Engine that is aimed at nonstandard or internal/testing uses, such as Catalyst::Engine::Embeddable, you should still be able to continue using that engine.</p>
<p>Advice for specific subclasses of Catalyst::Engine follows:</p> <h3>Upgrading the FastCGI Engine</h3>
<p>No upgrade is needed if your myapp_fastcgi.pl script is already upgraded to use Catalyst::Script::FastCGI.</p> <h3>Upgrading the mod_perl / Apache Engines</h3>
<p>The engines that are built upon the various iterations of mod_perl, Catalyst::Engine::Apache::MP13 (for mod_perl 1, and Apache 1.x) and Catalyst::Engine::Apache2::MP20 (for mod_perl 2, and Apache 2.x), should be seamless upgrades and will work using Plack::Handler::Apache1 or Plack::Handler::Apache2 as required.</p>
<p>Catalyst::Engine::Apache2::MP19, however, is no longer supported, as Plack does not support mod_perl version 1.99. This is unlikely to be a problem for anyone, as 1.99 was a brief beta-test release for mod_perl 2, and all users of mod_perl 1.99 are encouraged to upgrade to a supported release of Apache 2 and mod_perl 2.</p> <h3>Upgrading the HTTP Engine</h3>
<p>The default development server that comes with the Catalyst distribution should continue to work as expected with no changes as long as your &quot;myapp_server&quot; script is upgraded to use Catalyst::Script::HTTP.</p> <h3>Upgrading the CGI Engine</h3>
<p>If you were using Catalyst::Engine::CGI there is no upgrade needed if your myapp_cgi.pl script is already upgraded to use Catalyst::Script::CGI.</p> <h3>Upgrading Catalyst::Engine::HTTP::Prefork</h3>
<p>If you were using Catalyst::Engine::HTTP::Prefork then Starman is automatically loaded. You should (at least) change your &quot;Makefile.PL&quot; to depend on Starman.</p>
<p>You can regenerate your &quot;myapp_server.pl&quot; script with &quot;catalyst.pl&quot; and implement a &quot;MyApp::Script::Server&quot; class that looks like this:</p>

<pre>    package MyApp::Script::Server;
    use Moose;
    use namespace::autoclean;
    extends 'CatalystX::Script::Server::Starman';
    1;
</pre>
<p>This takes advantage of the new script system, and will add a number of options to the standard server script as extra options are added by Starman.</p>
<p>More information about these options can be seen at &quot;SYNOPSIS&quot; in CatalystX::Script::Server::Starman.</p>
<p>An alternate route to implement this functionality is to write a simple .psgi file for your application, and then use the plackup utility to start the server.</p> <h3>Upgrading the PSGI Engine</h3>
<p>If you were using Catalyst::Engine::PSGI, this new release supersedes this engine in supporting Plack. By default the Engine is now always Plack. As a result, you can remove the dependency on Catalyst::Engine::PSGI in your &quot;Makefile.PL&quot;.</p>
<p>Applications that were using Catalyst::Engine::PSGI previously should entirely continue to work in this release with no changes.</p>
<p>However, if you have an &quot;app.psgi&quot; script, then you no longer need to specify the PSGI engine. Instead, the Catalyst application class now has a new method &quot;psgi_app&quot; which returns a PSGI compatible coderef which you can wrap in the middleware of your choice.</p>
<p>Catalyst will use the .psgi for your application if it is located in the &quot;home&quot; directory of the application.</p>
<p>For example, if you were using Catalyst::Engine::PSGI in the past, you will have written (or generated) a &quot;script/myapp.psgi&quot; file similar to this one:</p>

<pre>    use Plack::Builder;
    use MyCatalytApp;
    MyCatalystApp-&gt;setup_engine('PSGI');
    builder {
        enable ... # enable your desired middleware
        sub { MyCatalystApp-&gt;run(@_) };
    };
</pre>
<p>Instead, you now say:</p>

<pre>    use Plack::Builder;
    use MyCatalystApp;
    builder {
        enable ... #enable your desired middleware
        MyCatalystApp-&gt;psgi_app;
    };
</pre>
<p>In the simplest case:</p>

<pre>    MyCatalystApp-&gt;setup_engine('PSGI');
    my $app = sub { MyCatalystApp-&gt;run(@_) }
</pre>
<p>becomes</p>

<pre>    my $app = MyCatalystApp-&gt;psgi_app(@_);
</pre>
<p><b>NOT</b>:</p>

<pre>    my $app = sub { MyCatalystApp-&gt;psgi_app(@_) };
    # If you make ^^ this mistake, your app won't work, and will confuse the hell out of you!
</pre>
<p>You can now move &quot;script/myapp.psgi&quot; to &quot;myapp.psgi&quot;, and the built-in Catalyst scripts and your test suite will start using your .psgi file.</p>
<p><b>NOTE:</b> If you rename your .psgi file without these modifications, then any tests run via Catalyst::Test will not be compatible with the new release, and will result in the development server starting, rather than the expected test running.</p>
<p><b>NOTE:</b> If you are directly accessing &quot;$c-&gt;req-&gt;env&quot; to get the PSGI environment then this accessor is moved to &quot;$c-&gt;engine-&gt;env&quot;, you will need to update your code.</p> <h3>Engines which are known to be broken</h3>
<p>The following engines <b>DO NOT</b> work as of Catalyst version 5.9. The core team will be happy to work with the developers and/or users of these engines to help them port to the new Plack/Engine system, but for now, applications which are currently using these engines <b>WILL NOT</b> run without modification to the engine code.</p>
<dl> 
<dt>Catalyst::Engine::Wx</dt> 
 
<dt>Catalyst::Engine::Zeus</dt> 
 
<dt>Catalyst::Engine::JobQueue::POE</dt> 
 
<dt>Catalyst::Engine::XMPP2</dt> 
 
<dt>Catalyst::Engine::SCGI</dt> 

</dl> <h3>Engines with unknown status</h3>
<p>The following engines are untested or have unknown compatibility. Reports are highly encouraged:</p>
<dl> 
<dt>Catalyst::Engine::Mojo</dt> 
 
<dt>Catalyst::Engine::Server (marked as Deprecated)</dt> 
 
<dt>Catalyst::Engine::HTTP::POE (marked as Deprecated)</dt> 

</dl> <h3>Plack functionality</h3>
<p>See Catalyst::PSGI.</p> <h3>Tests in 5.9</h3>
<p>Tests should generally work the same in Catalyst 5.9, but there are some differences.</p>
<p>Previously, if using Catalyst::Test and doing local requests (against a local server), if the application threw an exception then this exception propagated into the test.</p>
<p>This behavior has been removed, and now a 500 response will be returned to the test. This change standardizes behavior, so that local test requests behave similarly to remote requests.</p> <h2>Upgrading to Catalyst 5.80</h2>
<p>Most applications and plugins should run unaltered on Catalyst 5.80.</p>
<p>However, a lot of refactoring work has taken place, and several changes have been made which could cause incompatibilities. If your application or plugin is using deprecated code, or relying on side effects, then you could have issues upgrading to this release.</p>
<p>Most issues found with existing components have been easy to solve. This document provides a complete description of behavior changes which may cause compatibility issues, and of new Catalyst warnings which might be unclear.</p>
<p>If you think you have found an upgrade-related issue which is not covered in this document, please email the Catalyst list to discuss the problem.</p> <h2>Moose features</h2> <h3>Application class roles</h3>
<p>You can only apply method modifiers after the application's &quot;-&gt;setup&quot; method has been called. This means that modifiers will not work with methods run during the call to &quot;-&gt;setup&quot;.</p>
<p>See Catalyst::Manual::ExtendingCatalyst for more information about using Moose in your applications.</p> <h3>Controller actions in Moose roles</h3>
<p>You can use MooseX::MethodAttributes::Role if you want to declare actions inside Moose roles.</p> <h3>Using Moose in Components</h3>
<p>The correct way to use Moose in a component in a both forward and backwards compatible way is:</p>

<pre>    package TestApp::Controller::Root;
    use Moose;
    BEGIN { extends 'Catalyst::Component' }; # Or ::Controller, or whatever
</pre>
<p>See &quot;Components which inherit from Moose::Object before Catalyst::Component&quot;.</p> <h2>Known backwards compatibility breakages</h2> <h3>Applications in a single file</h3>
<p>Applications must be in their own file, and loaded at compile time. This issue generally only affects the tests of CPAN distributions. Your application will fail if you try to define an application inline in a block, and use plugins which supply a &quot; new &quot; method, then use that application latter in tests within the same file.</p>
<p>This is due to the fact that Catalyst is inlining a new method on your application class allowing it to be compatible with Moose. The method used to do this changed in 5.80004 to avoid the possibility of reporting an 'Unknown Error' if your application failed to compile.</p> <h3>Issues with Class::C3</h3>
<p>Catalyst 5.80 uses the Algorithm::C3 method dispatch order. This is built into Perl 5.10, and comes via Class::C3 for Perl 5.8. This replaces NEXT with Class::C3::Adopt::NEXT, forcing all components to resolve methods using C3, rather than the unpredictable dispatch order of NEXT.</p>
<p>This issue manifests itself by your application failing to start due to an error message about having a non-linear @ISA.</p>
<p>The Catalyst plugin most often causing this is Catalyst::Plugin::Session::Store::FastMmap - if you are using this plugin and see issues, then please upgrade your plugins, as it has been fixed. Note that Makefile.PL in the distribution will warn about known incompatible components.</p>
<p>This issue can, however, be found in your own application - the only solution is to go through each base class of the class the error was reported against, until you identify the ones in conflict, and resolve them.</p>
<p>To be able to generate a linear @ISA, the list of superclasses for each class must be resolvable using the C3 algorithm. Unfortunately, when superclasses are being used as mixins (to add functionality used in your class), and with multiple inheritance, it is easy to get this wrong.</p>
<p>Most common is the case of:</p>

<pre>    package Component1; # Note, this is the common case
    use base qw/Class::Accessor::Fast Class::Data::Inheritable/;
    package Component2; # Accidentally saying it this way causes a failure
    use base qw/Class::Data::Inheritable Class::Accessor::Fast/;
    package GoesBang;
    use base qw/Component1 Component2/;
</pre>
<p>Any situation like this will cause your application to fail to start.</p>
<p>For additional documentation about this issue, and how to resolve it, see Class::C3::Adopt::NEXT.</p> <h3>Components which inherit from Moose::Object before Catalyst::Component</h3>
<p>Moose components which say:</p>

<pre>    package TestApp::Controller::Example;
    use Moose;
    extends qw/Moose::Object Catalyst::Component/;
</pre>
<p>to use the constructor provided by Moose, while working (if you do some hacks with the &quot; BUILDARGS &quot; method), will not work with Catalyst 5.80 as &quot;Catalyst::Component&quot; inherits from &quot;Moose::Object&quot;, and so  @ISA  fails to linearize.</p>
<p>The correct way to use Moose in a component in a both forward and backwards compatible way is:</p>

<pre>    package TestApp::Controller::Root;
    use Moose;
    BEGIN { extends 'Catalyst::Component' }; # Or ::Controller, or whatever
</pre>
<p>Note that the &quot; extends &quot; declaration needs to occur in a begin block for attributes to operate correctly.</p>
<p>This way you do not inherit directly from &quot;Moose::Object&quot; yourself. Having components which do not inherit their constructor from &quot;Catalyst::Component&quot; is <b>unsupported</b>, and has never been recommended, therefore you're on your own if you're using this technique. You'll need to detect the version of Catalyst your application is running, and deal with it appropriately.</p>
<p>You also don't get the Moose::Object constructor, and therefore attribute initialization will not work as normally expected. If you want to use Moose attributes, then they need to be made lazy to correctly initialize.</p>
<p>Note that this only applies if your component needs to maintain component backwards compatibility for Catalyst versions before 5.71001 - in 5.71001 attributes work as expected, and the BUILD method is called normally (although BUILDARGS is not).</p>
<p>If you depend on Catalyst 5.8, then <b>all</b> Moose features work as expected.</p>
<p>You will also see this issue if you do the following:</p>

<pre>    package TestApp::Controller::Example;
    use Moose;
    use base 'Catalyst::Controller';
</pre>
<p>as &quot; use base &quot; appends to @ISA.</p>
<p><i>use Moose in MyApp</i></p>
<p>Similar to the above, this will also fail:</p>

<pre>    package MyApp;
    use Moose;
    use Catalyst qw/
      ConfigLoader
    /;
    __PACKAGE__-&gt;setup;
</pre>
<p>If you need to use Moose in your application class (e.g. for method modifiers etc.) then the correct technique is:</p>

<pre>    package MyApp;
    use Moose;
    use Catalyst;
    extends 'Catalyst';
    __PACKAGE__-&gt;config( name =&gt; 'MyApp' );
    __PACKAGE__-&gt;setup(qw/
        ConfigLoader
    /);
</pre> <h3>Anonymous closures installed directly into the symbol table</h3>
<p>If you have any code which installs anonymous subroutine references directly into the symbol table, you may encounter breakages. The simplest solution is to use Sub::Name to name the subroutine. Example:</p>

<pre>    # Original code, likely to break:
    my $full_method_name = join('::', $package_name, $method_name);
    *$full_method_name = sub { ... };
    # Fixed Code
    use Sub::Name 'subname';
    my $full_method_name = join('::',$package_name, $method_name);
    *$full_method_name = subname $full_method_name, sub { ... };
</pre>
<p>Additionally, you can take advantage of Catalyst's use of Class::MOP and install the closure using the appropriate metaclass. Example:</p>

<pre>    use Class::MOP;
    my $metaclass = Moose::Meta::Class-&gt;initialize($package_name);
    $metaclass-&gt;add_method($method_name =&gt; sub { ... });
</pre> <h3>Hooking into application setup</h3>
<p>To execute code during application start-up, the following snippet in MyApp.pm used to work:</p>

<pre>    sub setup {
        my ($class, @args) = @_;
        $class-&gt;NEXT::setup(@args);
        ... # things to do after the actual setup
    }
</pre>
<p>With Catalyst 5.80 this won't work anymore, because Catalyst no longer uses NEXT.pm for method resolution. The functionality was only ever originally operational as NEXT remembers what methods have already been called, and will not call them again.</p>
<p>Using this now causes infinite recursion between MyApp::setup and Catalyst::setup, due to other backwards compatibility issues related to how plugin setup works. Moose method modifiers like &quot;before|after|around setup =&gt; sub { ... };&quot; also will not operate correctly on the setup method.</p>
<p>The right way to do it is this:</p>

<pre>    after setup_finalize =&gt; sub {
        ... # things to do after the actual setup
    };
</pre>
<p>The setup_finalize hook was introduced as a way to avoid this issue.</p> <h3>Components with a new method which returns false</h3>
<p>Previously, if you had a component which inherited from Catalyst::COMPONENT, but overrode the new method to return false, then your class's configuration would be blessed into a hash on your behalf, and this would be returned from the COMPONENT method.</p>
<p>This behavior makes no sense, and so has been removed. Implementing your own &quot; new &quot; method in components is <b>highly</b> discouraged. Instead, you should inherit the new method from Catalyst::Component, and use Moose's BUILD functionality and/or Moose attributes to perform any construction work necessary for your class.</p> <h3>__PACKAGE__-&gt;mk_accessor('meta');</h3>
<p>Won't work due to a limitation of Moose. This is currently being fixed inside Moose.</p> <h3>Class::Data::Inheritable side effects</h3>
<p>Previously, writing to a class data accessor would copy the accessor method down into your package.</p>
<p>This behavior has been removed. While the class data is still stored per-class, it is stored on the metaclass of the class defining the accessor.</p>
<p>Therefore anything relying on the side effect of the accessor being copied down will be broken.</p>
<p>The following test demonstrates the problem:</p>

<pre>    {
        package BaseClass;
        use base qw/Class::Data::Inheritable/;
        __PACKAGE__-&gt;mk_classdata('foo');
    }
    {
        package Child;
        use base qw/BaseClass/;
    }
    BaseClass-&gt;foo('base class');
    Child-&gt;foo('sub class');
    use Test::More;
    isnt(BaseClass-&gt;can('foo'), Child-&gt;can('foo'));
</pre> <h3>Extending Catalyst::Request or other classes in an ad hoc manner using mk_accessors</h3>
<p>Previously, it was possible to add additional accessors to Catalyst::Request (or other classes) by calling the mk_accessors class method.</p>
<p>This is no longer supported - users should make a subclass of the class whose behavior they would like to change, rather than globally polluting the Catalyst objects.</p> <h3>Confused multiple inheritance with Catalyst::Component::COMPONENT</h3>
<p>Previously, Catalyst's COMPONENT method would delegate to the method on the right hand side, which could then delegate back again with NEXT. This is poor practice, and in addition, makes no sense with C3 method dispatch order, and is therefore no longer supported.</p>
<p>If a COMPONENT method is detected in the inheritance hierarchy to the right hand side of Catalyst::Component::COMPONENT, then the following warning message will be emitted:</p>

<pre>    There is a COMPONENT method resolving after Catalyst::Component
    in ${next_package}.
</pre>
<p>The correct fix is to re-arrange your class's inheritance hierarchy so that the COMPONENT method you would like to inherit is the first (left-hand most) COMPONENT method in your @ISA.</p> <h3>Development server relying on environment variables</h3>
<p>Previously, the development server would allow propagation of system environment variables into the request environment, this has changed with the adoption of Plack. You can use Plack::Middleware::ForceEnv to achieve the same effect.</p> <h2>WARNINGS</h2> <h3>Actions in your application class</h3>
<p>Having actions in your application class will now emit a warning at application startup as this is deprecated. It is highly recommended that these actions are moved into a MyApp::Controller::Root (as demonstrated by the scaffold application generated by catalyst.pl).</p>
<p>This warning, also affects tests. You should move actions in your test, creating a myTest::Controller::Root, like the following example:</p>

<pre>    package MyTest::Controller::Root;
    use strict;
    use warnings;
    use parent 'Catalyst::Controller';
    __PACKAGE__-&gt;config(namespace =&gt; '');
    sub action : Local {
        my ( $self, $c ) = @_;
        $c-&gt;do_something;
    }
    1;
</pre> <h3>::[MVC]:: naming scheme</h3>
<p>Having packages called MyApp::[MVC]::XX is deprecated and can no longer be generated by catalyst.pl</p>
<p>This is still supported, but it is recommended that you rename your application components to Model/View/Controller.</p>
<p>A warning will be issued at application startup if the ::[MVC]:: naming scheme is in use.</p> <h3>Catalyst::Base</h3>
<p>Any code using Catalyst::Base will now emit a warning; this module will be removed in a future release.</p> <h3>Methods in Catalyst::Dispatcher</h3>
<p>The following methods in Catalyst::Dispatcher are implementation details, which may change in the 5.8X release series, and therefore their use is highly deprecated.</p>
<dl> 
<dt>tree</dt> 
 
<dt>dispatch_types</dt> 
 
<dt>registered_dispatch_types</dt> 
 
<dt>method_action_class</dt> 
 
<dt>action_hash</dt> 
 
<dt>container_hash</dt> 

</dl>
<p>The first time one of these methods is called, a warning will be emitted:</p>

<pre>    Class $class is calling the deprecated method Catalyst::Dispatcher::$public_method_name,
    this will be removed in Catalyst 5.9
</pre>
<p>You should <b>NEVER</b> be calling any of these methods from application code.</p>
<p>Plugin authors and maintainers whose plugins currently call these methods should change to using the public API, or, if you do not feel the public API adequately supports your use case, please email the development list to discuss what API features you need so that you can be appropriately supported.</p> <h3>Class files with names that don't correspond to the packages they define</h3>
<p>In this version of Catalyst, if a component is loaded from disk, but no symbols are defined in that component's name space after it is loaded, this warning will be issued:</p>

<pre>    require $class was successful but the package is not defined.
</pre>
<p>This is to protect against confusing bugs caused by mistyping package names, and will become a fatal error in a future version.</p>
<p>Please note that 'inner packages' (via Devel::InnerPackage) are still fully supported; this warning is only issued when component file naming does not map to <b>any</b> of the packages defined within that component.</p> <h3>$c-&gt;plugin method</h3>
<p>Calling the plugin method is deprecated, and calling it at run time is <b>highly</b> <b>deprecated</b>.</p>
<p>Instead you are recommended to use Catalyst::Model::Adaptor or similar to compose the functionality you need outside of the main application name space.</p>
<p>Calling the plugin method will not be supported past Catalyst 5.81.</p>
