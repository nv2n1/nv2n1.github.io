---
title: "Object::Pluggable::Pipeline(3)"
name: "object-pluggable-pipeline"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pluggable-pipeline/"
description: "Object::Pluggable::Pipeline – The plugin pipeline for Object::Pluggable."
---

<p>Object::Pluggable::Pipeline – The plugin pipeline for Object::Pluggable.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Object::Pluggable;
  use Object::Pluggable::Pipeline;
  use My::Plugin;
  my $self = Object::Pluggable-&gt;new();
  # the following operations are presented in pairs
  # the first is the general procedure, the second is
  # the specific way using the pipeline directly
  # to install a plugin
  $self-&gt;plugin_add(mine =&gt; My::Plugin-&gt;new);
  $self-&gt;pipeline-&gt;push(mine =&gt; My::Plugin-&gt;new);  
  # to remove a plugin
  $self-&gt;plugin_del('mine');        # or the object
  $self-&gt;pipeline-&gt;remove('mine');  # or the object
  # to get a plugin
  my $plug = $self-&gt;plugin_get('mine');
  my $plug = $self-&gt;pipeline-&gt;get('mine');
  # there are other very specific operations that
  # the pipeline offers, demonstrated here:
  # to get the pipeline object itself
  my $pipe = $self-&gt;pipeline;
  # to install a plugin at the front of the pipeline
  $pipe-&gt;unshift(mine =&gt; My::Plugin-&gt;new);
  # to remove the plugin at the end of the pipeline
  my $plug = $pipe-&gt;pop;
  # to remove the plugin at the front of the pipeline
  my $plug = $pipe-&gt;shift;
  # to replace a plugin with another
  $pipe-&gt;replace(mine =&gt; newmine =&gt; My::Plugin-&gt;new);
  # to insert a plugin before another
  $pipe-&gt;insert_before(mine =&gt; newmine =&gt; My::Plugin-&gt;new);
  # to insert a plugin after another
  $pipe-&gt;insert_after(mine =&gt; newmine =&gt; My::Plugin-&gt;new);
  # to get the location in the pipeline of a plugin
  my $index = $pipe-&gt;get_index('mine');
  # to move a plugin closer to the front of the pipeline
  $pipe-&gt;bump_up('mine');
  # to move a plugin closer to the end of the pipeline
  $pipe-&gt;bump_down('mine');</code></pre><h2>DESCRIPTION</h2>
<p>Object::Pluggable::Pipeline defines the Plugin pipeline system for Object::Pluggable instances.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes one argument, the Object::Pluggable object to attach to.</p> <h3>&quot;push&quot;</h3>
<p>Takes at least two arguments, an alias for a plugin and the plugin object itself. Any extra arguments will be passed to the register method of the plugin object. If a plugin with that alias already exists, $@ will be set and &quot;undef&quot; will be returned. Otherwise, it adds the plugin to the end of the pipeline and registers it. This will yield a &quot;plugin_add&quot; event. If successful, it returns the size of the pipeline.</p>

<pre> my $new_size = $pipe-&gt;push($name, $plug, @register_args);
</pre> <h3>&quot;unshift&quot;</h3>
<p>Takes at least two arguments, an alias for a plugin and the plugin object itself. Any extra arguments will be passed to the register method of the plugin object. If a plugin with that alias already exists, $@ will be set and &quot;undef&quot; will be returned. Otherwise, it adds the plugin to the beginning of the pipeline and registers it. This will yield a &quot;plugin_add&quot; event. If successful, it returns the size of the pipeline.</p>

<pre> my $new_size = $pipe-&gt;push($name, $plug, @register_args);
</pre> <h3>&quot;shift&quot;</h3>
<p>Takes any number of arguments. The first plugin in the pipeline is removed. Any arguments will be passed to the unregister method of the plugin object. This will yield a &quot;plugin_del&quot; event. In list context, it returns the plugin and its alias; in scalar context, it returns only the plugin. If there were no elements, an empty list or &quot;undef&quot; will be returned.</p>

<pre> my ($plug, $name) = $pipe-&gt;shift(@unregister_args);
 my $plug = $pipe-&gt;shift(@unregister_args);
</pre> <h3>&quot;pop&quot;</h3>
<p>Takes any number of arguments. The last plugin in the pipeline is removed. Any arguments will be passed to the unregister method of the plugin object. This will yield an &quot;plugin_del&quot; event. In list context, it returns the plugin and its alias; in scalar context, it returns only the plugin. If there were no elements, an empty list or &quot;undef&quot; will be returned.</p>

<pre> my ($plug, $name) = $pipe-&gt;pop(@unregister_args);
 my $plug = $pipe-&gt;pop(@unregister_args);
</pre> <h3>&quot;replace&quot;</h3>
<p>Takes at least three arguments, the old plugin or its alias, an alias for the new plugin and the new plugin object itself. You can optionally pass two array references of arguments which will be delivered to the unregister method of the old plugin and the register method of the new plugin, respectively. If you only want to pass the latter, you can put &quot;undef&quot; in place of the former. If the old plugin doesn't exist, or if there is already a plugin with the new alias (besides the old plugin), $@ will be set and &quot;undef&quot; will be returned. Otherwise, it removes the old plugin (yielding an &quot;plugin_del&quot; event) and replaces it with the new plugin. This will yield an &quot;plugin_add&quot; event. If successful, it returns 1.</p>

