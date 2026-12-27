---
title: "Dpkg::BuildFlags(3)"
name: "dpkg-buildflags"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildflags/"
description: "Dpkg::BuildFlags – query build flags"
---

<p>Dpkg::BuildFlags – query build flags</p> <h2>DESCRIPTION</h2>
<p>This class is used by dpkg-buildflags and can be used to query the same information.</p> <h2>METHODS</h2>
<dl> 
<dt>$bf = Dpkg::BuildFlags-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::BuildFlags object. It will be initialized based on the value of several configuration files and environment variables. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>vendor_defaults</b></dt> 
<dd>If set to false, then no vendor defaults are initialized (it defaults to true).</dd>
</dl> 
<dl> 
<dt>$bf-&gt;<b>load_vendor_defaults()</b></dt> 
<dd>Reset the flags stored to the default set provided by the vendor.</dd> 
<dt>$bf-&gt;<b>load_system_config()</b></dt> 
<dd>Update flags from the system configuration.</dd> 
<dt>$bf-&gt;<b>load_user_config()</b></dt> 
<dd>Update flags from the user configuration.</dd> 
<dt>$bf-&gt;<b>load_environment_config()</b></dt> 
<dd>Update flags based on user directives stored in the environment. See <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) for details.</dd> 
<dt>$bf-&gt;<b>load_maintainer_config()</b></dt> 
<dd>Update flags based on maintainer directives stored in the environment. See <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) for details.</dd> 
<dt>$bf-&gt;<b>load_config()</b></dt> 
<dd>Call successively <b>load_system_config()</b>, <b>load_user_config()</b>, <b>load_environment_config()</b> and <b>load_maintainer_config()</b> to update the default build flags defined by the vendor.</dd> 
<dt>$bf-&gt;unset($flag)</dt> 
<dd>Unset the build flag $flag, so that it will not be known anymore.</dd> 
<dt>$bf-&gt;set($flag, $value, $source, $maint)</dt> 
<dd>Update the build flag $flag with value $value and record its origin as $source (if defined). Record it as maintainer modified if $maint is defined and true.</dd> 
<dt>$bf-&gt;set_feature($area, $feature, $enabled)</dt> 
<dd>Update the boolean state of whether a specific feature within a known feature area has been enabled. The only currently known feature areas are &quot;future&quot;, &quot;qa&quot;, &quot;sanitize&quot;, &quot;optimize&quot;, &quot;hardening&quot; and &quot;reproducible&quot;.</dd> 
<dt>$bf-&gt;get_feature($area, $feature)</dt> 
<dd>Returns the value for the given feature within a known feature area. This is relevant for builtin features where the feature has a ternary state of true, false and undef, and where the latter cannot be retrieved with <b>use_feature()</b>.</dd> 
<dt>$bf-&gt;use_feature($area, $feature)</dt> 
<dd>Returns true if the given feature within a known feature areas has been enabled, and false otherwise. The only currently recognized feature areas are &quot;future&quot;, &quot;qa&quot;, &quot;sanitize&quot;, &quot;optimize&quot;, &quot;hardening&quot; and &quot;reproducible&quot;.</dd> 
<dt>$bf-&gt;set_builtin($area, $feature, $enabled)</dt> 
<dd>Update the boolean state of whether a specific feature within a known feature area is handled (even if only in some architectures) as a builtin default by the compiler.</dd> 
<dt>$bf-&gt;get_builtins($area)</dt> 
<dd>Return, for the given area, a hash with keys as feature names, and values as booleans indicating whether the feature is handled as a builtin default by the compiler or not. Only features that might be handled as builtins on some architectures are returned as part of the hash. Missing features mean they are currently never handled as builtins by the compiler.</dd> 
<dt>$bf-&gt;set_option_value($option, $value)</dt> 
<dd><b>Private</b> method to set the value of a build option. Do not use outside of the dpkg project.</dd> 
<dt>$bf-&gt;get_option_value($option)</dt> 
<dd><b>Private</b> method to get the value of a build option. Do not use outside of the dpkg project.</dd> 
<dt>$bf-&gt;strip($flag, $value, $source, $maint)</dt> 
<dd>Update the build flag $flag by stripping the flags listed in $value and record its origin as $source (if defined). Record it as maintainer modified if $maint is defined and true.</dd> 
<dt>$bf-&gt;append($flag, $value, $source, $maint)</dt> 
<dd>Append the options listed in $value to the current value of the flag $flag. Record its origin as $source (if defined). Record it as maintainer modified if $maint is defined and true.</dd> 
<dt>$bf-&gt;prepend($flag, $value, $source, $maint)</dt> 
<dd>Prepend the options listed in $value to the current value of the flag $flag. Record its origin as $source (if defined). Record it as maintainer modified if $maint is defined and true.</dd> 
<dt>$bf-&gt;update_from_conffile($file, $source)</dt> 
<dd>Update the current build flags based on the configuration directives contained in $file. See <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1) for the format of the directives. <p>$source is the origin recorded for any build flag set or modified.</p> </dd> 
<dt>$bf-&gt;get($flag)</dt> 
<dd>Return the value associated to the flag. It might be undef if the flag doesn't exist.</dd> 
<dt>$bf-&gt;<b>get_feature_areas()</b></dt> 
<dd>Return the feature areas (i.e. the area values has_features will return true for).</dd> 
<dt>$bf-&gt;get_features($area)</dt> 
<dd>Return, for the given area, a hash with keys as feature names, and values as booleans indicating whether the feature is enabled or not.</dd> 
<dt>$bf-&gt;get_origin($flag)</dt> 
<dd>Return the origin associated to the flag. It might be undef if the flag doesn't exist.</dd> 
<dt>$bf-&gt;is_maintainer_modified($flag)</dt> 
<dd>Return true if the flag is modified by the maintainer.</dd> 
<dt>$bf-&gt;has_features($area)</dt> 
<dd>Returns true if the given area of features is known, and false otherwise. The only currently recognized feature areas are &quot;future&quot;, &quot;qa&quot;, &quot;sanitize&quot;, &quot;optimize&quot;, &quot;hardening&quot; and &quot;reproducible&quot;.</dd> 
<dt>$bf-&gt;has($option)</dt> 
<dd>Returns a boolean indicating whether the flags exists in the object.</dd> 
<dt>@flags = $bf-&gt;<b>list()</b></dt> 
<dd>Returns the list of flags stored in the object.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.06 (dpkg 1.21.15)</h3>
<p>New method: $bf-&gt;<b>get_feature()</b>.</p> <h3>Version 1.05 (dpkg 1.21.14)</h3>
<p>New option: 'vendor_defaults' in <b>new()</b>.</p>
<p>New methods: $bf-&gt;<b>load_vendor_defaults()</b>, $bf-&gt;<b>use_feature()</b>, $bf-&gt;<b>set_builtin()</b>, $bf-&gt;<b>get_builtins()</b>.</p> <h3>Version 1.04 (dpkg 1.20.0)</h3>
<p>New method: $bf-&gt;<b>unset()</b>.</p> <h3>Version 1.03 (dpkg 1.16.5)</h3>
<p>New method: $bf-&gt;<b>get_feature_areas()</b> to list possible values for $bf-&gt;get_features.</p>
<p>New method $bf-&gt;<b>is_maintainer_modified()</b> and new optional parameter to $bf-&gt;<b>set()</b>, $bf-&gt;<b>append()</b>, $bf-&gt;<b>prepend()</b>, $bf-&gt;<b>strip()</b>.</p> <h3>Version 1.02 (dpkg 1.16.2)</h3>
<p>New methods: $bf-&gt;<b>get_features()</b>, $bf-&gt;<b>has_features()</b>, $bf-&gt;<b>set_feature()</b>.</p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>New method: $bf-&gt;<b>prepend()</b> very similar to <b>append()</b>. Implement support of the prepend operation everywhere.</p>
<p>New method: $bf-&gt;<b>load_maintainer_config()</b> that update the build flags based on the package maintainer directives.</p> <h3>Version 1.00 (dpkg 1.15.7)</h3>
<p>Mark the module as public.</p>
