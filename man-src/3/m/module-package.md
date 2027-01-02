---
title: "Module::Package(3)"
name: "module-package"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-package/"
description: "In your \"Makefile.PL\":"
---

<p>In your "Makefile.PL":</p><pre><code>    use inc::Module::Package;</code></pre><p>or one of these invocations:</p><pre><code>    # These two are functionally the same as above:
    use inc::Module::Package ':basic';
    use inc::Module::Package 'Plugin:basic';
    # With Module::Package::Catalyst plugin options
    use inc::Module::Package 'Catalyst';
    # With Module::Package::Catalyst::common inline plugin class
    use inc::Module::Package 'Catalyst:common';
    # Pass options to the Module::Package::Ingy::modern constructor
    use inc::Module::Package 'Ingy:modern',
        option1 =&gt; 'value1',
        option2 =&gt; 'value2';</code></pre><h2>DESCRIPTION</h2>
<p>This module is a dropin replacement for Module::Install. It does everything Module::Install does, but just a bit better.</p>
<p>Actually this module is simply a wrapper around Module::Install. It attempts to drastically reduce what goes in a Makefile.PL, while at the same time, fixing many of the problems that people have had with Module::Install (and other module frameworks) over the years.</p> <h2>PROPAGANDA</h2>
<p>Module::Install took Makefile.PL authoring from a black art to a small set of powerful and reusable instructions. It allowed packaging gurus to take their fancy tricks and make them into one liners for the rest of us.</p>
<p>As the number of plugins has grown over the years, using Module::Install has itself become a bit of a black art. It's become hard to know all the latest tricks, put them in the correct order, and make sure you always use the correct sets for your various Perl modules.</p>
<p>Added to this is the fact that there are a few problems in Module::Install design and general usage that are hard to fix and deploy with certainty that it will work in all cases.</p>
<p>This is where Module::Package steps in. Module::Package is the next logical step in Makefile.PL authoring. It allows gurus to create well tested sets of Module::Install directives, and lets the rest of us use Makefile.PLs that are one line long. For example:</p>

<pre>    use inc::Module::Package 'Catalyst:widget';
</pre>
<p>could be the one line Makefile.PL for a Catalyst widget (whatever that is) module distribution. Assuming someone creates a module called Module::Package::Catalyst, with an inline class called Module::Package::Catalyst::widget that inherited from Module::Package::Plugin.</p>
<p>Module::Package is pragmatic. Even though you can do everything in one line, you are still able to make any Module::Install calls as usual. Also you can pass parameters to the Module::Package plugin.</p>

<pre>    use inc::Module::Package 'Catalyst:widget',
        deps_list =&gt; 0,
        some_cataylst_thing =&gt; '...';
    # All Module::Install plugins still work!
    requires 'Some::Module' =&gt; 3.14;
</pre>
<p>This allows Module::Package::Catalyst to be configurable, even on the properties like &quot;deps_list&quot; that are inherited from Module::Package::Plugin.</p>
<p>The point here is that with Module::Package, module packaging just got a whole lot more powerful and simple. A rare combination!</p> <h2>FEATURES</h2>
<p>Module::Package has many advantages over vanilla Module::Install.</p> <h3>Smaller Makefile.PL Files</h3>
<p>In the majority of cases you can reduce your Makefile.PL to a single command. The core Module::Package invokes the Module::Install plugins that it thinks you want. You can also name the Module::Package plugin that does exactly the plugins you want.</p> <h3>Reduces Module::Install Bloat</h3>
<p>Somewhere Module::Install development went awry, and allowed modules that only have useful code for an author, to be bundled into a distribution. Over time, this has created a lot of wasted space on CPAN mirrors. Module::Package fixes this.</p> <h3>Collaborator Plugin Discovery</h3>
<p>An increasing problem with Module::Install is that when people check out your module source from a repository, they don't know which Module::Install plugin modules you have used. That's because the Makefile.PL only requires the function names, not the module names that they come from.</p>
<p>Many people have realized this problem, and worked around it in various suboptimal ways. Module::Package manages this problem for you.</p> <h3>Feature Grouping and Reuse</h3>
<p>Module::Install has lots of plugins. Although it is possible with plain Module::Install, nobody seems to make plugins that group other plugins. This also might introduce subtle problems of using groups with other groups.</p>
<p>Module::Package has object oriented plugins whose main purpose is to create these groups. They inherit base functionality, subclass it to their design goals and can define options for the user to tweak how they will operate.</p> <h2>USAGE</h2>
<p>The basic anatomy of a Makefile.PL call to Module::Package is:</p>

<pre>    use inc::Module::Package 'PluginName:flavor &lt;version&gt;',
        $option1 =&gt; $value1;
</pre>
<p>The &quot;inc::Module::Package&quot; part uses the Module::Install &quot;inc&quot; bootstrapping trick.</p>
<p>&quot;PluginName:flavor&quot; (note the single ':') resolves to the inline class &quot;Module::Package::PluginName::flavor&quot;, within the module &quot;Module::Package::PluginName&quot;. Module::Package::PluginName::flavor must be a subclass of Module::Package::Plugin.</p>
<p>An optional version can be used after the plugin name.</p>
<p>Optional key/value pairs can follow the Plugin specification. They are used to pass information to the plugin. See Plugin docs for more details.</p>
<p>If &quot;:flavor&quot; is omitted, the class Module::Package::PluginName is used. The idea is that you can create a single module with many different plugin styles.</p>
<p>If &quot;PluginName&quot; is omitted, then &quot;:flavor&quot; is used against Module::Package::Plugin. These are a set of common plugin classes that you can use.</p>
<p>If &quot;PluginName:flavor&quot; is omitted altogether, it is the same as saying 'Plugin:basic'. Note that you need to specify the ':basic' plugin if you want to also pass it options.</p> <h2>STATUS</h2>
<p>This is still an early release. We are still shaking out the bugs. You might want to hold off for a bit longer before using Module::Package for important modules.</p>
