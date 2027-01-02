---
title: "Module::Package::Plugin(3)"
name: "module-package-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-package-plugin/"
description: "Module::Package::Plugin – This module is the base class for Module::Package plugins."
---

<pre><code>    package Module::Package::Name;
    package Module::Package::Name::flavor;
    use Moo;
    extends 'Module::Package::Plugin';
    sub main {
        my ($self) = @_;
        $self-&gt;mi-&gt;some_module_install_author_plugin;
        $self-&gt;mi-&gt;other_author_plugin;
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This module is the base class for Module::Package plugins.</p> <h2>EXAMPLE</h2>
<p>Take a look at the Module::Package::Ingy module, for a decent starting point example. That plugin module is actually used to package Module::Package itself.</p> <h2>API</h2>
<p>To create a Module::Package plugin you need to subclass Module::Package::Plugin and override the &quot;main&quot; method, and possibly other things. This section describes how that works.</p>
<p>Makefile.PL processing happens in the following order:</p>

<pre>    - 'use inc::Module::Package...' is invoked
    - $plugin-&gt;initial is called
    - BEGIN blocks in Makefile.PL are run
    - $plugin-&gt;main is called
    - The body of Makefile.PL is run
    - $plugin-&gt;final is called
</pre> <h3>initial</h3>
<p>This method is call during the processing of 'use inc::Module::Package'. You probably don't need to subclass it. If you do you probably want to call the SUPER method.</p>
<p>It runs the deps_list, if any and guesses the primary modules file path.</p> <h3>main</h3>
<p>This is the method you must override. Do all the things you want. You can call &quot;all_from&quot;, if you need to get sequencing right, otherwise it gets called by <b>final()</b>. Don't call &quot;WriteAll&quot;, it get's called automatically in <b>final()</b>.</p> <h3>final</h3>
<p>This does all the things after the entire Makefile.PL body has run. You probably don't need to override it.</p> <h2>OPTIONS</h2>
<p>The following options are available for use from the Makefile.PL:</p>

<pre>    use Module::Package 'Foo:bar',
        deps_list =&gt; 0|1,
        install_bin =&gt; 0|1,
        install_share =&gt; 0|1,
        manifest_skip =&gt; 0|1,
        requires_from =&gt; 0|1;
</pre>
<p>These options can be used by any subclass of this module.</p> <h3>deps_list</h3>
<p>Default is 1.</p>
<p>This option tells Module::Package to generate a &quot;author_requires&quot; deps list, when you run the Makefile.PL. This list will go in the file &quot;pkg/deps_list.pl&quot; if that exists, or after a '__END__' statement in your Makefile.PL. If neither is available, a reminder will be warned (only when the author runs it).</p>
<p>This list is important if you want people to be able to collaborate on your modules easily.</p> <h3>install_bin</h3>
<p>Default is 1.</p>
<p>All files in a &quot;bin/&quot; directory will be installed. It will call the &quot;install_script&quot; plugin for you. Set this option to 0 to disable it.</p> <h3>install_share</h3>
<p>Default is 1.</p>
<p>All files in a &quot;share/&quot; directory will be installed. It will call the &quot;install_share&quot; plugin for you. Set this option to 0 to disable it.</p> <h3>manifest_skip</h3>
<p>Default is 1.</p>
<p>This option will generate a sane MANIFEST.SKIP for you and delete it again when you run &quot;make clean&quot;. You can add your own skips in the file called &quot;pkg/manifest.skip&quot;. You almost certainly want this option on. Set to 0 if you are weird.</p> <h3>requires_from</h3>
<p>Default is 1.</p>
<p>This option will attempt to find all the requirements from the primary module. If you make any of your own requires or requires_from calls, this option will do nothing.</p>
