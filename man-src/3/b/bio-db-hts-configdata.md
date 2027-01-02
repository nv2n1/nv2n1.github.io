---
title: "Bio::DB::HTS::ConfigData(3)"
name: "bio-db-hts-configdata"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-hts-configdata/"
description: "Bio::DB::HTS::ConfigData – Configuration for Bio::DB::HTS"
---

<p>Bio::DB::HTS::ConfigData – Configuration for Bio::DB::HTS</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::HTS::ConfigData;
  $value = Bio::DB::HTS::ConfigData-&gt;config('foo');
  $value = Bio::DB::HTS::ConfigData-&gt;feature('bar');
  @names = Bio::DB::HTS::ConfigData-&gt;config_names;
  @names = Bio::DB::HTS::ConfigData-&gt;feature_names;
  Bio::DB::HTS::ConfigData-&gt;set_config(foo =&gt; $new_value);
  Bio::DB::HTS::ConfigData-&gt;set_feature(bar =&gt; $new_value);
  Bio::DB::HTS::ConfigData-&gt;write;  # Save changes</code></pre><h2>DESCRIPTION</h2>
<p>This module holds the configuration data for the &quot;Bio::DB::HTS&quot; module. It also provides a programmatic interface for getting or setting that configuration data. Note that in order to actually make changes, you'll have to have write access to the &quot;Bio::DB::HTS::ConfigData&quot; module, and you should attempt to understand the repercussions of your actions.</p> <h2>METHODS</h2>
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
<dd>Returns a list of all the names of config items currently defined in &quot;Bio::DB::HTS::ConfigData&quot;, or in scalar context the number of items.</dd> 
<dt><b>feature_names()</b></dt> 
<dd>Returns a list of all the names of features currently defined in &quot;Bio::DB::HTS::ConfigData&quot;, or in scalar context the number of features.</dd> 
<dt><b>auto_feature_names()</b></dt> 
<dd>Returns a list of all the names of features whose availability is dynamically determined, or in scalar context the number of such features. Does not include such features that have later been set to a fixed value.</dd> 
<dt><b>write()</b></dt> 
<dd>Commits any changes from set_config() and set_feature() to disk. Requires write access to the &quot;Bio::DB::HTS::ConfigData&quot; module.</dd>
</dl> <h2>AUTHOR</h2>
<p>&quot;Bio::DB::HTS::ConfigData&quot; was automatically created using &quot;Module::Build&quot;. &quot;Module::Build&quot; was written by Ken Williams, but he holds no authorship claim or copyright claim to the contents of &quot;Bio::DB::HTS::ConfigData&quot;.</p>
