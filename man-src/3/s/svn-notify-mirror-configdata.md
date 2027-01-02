---
title: "SVN::Notify::Mirror::ConfigData(3)"
name: "svn-notify-mirror-configdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-mirror-configdata/"
description: "SVN::Notify::Mirror::ConfigData – Configuration for SVN::Notify::Mirror"
---

<p>SVN::Notify::Mirror::ConfigData – Configuration for SVN::Notify::Mirror</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVN::Notify::Mirror::ConfigData;
  $value = SVN::Notify::Mirror::ConfigData-&gt;config('foo');
  $value = SVN::Notify::Mirror::ConfigData-&gt;feature('bar');
  @names = SVN::Notify::Mirror::ConfigData-&gt;config_names;
  @names = SVN::Notify::Mirror::ConfigData-&gt;feature_names;
  SVN::Notify::Mirror::ConfigData-&gt;set_config(foo =&gt; $new_value);
  SVN::Notify::Mirror::ConfigData-&gt;set_feature(bar =&gt; $new_value);
  SVN::Notify::Mirror::ConfigData-&gt;write;  # Save changes</code></pre><h2>DESCRIPTION</h2>
<p>This module holds the configuration data for the &quot;SVN::Notify::Mirror&quot; module. It also provides a programmatic interface for getting or setting that configuration data. Note that in order to actually make changes, you'll have to have write access to the &quot;SVN::Notify::Mirror::ConfigData&quot; module, and you should attempt to understand the repercussions of your actions.</p> <h2>METHODS</h2>
<dl> 
<dt>config($name)</dt> 
<dd>Given a string argument, returns the value of the configuration item by that name, or &quot;undef&quot; if no such item exists.</dd> 
<dt>feature($name)</dt> 
<dd>Given a string argument, returns the value of the feature by that name, or &quot;undef&quot; if no such feature exists.</dd> 
<dt>set_config($name, $value)</dt> 
<dd>Sets the configuration item with the given name to the given value. The value may be any Perl scalar that will serialize correctly using &quot;Data::Dumper&quot;. This includes references, objects (usually), and complex data structures. It probably does not include transient things like filehandles or sockets.</dd> 
<dt>set_feature($name, $value)</dt> 
<dd>Sets the feature with the given name to the given boolean value. The value will be converted to 0 or 1 automatically.</dd> 
<dt><b>config_names()</b></dt> 
<dd>Returns a list of all the names of config items currently defined in &quot;SVN::Notify::Mirror::ConfigData&quot;, or in scalar context the number of items.</dd> 
<dt><b>feature_names()</b></dt> 
<dd>Returns a list of all the names of features currently defined in &quot;SVN::Notify::Mirror::ConfigData&quot;, or in scalar context the number of features.</dd> 
<dt><b>auto_feature_names()</b></dt> 
<dd>Returns a list of all the names of features whose availability is dynamically determined, or in scalar context the number of such features. Does not include such features that have later been set to a fixed value.</dd> 
<dt><b>write()</b></dt> 
<dd>Commits any changes from &quot;set_config()&quot; and &quot;set_feature()&quot; to disk. Requires write access to the &quot;SVN::Notify::Mirror::ConfigData&quot; module.</dd>
</dl> <h2>AUTHOR</h2>
<p>&quot;SVN::Notify::Mirror::ConfigData&quot; was automatically created using &quot;Module::Build&quot;. &quot;Module::Build&quot; was written by Ken Williams, but he holds no authorship claim or copyright claim to the contents of &quot;SVN::Notify::Mirror::ConfigData&quot;.</p>
