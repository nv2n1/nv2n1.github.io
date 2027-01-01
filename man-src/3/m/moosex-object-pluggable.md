---
title: "MooseX::Object::Pluggable(3)"
name: "moosex-object-pluggable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-object-pluggable/"
description: "MooseX::Object::Pluggable – Make your classes pluggable"
---

<p>MooseX::Object::Pluggable – Make your classes pluggable</p> <h2>VERSION</h2>
<p>version 0.0014</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Moose;
    with 'MooseX::Object::Pluggable';
    ...
    package MyApp::Plugin::Pretty;
    use Moose::Role;
    sub pretty{ print "I am pretty" }
    1;
    #
    use MyApp;
    my $app = MyApp-&gt;new;
    $app-&gt;load_plugin('Pretty');
    $app-&gt;pretty;</code></pre><h2>DESCRIPTION</h2>
<p>This module is meant to be loaded as a role from Moose-based classes. It will add five methods and four attributes to assist you with the loading and handling of plugins and extensions for plugins. I understand that this may pollute your namespace, however I took great care in using the least ambiguous names possible.</p> <h2>How plugins Work</h2>
<p>Plugins and extensions are just Roles by a fancy name. They are loaded at runtime on demand and are instance, not class based. This means that if you have more than one instance of a class they can all have different plugins loaded. This is a feature.</p>
<p>Plugin methods are allowed to &quot;around&quot;, &quot;before&quot;, &quot;after&quot; their consuming classes, so it is important to watch for load order as plugins can and will overload each other. You may also add attributes through &quot;has&quot;.</p>
<p>Please note that when you load at runtime you lose the ability to wrap &quot;BUILD&quot; and roles using &quot;has&quot; will not go through compile time checks like &quot;required&quot; and &quot;default&quot;.</p>
<p>Even though &quot;override&quot; will work, I <b>STRONGLY</b> discourage its use and a warning will be thrown if you try to use it. This is closely linked to the way multiple roles being applied is handled and is not likely to change. &quot;override&quot; behavior is closely linked to inheritance and thus will likely not work as you expect it in multiple inheritance situations. Point being, save yourself the headache.</p> <h2>How plugins are loaded</h2>
<p>When roles are applied at runtime an anonymous class will wrap your class and &quot;$self-&gt;blessed&quot;, &quot;ref $self&quot; and &quot;$self-&gt;meta-&gt;name&quot; will no longer return the name of your object; they will instead return the name of the anonymous class created at runtime. See &quot;_original_class_name&quot;.</p> <h2>Usage</h2>
<p>For a simple example see the tests included in this distribution.</p> <h2>Attributes</h2> <h3>_plugin_ns</h3>
<p>String. The prefix to use for plugin names provided. &quot;MyApp::Plugin&quot; is sensible.</p> <h3>_plugin_app_ns</h3>
<p>An ArrayRef accessor that automatically dereferences into array on a read call. By default it will be filled with the class name and its precedents. It is used to determine which directories to look for plugins as well as which plugins take precedence upon namespace collisions. This allows you to subclass a pluggable class and still use its plugins while using yours first if they are available.</p> <h3>_plugin_locator</h3>
<p>An automatically built instance of Module::Pluggable::Object used to locate available plugins.</p> <h3>_original_class_name</h3>
<p>Because of the way roles apply, &quot;$self-&gt;blessed&quot;, &quot;ref $self&quot; and &quot;$self-&gt;meta-&gt;name&quot; will no longer return what you expect. Instead, upon instantiation, the name of the class instantiated will be stored in this attribute if you need to access the name the class held before any runtime roles were applied.</p> <h2>Public Methods</h2> <h3>load_plugins @plugins</h3> <h3>load_plugin $plugin</h3>
<p>Load the appropriate role for $plugin.</p> <h2>Private Methods</h2>
<p>There's nothing stopping you from using these, but if you are using them for anything that's not really complicated you are probably doing something wrong.</p> <h3>_role_from_plugin $plugin</h3>
<p>Creates a role name from a plugin name. If the plugin name is prepended with a &quot;+&quot; it will be treated as a full name returned as is. Otherwise a string consisting of $plugin prepended with the &quot;_plugin_ns&quot; and the first valid value from &quot;_plugin_app_ns&quot; will be returned. Example</p>

<pre>   #assuming appname MyApp and C&lt;_plugin_ns&gt; 'Plugin'
   $self-&gt;_role_from_plugin(&quot;MyPlugin&quot;); # MyApp::Plugin::MyPlugin
</pre> <h3>_load_and_apply_role @roles</h3>
<p>Require $role if it is not already loaded and apply it. This is the meat of this module.</p> <h3>_build_plugin_app_ns</h3>
<p>Automatically builds the _plugin_app_ns attribute with the classes in the class precedence list that are not part of Moose.</p> <h3>_build_plugin_locator</h3>
<p>Automatically creates a Module::Pluggable::Object instance with the correct search_path.</p> <h3>meta</h3>
<p>Keep tests happy. See Moose</p> <h2>SEE ALSO</h2>
<p>Moose, Moose::Role, Class::Inspector</p> <h2>BUGS</h2>
<p>Holler?</p>
<p>Please report any bugs or feature requests to &quot;bug-MooseX-Object-Pluggable at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Object-Pluggable&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooseX-Object-Pluggable
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooseX-Object-Pluggable&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooseX-Object-Pluggable&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooseX-Object-Pluggable&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooseX-Object-Pluggable&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>#Moose - Huge number of questions</dt> 
 
<dt>Matt S Trout &lt;mst@shadowcatsystems.co.uk&gt; - ideas / planning.</dt> 
 
<dt>Stevan Little - EVERYTHING. Without him this would have never happened.</dt> 
 
<dt>Shawn M Moore - bugfixes</dt> 

</dl> <h2>AUTHOR</h2>
<p>Guillermo Roditi &lt;groditi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Guillermo Roditi &lt;groditi@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Robert Boone &lt;robo4288@gmail.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Todd Hepler &lt;thepler@employees.org&gt;</li>
</ul>
