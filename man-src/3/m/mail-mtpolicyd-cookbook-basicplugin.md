---
title: "Mail::MtPolicyd::Cookbook::BasicPlugin(3)"
name: "mail-mtpolicyd-cookbook-basicplugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-cookbook-basicplugin/"
description: "Mail::MtPolicyd::Cookbook::BasicModule – how to write your own mtpolicyd plugin"
---

<p>Mail::MtPolicyd::Cookbook::BasicModule – how to write your own mtpolicyd plugin</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>How to write your own mtpolicyd plugin</h2>
<p>mtpolicyd makes use of Moose. If you're not yet familiar with Moose you should start reading the Moose::Intro first.</p> <h3>Basic skeleton of a mtpolicyd plugin</h3>
<p>A plugin in mtpolicyd is basically a class which inherits from Mail::MtPolicyd::Plugin and is located below the Mail::MtPolicyd::Plugin:: namespace:</p>

<pre>  package Mail::MtPolicyd::Plugin::HelloWorld;
  use Moose;
  use namespace::autoclean;
  # VERSION
  # ABSTRACT: a mtpolicyd plugin which just returns a hello world reject
  extends 'Mail::MtPolicyd::Plugin';
  use Mail::MtPolicyd::Plugin::Result;
  sub run {
    my ( $self, $r ) = @_;
    return Mail::MtPolicyd::Plugin::Result-&gt;new(
      action =&gt; 'reject Hello World!',
      abort =&gt; 1,
    );
  }
  __PACKAGE__-&gt;meta-&gt;make_immutable;
  1;
</pre>
<p>Every plugin must implement a <b>run()</b> method. mtpolicyd will call <b>run()</b> every time your module is called from the configuration to process a request. A Mail::MtPolicyd::Request object containing the current request is passed to the method. The <b>run()</b> method must return undef or a &lt;Mail::MtPolicyd::Plugin::Result&gt; object. If undef is return mtpolicyd will continue with the next plugin. If a result is returned mtpolicyd will push the result to the list of results and abort processing the request if abort is set.</p>
<p>After you placed the module with your lib search path you should be able to use the plugin within mtpolicyd.conf:</p>

<pre>  &lt;Plugin hello-world&gt;
    module = &quot;HelloWorld&quot;
  &lt;/Plugin&gt;
</pre>
<p>For now our plugin will just return an &quot;reject Hello World!&quot; action to the MTA.</p> <h3>Adding configuration options</h3>
<p>All options defined in the configuration file will be passed to the object constructor <b>new()</b> when creating an object of your plugin class.</p>
<p>The parameter &quot;module&quot; is not passed to the object constructor because it contains the name of your class.</p>
<p>You can defined configuration parameters by adding attributes to your class.</p>
<p>You're class already inherits 3 attributes from the Plugin base class:</p>
<dl> 
<dt>name (required)</dt> 
<dd>Which contains the name of your &lt;Plugin&gt; section.</dd> 
<dt>log_level (default: 4)</dt> 
<dd>Which contains the level used when your plugin calls $self-&gt;log( $r, '...');.</dd> 
<dt>on_error (default: undef)</dt> 
<dd>Tells mtpolicyd what to do when the plugin dies. <p>If set to &quot;continue&quot; mtpolicyd will continue processing and just leaves a line in the log.</p> </dd>
</dl>
<p>Add a new attribute to your plugin class:</p>

<pre>  has 'text' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', default =&gt; 'Hello World!');
</pre>
<p>Return this string instead of the hard coded string:</p>

<pre>      action =&gt; 'reject '.$self-&gt;text,
</pre>
<p>The string is now configurable from the configuration:</p>

<pre>  &lt;Plugin hello-world&gt;
    module = &quot;HelloWorld&quot;
    text = &quot;Hello Universe!&quot;
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
