---
title: "Template::Config(3)"
name: "template-config"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-config/"
description: "Template::Config – Factory module for instantiating other TT2 modules"
---

<p>Template::Config – Factory module for instantiating other TT2 modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Config;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements various methods for loading and instantiating other modules that comprise the Template Toolkit. It provides a consistent way to create toolkit components and allows custom modules to be used in place of the regular ones.</p>
<p>Package variables such as $STASH, $SERVICE, $CONTEXT, etc., contain the default module/package name for each component (Template::Stash, Template::Service and Template::Context, respectively) and are used by the various factory methods (<b>stash()</b>, <b>service()</b> and <b>context()</b>) to load the appropriate module. Changing these package variables will cause subsequent calls to the relevant factory method to load and instantiate an object from the new class.</p> <h2>PUBLIC METHODS</h2> <h3>load($module)</h3>
<p>Load a module using Perl's <b>require()</b>. Any occurrences of '&quot;::&quot;' in the module name are be converted to '&quot;/&quot;', and '&quot;.pm&quot;' is appended. Returns 1 on success or undef on error. Use &quot;$class-&gt;error()&quot; to examine the error string.</p> <h3><b>preload()</b></h3>
<p>This method preloads all the other &quot;Template::*&quot; modules that are likely to be used. It is called automatically by the Template module when running under mod_perl ($ENV{MOD_PERL} is set).</p> <h3>parser(\%config)</h3>
<p>Instantiate a new parser object of the class whose name is denoted by the package variable $PARSER (default: Template::Parser). Returns a reference to a newly instantiated parser object or undef on error.</p> <h3>provider(\%config)</h3>
<p>Instantiate a new template provider object (default: Template::Provider). Returns an object reference or undef on error, as above.</p> <h3>plugins(\%config)</h3>
<p>Instantiate a new plugins provider object (default: Template::Plugins). Returns an object reference or undef on error, as above.</p> <h3>filters(\%config)</h3>
<p>Instantiate a new filter provider object (default: Template::Filters). Returns an object reference or undef on error, as above.</p> <h3>stash(\%vars)</h3>
<p>Instantiate a new stash object (Template::Stash or Template::Stash::XS depending on the default set at installation time) using the contents of the optional hash array passed by parameter as initial variable definitions. Returns an object reference or undef on error, as above.</p> <h3>context(\%config)</h3>
<p>Instantiate a new template context object (default: Template::Context). Returns an object reference or undef on error, as above.</p> <h3>service(\%config)</h3>
<p>Instantiate a new template service object (default: Template::Service). Returns an object reference or undef on error, as above.</p> <h3>iterator(\%config)</h3>
<p>Instantiate a new template iterator object (default: Template::Iterator). Returns an object reference or undef on error, as above.</p> <h3>constants(\%config)</h3>
<p>Instantiate a new namespace handler for compile time constant folding (default: Template::Namespace::Constants). Returns an object reference or undef on error, as above.</p> <h3>instdir($dir)</h3>
<p>Returns the root directory of the Template Toolkit installation under which optional components are installed. Any relative directory specified as an argument will be appended to the returned directory.</p>

<pre>    # e.g. returns '/usr/local/tt2'
    my $ttroot = Template::Config-&gt;instdir()
        || die &quot;$Template::Config::ERROR\n&quot;;
    # e.g. returns '/usr/local/tt2/templates'
    my $template = Template::Config-&gt;instdir('templates')
        || die &quot;$Template::Config::ERROR\n&quot;;
</pre>
<p>Returns &quot;undef&quot; and sets $Template::Config::ERROR appropriately if the optional components of the Template Toolkit have not been installed.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template</p>