<pre> my $success = $pipe-&gt;replace($name, $new_name, $new_plug, \@unregister_args, \@register_args);
 my $success = $pipe-&gt;replace($plug, $new_name, $new_plug, \@unregister_args, \@register_args);
</pre> <h3>&quot;insert_before&quot;</h3>
<p>Takes at least three arguments, the plugin that is relative to the operation, an alias for the new plugin and the new plugin object itself. Any extra arguments will be passed to the register method of the new plugin object. If the first plugin doesn't exist, or if there is already a plugin with the new alias, $@ will be set and &quot;undef&quot; will be returned. Otherwise, the new plugin is placed just prior to the other plugin in the pipeline. If successful, it returns 1.</p>

<pre> my $success = $pipe-&gt;insert_before($name, $new_name, $new_plug, @register_args);
 my $success = $pipe-&gt;insert_before($plug, $new_name, $new_plug, @register_args);
</pre> <h3>&quot;insert_after&quot;</h3>
<p>Takes at least three arguments, the plugin that is relative to the operation, an alias for the new plugin and the new plugin object itself. any extra arguments will be passed to the register method of the new plugin object. If the first plugin doesn't exist, or if there is already a plugin with the new alias, $@ will be set and &quot;undef&quot; will be returned. Otherwise, the new plugin is placed just after to the other plugin in the pipeline. If successful, it returns 1.</p>

<pre> my $success = $pipe-&gt;insert_after($name, $new_name, $new_plug, @register_args);
 my $success = $pipe-&gt;insert_after($plug, $new_name, $new_plug, @register_args);
</pre> <h3>&quot;bump_up&quot;</h3>
<p>Takes one or two arguments, the plugin or its alias, and the distance to bump the plugin. The distance defaults to 1. If the plugin doesn't exist, $@ will be set and <b>-1 will be returned, not undef</b>. Otherwise, the plugin will be moved the given distance closer to the front of the pipeline. A warning is issued alerting you if it would have been moved past the beginning of the pipeline, and the plugin is placed at the beginning. If successful, the new index of the plugin in the pipeline is returned.</p>

<pre> my $pos = $pipe-&gt;bump_up($name);
 my $pos = $pipe-&gt;bump_up($plug);
 my $pos = $pipe-&gt;bump_up($name, $delta);
 my $pos = $pipe-&gt;bump_up($plug, $delta);
</pre> <h3>&quot;bump_down&quot;</h3>
<p>Takes one or two arguments, the plugin or its alias, and the distance to bump the plugin. The distance defaults to 1. If the plugin doesn't exist, $@ will be set and <b>-1 will be returned, not </b><b>&quot;undef&quot;</b><b></b>. Otherwise, the plugin will be moved the given distance closer to the end of the pipeline. A warning is issued alerting you if it would have been moved past the end of the pipeline, and the plugin is placed at the end. If successful, the new index of the plugin in the pipeline is returned.</p>

<pre> my $pos = $pipe-&gt;bump_down($name);
 my $pos = $pipe-&gt;bump_down($plug);
 my $pos = $pipe-&gt;bump_down($name, $delta);
 my $pos = $pipe-&gt;bump_down($plug, $delta);
</pre> <h3>&quot;remove&quot;</h3>
<p>Takes at least one argument, a plugin or its alias. Any arguments will be passed to the unregister method of the plugin object. If the plugin doesn't exist, $@ will be set and &quot;undef&quot; will be returned. Otherwise, the plugin is removed from the pipeline. This will yield an &quot;plugin_del&quot; event. In list context, it returns the plugin and its alias; in scalar context, it returns only the plugin.</p>

<pre> my ($plug, $name) = $pipe-&gt;remove($the_name, @unregister_args);
 my ($plug, $name) = $pipe-&gt;remove($the_plug, @unregister_args);
 my $plug = $pipe-&gt;remove($the_name, @unregister_args);
 my $plug = $pipe-&gt;remove($the_plug, @unregister_args);
</pre> <h3>&quot;get&quot;</h3>
<p>Takes one argument, a plugin or its alias. If no such plugin exists, $@ will be set and &quot;undef&quot; will be returned. In list context, it returns the plugin and its alias; in scalar context, it returns only the plugin.</p>

<pre> my ($plug, $name) = $pipe-&gt;get($the_name);
 my ($plug, $name) = $pipe-&gt;get($the_plug);
 my $plug = $pipe-&gt;get($the_name);
 my $plug = $pipe-&gt;get($the_plug);
</pre> <h3>&quot;get_index&quot;</h3>
<p>Takes one argument, a plugin or its alias. If no such plugin exists, $@ will be set and <b>-1 will be returned, not </b><b>&quot;undef&quot;</b><b></b>. Otherwise, the index in the pipeline is returned.</p>

<pre> my $pos = $pipe-&gt;get_index($name);
 my $pos = $pipe-&gt;get_index($plug);
</pre> <h2>BUGS</h2>
<p>None known so far.</p> <h2>AUTHOR</h2>
<p>Jeff &quot;japhy&quot; Pinyan, <i>japhy@perlmonk.org</i>.</p> <h2>MAINTAINER</h2>
<p>Chris &quot;BinGOs&quot; Williams, <i>chris@bingosnet.co.uk</i>.</p> <h2>SEE ALSO</h2>
<p>Object::Pluggable.</p>
<p>POE::Component::IRC,</p>
