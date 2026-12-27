---
title: "Test2(3)"
name: "test2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2/"
description: "Test2 – Framework for writing test tools that all work together."
---

<p>Test2 – Framework for writing test tools that all work together.</p> <h2>DESCRIPTION</h2>
<p>Test2 is a new testing framework produced by forking Test::Builder, completely refactoring it, adding many new features and capabilities.</p> <h3>WHAT IS NEW?</h3>
<dl> 
<dt>Easier to test new testing tools.</dt> 
<dd>From the beginning Test2 was built with introspection capabilities. With Test::Builder it was difficult at best to capture test tool output for verification. Test2 Makes it easy with Test2::API::intercept().</dd> 
<dt>Better diagnostics capabilities.</dt> 
<dd>Test2 uses an Test2::API::Context object to track filename, line number, and tool details. This object greatly simplifies tracking for where errors should be reported.</dd> 
<dt>Event driven.</dt> 
<dd>Test2 based tools produce events which get passed through a processing system before being output by a formatter. This event system allows for rich plugin and extension support.</dd> 
<dt>More complete API.</dt> 
<dd>Test::Builder only provided a handful of methods for generating lines of TAP. Test2 took inventory of everything people were doing with Test::Builder that required hacking it up. Test2 made public API functions for nearly all the desired functionality people didn't previously have.</dd> 
<dt>Support for output other than TAP.</dt> 
<dd>Test::Builder assumed everything would end up as TAP. Test2 makes no such assumption. Test2 provides ways for you to specify alternative and custom formatters.</dd> 
<dt>Subtest implementation is more sane.</dt> 
<dd>The Test::Builder implementation of subtests was certifiably insane. Test2 uses a stacked event hub system that greatly improves how subtests are implemented.</dd> 
<dt>Support for threading/forking.</dt> 
<dd>Test2 support for forking and threading can be turned on using Test2::IPC. Once turned on threading and forking operate sanely and work as one would expect.</dd>
</dl> <h2>GETTING STARTED</h2>
<p>If you are interested in writing tests using new tools then you should look at Test2::Suite. Test2::Suite is a separate cpan distribution that contains many tools implemented on Test2.</p>
<p>If you are interested in writing new tools you should take a look at Test2::API first.</p> <h2>NAMESPACE LAYOUT</h2>
<p>This describes the namespace layout for the Test2 ecosystem. Not all the namespaces listed here are part of the Test2 distribution, some are implemented in Test2::Suite.</p> <h3>Test2::Tools::</h3>
<p>This namespace is for sets of tools. Modules in this namespace should export tools like ok() and is(). Most things written for Test2 should go here. Modules in this namespace <b>MUST NOT</b> export subs from other tools. See the &quot;Test2::Bundle::&quot; namespace if you want to do that.</p> <h3>Test2::Plugin::</h3>
<p>This namespace is for plugins. Plugins are modules that change or enhance the behavior of Test2. An example of a plugin is a module that sets the encoding to utf8 globally. Another example is a module that causes a bail-out event after the first test failure.</p> <h3>Test2::Bundle::</h3>
<p>This namespace is for bundles of tools and plugins. Loading one of these may load multiple tools and plugins. Modules in this namespace should not implement tools directly. In general modules in this namespace should load tools and plugins, then re-export things into the consumers namespace.</p> <h3>Test2::Require::</h3>
<p>This namespace is for modules that cause a test to be skipped when conditions do not allow it to run. Examples would be modules that skip the test on older perls, or when non-essential modules have not been installed.</p> <h3>Test2::Formatter::</h3>
<p>Formatters live under this namespace. Test2::Formatter::TAP is the only formatter currently. It is acceptable for third party distributions to create new formatters under this namespace.</p> <h3>Test2::Event::</h3>
<p>Events live under this namespace. It is considered acceptable for third party distributions to add new event types in this namespace.</p> <h3>Test2::Hub::</h3>
<p>Hub subclasses (and some hub utility objects) live under this namespace. It is perfectly reasonable for third party distributions to add new hub subclasses in this namespace.</p> <h3>Test2::IPC::</h3>
<p>The IPC subsystem lives in this namespace. There are not many good reasons to add anything to this namespace, with exception of IPC drivers.</p>
<p><i>Test2::IPC::Driver::</i></p>
<p>IPC drivers live in this namespace. It is fine to create new IPC drivers and to put them in this namespace.</p> <h3>Test2::Util::</h3>
<p>This namespace is for general utilities used by testing tools. Please be considerate when adding new modules to this namespace.</p> <h3>Test2::API::</h3>
<p>This is for Test2 API and related packages.</p> <h3>Test2::</h3>
<p>The Test2:: namespace is intended for extensions and frameworks. Tools, Plugins, etc should not go directly into this namespace. However extensions that are used to build tools and plugins may go here.</p>
<p>In short: If the module exports anything that should be run directly by a test script it should probably NOT go directly into &quot;Test2::XXX&quot;.</p> <h2>SEE ALSO</h2>
<p>Test2::API - Primary API functions.</p>
<p>Test2::API::Context - Detailed documentation of the context object.</p>
<p>Test2::IPC - The IPC system used for threading/fork support.</p>
<p>Test2::Formatter - Formatters such as TAP live here.</p>
<p>Test2::Event - Events live in this namespace.</p>
<p>Test2::Hub - All events eventually funnel through a hub. Custom hubs are how intercept() and run_subtest() are implemented.</p> <h2>CONTACTING US</h2>
<p>Many Test2 developers and users lurk on &lt;irc://irc.perl.org/#perl-qa&gt; and &lt;irc://irc.perl.org/#toolchain&gt;. We also have a slack team that can be joined by anyone with an &quot;@cpan.org&quot; email address &lt;https://perl-test2.slack.com/&gt; If you do not have an &quot;@cpan.org&quot; email you can ask for a slack invite by emailing Chad Granum &lt;exodist@cpan.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
