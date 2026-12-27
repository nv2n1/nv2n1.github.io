---
title: "Dpkg::BuildOptions(3)"
name: "dpkg-buildoptions"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildoptions/"
description: "Dpkg::BuildOptions – parse and update build options"
---

<p>Dpkg::BuildOptions – parse and update build options</p> <h2>DESCRIPTION</h2>
<p>This class can be used to manipulate options stored in environment variables like DEB_BUILD_OPTIONS and DEB_BUILD_MAINT_OPTIONS.</p> <h2>METHODS</h2>
<dl> 
<dt>$bo = Dpkg::BuildOptions-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::BuildOptions object. It will be initialized based on the value of the environment variable named <b>DEB_BUILD_OPTIONS</b>. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>envvar</b></dt> 
<dd>Set the environment variable name to use instead of <b>DEB_BUILD_OPTIONS</b> to initialize the build flags.</dd>
</dl> 
<dl> 
<dt>$bo-&gt;<b>reset()</b></dt> 
<dd>Reset the object to not have any option (it's empty).</dd> 
<dt>$bo-&gt;merge($content, $source)</dt> 
<dd>Merge the options set in $content and record that they come from the source $source. $source is mainly used in warning messages currently to indicate where invalid options have been detected. <p>$content is a space separated list of options with optional assigned values like &quot;nocheck parallel=2&quot;.</p> </dd> 
<dt>$bo-&gt;set($option, $value, [$source])</dt> 
<dd>Store the given option in the object with the given value. It's legitimate for a value to be undefined if the option is a simple boolean (its presence means true, its absence means false). The $source is optional and indicates where the option comes from. <p>The known options have their values checked for sanity. Options without values have their value removed and options with invalid values are discarded.</p> </dd> 
<dt>$bo-&gt;get($option)</dt> 
<dd>Return the value associated to the option. It might be undef even if the option exists. You might want to check with $bo-&gt;has($option) to verify if the option is stored in the object.</dd> 
<dt>$bo-&gt;has($option)</dt> 
<dd>Returns a boolean indicating whether the option is stored in the object.</dd> 
<dt>$bo-&gt;parse_features($option, $use_feature)</dt> 
<dd>Parse the $option values, as a set of known features to enable or disable, as specified in the $use_feature hash reference. <p>Each feature is prefixed with a '<b>+</b>' or a '<b>-</b>' character as a marker to enable or disable it. The special feature &quot;<b>all</b>&quot; can be used to act on all known features.</p> <p>Unknown or malformed features will emit warnings.</p> </dd> 
<dt>$string = $bo-&gt;output($fh)</dt> 
<dd>Return a string representation of the build options suitable to be assigned to an environment variable. Can optionally output that string to the given filehandle.</dd> 
<dt>$bo-&gt;export([$var])</dt> 
<dd>Export the build options to the given environment variable. If omitted, the environment variable defined at creation time is assumed. The value set to the variable is also returned.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.02 (dpkg 1.18.19)</h3>
<p>New method: $bo-&gt;<b>parse_features()</b>.</p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>Enable to use another environment variable instead of DEB_BUILD_OPTIONS. Thus add support for the &quot;envvar&quot; option at creation time.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
